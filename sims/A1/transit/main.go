// Command transit fits the light curve of a planet in front of a star darkened toward its limb to the TESS light
// curve of HD 209458 in sector 56. It is the simulation transit of A1, Chapter 13, and writes the data of the
// figures of the lab (lab:exo-tess-transit):
//
//	go run ./A1/transit -out A1/transit/out
//
// It reads data/A1/tess-hot-jupiter, keeps the times with the flag 0, cuts a window around each transit and divides
// it by a straight line fitted outside the transit. It folds the windows on the period, takes the mean in bins of
// 5 minutes and fits k = Rp/R*, b, a/R* and u (the model of the package model). It then fits the middle of each
// transit with that shape, fits a straight line to the middles for the period, and folds again, three times over.
// It writes fold.csv (the bins, the two models and the residuals), times.csv (the middles), profile.csv (the least
// chi^2 at fixed k), curves.csv (model curves for the figures) and summary.json. With no -out it prints the summary.
// For the comparison with Torres, Winn and Holman (2008) it also fits with their b and a/R* held, and with the
// quadratic law of limb darkening.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/A1/transit/model"
)

// The star HD 209458: its radius, R* = 1.155 RSun with an error of 0.015 RSun, from Torres, Winn and Holman (2008),
// refs/torres2008.yaml, and the nominal solar and Jovian radii of IAU 2015 Resolution B3 (the equatorial radius of
// Jupiter).
const (
	RStar    = 1.155
	SigRStar = 0.015
	RSun     = 6.957e8  // m
	RJup     = 7.1492e7 // m
	Day      = 86400.0  // s
	Out      = 0.1      // days: the times farther than this from the middle are outside the transit
	Half     = 0.35     // days: the half-width of a window
	MinOut   = 100      // the times outside the transit that a window needs
	MinBin   = 6        // the points that a bin needs
	ProfStep = 0.0005   // the step of the profile in k
	ProfN    = 4        // the profile runs from k - ProfN ProfStep to k + ProfN ProfStep
	MidSpan  = 0.02     // days: the search for the middle of a transit, +- 29 minutes
	RoundsEp = 3        // the rounds of fold, fit and ephemeris
)

// The shape of the transit of HD 209458 b from Torres, Winn and Holman (2008), Table 4 (refs/torres2008.yaml), for
// the comparison: the fit is done again with their b and aR held.
const (
	TorresK  = 0.12086
	TorresB  = 0.507
	TorresAR = 8.76
)

// Transit is a middle of a transit in times.csv and summary.json.
type Transit struct {
	N      int     `json:"n"`
	T      float64 `json:"t_btjd"`
	SigMin float64 `json:"sigma_min"`
	ResMin float64 `json:"resid_min"`
}

// Summary is the content of summary.json.
type Summary struct {
	Rows        int                  `json:"rows"`
	Good        int                  `json:"good"`
	Transits    int                  `json:"transits"`
	T0          float64              `json:"t0_btjd"`
	P           float64              `json:"period_d"`
	SigT0       float64              `json:"sigma_t0_d"`
	SigP        float64              `json:"sigma_period_d"`
	MaxResMin   float64              `json:"max_abs_resid_min"`
	RMSResMin   float64              `json:"rms_resid_min"`
	Times       []Transit            `json:"times"`
	BinMin      float64              `json:"bin_min"`
	Bins        int                  `json:"bins"`
	Sigma       float64              `json:"sigma_bin"`
	DepthData   float64              `json:"depth_data"` // 1 - the mean of the bins within 15 minutes of the middle
	KDepth      float64              `json:"k_from_depth"`
	Fit         model.Params         `json:"fit"`
	Chi2        float64              `json:"chi2"`
	Dof         int                  `json:"dof"`
	SigK        float64              `json:"sigma_k"` // from the profile, scaled by sqrt(chi2/dof) when that is above 1
	DepthModel  float64              `json:"depth_model"`
	T14h        float64              `json:"t14_h"`
	Uniform     model.Params         `json:"uniform"`
	Chi2Uniform float64              `json:"chi2_uniform"`
	RpM         float64              `json:"rp_m"`
	RpJ         float64              `json:"rp_rjup"`
	SigRpJ      float64              `json:"sigma_rp_rjup"`
	RhoStar     float64              `json:"rho_star"` // kg/m^3
	Profile     []model.ProfilePoint `json:"profile"`
	// the fit with b and aR held at the values of Torres et al., for the linear law (k and u fitted) and for the
	// quadratic law (k, u1 and u2 fitted), and the quadratic law with all five free
	TorresLinear     model.Params `json:"torres_geometry_linear"`
	Chi2TorresLinear float64      `json:"chi2_torres_geometry_linear"`
	Quad             model.Quad   `json:"quadratic"`
	Chi2Quad         float64      `json:"chi2_quadratic"`
	TorresQuad       model.Quad   `json:"torres_geometry_quadratic"`
	Chi2TorresQuad   float64      `json:"chi2_torres_geometry_quadratic"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "transit:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("transit", flag.ContinueOnError)
	fs.SetOutput(w)
	data := fs.String("data", "../data/A1/tess-hot-jupiter/extract/hd209458-s56.csv", "the light curve, from the folder sims")
	t0 := fs.Float64("t0", 2826.78, "a first guess of the middle of the first transit, BTJD")
	per := fs.Float64("p", 3.5247, "a first guess of the period, days")
	binMin := fs.Float64("bin", 5, "the width of a bin, minutes")
	out := fs.String("out", "", "output folder; with none, print the summary only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*binMin >= 1 && *binMin <= 30) {
		return fmt.Errorf("bin %g minutes is not from 1 to 30", *binMin)
	}
	if !(*per > 0.5 && *per < 14) {
		return fmt.Errorf("period %g days is not from 0.5 to 14", *per)
	}
	f, err := os.Open(*data)
	if err != nil {
		return err
	}
	obs, rows, err := model.ReadCSV(f)
	f.Close()
	if err != nil {
		return err
	}
	s, fold, uni := analyse(obs, *t0, *per, *binMin/1440)
	s.Rows = rows
	if *out == "" {
		return writeSummary(w, s)
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	cmd := "# go run ./A1/transit " + strings.Join(args, " ") + "\n"
	files := map[string]string{
		"fold.csv":    cmd + foldTable(fold, s, uni),
		"times.csv":   cmd + timesTable(s.Times),
		"profile.csv": cmd + profileTable(s.Profile),
		"curves.csv":  cmd + curvesTable(s),
	}
	for name, text := range files {
		if err := write(*out, name, text); err != nil {
			return err
		}
	}
	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	return write(*out, "summary.json", string(js)+"\n")
}

// analyse runs the rounds of fold, fit and ephemeris, then the uniform disk, the profile and the derived numbers.
func analyse(obs []model.Obs, T0, P, bw float64) (Summary, model.Fitter, model.Params) {
	s := Summary{Good: len(obs), BinMin: bw * 1440}
	p := model.Params{K: 0.12, B: 0.5, AR: 8.8, U: 0.45}
	var fit model.Fitter
	for round := 0; round < RoundsEp; round++ {
		ws := model.Windows(obs, T0, P, Half, Out, MinOut)
		bins := model.Fold(ws, bw, MinBin)
		fit = model.Fitter{Bins: bins, P: P, W: bw, Sub: 5, Sigma: model.Scatter(bins, Out)}
		p, s.Chi2 = fit.Fit(p)
		var ns []int
		var ts, sig []float64
		for _, win := range ws {
			d, e := model.MidTime(win, p, P, MidSpan)
			ns = append(ns, win.N)
			ts = append(ts, win.Tc+d)
			sig = append(sig, e)
		}
		eph, err := model.FitEphemeris(ns, ts)
		if err != nil {
			break
		}
		// count the transits from the first one
		T0, P = eph.T0+float64(ns[0])*eph.P, eph.P
		s.T0, s.P, s.SigT0, s.SigP = T0, P, eph.SigT0, eph.SigP
		s.Times, s.MaxResMin, s.RMSResMin = nil, 0, 0
		for i := range ns {
			r := eph.Resid[i] * 1440
			s.Times = append(s.Times, Transit{ns[i] - ns[0], ts[i], sig[i] * 1440, r})
			s.MaxResMin = math.Max(s.MaxResMin, math.Abs(r))
			s.RMSResMin += r * r / float64(len(ns))
		}
		s.RMSResMin = math.Sqrt(s.RMSResMin)
		s.Transits = len(ns)
	}
	// the final fold on the last ephemeris
	ws := model.Windows(obs, T0, P, Half, Out, MinOut)
	bins := model.Fold(ws, bw, MinBin)
	fit = model.Fitter{Bins: bins, P: P, W: bw, Sub: 5, Sigma: model.Scatter(bins, Out)}
	p, s.Chi2 = fit.Fit(p)
	s.Fit, s.Bins, s.Sigma, s.Dof = p, len(bins), fit.Sigma, len(bins)-4
	var mid []float64
	for _, b := range bins {
		if math.Abs(b.T) <= 15.0/1440+1e-9 {
			mid = append(mid, 1-b.F)
		}
	}
	for _, d := range mid {
		s.DepthData += d / float64(len(mid))
	}
	s.KDepth = math.Sqrt(s.DepthData)
	s.DepthModel = 1 - model.Model(0, p, P, 0, 0)
	s.T14h = model.Duration(p, P) * 24
	u0 := model.Params{K: math.Sqrt(s.DepthData), B: 0.5, AR: p.AR, U: 0}
	s.Uniform, s.Chi2Uniform = fit.Fit(u0, "u")
	var ks []float64
	for i := -ProfN; i <= ProfN; i++ {
		ks = append(ks, p.K+float64(i)*ProfStep)
	}
	s.Profile = fit.Profile(p, ks)
	s.SigK = model.Curvature(s.Profile[ProfN-1].Chi2, s.Chi2, s.Profile[ProfN+1].Chi2, ProfStep)
	if r := s.Chi2 / float64(s.Dof); r > 1 {
		s.SigK *= math.Sqrt(r)
	}
	s.RpM = p.K * RStar * RSun
	s.RpJ = s.RpM / RJup
	s.SigRpJ = s.RpJ * math.Hypot(SigRStar/RStar, s.SigK/p.K)
	s.RhoStar = model.StarDensity(p.AR, P*Day)
	s.TorresLinear, s.Chi2TorresLinear = fit.Fit(model.Params{K: p.K, B: TorresB, AR: TorresAR, U: p.U}, "b", "aR")
	s.Quad, s.Chi2Quad = fit.FitQuad(model.Quad{K: p.K, B: p.B, AR: p.AR, U1: p.U, U2: 0})
	q := s.Quad
	q.B, q.AR = TorresB, TorresAR
	s.TorresQuad, s.Chi2TorresQuad = fit.FitQuad(q, "b", "aR")
	return s, fit, s.Uniform
}

func foldTable(f model.Fitter, s Summary, uni model.Params) string {
	var b strings.Builder
	b.WriteString("t_min,flux,n,model,uniform,resid_ppm\n")
	for _, x := range f.Bins {
		m := model.Model(x.T, s.Fit, f.P, f.W, f.Sub)
		mu := model.Model(x.T, uni, f.P, f.W, f.Sub)
		fmt.Fprintf(&b, "%.1f,%.7f,%d,%.7f,%.7f,%.1f\n", x.T*1440, x.F, x.N, m, mu, (x.F-m)*1e6)
	}
	return b.String()
}

func timesTable(ts []Transit) string {
	var b strings.Builder
	b.WriteString("n,t_btjd,sigma_min,resid_min\n")
	for _, t := range ts {
		fmt.Fprintf(&b, "%d,%.5f,%.3f,%.3f\n", t.N, t.T, t.SigMin, t.ResMin)
	}
	return b.String()
}

func profileTable(ps []model.ProfilePoint) string {
	var b strings.Builder
	b.WriteString("k,chi2,b,a_over_rstar,u\n")
	for _, p := range ps {
		fmt.Fprintf(&b, "%.4f,%.3f,%.4f,%.4f,%.4f\n", p.K, p.Chi2, p.B, p.AR, p.U)
	}
	return b.String()
}

// curvesTable gives the model of the fit with no binning, the same planet in front of a disk of even brightness
// (u = 0), and the fit with b = 0 and b = 0.8 (k, aR and u as fitted), every minute from -150 to 150 minutes.
func curvesTable(s Summary) string {
	var b strings.Builder
	b.WriteString("t_min,fit,u0,b0,b08\n")
	p := s.Fit
	pu, p0, p8 := p, p, p
	pu.U, p0.B, p8.B = 0, 0, 0.8
	for m := -150; m <= 150; m++ {
		t := float64(m) / 1440
		fmt.Fprintf(&b, "%d,%.7f,%.7f,%.7f,%.7f\n", m, model.Model(t, p, s.P, 0, 0), model.Model(t, pu, s.P, 0, 0),
			model.Model(t, p0, s.P, 0, 0), model.Model(t, p8, s.P, 0, 0))
	}
	return b.String()
}

func writeSummary(w io.Writer, s Summary) error {
	fmt.Fprintf(w, "%d rows, %d with the flag 0; %d transits\n", s.Rows, s.Good, s.Transits)
	fmt.Fprintf(w, "P = %.6f +- %.6f d, T0 = %.5f +- %.5f BTJD; residuals rms %.2f min, largest %.2f min\n", s.P, s.SigP,
		s.T0, s.SigT0, s.RMSResMin, s.MaxResMin)
	fmt.Fprintf(w, "%d bins of %g min, sigma %.1f ppm; depth at the middle %.5f, k from the depth %.4f\n", s.Bins,
		s.BinMin, s.Sigma*1e6, s.DepthData, s.KDepth)
	fmt.Fprintf(w, "fit: k = %.4f +- %.4f, b = %.3f, a/R* = %.3f, u = %.3f; chi2 %.1f for %d dof\n", s.Fit.K, s.SigK,
		s.Fit.B, s.Fit.AR, s.Fit.U, s.Chi2, s.Dof)
	fmt.Fprintf(w, "uniform disk: k = %.4f, b = %.3f, a/R* = %.3f; chi2 %.1f\n", s.Uniform.K, s.Uniform.B, s.Uniform.AR,
		s.Chi2Uniform)
	fmt.Fprintf(w, "T14 = %.3f h, depth of the model %.5f; Rp = %.4g m = %.3f +- %.3f RJ; rho* = %.0f kg/m^3\n", s.T14h,
		s.DepthModel, s.RpM, s.RpJ, s.SigRpJ, s.RhoStar)
	return nil
}

func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}

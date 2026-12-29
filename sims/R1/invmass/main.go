// Command invmass computes the invariant mass of pairs of muons from their energies and momenta, counts the masses
// in histograms and fits the peaks of the J/psi and the Z. It is the simulation invmass of R1, Chapter 9, and it
// gives the numbers of the lab lab:cld-dimuons:
//
//	go run ./R1/invmass -out R1/invmass/out
//
// It reads the first 4000 events of the dimuon file of CMS (data/R1/cms-dimuons/extract/events.csv), with the
// four-vectors of both muons, and the 100 000 masses that CMS computed (masses.csv). It compares its masses with
// the column M, fits each peak in both files and compares the centres with the masses of the Review of Particle
// Physics (data/R1/pdg-masses). It writes spectrum.csv, fits.csv and summary.json. With no -out it prints the fits.
//
// With -lo, -hi and -width it fits one window of the reader's choice instead, in both files.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/R1/invmass/model"
)

// Window is a range of mass in which a peak is fitted, with the width of the bins and a first guess of the width
// of the peak, all in GeV. Key is the name of the particle in pdg-masses; it is empty for a window of the reader.
type Window struct {
	Name, Key      string
	Lo, Hi, Width  float64
	Sigma          float64
	MeanLo, MeanHi float64 // the narrower window of the plain mean, as in the lab
}

// windows are the two peaks of the lab.
var windows = []Window{
	{Name: "J/psi", Key: "J/psi(1S)", Lo: 2.8, Hi: 3.4, Width: 0.02, Sigma: 0.03, MeanLo: 3.0, MeanHi: 3.2},
	{Name: "Z", Key: "Z", Lo: 76, Hi: 106, Width: 1, Sigma: 2.5, MeanLo: 86, MeanHi: 96},
}

// Result is the fit of one window in one file, with the plain mean of the narrower window.
type Result struct {
	File      string  `json:"file"`
	Peak      string  `json:"peak"`
	Lo        float64 `json:"lo_GeV"`
	Hi        float64 `json:"hi_GeV"`
	Width     float64 `json:"bin_GeV"`
	Bins      int     `json:"bins"`
	Count     int     `json:"events_in_window"`
	A         float64 `json:"height"`
	Mu        float64 `json:"centre_GeV"`
	ErrMu     float64 `json:"centre_error_GeV"`
	Sigma     float64 `json:"sigma_GeV"`
	ErrSigma  float64 `json:"sigma_error_GeV"`
	B0        float64 `json:"background_at_middle"`
	B1        float64 `json:"background_slope_per_GeV"`
	Deviance  float64 `json:"deviance"`
	Ndf       int     `json:"ndf"`
	PDG       float64 `json:"pdg_GeV,omitempty"`
	ErrPDG    float64 `json:"pdg_error_GeV,omitempty"`
	Pull      float64 `json:"errors_from_pdg,omitempty"`
	Mean      float64 `json:"mean_GeV,omitempty"`
	ErrMean   float64 `json:"mean_error_GeV,omitempty"`
	MeanCount int     `json:"events_in_mean,omitempty"`
	MeanLo    float64 `json:"mean_lo_GeV,omitempty"`
	MeanHi    float64 `json:"mean_hi_GeV,omitempty"`
}

// Summary is the content of summary.json.
type Summary struct {
	Events       int      `json:"events"`
	Masses       int      `json:"masses"`
	MaxDiff      float64  `json:"largest_difference_from_column_M_GeV"`
	MaxDiffEvent string   `json:"event_of_largest_difference"`
	MuonMass     float64  `json:"muon_mass_from_median_of_E2_minus_p2_GeV"`
	NegativeE2P2 int      `json:"muons_with_negative_E2_minus_p2"`
	Fits         []Result `json:"fits"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "invmass:", err)
		os.Exit(1)
	}
}

// table reads a CSV file with a header and returns the index of each column and the rows.
func table(path string) (map[string]int, [][]string, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, nil, err
	}
	defer f.Close()
	r := csv.NewReader(f)
	r.Comment = '#'
	rows, err := r.ReadAll()
	if err != nil {
		return nil, nil, fmt.Errorf("%s: %v", path, err)
	}
	if len(rows) < 2 {
		return nil, nil, fmt.Errorf("%s: no rows", path)
	}
	col := map[string]int{}
	for i, h := range rows[0] {
		col[strings.TrimSpace(h)] = i
	}
	return col, rows[1:], nil
}

func number(path string, row []string, col map[string]int, name string) (float64, error) {
	i, ok := col[name]
	if !ok {
		return 0, fmt.Errorf("%s: no column %s", path, name)
	}
	v, err := strconv.ParseFloat(strings.TrimSpace(row[i]), 64)
	if err != nil {
		return 0, fmt.Errorf("%s: %v", path, err)
	}
	return v, nil
}

// Event is one event of events.csv: the two muons and the mass that CMS wrote in the column M.
type Event struct {
	ID    string
	Mu1   model.Vector
	Mu2   model.Vector
	MFile float64
}

func readEvents(path string) ([]Event, error) {
	col, rows, err := table(path)
	if err != nil {
		return nil, err
	}
	var evs []Event
	for _, r := range rows {
		var v [9]float64
		for k, name := range []string{"E1", "px1", "py1", "pz1", "E2", "px2", "py2", "pz2", "M"} {
			if v[k], err = number(path, r, col, name); err != nil {
				return nil, err
			}
		}
		id := ""
		if i, ok := col["Run"]; ok {
			id = r[i]
		}
		if i, ok := col["Event"]; ok {
			id += "/" + r[i]
		}
		evs = append(evs, Event{id, model.Vector{E: v[0], Px: v[1], Py: v[2], Pz: v[3]},
			model.Vector{E: v[4], Px: v[5], Py: v[6], Pz: v[7]}, v[8]})
	}
	return evs, nil
}

func readMasses(path string) ([]float64, error) {
	col, rows, err := table(path)
	if err != nil {
		return nil, err
	}
	ms := make([]float64, len(rows))
	for i, r := range rows {
		if ms[i], err = number(path, r, col, "M_GeV"); err != nil {
			return nil, err
		}
	}
	return ms, nil
}

// readPDG returns the mass and its uncertainty of each particle in pdg-masses.
func readPDG(path string) (map[string][2]float64, error) {
	col, rows, err := table(path)
	if err != nil {
		return nil, err
	}
	out := map[string][2]float64{}
	for _, r := range rows {
		m, err := number(path, r, col, "mass_GeV")
		if err != nil {
			return nil, err
		}
		e, err := number(path, r, col, "mass_err_GeV")
		if err != nil {
			return nil, err
		}
		out[r[col["particle"]]] = [2]float64{m, e}
	}
	return out, nil
}

// fit fits the window w in the masses ms of the file named file.
func fit(file string, ms []float64, w Window, pdg map[string][2]float64) (Result, error) {
	nb := int(math.Round((w.Hi - w.Lo) / w.Width))
	x, n := model.Hist(ms, w.Lo, w.Hi, nb)
	total, top := 0.0, 0.0
	for _, c := range n {
		total += c
		top = math.Max(top, c)
	}
	if total < 20 {
		return Result{}, fmt.Errorf("%s: only %.0f events from %g to %g GeV", file, total, w.Lo, w.Hi)
	}
	edge := math.Max((n[0]+n[1]+n[nb-2]+n[nb-1])/4, 0.5)
	mid := 0.5 * (w.Lo + w.Hi)
	guess := model.Peak{A: math.Max(top-edge, 1), Mu: mid, Sigma: w.Sigma, B0: edge, X0: mid}
	if m, ok := pdg[w.Key]; ok && m[0] > w.Lo && m[0] < w.Hi {
		guess.Mu = m[0]
	} else {
		// the bin with the most events
		for i, c := range n {
			if c == top {
				guess.Mu = x[i]
				break
			}
		}
	}
	f, err := model.FitPeak(x, n, guess)
	if err != nil {
		return Result{}, fmt.Errorf("%s, %s: %v", file, w.Name, err)
	}
	r := Result{File: file, Peak: w.Name, Lo: w.Lo, Hi: w.Hi, Width: w.Width, Bins: nb, Count: int(total),
		A: f.A, Mu: f.Mu, ErrMu: f.ErrMu, Sigma: f.Sigma, ErrSigma: f.ErrSigma, B0: f.B0, B1: f.B1,
		Deviance: f.Deviance, Ndf: f.Ndf}
	if m, ok := pdg[w.Key]; ok {
		r.PDG, r.ErrPDG = m[0], m[1]
		r.Pull = (f.Mu - m[0]) / math.Hypot(f.ErrMu, m[1])
	}
	if w.MeanHi > w.MeanLo {
		r.Mean, r.ErrMean, r.MeanCount = model.Window(ms, w.MeanLo, w.MeanHi)
		r.MeanLo, r.MeanHi = w.MeanLo, w.MeanHi
	}
	return r, nil
}

func show(w io.Writer, rs []Result) {
	for _, r := range rs {
		fmt.Fprintf(w, "%-11s %-6s %g to %g GeV in bins of %g: %d events, centre %.5g +- %.2g GeV, sigma %.3g GeV, deviance %.1f for %d",
			r.File, r.Peak, r.Lo, r.Hi, r.Width, r.Count, r.Mu, r.ErrMu, r.Sigma, r.Deviance, r.Ndf)
		if r.PDG > 0 {
			fmt.Fprintf(w, "; PDG %.5g, %.1f errors away", r.PDG, r.Pull)
		}
		fmt.Fprintln(w)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("invmass", flag.ContinueOnError)
	fs.SetOutput(w)
	evPath := fs.String("events", "../data/R1/cms-dimuons/extract/events.csv", "the events with the four-vectors, from the folder sims")
	msPath := fs.String("masses", "../data/R1/cms-dimuons/extract/masses.csv", "the 100 000 masses of CMS")
	pdgPath := fs.String("pdg", "../data/R1/pdg-masses/extract/masses.csv", "the masses of the Review of Particle Physics")
	lo := fs.Float64("lo", 0, "the lower end of a window of your own, in GeV")
	hi := fs.Float64("hi", 0, "the upper end of the window, in GeV")
	width := fs.Float64("width", 0, "the width of the bins in the window, in GeV")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the fits")
	if err := fs.Parse(args); err != nil {
		return err
	}
	own := *lo != 0 || *hi != 0 || *width != 0
	if own {
		switch {
		case !(*lo >= 0.3 && *hi <= 300 && *hi > *lo):
			return errors.New("need a window with 0.3 <= lo < hi <= 300 GeV")
		case !(*width > 0):
			return errors.New("need a positive width of the bins")
		case (*hi-*lo) / *width < 8 || (*hi-*lo) / *width > 10000:
			return errors.New("need from 8 to 10 000 bins in the window")
		}
	}
	evs, err := readEvents(*evPath)
	if err != nil {
		return err
	}
	all, err := readMasses(*msPath)
	if err != nil {
		return err
	}
	pdg, err := readPDG(*pdgPath)
	if err != nil {
		return err
	}
	s := Summary{Events: len(evs), Masses: len(all)}
	mine := make([]float64, len(evs))
	var sq []float64
	for i, e := range evs {
		mine[i] = model.Mass(e.Mu1, e.Mu2)
		if d := math.Abs(mine[i] - e.MFile); d > s.MaxDiff {
			s.MaxDiff, s.MaxDiffEvent = d, e.ID
		}
		for _, m := range []model.Vector{e.Mu1, e.Mu2} {
			sq = append(sq, m.Square())
			if m.Square() < 0 {
				s.NegativeE2P2++
			}
		}
	}
	s.MuonMass = math.Sqrt(model.Median(sq))

	ws := windows
	if own {
		ws = []Window{{Name: "own", Lo: *lo, Hi: *hi, Width: *width, Sigma: 10 * *width}}
	}
	for _, win := range ws {
		for _, set := range []struct {
			name string
			ms   []float64
		}{{"events.csv", mine}, {"masses.csv", all}} {
			r, err := fit(set.name, set.ms, win, pdg)
			if err != nil {
				return err
			}
			s.Fits = append(s.Fits, r)
		}
	}
	fmt.Fprintf(w, "%d events: the largest difference from the column M is %.4f GeV; the muon mass from the median of E^2 - p^2 is %.5f GeV\n",
		s.Events, s.MaxDiff, s.MuonMass)
	show(w, s.Fits)
	if *out == "" || own {
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	head := "# invmass " + strings.Join(args, " ") + "\n"
	var b strings.Builder
	b.WriteString(head + "lo_GeV,hi_GeV,events_csv,masses_csv\n")
	edges, ne := model.LogHist(mine, 0.3, 300, 300)
	_, na := model.LogHist(all, 0.3, 300, 300)
	for i := range ne {
		fmt.Fprintf(&b, "%.5g,%.5g,%.0f,%.0f\n", edges[i], edges[i+1], ne[i], na[i])
	}
	if err := os.WriteFile(filepath.Join(*out, "spectrum.csv"), []byte(b.String()), 0o644); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "file,peak,lo_GeV,hi_GeV,bin_GeV,events,centre_GeV,centre_error_GeV,sigma_GeV,sigma_error_GeV,deviance,ndf,pdg_GeV,errors_from_pdg\n")
	for _, r := range s.Fits {
		fmt.Fprintf(&b, "%s,%s,%g,%g,%g,%d,%.6g,%.2g,%.4g,%.2g,%.1f,%d,%g,%.2f\n", r.File, r.Peak, r.Lo, r.Hi, r.Width,
			r.Count, r.Mu, r.ErrMu, r.Sigma, r.ErrSigma, r.Deviance, r.Ndf, r.PDG, r.Pull)
	}
	if err := os.WriteFile(filepath.Join(*out, "fits.csv"), []byte(b.String()), 0o644); err != nil {
		return err
	}
	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(js, '\n'), 0o644)
}

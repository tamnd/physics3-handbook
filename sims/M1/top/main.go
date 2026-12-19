// Command top integrates a heavy symmetric top in its Euler angles with RK4 and writes the data for M1, Chapter 9
// (angular momentum):
//
//	go run ./M1/top -out M1/top/out
//
// The default top is the bicycle wheel of ex:bicycle-wheel-precession: the mass 2.0 kg, the radius of gyration
// 0.30 m about the axle, the centre 0.20 m from the pivot, the axle let go level. It writes rate.csv (the mean
// precession rate against the spin, from the integration and from the exact integrals, next to the slow-precession
// rate M g d/(I3 omega3)), path-fast.csv, path-slow.csv and path-push.csv (the nodding path of the axle) and
// summary.json.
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
)

const deg = 180 / math.Pi

// Path is one path of the axle in summary.json.
type Path struct {
	File     string  `json:"file"`
	Omega3   float64 `json:"omega3"`
	Hz       float64 `json:"f_hz"`
	DPhi0    float64 `json:"dphi0"`           // the precession rate at the release, rad/s
	Slow     float64 `json:"slow"`            // M g d/(I3 omega3)
	Mean     float64 `json:"mean"`            // the mean precession rate from the integration
	Period   float64 `json:"period"`          // the period of the nodding from the integration
	Fast     float64 `json:"fast"`            // 2 pi I1/(I3 omega3), the period of the nodding of a fast top
	ThetaMin float64 `json:"theta_min"`       // degrees
	ThetaMax float64 `json:"theta_max"`       // degrees
	Bound    float64 `json:"bound,omitempty"` // the largest tilt from E and p_phi, degrees (at rest only)
	Dip      float64 `json:"dip"`             // theta_max - theta_min, degrees
	MaxE     float64 `json:"max_energy"`
	MaxPPhi  float64 `json:"max_pphi"`
	MaxPPsi  float64 `json:"max_ppsi"`
}

// Summary is the content of summary.json.
type Summary struct {
	M         float64 `json:"m"`
	K         float64 `json:"k"`
	D         float64 `json:"d"`
	G         float64 `json:"g"`
	I1        float64 `json:"i1"`
	I3        float64 `json:"i3"`
	Theta0    float64 `json:"theta0"`
	Steps     int     `json:"steps"` // steps for each period of the nodding
	Periods   int     `json:"periods"`
	Paths     []Path  `json:"paths"`
	Rows      int     `json:"rate_rows"`
	MaxMean   float64 `json:"rate_max_mean"`   // the largest relative difference of the mean rate from Quad
	MaxPeriod float64 `json:"rate_max_period"` // the same for the period
	MaxE      float64 `json:"rate_max_energy"`
	Within1   float64 `json:"within_1pc"`  // the smallest spin of the table above which mean/slow is within 1 %
	Within10  float64 `json:"within_10pc"` // the same within 10 %
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "top:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, integrates, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("top", flag.ContinueOnError)
	m := fs.Float64("m", 2.0, "the mass, kg")
	k := fs.Float64("k", 0.30, "the radius of gyration about the axle, m")
	d := fs.Float64("d", 0.20, "the distance from the pivot to the centre, m")
	g := fs.Float64("g", 9.81, "the gravity, m/s^2")
	th0 := fs.Float64("theta0", 90, "the tilt of the axle from the upward vertical at the release, degrees")
	fast := fs.Float64("fast", 10, "the spin of path-fast.csv, turns each second")
	slow := fs.Float64("slow", 20, "the spin of path-slow.csv and path-push.csv, rad/s")
	push := fs.Float64("push", -1, "the precession rate at the release of path-push.csv, in units of M g d/(I3 omega3)")
	wmin := fs.Float64("wmin", 5, "the smallest spin of rate.csv, rad/s")
	wmax := fs.Float64("wmax", 80, "the largest spin of rate.csv, rad/s")
	wstep := fs.Float64("wstep", 2.5, "the spin step of rate.csv, rad/s")
	periods := fs.Int("periods", 20, "the periods of the nodding for each rate")
	steps := fs.Int("steps", 2000, "the RK4 steps for each period of the nodding")
	turns := fs.Int("turns", 4, "the periods of the nodding in each path")
	every := fs.Int("every", 10, "keep one point of a path in this many steps")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *m <= 0 || *k <= 0 || *d <= 0 || *g <= 0 || *th0 <= 0 || *th0 >= 180 || *fast <= 0 || *slow <= 0 ||
		*wmin <= 0 || *wmax < *wmin || *wstep <= 0 || *periods < 1 || *steps < 100 || *turns < 1 || *every < 1 {
		return fmt.Errorf("need positive m, k, d, g, spins and steps, 0 < theta0 < 180 and wmin <= wmax")
	}
	tp := Top{M: *m, L: *d, I1: *m * (*k**k/2 + *d**d), I3: *m * *k * *k, G: *g}
	theta0 := *th0 / deg
	sum := Summary{M: *m, K: *k, D: *d, G: *g, I1: tp.I1, I3: tp.I3, Theta0: *th0, Steps: *steps, Periods: *periods}
	head := fmt.Sprintf("# top -m %g -k %g -d %g -g %g -theta0 %g (I1 = M (k^2/2 + d^2) = %.6g, I3 = M k^2 = %.6g)\n",
		*m, *k, *d, *g, *th0, tp.I1, tp.I3)

	var b strings.Builder
	b.WriteString(head + "omega3,f_hz,slow,mean,mean_exact,mean_over_slow,period,period_exact,fast_period," +
		"theta_max_deg,bound_deg\n")
	sum.Within1, sum.Within10 = -1, -1
	for i := 0; ; i++ {
		w3 := *wmin + float64(i)**wstep
		if w3 > *wmax+1e-9 {
			break
		}
		per, mean := tp.Quad(theta0, w3, 4000)
		tr := tp.Measure(Release(theta0, w3, 0), per, *periods, *steps)
		_, bound := tp.Bounds(theta0, w3)
		slw := tp.Slow(w3)
		sum.MaxMean = math.Max(sum.MaxMean, math.Abs(tr.Mean-mean)/mean)
		sum.MaxPeriod = math.Max(sum.MaxPeriod, math.Abs(tr.Period-per)/per)
		sum.MaxE = math.Max(sum.MaxE, tr.MaxE)
		r := tr.Mean / slw
		if math.Abs(r-1) > 0.01 {
			sum.Within1 = -1
		} else if sum.Within1 < 0 {
			sum.Within1 = w3
		}
		if math.Abs(r-1) > 0.10 {
			sum.Within10 = -1
		} else if sum.Within10 < 0 {
			sum.Within10 = w3
		}
		fmt.Fprintf(&b, "%g,%.6f,%.9f,%.9f,%.9f,%.9f,%.9f,%.9f,%.9f,%.6f,%.6f\n", w3, w3/(2*math.Pi), slw, tr.Mean,
			mean, r, tr.Period, per, 2*math.Pi*tp.I1/(tp.I3*w3), tr.ThetaMax*deg, bound*deg)
		sum.Rows++
	}
	if err := write(*out, "rate.csv", b.String()); err != nil {
		return err
	}

	runs := []struct {
		file      string
		w3, dphi0 float64
	}{
		{"path-fast.csv", 2 * math.Pi * *fast, 0},
		{"path-slow.csv", *slow, 0},
		{"path-push.csv", *slow, *push * tp.Slow(*slow)},
	}
	for _, rn := range runs {
		per, _ := tp.Quad(theta0, rn.w3, 4000)
		s0 := Release(theta0, rn.w3, rn.dphi0)
		tr := tp.Measure(s0, per, *periods, *steps)
		p := Path{File: rn.file, Omega3: rn.w3, Hz: rn.w3 / (2 * math.Pi), DPhi0: rn.dphi0, Slow: tp.Slow(rn.w3),
			Mean: tr.Mean, Period: tr.Period, Fast: 2 * math.Pi * tp.I1 / (tp.I3 * rn.w3),
			ThetaMin: tr.ThetaMin * deg, ThetaMax: tr.ThetaMax * deg, Dip: (tr.ThetaMax - tr.ThetaMin) * deg,
			MaxE: tr.MaxE, MaxPPhi: tr.MaxPPhi, MaxPPsi: tr.MaxPPsi}
		if rn.dphi0 == 0 {
			_, bd := tp.Bounds(theta0, rn.w3)
			p.Bound = bd * deg
		}
		sum.Paths = append(sum.Paths, p)

		b.Reset()
		fmt.Fprintf(&b, "%s# omega3 %.9g rad/s, phi' %.9g rad/s at the release; x, y, z: the unit vector along the "+
			"axle, z up\nt,theta_deg,phi_deg,dphi,x,y,z\n", head, rn.w3, rn.dphi0)
		h := tr.Period / float64(*steps)
		n := 0
		tp.Run(s0, float64(*turns)*tr.Period, h, func(s State, t float64) {
			if n%*every == 0 {
				st, ct := math.Sincos(s.Th)
				sp, cp := math.Sincos(s.Ph)
				fmt.Fprintf(&b, "%.6f,%.6f,%.6f,%.6f,%.9f,%.9f,%.9f\n", t, s.Th*deg, s.Ph*deg, s.DPh, st*cp, st*sp, ct)
			}
			n++
		})
		if err := write(*out, rn.file, b.String()); err != nil {
			return err
		}
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "rate: %d spins from %g to %g rad/s; mean rate to %.2e of the integrals, period to %.2e, energy "+
		"to %.2e; mean/slow within 1%% from %g rad/s, within 10%% from %g rad/s\n", sum.Rows, *wmin, *wmax,
		sum.MaxMean, sum.MaxPeriod, sum.MaxE, sum.Within1, sum.Within10)
	for _, p := range sum.Paths {
		fmt.Fprintf(w, "%s: omega3 %.4g rad/s, phi' %.4g at the release, slow %.4f, mean %.4f rad/s, period %.4f s "+
			"(fast %.4f), theta %.3f to %.3f degrees, dip %.3f\n", p.File, p.Omega3, p.DPhi0, p.Slow, p.Mean, p.Period,
			p.Fast, p.ThetaMin, p.ThetaMax, p.Dip)
	}
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}

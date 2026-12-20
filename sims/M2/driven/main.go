// Command driven drives a damped oscillator with a sine-wave force by RK4 and writes the data for M2, Chapter 3
// (driven oscillations and resonance):
//
//	go run ./M2/driven -out M2/driven/out
//
// The oscillator is x” + gamma x' + w0^2 x = F0 cos(w t) with f0 = 1 Hz (T0 = 1 s) and F0 = w0^2, so that the
// static displacement F0/w0^2 is 1 and the amplitude is in units of it. For each frequency the oscillator starts at
// rest and runs until the transient has gone, and x is then projected on the cosine and the sine of the drive. The
// files are response.csv (the amplitude, the lag and the mean power for several Q), regions.csv (the motion below,
// at and above resonance), buildup.csv (the start at resonance), beats.csv (the start near resonance),
// transmission.csv (a mass on a spring driven through the spring) and summary.json.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

// Curve is the response for one Q in summary.json. Angular frequencies are over w0, amplitudes over F0/w0^2.
type Curve struct {
	Q       float64 `json:"q"`
	PeakW   float64 `json:"peak_omega"`        // the drive of the largest amplitude
	PeakWF  float64 `json:"peak_omega_exact"`  // sqrt(1 - 1/(2 Q^2))
	PeakA   float64 `json:"peak_amp"`          // the largest amplitude
	PeakAF  float64 `json:"peak_amp_exact"`    // Q/sqrt(1 - 1/(4 Q^2))
	ResA    float64 `json:"amp_at_omega0"`     // Q
	ResLag  float64 `json:"lag_at_omega0_deg"` // 90
	W1      float64 `json:"omega1"`            // the half-power points of the mean power
	W2      float64 `json:"omega2"`
	W1F     float64 `json:"omega1_exact"` // sqrt(1 + 1/(4 Q^2)) -+ 1/(2 Q)
	W2F     float64 `json:"omega2_exact"`
	Width   float64 `json:"width"` // omega2 - omega1, = 1/Q
	QWidth  float64 `json:"q_from_width"`
	Lag1    float64 `json:"lag1_deg"` // 45
	Lag2    float64 `json:"lag2_deg"` // 135
	AmpErr  float64 `json:"amp_error"`
	LagErr  float64 `json:"lag_error"`
	PowErr  float64 `json:"power_error"`
	Samples int     `json:"points"`
}

// Summary is the content of summary.json.
type Summary struct {
	F0       float64   `json:"f0"`
	Omega0   float64   `json:"omega0"`
	Steps    int       `json:"steps"`
	Curves   []Curve   `json:"curves"`
	BuildQ   float64   `json:"build_q"`
	Build    float64   `json:"build_63"`       // the time for the swing at w0 to reach 1 - 1/e of the steady amplitude, s
	BuildF   float64   `json:"build_63_exact"` // 2Q/w0
	BuildErr float64   `json:"build_error"`    // the largest error of x against the exact start, in units of Q
	BeatQ    float64   `json:"beat_q"`
	BeatW    float64   `json:"beat_omega"`  // the drive, over w0
	BeatT    float64   `json:"beat_period"` // 2 pi/|w - omega_d|, s
	BeatErr  float64   `json:"beat_error"`  // the largest error of x against the exact start, in units of F0/w0^2
	BeatAmp  float64   `json:"beat_steady_amp"`
	BeatMax  float64   `json:"beat_max"` // the largest |x| in the run
	RegionQ  float64   `json:"region_q"`
	RegErr   float64   `json:"region_error"` // the largest drift from the steady motion over 3 periods
	Regions  []Region  `json:"regions"`
	TransQ   []float64 `json:"transmission_q"`
	TransX   []float64 `json:"transmission_at_sqrt2"` // the ratio at w = sqrt(2) w0, 1 for every Q
	TransErr float64   `json:"transmission_error"`
}

// Region is one drive of regions.csv.
type Region struct {
	W   float64 `json:"omega"`
	Amp float64 `json:"amp"`
	Lag float64 `json:"lag_deg"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "driven:", err)
		os.Exit(1)
	}
}

func parseList(s, name string, least float64) ([]float64, error) {
	var xs []float64
	for _, f := range strings.Split(s, ",") {
		x, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || x <= least {
			return nil, fmt.Errorf("bad %s %q", name, f)
		}
		xs = append(xs, x)
	}
	return xs, nil
}

// run parses the flags in args, drives the oscillators, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("driven", flag.ContinueOnError)
	f0 := fs.Float64("f0", 1, "the natural frequency w0/(2 pi), Hz")
	steps := fs.Int("steps", 200, "the RK4 steps in each period")
	qlist := fs.String("q", "1,2,5,10,30", "the Q of the response curves (above 1/sqrt(2), for a peak)")
	points := fs.Int("points", 150, "the points on each curve, w/w0 from 3/points to 3")
	bq := fs.Float64("build-q", 10, "the Q of the start at resonance")
	beatQ := fs.Float64("beat-q", 30, "the Q of the start near resonance")
	beatW := fs.Float64("beat-w", 0.9, "the drive of the start near resonance, over w0")
	regQ := fs.Float64("region-q", 5, "the Q of the motion below, at and above resonance")
	tlist := fs.String("tq", "1,2,5,10", "the Q of the transmission curves")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	qs, err := parseList(*qlist, "Q", 1/math.Sqrt2)
	if err != nil {
		return err
	}
	tqs, err := parseList(*tlist, "Q", 0.5)
	if err != nil {
		return err
	}
	if *f0 <= 0 || *steps < 20 || *points < 3 || *bq <= 0.5 || *beatQ <= 0.5 || *beatW <= 0 || *regQ <= 0.5 {
		return fmt.Errorf("need positive f0 and beat-w, steps >= 20, points >= 3 and each Q above 1/2")
	}
	head := fmt.Sprintf("# driven -f0 %g -steps %d -q %s -points %d -build-q %g -beat-q %g -beat-w %g -region-q %g -tq %s\n",
		*f0, *steps, *qlist, *points, *bq, *beatQ, *beatW, *regQ, *tlist)
	w0 := 2 * math.Pi * *f0
	T0 := 1 / *f0
	F := w0 * w0
	sum := Summary{F0: *f0, Omega0: w0, Steps: *steps}

	// The response curves.
	var b strings.Builder
	b.WriteString(head + "q,omega_over_omega0,amp,amp_exact,lag_deg,lag_exact_deg,power,power_exact\n")
	for _, q := range qs {
		o := Osc{W0: w0, Gamma: w0 / q}
		cv := Curve{Q: q, Samples: *points}
		for k := 1; k <= *points; k++ {
			x := 3 * float64(k) / float64(*points)
			wd := x * w0
			a, lag, p := o.Steady(Drive{Fc: F, W: wd}, *steps)
			ae, le := o.Amp(F, wd), o.Lag(wd)
			pe := o.Gamma * wd * wd * ae * ae / 2
			cv.AmpErr = math.Max(cv.AmpErr, math.Abs(a/ae-1))
			cv.LagErr = math.Max(cv.LagErr, math.Abs(lag-le))
			cv.PowErr = math.Max(cv.PowErr, math.Abs(p/pe-1))
			fmt.Fprintf(&b, "%g,%.4f,%.9e,%.9e,%.6f,%.6f,%.9e,%.9e\n", q, x, a, ae, lag*180/math.Pi, le*180/math.Pi,
				p, pe)
		}
		amp := func(wd float64) float64 { a, _, _ := o.Steady(Drive{Fc: F, W: wd}, *steps); return a }
		pw, pa := o.Peak()
		cv.PeakWF, cv.PeakAF = pw/w0, pa
		cv.PeakW = Golden(amp, w0*math.Max(0.3, 1-1/q), w0, 50) / w0
		cv.PeakA = amp(cv.PeakW * w0)
		var lag, pmax float64
		cv.ResA, lag, pmax = o.Steady(Drive{Fc: F, W: w0}, *steps)
		cv.ResLag = lag * 180 / math.Pi
		half := func(wd float64) float64 { _, _, p := o.Steady(Drive{Fc: F, W: wd}, *steps); return p - pmax/2 }
		w1, w2 := o.HalfPower()
		cv.W1F, cv.W2F = w1/w0, w2/w0
		cv.W1 = Bisect(half, w0*math.Max(0.05, 1-1/q), w0) / w0
		cv.W2 = Bisect(half, w0, w0*(1+1/q)) / w0
		cv.Width = cv.W2 - cv.W1
		cv.QWidth = 1 / cv.Width
		_, l1, _ := o.Steady(Drive{Fc: F, W: cv.W1 * w0}, *steps)
		_, l2, _ := o.Steady(Drive{Fc: F, W: cv.W2 * w0}, *steps)
		cv.Lag1, cv.Lag2 = l1*180/math.Pi, l2*180/math.Pi
		sum.Curves = append(sum.Curves, cv)
	}
	if err := write(*out, "response.csv", b.String()); err != nil {
		return err
	}

	// The motion below, at and above resonance, started on the steady motion, over 3 periods T0.
	sum.RegionQ = *regQ
	ro := Osc{W0: w0, Gamma: w0 / *regQ}
	ws := []float64{0.5, 1, 2}
	h := T0 / float64(*steps*4)
	n := 3 * *steps * 4
	var rr [3][]State
	for i, x := range ws {
		d := Drive{Fc: F, W: x * w0}
		// the steady motion Re(F Response e^{i w t}) at t = 0
		r := complex(F, 0) * ro.Response(d.W)
		x0, v0 := real(r), real(complex(0, d.W)*r)
		rr[i] = ro.Run(d, State{x0, v0}, h, n)
		for k, s := range rr[i] {
			t := float64(k) * h
			xs := F * ro.Amp(1, d.W) * math.Cos(d.W*t-ro.Lag(d.W))
			sum.RegErr = math.Max(sum.RegErr, math.Abs(s.X-xs)/ro.Amp(F, d.W))
		}
		sum.Regions = append(sum.Regions, Region{W: x, Amp: ro.Amp(F, d.W), Lag: ro.Lag(d.W) * 180 / math.Pi})
	}
	b.Reset()
	b.WriteString(head + "t,force_low,x_low,force_res,x_res,force_high,x_high\n")
	for k := 0; k <= n; k += 4 {
		t := float64(k) * h
		fmt.Fprintf(&b, "%.4f", t)
		for i, x := range ws {
			fmt.Fprintf(&b, ",%.9f,%.9f", math.Cos(x*w0*t), rr[i][k].X)
		}
		b.WriteString("\n")
	}
	if err := write(*out, "regions.csv", b.String()); err != nil {
		return err
	}

	// The start at resonance from rest: x = A (sin(w0 t) - (w0/omega_d) e^{-gamma t/2} sin(omega_d t)), A = Q.
	sum.BuildQ = *bq
	bo := Osc{W0: w0, Gamma: w0 / *bq}
	d := Drive{Fc: F, W: w0}
	h = T0 / float64(*steps)
	n = int(math.Ceil(8**bq/(2*math.Pi))) * *steps
	st := bo.Run(d, State{}, h, n)
	A := bo.Amp(F, w0)
	b.Reset()
	b.WriteString(head + "t,x,x_exact,envelope\n")
	var mt, mx []float64
	for k, s := range st {
		t := float64(k) * h
		x, _ := bo.Exact(d, 0, 0, t)
		sum.BuildErr = math.Max(sum.BuildErr, math.Abs(s.X-x)/A)
		if k%(max(1, *steps/50)) == 0 {
			fmt.Fprintf(&b, "%.4f,%.9f,%.9f,%.9f\n", t, s.X, x, A*(1-math.Exp(-bo.Gamma*t/2)))
		}
		if k > 0 && k < n && math.Abs(s.X) >= math.Abs(st[k-1].X) && math.Abs(s.X) > math.Abs(st[k+1].X) {
			mt, mx = append(mt, t), append(mx, math.Abs(s.X))
		}
	}
	if err := write(*out, "buildup.csv", b.String()); err != nil {
		return err
	}
	sum.BuildF = 2 * *bq / w0
	for i := 1; i < len(mx); i++ {
		if lim := A * (1 - 1/math.E); mx[i] >= lim && mx[i-1] < lim {
			sum.Build = mt[i-1] + (lim-mx[i-1])/(mx[i]-mx[i-1])*(mt[i]-mt[i-1])
			break
		}
	}

	// The start near resonance from rest: beats at |w - omega_d| that die away.
	sum.BeatQ, sum.BeatW = *beatQ, *beatW
	eo := Osc{W0: w0, Gamma: w0 / *beatQ}
	d = Drive{Fc: F, W: *beatW * w0}
	sum.BeatT = 2 * math.Pi / math.Abs(d.W-eo.Wd())
	sum.BeatAmp = eo.Amp(F, d.W)
	n = int(math.Ceil(6*sum.BeatT/T0)) * *steps
	st = eo.Run(d, State{}, h, n)
	b.Reset()
	b.WriteString(head + "t,x,x_exact,steady\n")
	for k, s := range st {
		t := float64(k) * h
		x, _ := eo.Exact(d, 0, 0, t)
		sum.BeatErr = math.Max(sum.BeatErr, math.Abs(s.X-x))
		sum.BeatMax = math.Max(sum.BeatMax, math.Abs(s.X))
		if k%(max(1, *steps/50)) == 0 {
			fmt.Fprintf(&b, "%.4f,%.9f,%.9f,%.9f\n", t, s.X, x, sum.BeatAmp*math.Cos(d.W*t-eo.Lag(d.W)))
		}
	}
	if err := write(*out, "beats.csv", b.String()); err != nil {
		return err
	}

	// A mass on a spring whose far end moves as Y cos(w t): x'' + gamma (x' - y') + w0^2 (x - y) = 0, the force
	// Y (w0^2 cos(w t) - gamma w sin(w t)). The ratio X/Y is 1 at w = sqrt(2) w0 for every Q.
	b.Reset()
	b.WriteString(head + "q,omega_over_omega0,ratio,ratio_exact\n")
	sum.TransQ = tqs
	for _, q := range tqs {
		o := Osc{W0: w0, Gamma: w0 / q}
		ratio := func(wd float64) float64 {
			a, _, _ := o.Steady(Drive{Fc: w0 * w0, Fs: -o.Gamma * wd, W: wd}, *steps)
			return a
		}
		exact := func(wd float64) float64 {
			return math.Hypot(w0*w0, o.Gamma*wd) * o.Amp(1, wd)
		}
		for k := 1; k <= 100; k++ {
			wd := 3 * float64(k) / 100 * w0
			r, re := ratio(wd), exact(wd)
			sum.TransErr = math.Max(sum.TransErr, math.Abs(r/re-1))
			fmt.Fprintf(&b, "%g,%.2f,%.9e,%.9e\n", q, wd/w0, r, re)
		}
		sum.TransX = append(sum.TransX, ratio(math.Sqrt2*w0))
	}
	if err := write(*out, "transmission.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}

	fmt.Fprintf(w, "driven: f0 = %g Hz, w0 = %.6f rad/s, F0/w0^2 = 1, %d steps in a period\n", *f0, w0, *steps)
	for _, c := range sum.Curves {
		fmt.Fprintf(w, "Q = %g: peak at %.6f w0 (exact %.6f), amplitude %.6f (exact %.6f); at w0 %.6f and %.4f deg; "+
			"half power at %.6f and %.6f w0 (exact %.6f, %.6f), width %.6f, Q %.4f, lags %.3f and %.3f deg; errors "+
			"amp %.1e, lag %.1e rad, power %.1e\n", c.Q, c.PeakW, c.PeakWF, c.PeakA, c.PeakAF, c.ResA, c.ResLag, c.W1,
			c.W2, c.W1F, c.W2F, c.Width, c.QWidth, c.Lag1, c.Lag2, c.AmpErr, c.LagErr, c.PowErr)
	}
	for _, r := range sum.Regions {
		fmt.Fprintf(w, "Q = %g at %g w0: amplitude %.6f, lag %.3f deg\n", *regQ, r.W, r.Amp, r.Lag)
	}
	fmt.Fprintf(w, "regions: drift from the steady motion %.1e\n", sum.RegErr)
	fmt.Fprintf(w, "build-up, Q = %g: 1 - 1/e of the amplitude at %.4f s (2Q/w0 = %.4f s), error %.1e\n", *bq,
		sum.Build, sum.BuildF, sum.BuildErr)
	fmt.Fprintf(w, "beats, Q = %g at %g w0: beat period %.4f s, steady amplitude %.4f, largest |x| %.4f, error %.1e\n",
		*beatQ, *beatW, sum.BeatT, sum.BeatAmp, sum.BeatMax, sum.BeatErr)
	fmt.Fprintf(w, "transmission at sqrt(2) w0: %v for Q = %v, error on the curves %.1e\n", sum.TransX, tqs, sum.TransErr)
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}

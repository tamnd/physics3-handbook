// Command rlc drives a series RLC circuit with a sine-wave source by RK4 and writes the data for E1, Chapter 11
// (inductance and AC circuits):
//
//	go run ./E1/rlc -out E1/rlc/out
//
// The default circuit is L = 10 mH and C = 1 uF (omega0 = 1e4 rad/s, f0 = 1591.5 Hz) with R = 10 Ohm (Q = 10), and
// with R = 50 Ohm (Q = 2) and R = 2 Ohm (Q = 50) for the other resonance curves; the source has the amplitude 1 V.
// For each frequency the circuit starts at rest and runs until the transient has gone, and the current is then
// projected on the sine and the cosine of the source. The files are resonance.csv, transient.csv (the build-up at
// resonance), ring.csv (the free decay of the charged circuit), lc.csv (the energy of the circuit with R = 0) and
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
	"strconv"
	"strings"
)

// Curve is one resonance curve in summary.json.
type Curve struct {
	R       float64 `json:"r"`
	Q       float64 `json:"q"`           // (1/R) sqrt(L/C)
	IMax    float64 `json:"i_max"`       // the current at omega0, A
	IMaxF   float64 `json:"i_max_exact"` // V0/R
	W1      float64 `json:"omega1"`      // the lower half-power angular frequency, rad/s
	W2      float64 `json:"omega2"`
	W1F     float64 `json:"omega1_exact"` // sqrt(omega0^2 + gamma^2) - gamma
	W2F     float64 `json:"omega2_exact"`
	Width   float64 `json:"width"`       // omega2 - omega1, rad/s
	WidthF  float64 `json:"width_exact"` // R/L
	QFWHM   float64 `json:"q_fwhm"`      // omega0/(omega2 - omega1)
	Lag1    float64 `json:"lag1_deg"`    // the phase lag at omega1, degrees (-45)
	Lag2    float64 `json:"lag2_deg"`    // (+45)
	VC      float64 `json:"vc_over_v0"`  // the capacitor voltage at omega0 over V0 (Q)
	AmpErr  float64 `json:"amp_error"`   // the largest relative error of the amplitude on the curve
	LagErr  float64 `json:"lag_error"`   // the largest error of the phase on the curve, rad
	Samples int     `json:"points"`
}

// Summary is the content of summary.json.
type Summary struct {
	L         float64 `json:"l"`
	C         float64 `json:"c"`
	V0        float64 `json:"v0"`
	Omega0    float64 `json:"omega0"`
	F0        float64 `json:"f0"`
	Steps     int     `json:"steps"`
	Curves    []Curve `json:"curves"`
	Build     float64 `json:"build_63"`           // the time to reach 1 - 1/e of the steady amplitude at omega0, s
	BuildF    float64 `json:"build_63_exact"`     // 2L/R
	WD        float64 `json:"ring_omega_d"`       // the angular frequency of the free decay, from the zero crossings
	WDF       float64 `json:"ring_omega_d_exact"` // sqrt(omega0^2 - gamma^2)
	Decay     float64 `json:"ring_decay"`         // the fit of ln of the energy at the zero crossings of i against t, 1/s
	DecayF    float64 `json:"ring_decay_exact"`   // R/L
	RingErr   float64 `json:"ring_error"`         // the largest error of q over C V0
	LCPeriods int     `json:"lc_periods"`
	LCDrift   float64 `json:"lc_energy_drift"` // the relative change of the energy after the periods, R = 0
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "rlc:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, drives the circuits, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("rlc", flag.ContinueOnError)
	L := fs.Float64("l", 10e-3, "the inductance, H")
	C := fs.Float64("c", 1e-6, "the capacitance, F")
	rlist := fs.String("r", "10,50,2",
		"the resistances of the curves, Ohm (the first one also for the build-up and the ring)")
	v0 := fs.Float64("v0", 1, "the amplitude of the source, V")
	steps := fs.Int("steps", 200, "the steps in each period")
	points := fs.Int("points", 121, "the points on each curve, from omega0/4 to 4 omega0")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	var rs []float64
	for _, f := range strings.Split(*rlist, ",") {
		r, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || r <= 0 {
			return fmt.Errorf("bad resistance %q", f)
		}
		rs = append(rs, r)
	}
	if *L <= 0 || *C <= 0 || *v0 <= 0 || *steps < 20 || *points < 3 {
		return fmt.Errorf("need positive l, c and v0, steps >= 20 and points >= 3")
	}
	head := fmt.Sprintf("# rlc -l %g -c %g -r %s -v0 %g -steps %d -points %d\n", *L, *C, *rlist, *v0, *steps, *points)
	w0 := 1 / math.Sqrt(*L**C)
	sum := Summary{L: *L, C: *C, V0: *v0, Omega0: w0, F0: w0 / (2 * math.Pi), Steps: *steps}

	// The resonance curves, with the points spaced evenly in ln(omega) and omega0 among them.
	var b strings.Builder
	b.WriteString(head + "q,omega_over_omega0,f,i0,i0_exact,lag_deg,lag_exact_deg,power,power_exact,vc0\n")
	for _, r := range rs {
		c := Circuit{R: r, L: *L, C: *C}
		cv := Curve{R: r, Q: c.Q(), IMaxF: *v0 / r, Samples: *points}
		for k := range *points {
			x := math.Pow(16, float64(k)/float64(*points-1)) / 4
			om := x * w0
			a, lag, vc := c.Steady(*v0, om, *steps)
			ae, le := c.Amp(*v0, om), c.Phase(om)
			cv.AmpErr = math.Max(cv.AmpErr, math.Abs(a/ae-1))
			cv.LagErr = math.Max(cv.LagErr, math.Abs(lag-le))
			fmt.Fprintf(&b, "%.6g,%.6g,%.6f,%.9e,%.9e,%.6f,%.6f,%.9e,%.9e,%.9e\n", cv.Q, x, om/(2*math.Pi), a, ae,
				lag*180/math.Pi, le*180/math.Pi, a*a*r/2, ae*ae*r/2, vc)
		}
		var vc float64
		cv.IMax, _, vc = c.Steady(*v0, w0, *steps)
		cv.VC = vc / *v0
		half := func(om float64) float64 {
			a, _, _ := c.Steady(*v0, om, *steps)
			return a*a - cv.IMax*cv.IMax/2
		}
		cv.W1F, cv.W2F = c.HalfPower()
		cv.W1 = Bisect(half, w0/4, w0)
		cv.W2 = Bisect(half, w0, 4*w0)
		cv.Width, cv.WidthF = cv.W2-cv.W1, r / *L
		cv.QFWHM = w0 / cv.Width
		_, l1, _ := c.Steady(*v0, cv.W1, *steps)
		_, l2, _ := c.Steady(*v0, cv.W2, *steps)
		cv.Lag1, cv.Lag2 = l1*180/math.Pi, l2*180/math.Pi
		sum.Curves = append(sum.Curves, cv)
	}
	if err := write(*out, "resonance.csv", b.String()); err != nil {
		return err
	}

	c := Circuit{R: rs[0], L: *L, C: *C}
	T0 := 2 * math.Pi / w0
	h := T0 / float64(*steps)
	tau := 2 * *L / rs[0]

	// The build-up at resonance from rest: the amplitude in each period from the projection on sin and cos.
	b.Reset()
	b.WriteString(head + "t,v,i,envelope_exact\n")
	src := func(t float64) float64 { return *v0 * math.Sin(w0*t) }
	imax := c.Amp(*v0, w0)
	goal := imax * (1 - 1/math.E)
	var s State
	n := int(math.Ceil(6*tau/T0)) * *steps
	var pa, pb, prevAmp float64
	for k := 0; k <= n; k++ {
		t := float64(k) * h
		fmt.Fprintf(&b, "%.9g,%.9g,%.9e,%.9e\n", t, src(t), s.I, imax*(1-math.Exp(-t/tau)))
		if k > 0 && k%*steps == 0 {
			amp := math.Hypot(pa, pb) * 2 / float64(*steps)
			mid := t - T0/2 // the middle of the period that ends at t
			if sum.Build == 0 && amp >= goal && k > *steps {
				sum.Build = mid - T0*(amp-goal)/(amp-prevAmp)
			}
			prevAmp, pa, pb = amp, 0, 0
		}
		sn, cs := math.Sincos(w0 * t)
		pa, pb = pa+s.I*sn, pb+s.I*cs
		s = c.RK4(src, t, s, h)
	}
	sum.BuildF = tau
	if err := write(*out, "transient.csv", b.String()); err != nil {
		return err
	}

	// The free decay from q = C V0, i = 0.
	b.Reset()
	b.WriteString(head + "t,q,i,q_exact,energy\n")
	g := c.Gamma()
	wd := math.Sqrt(w0*w0 - g*g)
	sum.WDF, sum.DecayF = wd, rs[0] / *L
	off := func(float64) float64 { return 0 }
	s = State{Q: *C * *v0}
	n = int(math.Ceil(5*tau/T0)) * *steps
	var zs, es []float64 // the zero crossings of i (from - to +) and ln of the energy there
	for k := 0; k <= n; k++ {
		t := float64(k) * h
		qe := *C * *v0 * math.Exp(-g*t) * (math.Cos(wd*t) + g/wd*math.Sin(wd*t))
		sum.RingErr = math.Max(sum.RingErr, math.Abs(s.Q-qe)/(*C**v0))
		fmt.Fprintf(&b, "%.9g,%.9e,%.9e,%.9e,%.9e\n", t, s.Q, s.I, qe, c.Energy(s))
		ns := c.RK4(off, t, s, h)
		if s.I < 0 && ns.I >= 0 {
			f := s.I / (s.I - ns.I)
			zs = append(zs, t+f*h)
			es = append(es, math.Log(c.Energy(State{s.Q + f*(ns.Q-s.Q), 0})))
		}
		s = ns
	}
	sum.WD = 2 * math.Pi * float64(len(zs)-1) / (zs[len(zs)-1] - zs[0])
	sum.Decay = -slope(zs, es)
	if err := write(*out, "ring.csv", b.String()); err != nil {
		return err
	}

	// The circuit with R = 0: the energy over 1000 periods.
	b.Reset()
	b.WriteString(head + "period,energy_over_start\n")
	lc := Circuit{R: 0, L: *L, C: *C}
	s = State{Q: *C * *v0}
	e0 := lc.Energy(s)
	sum.LCPeriods = 1000
	for p := 1; p <= sum.LCPeriods; p++ {
		for k := range *steps {
			s = lc.RK4(off, float64((p-1)**steps+k)*h, s, h)
		}
		if p%10 == 0 {
			fmt.Fprintf(&b, "%d,%.15f\n", p, lc.Energy(s)/e0)
		}
	}
	sum.LCDrift = lc.Energy(s)/e0 - 1
	if err := write(*out, "lc.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "omega0 %.6g rad/s, f0 %.6g Hz\n", w0, sum.F0)
	for _, cv := range sum.Curves {
		fmt.Fprintf(w, "R %g Ohm, Q %.4g: I max %.9g A (V0/R %.9g), half power %.6f to %.6f rad/s (exact %.6f to %.6f), "+
			"width %.6f (R/L %.6f), Q %.6f, lag %.3f and %.3f deg, Vc/V0 %.4f at omega0; curve errors %.1e, %.1e rad\n",
			cv.R, cv.Q, cv.IMax, cv.IMaxF, cv.W1, cv.W2, cv.W1F, cv.W2F, cv.Width, cv.WidthF, cv.QFWHM, cv.Lag1,
			cv.Lag2, cv.VC, cv.AmpErr, cv.LagErr)
	}
	fmt.Fprintf(w, "build-up: 1 - 1/e at %.4g s (2L/R %.4g s)\n", sum.Build, sum.BuildF)
	fmt.Fprintf(w, "ring: omega_d %.6f rad/s (exact %.6f), energy decay %.6f 1/s (R/L %.6f), error %.1e\n", sum.WD,
		sum.WDF, sum.Decay, sum.DecayF, sum.RingErr)
	fmt.Fprintf(w, "LC: energy change %.2e after %d periods\n", sum.LCDrift, sum.LCPeriods)
	return nil
}

// slope is the least-squares slope of y against x.
func slope(x, y []float64) float64 {
	var mx, my float64
	for i := range x {
		mx, my = mx+x[i], my+y[i]
	}
	mx, my = mx/float64(len(x)), my/float64(len(x))
	var sxy, sxx float64
	for i := range x {
		sxy += (x[i] - mx) * (y[i] - my)
		sxx += (x[i] - mx) * (x[i] - mx)
	}
	return sxy / sxx
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}

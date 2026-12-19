// Command rc integrates the charge and the discharge of a capacitor through a resistor, with a step source and with
// a square-wave source, by RK4, and writes the data for E1, Chapter 6 (current):
//
//	go run ./E1/rc -out E1/rc/out
//
// The default circuit is R = 10 kOhm and C = 100 uF (RC = 1 s) with a 5 V source, the values of an Arduino lab. It
// writes charge.csv, discharge.csv, square.csv (the square wave from rest to the steady state, for 20 RC and at
// least 4 periods), steps.csv (the error of RK4 and of Euler's method against the step) and summary.json.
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

// Square is one square-wave run in summary.json.
type Square struct {
	P        float64 `json:"period_over_tau"`
	Periods  int     `json:"periods"`
	VMin     float64 `json:"vmin"`       // the lowest voltage in the last period, V
	VMax     float64 `json:"vmax"`       // the highest voltage in the last period, V
	VMinF    float64 `json:"vmin_exact"` // V0 x/(1 + x), x = exp(-P/2RC)
	VMaxF    float64 `json:"vmax_exact"` // V0/(1 + x)
	Heat     float64 `json:"heat"`       // the heat in R in the last period, J
	HeatF    float64 `json:"heat_exact"` // V0 C (Vmax - Vmin)
	MaxError float64 `json:"max_error"`  // the largest difference from the exact piecewise solution, V
}

// Summary is the content of summary.json.
type Summary struct {
	R          float64  `json:"r"`
	C          float64  `json:"c"`
	V0         float64  `json:"v0"`
	Tau        float64  `json:"tau"`
	Steps      int      `json:"steps_per_tau"`
	AtTau      float64  `json:"v_at_tau_over_v0"`  // Vc(RC)/V0 while charging, 1 - 1/e
	T63        float64  `json:"t63_over_tau"`      // the time to 63.2 per cent, in units of RC
	T90        float64  `json:"t90_over_tau"`      // ln 10
	T99        float64  `json:"t99_over_tau"`      // ln 100
	ChargeErr  float64  `json:"charge_max_error"`  // the largest difference from V0 (1 - exp(-t/RC)), V
	EndTime    float64  `json:"end_over_tau"`      // the end of the charge and the discharge runs, in units of RC
	EC         float64  `json:"charge_ec"`         // the energy in C at the end of the charge, J
	ER         float64  `json:"charge_er"`         // the heat in R during the charge, J
	ES         float64  `json:"charge_es"`         // the energy from the source during the charge, J
	HalfCV2    float64  `json:"half_c_v0_sq"`      // (1/2) C V0^2, J
	SplitR     float64  `json:"charge_er_over_es"` // tends to 1/2
	DisER      float64  `json:"discharge_er"`      // the heat in R during the discharge, J
	DisErr     float64  `json:"discharge_max_error"`
	Squares    []Square `json:"square"`
	OrderRK4   float64  `json:"order_rk4"`
	OrderEuler float64  `json:"order_euler"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "rc:", err)
		os.Exit(1)
	}
}

// cross finds the first time where f crosses the level, by a linear interpolation between the samples.
func cross(ts, fs []float64, level float64) float64 {
	for i := 1; i < len(fs); i++ {
		if (fs[i-1]-level)*(fs[i]-level) <= 0 && fs[i] != fs[i-1] {
			return ts[i-1] + (level-fs[i-1])/(fs[i]-fs[i-1])*(ts[i]-ts[i-1])
		}
	}
	return math.NaN()
}

// run parses the flags in args, integrates, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("rc", flag.ContinueOnError)
	r := fs.Float64("r", 10e3, "the resistance, Ohm")
	c := fs.Float64("c", 100e-6, "the capacitance, F")
	v0 := fs.Float64("v0", 5, "the source voltage, V")
	steps := fs.Int("steps", 1000, "the RK4 steps in each RC")
	end := fs.Float64("end", 8, "the end of the charge and the discharge, in units of RC")
	every := fs.Int("every", 20, "keep one point in this many steps")
	plist := fs.String("periods", "10,2,0.5", "the periods of the square wave, in units of RC")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	var ps []float64
	for _, f := range strings.Split(*plist, ",") {
		p, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || p <= 0 {
			return fmt.Errorf("bad period %q", f)
		}
		ps = append(ps, p)
	}
	if *r <= 0 || *c <= 0 || *v0 <= 0 || *steps < 10 || *end < 5 || *every < 1 {
		return fmt.Errorf("need positive r, c and v0, steps >= 10, end >= 5 and every >= 1")
	}
	tau := *r * *c
	sum := Summary{R: *r, C: *c, V0: *v0, Tau: tau, Steps: *steps, EndTime: *end, HalfCV2: *c * *v0 * *v0 / 2,
		T90: math.Ln10, T99: 2 * math.Ln10}
	head := fmt.Sprintf("# rc -r %g -c %g -v0 %g -steps %d (RC = %g s)\n", *r, *c, *v0, *steps, tau)
	cols := "t,vs,vc,vc_exact,i,e_c,e_r,e_s\n"
	n := int(math.Round(*end * float64(*steps)))

	// The charge from Vc = 0 and the discharge from Vc = V0.
	for _, down := range []bool{false, true} {
		ck := Circuit{R: *r, C: *c, Src: StepSource{V0: *v0, Down: down}}
		var b strings.Builder
		b.WriteString(head + cols)
		vc0 := 0.0
		if down {
			vc0 = *v0
		}
		var ts, vs []float64
		maxErr := 0.0
		k := 0
		last := ck.Run(State{Q: *c * vc0}, *end*tau, n, false, func(t float64, s State) {
			vc := s.Q / *c
			ex := ck.Exact(vc0, t)
			maxErr = math.Max(maxErr, math.Abs(vc-ex))
			ts, vs = append(ts, t), append(vs, vc)
			if k%*every == 0 {
				src := ck.Src.V(t + 1e-12*tau)
				fmt.Fprintf(&b, "%.6g,%g,%.9f,%.9f,%.9g,%.9g,%.9g,%.9g\n", t, src, vc, ex, (src-vc) / *r,
					*c*vc*vc/2, s.ER, s.ES)
			}
			k++
		})
		name := "charge.csv"
		if down {
			name = "discharge.csv"
			sum.DisER, sum.DisErr = last.ER, maxErr
		} else {
			sum.ChargeErr = maxErr
			sum.AtTau = vs[*steps] / *v0
			sum.T63 = cross(ts, vs, *v0*(1-math.Exp(-1))) / tau
			sum.T90 = cross(ts, vs, 0.9**v0) / tau
			sum.T99 = cross(ts, vs, 0.99**v0) / tau
			sum.EC, sum.ER, sum.ES = *c*vs[len(vs)-1]*vs[len(vs)-1]/2, last.ER, last.ES
			sum.SplitR = last.ER / last.ES
		}
		if err := write(*out, name, b.String()); err != nil {
			return err
		}
	}

	// The square wave from Vc = 0, until the steady state.
	var b strings.Builder
	b.WriteString(head + "period_over_tau," + cols)
	for _, p := range ps {
		src := SquareSource{V0: *v0, P: p * tau}
		ck := Circuit{R: *r, C: *c, Src: src}
		periods := int(math.Max(4, math.Ceil(20/p)))
		perHalf := int(math.Ceil(p / 2 * float64(*steps)))
		total := 2 * perHalf * periods
		keep := int(math.Max(1, math.Round(float64(2*perHalf*periods)/1200)))
		sq := Square{P: p, Periods: periods, VMin: math.Inf(1), VMax: math.Inf(-1)}
		sq.VMinF, sq.VMaxF = SquareLimits(*v0, p*tau, tau)
		var erStart float64
		k := 0
		last := ck.Run(State{}, float64(periods)*p*tau, total, false, func(t float64, s State) {
			vc := s.Q / *c
			ex := ck.Exact(0, t)
			sq.MaxError = math.Max(sq.MaxError, math.Abs(vc-ex))
			if k == 2*perHalf*(periods-1) {
				erStart = s.ER
			}
			if k >= 2*perHalf*(periods-1) {
				sq.VMin, sq.VMax = math.Min(sq.VMin, vc), math.Max(sq.VMax, vc)
			}
			if k%keep == 0 {
				sv := src.V(t + 1e-12*tau)
				fmt.Fprintf(&b, "%g,%.6g,%g,%.9f,%.9f,%.9g,%.9g,%.9g,%.9g\n", p, t, sv, vc, ex, (sv-vc) / *r,
					*c*vc*vc/2, s.ER, s.ES)
			}
			k++
		})
		sq.Heat = last.ER - erStart
		sq.HeatF = *v0 * *c * (sq.VMaxF - sq.VMinF)
		sum.Squares = append(sum.Squares, sq)
	}
	if err := write(*out, "square.csv", b.String()); err != nil {
		return err
	}

	// The error at t = 3 RC of the charge against the steps in each RC.
	b.Reset()
	b.WriteString(head + "steps_per_tau,h_over_tau,error_rk4,error_euler\n")
	ck := Circuit{R: *r, C: *c, Src: StepSource{V0: *v0}}
	ex := ck.Exact(0, 3*tau)
	var e1, e2 [2]float64
	ns := []int{5, 10, 20, 40, 80, 160, 320}
	for j, m := range ns {
		er := math.Abs(ck.Run(State{}, 3*tau, 3*m, false, nil).Q / *c - ex)
		ee := math.Abs(ck.Run(State{}, 3*tau, 3*m, true, nil).Q / *c - ex)
		fmt.Fprintf(&b, "%d,%g,%.6e,%.6e\n", m, 1/float64(m), er, ee)
		if j == len(ns)-2 {
			e1 = [2]float64{er, ee}
		}
		if j == len(ns)-1 {
			e2 = [2]float64{er, ee}
		}
	}
	sum.OrderRK4, sum.OrderEuler = math.Log2(e1[0]/e2[0]), math.Log2(e1[1]/e2[1])
	if err := write(*out, "steps.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "charge: Vc(RC)/V0 %.6f, t90 %.4f RC, t99 %.4f RC, error %.2e V; heat %.6g J, source %.6g J, "+
		"heat/source %.6f, (1/2) C V0^2 = %.6g J\n", sum.AtTau, sum.T90, sum.T99, sum.ChargeErr, sum.ER, sum.ES,
		sum.SplitR, sum.HalfCV2)
	fmt.Fprintf(w, "discharge: heat %.6g J, error %.2e V\n", sum.DisER, sum.DisErr)
	for _, s := range sum.Squares {
		fmt.Fprintf(w, "square P = %g RC: Vc %.6f to %.6f V (exact %.6f to %.6f), heat %.6g J each period (exact "+
			"%.6g), error %.2e V\n", s.P, s.VMin, s.VMax, s.VMinF, s.VMaxF, s.Heat, s.HeatF, s.MaxError)
	}
	fmt.Fprintf(w, "order: RK4 %.3f, Euler %.3f\n", sum.OrderRK4, sum.OrderEuler)
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}

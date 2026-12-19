package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// TestChargeExact checks the charge against V0 (1 - exp(-t/RC)) and the discharge against V0 exp(-t/RC).
func TestChargeExact(t *testing.T) {
	for _, down := range []bool{false, true} {
		ck := Circuit{R: 1e3, C: 1e-3, Src: StepSource{V0: 5, Down: down}}
		vc0 := 0.0
		if down {
			vc0 = 5
		}
		maxErr := 0.0
		ck.Run(State{Q: 1e-3 * vc0}, 8, 8000, false, func(tt float64, s State) {
			want := 5 * (1 - math.Exp(-tt))
			if down {
				want = 5 * math.Exp(-tt)
			}
			maxErr = math.Max(maxErr, math.Abs(s.Q/1e-3-want))
		})
		if maxErr > 1e-11 {
			t.Errorf("down %v: largest error %.3e V", down, maxErr)
		}
	}
}

// TestEnergySplit checks that the source gives C V0^2 for a full charge, half of it to the capacitor and half to
// the resistor, whatever the resistance, and that the discharge turns (1/2) C V0^2 to heat.
func TestEnergySplit(t *testing.T) {
	for _, r := range []float64{10, 1e3, 1e5} {
		c := 1e-4
		tau := r * c
		ck := Circuit{R: r, C: c, Src: StepSource{V0: 5}}
		s := ck.Run(State{}, 30*tau, 30000, false, nil)
		ec := (s.Q / c) * (s.Q / c) * c / 2
		half := c * 25 / 2
		if math.Abs(s.ES/(2*half)-1) > 1e-9 || math.Abs(s.ER/half-1) > 1e-9 || math.Abs(ec/half-1) > 1e-9 {
			t.Errorf("R %g: source %.9g, heat %.9g, capacitor %.9g, half C V0^2 %.9g", r, s.ES, s.ER, ec, half)
		}
		// at any time, heat = (1/2) C V0^2 (1 - exp(-2t/RC))
		s = ck.Run(State{}, tau, 1000, false, nil)
		if want := half * (1 - math.Exp(-2)); math.Abs(s.ER/want-1) > 1e-9 {
			t.Errorf("R %g: heat at RC %.9g, want %.9g", r, s.ER, want)
		}
		d := Circuit{R: r, C: c, Src: StepSource{V0: 5, Down: true}}
		s = d.Run(State{Q: 5 * c}, 30*tau, 30000, false, nil)
		if math.Abs(s.ER/half-1) > 1e-9 || s.ES != 0 {
			t.Errorf("R %g: discharge heat %.9g, source %.3g", r, s.ER, s.ES)
		}
	}
}

// TestSquareSteadyState checks the square wave against the exact solution piece by piece, and the last period
// against the limits V0 x/(1 + x) and V0/(1 + x).
func TestSquareSteadyState(t *testing.T) {
	for _, p := range []float64{0.5, 2, 10} {
		ck := Circuit{R: 1e3, C: 1e-3, Src: SquareSource{V0: 5, P: p}}
		periods := int(math.Max(4, math.Ceil(30/p)))
		per := 2 * int(math.Ceil(p/2*1000))
		lo, hi := math.Inf(1), math.Inf(-1)
		maxErr := 0.0
		k := 0
		ck.Run(State{}, float64(periods)*p, per*periods, false, func(tt float64, s State) {
			maxErr = math.Max(maxErr, math.Abs(s.Q/1e-3-ck.Exact(0, tt)))
			if k >= per*(periods-1) {
				lo, hi = math.Min(lo, s.Q/1e-3), math.Max(hi, s.Q/1e-3)
			}
			k++
		})
		wlo, whi := SquareLimits(5, p, 1)
		if maxErr > 1e-10 || math.Abs(lo-wlo) > 1e-9 || math.Abs(hi-whi) > 1e-9 {
			t.Errorf("P %g: error %.3e, Vc %.9f to %.9f, want %.9f to %.9f", p, maxErr, lo, hi, wlo, whi)
		}
	}
}

// TestOrder checks that the error at t = 3 RC falls as h^4 for RK4 and as h for Euler's method.
func TestOrder(t *testing.T) {
	ck := Circuit{R: 1, C: 1, Src: StepSource{V0: 1}}
	ex := 1 - math.Exp(-3)
	e := func(n int, euler bool) float64 { return math.Abs(ck.Run(State{}, 3, n, euler, nil).Q - ex) }
	if p := math.Log2(e(60, false) / e(120, false)); p < 3.9 || p > 4.1 {
		t.Errorf("RK4 order %.3f", p)
	}
	if p := math.Log2(e(600, true) / e(1200, true)); p < 0.95 || p > 1.05 {
		t.Errorf("Euler order %.3f", p)
	}
}

// TestRunWritesOut runs the command with few steps and checks the files and the summary.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-steps", "200", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"charge.csv", "discharge.csv", "square.csv", "steps.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var sum Summary
	if err := json.Unmarshal(b, &sum); err != nil {
		t.Fatal(err)
	}
	if math.Abs(sum.Tau-1) > 1e-12 || math.Abs(sum.AtTau-(1-math.Exp(-1))) > 1e-9 ||
		math.Abs(sum.T63-1) > 1e-3 || math.Abs(sum.T90-math.Ln10) > 1e-3 || len(sum.Squares) != 3 ||
		math.Abs(sum.DisER/sum.HalfCV2-1) > 1e-3 {
		t.Errorf("summary %+v", sum)
	}
	if err := run([]string{"-r", "0"}, &w); err == nil {
		t.Error("r = 0 is accepted")
	}
}

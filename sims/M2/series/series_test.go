package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// simpson is the integral of f from a to b by Simpson's rule with m intervals.
func simpson(f func(float64) float64, a, b float64, m int) float64 {
	h := (b - a) / float64(m)
	s := f(a) + f(b)
	for i := 1; i < m; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(a+float64(i)*h)
	}
	return s * h / 3
}

// integral is the integral of f from 0 to 1, cut at the corner c.
func integral(f func(float64) float64, c float64, m int) float64 {
	return simpson(f, 0, c, m) + simpson(f, c, 1, m)
}

// TestCoefficients checks the coefficients of the square wave, the pluck and the strike against numerical
// integrals.
func TestCoefficients(t *testing.T) {
	pf, pc := Pluck(0.3), PluckCoef(0.3)
	sc := StrikeCoef(0.3, 0.1)
	for _, n := range []int{1, 2, 3, 8} {
		s := func(x float64) float64 { return math.Sin(float64(n) * math.Pi * x) }
		if v := 2 * integral(func(x float64) float64 { return Square(x) * s(x) }, 0.5, 2000); math.Abs(v-SquareCoef(n)) > 1e-10 {
			t.Errorf("square b_%d = %g against %g", n, v, SquareCoef(n))
		}
		if v := 2 * integral(func(x float64) float64 { return pf(x) * s(x) }, 0.3, 2000); math.Abs(v-pc(n)) > 1e-10 {
			t.Errorf("pluck b_%d = %g against %g", n, v, pc(n))
		}
		w := 2 * simpson(s, 0.25, 0.35, 2000) // the hammer gives the speed 1 to 0.25 < x < 0.35
		if math.Abs(w-sc(n)) > 1e-12 {
			t.Errorf("strike c_%d = %g against %g", n, w, sc(n))
		}
	}
}

// TestGibbs checks that the first maximum of the partial sum is at 1/(n + 1), that the overshoot tends to the limit
// 0.0894899 and does not shrink, and the value of Si(pi).
func TestGibbs(t *testing.T) {
	if math.Abs(Si(math.Pi)-1.851937051982466) > 1e-14 {
		t.Errorf("Si(pi) = %.15f", Si(math.Pi))
	}
	if math.Abs(GibbsLimit()-0.0894898722) > 1e-9 {
		t.Errorf("limit %.10f", GibbsLimit())
	}
	for _, n := range []int{9, 99, 999} {
		x, y := GibbsPeak(n)
		h := 1e-4 * x
		if Partial(SquareCoef, n, x-h) >= y || Partial(SquareCoef, n, x+h) >= y {
			t.Errorf("n = %d: x = %g is not a maximum", n, x)
		}
		if ov := (y - 1) / 2; ov < 0.089 || math.Abs(ov-GibbsLimit()) > 0.5/float64(n) {
			t.Errorf("n = %d: overshoot %g", n, ov)
		}
	}
}

// TestParseval checks that the sum of b_n^2 equals twice the integral of f^2, and that the rms error of the
// partial sum of the square wave agrees with the tail of the sum.
func TestParseval(t *testing.T) {
	n := 1000000
	// The tail of the sum over odd m > n of 16/(m pi)^2 is about 8/(pi^2 (n + 1)).
	if s := SumSquares(SquareCoef, n); math.Abs(s+8/(math.Pi*math.Pi*float64(n+1))-2) > 1e-11 {
		t.Errorf("square: %g", s)
	}
	for _, p := range []float64{0.5, 0.2} {
		if s := SumSquares(PluckCoef(p), n); math.Abs(s-2.0/3) > 1e-12 {
			t.Errorf("pluck at %g: %g", p, s)
		}
	}
	for _, m := range []int{5, 21} {
		rms := RMSError(Square, SquareCoef, m, 200000)
		want := math.Sqrt((2 - SumSquares(SquareCoef, m)) / 2)
		if math.Abs(rms-want) > 1e-4 {
			t.Errorf("n = %d: rms %g against %g", m, rms, want)
		}
	}
}

// TestModeEnergy checks that the mode energies of a pluck and a strike add up to their energies, and that a pluck
// at the middle has 8/pi^2 of the energy in the fundamental.
func TestModeEnergy(t *testing.T) {
	pc, sc := PluckCoef(0.2), StrikeCoef(0.2, 0.02)
	ep, es := 0.0, 0.0
	for n := 1; n <= 200000; n++ {
		k := float64(n) * math.Pi
		ep += k * k * pc(n) * pc(n) / 4
		es += sc(n) * sc(n) / 4
	}
	if math.Abs(ep*2*0.2*0.8-1) > 1e-5 || math.Abs(es/0.01-1) > 1e-4 {
		t.Errorf("energies %g and %g", ep, es)
	}
	m := PluckCoef(0.5)(1)
	if f := math.Pi * math.Pi * m * m / 4 / 2; math.Abs(f-8/(math.Pi*math.Pi)) > 1e-14 {
		t.Errorf("fundamental %g", f)
	}
}

// TestRunWritesOut runs the command with fewer points and checks the files and the summary.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-points", "500", "-parseval", "10000", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"square.csv", "gibbs.csv", "converge.csv", "pluck.csv", "spectrum.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	g := len(s.Overshoot)
	if math.Abs(s.Overshoot[g-1]-s.GibbsLimit) > 1e-3 || math.Abs(s.SquareOrder-0.5) > 0.02 ||
		math.Abs(s.PluckOrder-1) > 0.1 || len(s.MissingPluck) != 4 || s.MissingPluck[0] != 5 {
		t.Errorf("summary %+v", s)
	}
	for _, bad := range [][]string{{"-square", "1,4"}, {"-p", "1.2"}, {"-p", "0.1234"}, {"-hammer", "0.5"}} {
		if err := run(append(bad, "-out", dir), &w); err == nil {
			t.Errorf("%v is accepted", bad)
		}
	}
}

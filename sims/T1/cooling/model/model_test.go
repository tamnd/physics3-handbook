package model

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s is %.12g, want %.12g within %g", what, got, want, tol)
	}
}

// The mug of lab:htr-cup-cooling: 1271.5 J/K, 0.28 W/K, a room at 21 C, and an open surface.
var mug = Cup{C: 1271.5, HA: 0.28, Ta: 21, Ev: 3.4e-4, RH: 0.5}

// With contact alone, the step-by-step curve is Newton's law with tau = C/hA.
func TestCurve(t *testing.T) {
	c := mug
	c.Ev = 0
	y := c.Curve(74, 60, 90, 4)
	for i, v := range y {
		near(t, "T", v, Newton(21, 74, c.C/c.HA, float64(i)*60), 1e-9)
	}
}

// The heat lost over the run is C times the fall of the temperature, with radiation and evaporation too.
func TestBalance(t *testing.T) {
	c := mug
	c.EA = 0.02
	const n = 5400
	y := c.Curve(74, 1, n, 1)
	var q float64
	for i, v := range y {
		w := []float64{2, 4}[i%2]
		if i == 0 || i == n {
			w = 1
		}
		a, r, e := c.Loss(v)
		q += w * (a + r + e) / 3
	}
	near(t, "the heat over C dT", q/(c.C*(y[0]-y[n])), 1, 1e-8)
}

// Near the room, radiation acts as a loss 4 sigma EA Ta^3 (T - Ta).
func TestRadiation(t *testing.T) {
	c := Cup{C: 1, Ta: 20, EA: 1}
	_, r, _ := c.Loss(20.01)
	near(t, "h of radiation", r/0.01, 4*Sigma*math.Pow(293.15, 3), 1e-3)
}

// A fit to a curve with no noise gives its parameters back.
func TestExactFits(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 1))
	ts, y := Log(rng, 21, 74, 4541, 60, 0, 90)
	f, err := FitNewton(ts, y, 21)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "T0", f.P[0], 74, 1e-8)
	near(t, "tau", f.P[1], 4541, 1e-5)
	start := mug
	start.HA, start.Ev = 0.2, 1e-4
	f, err = FitOpen(mug.Curve(73, 60, 90, 4), 60, start, true)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "T0", f.P[0], 73, 1e-7)
	near(t, "hA", f.P[1], 0.28, 1e-8)
	near(t, "the evaporation", f.P[2], 3.4e-4, 1e-11)
}

// The uncertainty is the right size: in 1000 runs with white noise of 0.04 K, the fitted tau is within two standard
// uncertainties of the true one in about 95 percent, and within one in about 68 percent.
func TestCoverage(t *testing.T) {
	for _, c := range []struct{ k, want, tol float64 }{{2, 0.951, 0.02}, {1, 0.68, 0.045}} {
		got, err := Coverage(5, 21, 74, 4541, 60, 0.04, 90, 1000, c.k)
		if err != nil {
			t.Fatal(err)
		}
		t.Logf("within %g u: %.3f", c.k, got)
		near(t, "the coverage", got, c.want, c.tol)
	}
}

// The same for the fit with evaporation, in 200 runs.
func TestOpenCoverage(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 9))
	y0 := mug.Curve(73, 60, 90, 4)
	in, runs := 0, 200
	for range runs {
		y := make([]float64, len(y0))
		for i, v := range y0 {
			y[i] = v + 0.04*rng.NormFloat64()
		}
		f, err := FitOpen(y, 60, mug, true)
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(f.P[2]-mug.Ev) <= 2*f.U[2] {
			in++
		}
	}
	near(t, "the coverage", float64(in)/float64(runs), 0.95, 0.05)
}

func TestRefuses(t *testing.T) {
	ts := []float64{0, 60, 120}
	for _, y := range [][]float64{{50, 49}, {20, 20, 20}, {50, 40, 20}, {50, 55, 60}} {
		if _, err := FitNewton(ts, y, 21); err == nil {
			t.Errorf("a fit to %v gave no error", y)
		}
	}
	if _, err := FitOpen([]float64{50, 49, 48}, 60, mug, true); err == nil {
		t.Error("a fit of three parameters to three readings gave no error")
	}
}

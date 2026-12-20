package main

import (
	"encoding/json"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g (tolerance %g)", what, got, want, tol)
	}
}

// TestPolynomial checks the trapezoid rule on exact polynomial records: a constant and a linear acceleration give the
// exact velocity, a constant one the exact position, and a linear one the position error T dt^2 a'/12.
func TestPolynomial(t *testing.T) {
	for _, dt := range []float64{0.1, 0.01, 0.0025} {
		n := int(math.Round(10 / dt))
		// a = 3: v = 1 + 3t, x = 2 + t + 1.5 t^2.
		tt, a := Sample(func(float64) float64 { return 3 }, dt, n)
		v, x := Twice(a, dt, 1, 2)
		for k := range tt {
			near(t, "v const", v[k], 1+3*tt[k], 1e-11)
			near(t, "x const", x[k], 2+tt[k]+1.5*tt[k]*tt[k], 1e-10)
		}
		// a = 6t (the problem of the chapter): v = 3t^2, x = t^3; the rule is exact for v, and x is too large by
		// t dt^2 a'/12 = t dt^2 / 2.
		tt, a = Sample(func(s float64) float64 { return 6 * s }, dt, n)
		v, x = Twice(a, dt, 0, 0)
		for k := range tt {
			near(t, "v linear", v[k], 3*tt[k]*tt[k], 1e-10)
			near(t, "x linear", x[k]-tt[k]*tt[k]*tt[k], tt[k]*dt*dt/2, 1e-9)
		}
	}
	// The examples of the text: three samples 0, 2.0 and 3.0 m/s^2 at 0.25 s give 0.875 m/s.
	near(t, "trapezoid example", Trapezoid([]float64{0, 2, 3}, 0.25, 0)[2], 0.875, 1e-15)
	near(t, "check 4", Trapezoid([]float64{0, 1, 2}, 0.5, 0)[2], 1.0, 1e-15)
	if Trapezoid(nil, 1, 0) != nil {
		t.Error("an empty record gives samples")
	}
}

// TestDrift checks that a constant offset gives the position error offset t^2 / 2 exactly, and that the cures of the
// chapter remove it.
func TestDrift(t *testing.T) {
	for _, d := range []float64{0.01, 0.05, 0.10} {
		v, x := Twice(constant(d, 4001), 1.0/400, 0, 0)
		near(t, "v drift", v[4000], 10*d, 1e-12)
		near(t, "x drift", x[4000], 50*d, 1e-10)
	}
	// The lift of fig:lift-height-two-ways climbs 30 m; at 100 Hz the rule finds it to a few millimetres.
	var lift Lift
	for _, rate := range []float64{50, 100, 400} {
		dt := 1 / rate
		n := int(math.Round(25 * rate))
		tt, a := Sample(lift.A, dt, n)
		v, y := Twice(a, dt, 0, 0)
		for k := range tt {
			near(t, "lift v", v[k], lift.V(tt[k]), dt)
			near(t, "lift y", y[k], lift.Y(tt[k]), 2*dt)
		}
		near(t, "lift end", y[n], 30, 1e-9)
		// With an offset of 0.02 m/s^2 the height drifts by 0.01 t^2, 6.25 m at 25 s.
		rec := Sensor(a, 0.02, 0, nil)
		_, yr := Twice(rec, dt, 0, 0)
		near(t, "lift drift", yr[n]-y[n], 6.25, 1e-9)
		// The mean of the first 2 s at rest is the offset, and taking it off gives the clean height.
		near(t, "rest offset", RestOffset(rec, dt, 2), 0.02, 1e-15)
		_, ys := Twice(Sensor(rec, -RestOffset(rec, dt, 2), 0, nil), dt, 0, 0)
		near(t, "rest cure", ys[n], y[n], 1e-9)
		// The lab: v_end / T is the offset, and the corrected velocity integrates to the clean height.
		vr, _ := Twice(rec, dt, 0, 0)
		ve, off := EndCorrect(vr, dt)
		near(t, "end offset", off, 0.02, 1e-12)
		near(t, "end cure", Trapezoid(ve, dt, 0)[n], y[n], 1e-9)
	}
}

// TestStep checks that the error of the shake a = 2 cos(2 pi t) falls as the square of the step, and the problem
// exr:trapezoid-program.
func TestStep(t *testing.T) {
	shake := func(s float64) float64 { return 2 * math.Cos(2*math.Pi*s) }
	exact := func(s float64) float64 { return 2 / (4 * math.Pi * math.Pi) * (1 - math.Cos(2*math.Pi*s)) }
	err := func(rate float64) float64 {
		n := int(math.Round(10 * rate))
		tt, a := Sample(shake, 1/rate, n)
		_, x := Twice(a, 1/rate, 0, 0)
		e := 0.0
		for k := range tt {
			e = math.Max(e, math.Abs(x[k]-exact(tt[k])))
		}
		return e
	}
	for _, r := range []float64{50, 100, 200} {
		near(t, "order 2", err(r)/err(2*r), 4, 0.01)
	}
	_, a := Sample(shake, 0.02, 500)
	_, x := Twice(a, 0.02, 0, 0)
	near(t, "shake at 10 s", x[500], exact(10), 1e-6)
	_, xo := Twice(Sensor(a, 0.01, 0, nil), 0.02, 0, 0)
	near(t, "shake offset", xo[500]-x[500], 0.50, 1e-12)
}

// TestNoise checks that white noise integrated twice gives the position error sigma sqrt(dt t^3 / 3), much less than
// an offset of the same size.
func TestNoise(t *testing.T) {
	const sigma, dt, trials = 0.05, 1.0 / 400, 2000
	n := 4000
	rng := rand.New(rand.NewPCG(7, 7))
	zero := make([]float64, n+1)
	sx, sv := 0.0, 0.0
	for range trials {
		v, x := Twice(Sensor(zero, 0, sigma, rng), dt, 0, 0)
		sx += x[n] * x[n]
		sv += v[n] * v[n]
	}
	near(t, "rms x", math.Sqrt(sx/trials)/NoiseRMS(sigma, dt, 10), 1, 0.05)
	near(t, "rms v", math.Sqrt(sv/trials)/(sigma*math.Sqrt(dt*10)), 1, 0.05)
	if NoiseRMS(sigma, dt, 10) > 0.05*0.5*sigma*100 {
		t.Error("the noise is not much smaller than an offset of the same size")
	}
}

// TestRunWritesOut runs the command and checks the values of the text.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-trials", "200", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"drift.csv", "step.csv", "lift.csv", "noise.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	raw, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(raw, &s); err != nil {
		t.Fatal(err)
	}
	for i, want := range []float64{0.5, 2.5, 5.0} {
		near(t, "drift at 10 s", s.DriftAt10[i], want, 1e-10)
	}
	near(t, "drift error", s.DriftErr, 0, 1e-10)
	near(t, "tilt offset", s.TiltOffset, 0.051, 0.0005)
	near(t, "tilt v", s.TiltV10, 0.51, 0.005)
	near(t, "tilt x 10 s", s.TiltX10, 2.6, 0.05)
	near(t, "tilt x 60 s", s.TiltX60, 92, 0.5)
	near(t, "needed offset", s.TiltNeeded, 2e-4, 1e-15)
	near(t, "needed tilt", s.TiltNeededDeg, 0.001, 0.0002)
	near(t, "check 3 v", s.Check3V, 0.6, 1e-12)
	near(t, "check 3 x", s.Check3X, 9.0, 1e-9)
	near(t, "shake offset", s.ShakeOffset, 0.50, 1e-12)
	near(t, "shake offset v", s.ShakeOffsetV, 0.10, 1e-12)
	near(t, "step order", s.StepOrder, 2, 0.02)
	near(t, "lift", s.LiftClean, 30, 1e-9)
	near(t, "lift offset", s.LiftRaw, 36.25, 1e-9)
	near(t, "exercise top speed", s.ExrLiftTop, 2.0, 1e-9)
	near(t, "exercise height", s.ExrLiftHeight, 25, 1e-9)
	if math.Abs(s.LiftEnd-30) > math.Abs(s.LiftNoisy-30) {
		t.Errorf("the end correction made the height worse: %g against %g", s.LiftEnd, s.LiftNoisy)
	}
	for _, bad := range [][]string{{"-rate", "1"}, {"-noise", "-1"}, {"-offset", "5"}, {"-trials", "1"}} {
		if err := run(append(bad, "-out", dir), io.Discard); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}

package main

import (
	"bytes"
	"math"
	"os"
	"path/filepath"
	"testing"
)

var base = Circuit{R: 10, L: 10e-3, C: 1e-6}

func TestValues(t *testing.T) {
	if math.Abs(base.Omega0()-1e4) > 1e-9 || math.Abs(base.Q()-10) > 1e-12 {
		t.Errorf("omega0 %g, Q %g", base.Omega0(), base.Q())
	}
	w1, w2 := base.HalfPower()
	if math.Abs(w2-w1-base.R/base.L) > 1e-9 || math.Abs(w1*w2/1e8-1) > 1e-12 {
		t.Errorf("half power %g %g", w1, w2)
	}
	for _, w := range []float64{w1, w2} {
		a := base.Amp(1, w)
		if math.Abs(a*a/(1/(base.R*base.R))-0.5) > 1e-12 || math.Abs(math.Abs(base.Phase(w))-math.Pi/4) > 1e-12 {
			t.Errorf("omega %g: amp %g, phase %g", w, a, base.Phase(w))
		}
	}
}

// The steady current from the simulation agrees with V0/|Z| and atan(X/R).
func TestSteady(t *testing.T) {
	for _, c := range []Circuit{base, {R: 2, L: 10e-3, C: 1e-6}, {R: 50, L: 10e-3, C: 1e-6}} {
		for _, x := range []float64{0.3, 0.9, 1, 1.05, 3} {
			w := x * c.Omega0()
			a, lag, vc := c.Steady(1, w, 200)
			if math.Abs(a/c.Amp(1, w)-1) > 1e-6 || math.Abs(lag-c.Phase(w)) > 1e-6 {
				t.Errorf("R %g, omega/omega0 %g: amp %g (want %g), lag %g (want %g)", c.R, x, a, c.Amp(1, w), lag,
					c.Phase(w))
			}
			if math.Abs(vc/(c.Amp(1, w)/(w*c.C))-1) > 1e-6 {
				t.Errorf("R %g, omega/omega0 %g: Vc %g", c.R, x, vc)
			}
		}
	}
	// at resonance the capacitor voltage is Q V0
	if _, _, vc := base.Steady(1, 1e4, 200); math.Abs(vc-10) > 1e-5 {
		t.Errorf("Vc at resonance %g", vc)
	}
}

// The half-power points from the simulated curve give the width R/L.
func TestWidth(t *testing.T) {
	c := base
	imax, _, _ := c.Steady(1, c.Omega0(), 100)
	half := func(w float64) float64 {
		a, _, _ := c.Steady(1, w, 100)
		return a*a - imax*imax/2
	}
	w1 := Bisect(half, 2500, 1e4)
	w2 := Bisect(half, 1e4, 4e4)
	f1, f2 := c.HalfPower()
	if math.Abs(w1/f1-1) > 1e-6 || math.Abs(w2/f2-1) > 1e-6 || math.Abs(1e4/(w2-w1)-10) > 1e-4 {
		t.Errorf("half power %g %g, want %g %g", w1, w2, f1, f2)
	}
}

// Without the source the circuit rings down as C V0 exp(-gamma t) (cos(wd t) + (gamma/wd) sin(wd t)).
func TestRing(t *testing.T) {
	c := base
	g := c.Gamma()
	wd := math.Sqrt(1e8 - g*g)
	h := 2 * math.Pi / 1e4 / 200
	s := State{Q: 1e-6}
	off := func(float64) float64 { return 0 }
	for k := 1; k <= 4000; k++ {
		s = c.RK4(off, 0, s, h)
		tt := float64(k) * h
		qe := 1e-6 * math.Exp(-g*tt) * (math.Cos(wd*tt) + g/wd*math.Sin(wd*tt))
		if math.Abs(s.Q-qe) > 1e-6*1e-6 {
			t.Fatalf("t %g: q %g, want %g", tt, s.Q, qe)
		}
	}
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-r", "10", "-steps", "40", "-points", "5", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"resonance.csv", "transient.csv", "ring.csv", "lc.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	if err := run([]string{"-r", "10,-1", "-out", dir}, &w); err == nil {
		t.Error("negative R: want an error")
	}
}

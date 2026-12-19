package main

import (
	"bytes"
	"math"
	"os"
	"path/filepath"
	"testing"
)

func proton(e float64) Particle {
	return Particle{Q: charge, M: mProton, B: Vec{Z: 1}, E: Vec{Y: e}}
}

// The radius and the period agree with the Boris values to round-off, and with m v/(q B) and 2 pi m/(q B) to the
// order of h^2.
func TestCircle(t *testing.T) {
	p := proton(0)
	om := p.Omega()
	T := 2 * math.Pi / om
	v := 1e6
	r0 := mProton * v / (charge * 1)
	for _, ns := range []int{20, 100, 1000} {
		h := T / float64(ns)
		g := p.Measure(p.Run(Vec{}, Vec{X: v}, h, 3*ns))
		rb := r0 * math.Sqrt(1+(om*h/2)*(om*h/2))
		if math.Abs(g.Radius/rb-1) > 1e-9 || g.RadiusSpread/rb > 1e-9 {
			t.Errorf("steps %d: radius %g, Boris %g, spread %g", ns, g.Radius, rb, g.RadiusSpread)
		}
		if math.Abs(g.Angle/BorisAngle(om, h)-1) > 1e-9 {
			t.Errorf("steps %d: angle %g, Boris %g", ns, g.Angle, BorisAngle(om, h))
		}
		x := om * h
		if e := math.Abs(g.Radius/r0 - 1); e > x*x/8*1.01 {
			t.Errorf("steps %d: radius error %g over (omega h)^2/8 = %g", ns, e, x*x/8)
		}
		if e := math.Abs(2*math.Pi*h/g.Angle/T - 1); e > x*x/12*1.01 {
			t.Errorf("steps %d: period error %g over (omega h)^2/12 = %g", ns, e, x*x/12)
		}
	}
	if math.Abs(r0-0.010439) > 1e-6 || math.Abs(T-65.59e-9) > 0.01e-9 {
		t.Errorf("proton at 1e6 m/s in 1 T: r %g m, T %g s", r0, T)
	}
}

// The push keeps the speed in a magnetic field with no E.
func TestSpeed(t *testing.T) {
	p := proton(0)
	h := 2 * math.Pi / p.Omega() / 37
	v0 := Vec{X: 3e5, Y: -1e5, Z: 2e5}
	for _, s := range p.Run(Vec{}, v0, h, 2000) {
		if math.Abs(s.V.Norm()/v0.Norm()-1) > 1e-13 || math.Abs(s.V.Z-v0.Z) > 1e-6 {
			t.Fatalf("speed %g, v_z %g at t %g", s.V.Norm(), s.V.Z, s.T)
		}
	}
}

// In crossed fields the centre of the velocity circle is E/B, and the mean speed along x over whole turns is E/B.
// At v0 = E/B the path is a straight line; at v0 = 0 it is a cycloid of the height 2 m E/(q B^2).
func TestCrossed(t *testing.T) {
	E := 1e5
	p := proton(E)
	om := p.Omega()
	h := 2 * math.Pi / om / 500
	vd := E / 1
	for _, f := range []float64{0, 0.5, -1} {
		path := p.Run(Vec{}, Vec{X: f * vd}, h, 1500)
		g := p.Measure(path)
		if math.Abs(g.Drift.X/vd-1) > 1e-9 || math.Abs(g.Drift.Y) > 1e-9*vd || g.DriftSpread > 1e-9*vd {
			t.Errorf("v0 %g E/B: drift %v, spread %g", f, g.Drift, g.DriftSpread)
		}
		rb := mProton * math.Abs(f-1) * vd / charge * math.Sqrt(1+(om*h/2)*(om*h/2))
		if math.Abs(g.Radius/rb-1) > 1e-8 {
			t.Errorf("v0 %g E/B: radius %g, Boris %g", f, g.Radius, rb)
		}
	}
	path := p.Run(Vec{}, Vec{X: vd}, h, 1500)
	for _, s := range path {
		if math.Abs(s.X.Y) > 1e-15 || math.Abs(s.V.X/vd-1) > 1e-12 {
			t.Fatalf("selector: y %g, v_x %g at t %g", s.X.Y, s.V.X, s.T)
		}
	}
	// the cycloid from rest: the force q E is along +y, and y goes from 0 to 2 m E/(q B^2)
	path = p.Run(Vec{}, Vec{}, h, 1000)
	lo, hi := 0.0, 0.0
	for _, s := range path {
		lo, hi = math.Min(lo, s.X.Y), math.Max(hi, s.X.Y)
	}
	want := 2 * mProton * E / charge
	if math.Abs((hi-lo)/want-1) > 1e-4 {
		t.Errorf("cycloid height %g, want %g", hi-lo, want)
	}
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-steps", "100", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"circle.csv", "helix.csv", "crossed.csv", "steps.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	if err := run([]string{"-steps", "4", "-out", dir}, &w); err == nil {
		t.Error("steps 4: want an error")
	}
}

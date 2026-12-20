package main

import (
	"bytes"
	"math"
	"os"
	"path/filepath"
	"testing"
)

func TestElliptic(t *testing.T) {
	for _, c := range []struct{ k, K, E float64 }{
		{0, math.Pi / 2, math.Pi / 2},
		{math.Sqrt2 / 2, 1.854074677301372, 1.350643881047675},
		{0.99, 3.356600523361192, 1.028475809028791},
	} {
		K, E := Elliptic(c.k)
		if math.Abs(K-c.K) > 1e-13 || math.Abs(E-c.E) > 1e-13 {
			t.Errorf("k %g: K %.16g E %.16g, want %.16g %.16g", c.k, K, E, c.K, c.E)
		}
	}
}

// On the axis the sum is exact for any number of pieces; off the axis it agrees with the elliptic integrals.
func TestLoop(t *testing.T) {
	R := 0.1
	w := Loop(1, R, 0, 720)
	if c := w.B(Vec{}).Z; math.Abs(c/(Mu0/(2*R))-1) > 1e-13 || math.Abs(c-6.283185e-6) > 1e-12 {
		t.Errorf("centre %g", c)
	}
	for _, z := range []float64{-0.3, -0.05, 0.02, 0.1, 1} {
		f := w.B(Vec{Z: z})
		if math.Abs(f.Z/LoopAxis(1, R, z)-1) > 1e-12 || math.Hypot(f.X, f.Y) > 1e-12*f.Z {
			t.Errorf("z %g: %v, want %g", z, f, LoopAxis(1, R, z))
		}
	}
	for _, p := range [][2]float64{{0.05, 0.03}, {0.15, 0.02}, {0.03, -0.1}, {0.2, 0.2}, {0.09, 0}} {
		f := w.B(Vec{X: p[0], Z: p[1]})
		br, bz := LoopExact(1, R, p[0], p[1])
		if math.Hypot(f.X-br, f.Z-bz) > 1e-10*math.Hypot(br, bz) || math.Abs(f.Y) > 1e-12*math.Abs(bz) {
			t.Errorf("(%g, %g): %v, want %g %g", p[0], p[1], f, br, bz)
		}
	}
	// far away the loop is a dipole: B = mu0 m/(2 pi z^3) on the axis with m = I pi R^2
	z := 100 * R
	if b := w.B(Vec{Z: z}).Z; math.Abs(b/(Mu0*math.Pi*R*R/(2*math.Pi*z*z*z))-1) > 2e-4 {
		t.Errorf("far field %g", b)
	}
}

// The helix of 200 turns agrees with the current sheet on the axis and with a stack of loops off the axis.
func TestSolenoid(t *testing.T) {
	R, L, N := 0.02, 0.2, 200
	n := float64(N) / L
	w := Helix(1, R, L, N, 90)
	long := Mu0 * n
	for _, z := range []float64{0, 0.05, -0.08, 0.15} {
		if f := w.B(Vec{Z: z}); math.Abs(f.Z-SheetAxis(1, n, R, L, z)) > 1e-4*long {
			t.Errorf("z %g: %g, sheet %g", z, f.Z, SheetAxis(1, n, R, L, z))
		}
	}
	c := w.B(Vec{}).Z
	if math.Abs(c/(long*L/(2*math.Hypot(R, L/2)))-1) > 1e-5 || math.Abs(c/long-0.9806) > 1e-4 {
		t.Errorf("centre %g, infinite %g", c, long)
	}
	for _, p := range [][2]float64{{0.005, 0}, {0.01, 0.06}, {0.008, -0.03}} {
		f := w.B(Vec{X: p[0], Z: p[1]})
		var br, bz float64
		for k := range N {
			a, b := LoopExact(1, R, p[0], p[1]-(-L/2+(float64(k)+0.5)*L/float64(N)))
			br, bz = br+a, bz+b
		}
		if math.Abs(f.Z-bz) > 1e-4*long || math.Abs(f.X-br) > 1e-4*long {
			t.Errorf("(%g, %g): %v, loops %g %g", p[0], p[1], f, br, bz)
		}
	}
}

// The pair at the spacing R has B0 = (4/5)^(3/2) mu0 I/R, no second derivative at the centre, and a field within 1%
// out to about 0.305 R on the axis.
func TestHelmholtz(t *testing.T) {
	R := 0.1
	w := Helmholtz(1, R, R, 720)
	b0 := w.B(Vec{}).Z
	if math.Abs(b0/HelmholtzCentre(1, R)-1) > 1e-13 || math.Abs(b0-8.99176e-6) > 1e-10 {
		t.Errorf("centre %g, formula %g", b0, HelmholtzCentre(1, R))
	}
	f := func(z float64) float64 { return w.B(Vec{Z: z}).Z / b0 }
	if c := Curvature(f, R); math.Abs(c) > 1e-6 {
		t.Errorf("curvature %g", c)
	}
	if z := Reach(f, 0.01, R/1000, R) / R; math.Abs(z-math.Pow(0.01*125/144, 0.25)) > 0.01 {
		t.Errorf("1%% half-length %g R", z)
	}
	if d := BestSpacing(1, R, 0.01, 64); d < 1.05 || d > 1.2 {
		t.Errorf("best spacing for 1%%: %g R", d)
	}
	// a smaller or a larger spacing has a curvature of the other sign
	for _, d := range []float64{0.8, 1.2} {
		v := Helmholtz(1, R, d*R, 64)
		g := func(z float64) float64 { return v.B(Vec{Z: z}).Z }
		c := Curvature(g, R)
		if (d < 1) != (c < 0) || math.Abs(c) < 0.1 {
			t.Errorf("d %g R: second difference %g", d, c)
		}
	}
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-n", "64", "-st", "20", "-sn", "16", "-grid", "4", "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"loop-axis.csv", "loop-map.csv", "solenoid-axis.csv", "solenoid-map.csv",
		"helmholtz-axis.csv", "helmholtz-map.csv", "spacing.csv", "convergence.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	if err := run([]string{"-n", "4", "-out", dir}, &w); err == nil {
		t.Error("n 4: want an error")
	}
}

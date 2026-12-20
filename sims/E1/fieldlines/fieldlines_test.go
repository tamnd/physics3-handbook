package main

import (
	"encoding/csv"
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol || math.IsNaN(got) {
		t.Errorf("%s = %.12g, want %.12g within %.1g", what, got, want, tol)
	}
}

func TestField(t *testing.T) {
	cs := []Charge{{2, -1, 0}, {-1, 1, 0.5}}
	// E = -grad V, by central differences
	x, y, z, h := 0.3, 0.7, -0.4, 1e-5
	ex, ey, ez := Field(cs, x, y, z)
	gx := -(Potential(cs, x+h, y, z) - Potential(cs, x-h, y, z)) / (2 * h)
	gy := -(Potential(cs, x, y+h, z) - Potential(cs, x, y-h, z)) / (2 * h)
	gz := -(Potential(cs, x, y, z+h) - Potential(cs, x, y, z-h)) / (2 * h)
	near(t, "Ex", ex, gx, 1e-8)
	near(t, "Ey", ey, gy, 1e-8)
	near(t, "Ez", ez, gz, 1e-8)
	// Coulomb: Q/r^2 at r = 2
	ex, _, _ = Field([]Charge{{3, 0, 0}}, 2, 0, 0)
	near(t, "Coulomb", ex, 0.75, 1e-15)
	// Gauss-Legendre with n points is exact for polynomials of degree 2n - 1
	for _, n := range []int{1, 2, 5, 16, 64} {
		u, w := GaussLegendre(n)
		s0, s := 0.0, 0.0
		for i := range u {
			s0 += w[i]
			s += w[i] * math.Pow(u[i], float64(2*n-2))
		}
		near(t, "sum of weights", s0, 2, 1e-13)
		near(t, "integral of x^(2n-2)", s, 2/float64(2*n-1), 1e-13)
	}
}

func TestLines(t *testing.T) {
	ccs := []Charge{{2, -1, 0}, {-1, 1, 0}}
	m, _ := traceMap("opening", ccs, 12, Box{-12, 14, -12, 12}, 0.13, 0.015, 0, 8000)
	if m.Lines != 24 || m.Leave[0] != 24 || m.Arrive[1] != 12 || m.Far != 12 || m.Lost != 0 {
		t.Errorf("opening: %+v, want 24 lines, 12 on -q and 12 far", m)
	}
	if m.Crossings != 0 {
		t.Errorf("opening: %d pairs of lines cross", m.Crossings)
	}
	if m.Stream == nil || *m.Stream > 1e-6 {
		t.Errorf("opening: the stream function drifts by %v along a line", m.Stream)
	}
	m, _ = traceMap("dipole", []Charge{{1, -1, 0}, {-1, 1, 0}}, 16, Box{-300, 300, -300, 300}, 0.13, 0.02, 0, 20000)
	if m.Lines != 16 || m.Arrive[1] != 16 || m.Far != 0 || m.Crossings != 0 {
		t.Errorf("dipole: %+v, want all 16 lines on -q", m)
	}
	m, _ = traceMap("like", []Charge{{1, -1, 0}, {1, 1, 0}}, 16, Box{-6, 6, -6, 6}, 0.13, 0.02, 0, 4000)
	if m.Lines != 32 || m.Arrive[0]+m.Arrive[1] != 0 || m.Far != 32 || m.Crossings != 0 {
		t.Errorf("like: %+v, want 32 lines far away", m)
	}
	// a negative net charge: lines start on the negative charges too, against E
	m, _ = traceMap("negative", []Charge{{1, -1, 0}, {-2, 1, 0}}, 8, Box{-12, 12, -12, 12}, 0.13, 0.02, 0, 8000)
	if m.Leave[0] != 8 || m.Arrive[1] != 16 || m.Lines != 16 || m.Far != 8 || m.Lost != 0 || m.Crossings != 0 {
		t.Errorf("+q and -2q: %+v, want 8 lines from +q to -2q and 8 more from far away", m)
	}

	// fig:gau-lines-count: out minus in is 8 per unit of enclosed charge
	_, lines := traceMap("count", ccs, 8, Box{-12, 12, -12, 12}, 0.13, 0.02, 0, 8000)
	for _, c := range []struct {
		curve Curve
		net   int
	}{
		{Blob(-1, 0, 0.5, nil, 720), 16},
		{Blob(1, 0, 0.42, nil, 720), -8},
		{Blob(0, 0, 2.25, [][3]float64{{0.12, 2, 0}, {0.06, 3, 1}}, 1440), 8},
		{Blob(-3.65, 0, 0.62, [][3]float64{{0.2, 2, 0.8}}, 720), 0},
	} {
		o, in := Crossings(lines, c.curve)
		if o-in != c.net || o-in != int(8*Enclosed(ccs, c.curve)) {
			t.Errorf("curve: out %d, in %d, want net %d", o, in, c.net)
		}
	}
	if o, in := Crossings(lines, Blob(-3.65, 0, 0.62, [][3]float64{{0.2, 2, 0.8}}, 720)); o == 0 || o != in {
		t.Errorf("S4: out %d, in %d, want equal and not zero", o, in)
	}
}

func TestEquipotential(t *testing.T) {
	ccs := []Charge{{2, -1, 0}, {-1, 1, 0}}
	// V = 0 where 2/r1 = 1/r2: the circle about (5/3, 0) of radius 4/3
	pts, closed, dv := Equipotential(ccs, 3, 0, Box{-12, 12, -12, 12}, 0.01, 40000)
	if !closed {
		t.Fatal("the V = 0 curve did not close")
	}
	worst := 0.0
	for _, p := range pts {
		worst = math.Max(worst, math.Abs(math.Hypot(p.X-5.0/3, p.Y)-4.0/3))
	}
	if worst > 1e-6 || dv > 1e-6 {
		t.Errorf("V = 0 circle: radius error %.1e, dV %.1e", worst, dv)
	}
	// E = 0 on the axis at 3 + 2 sqrt 2, and at the midpoint of two equal charges
	x := Bisect(func(x float64) float64 { ex, _, _ := Field(ccs, x, 0, 0); return ex }, 2, 50)
	near(t, "zero of E", x, 3+2*math.Sqrt2, 1e-12)
	ex, ey, _ := Field([]Charge{{1, -1, 0}, {1, 1, 0}}, 0, 0, 0)
	near(t, "midpoint", math.Hypot(ex, ey), 0, 1e-15)
}

func TestFlux(t *testing.T) {
	ccs := []Charge{{2, -1, 0}, {-1, 1, 0}}
	for _, c := range []struct {
		cs     []Charge
		cx, r  float64
		inside float64
	}{
		{[]Charge{{1, 0.3, 0.2}}, 0, 1, 1},
		{[]Charge{{1, 1.5, 0}}, 0, 1, 0},
		{ccs, 0, 3, 1},
		{ccs, -1, 1.5, 2},
		{[]Charge{{1, -1, 0}, {-1, 1, 0}}, 0, 3, 0},
	} {
		near(t, "sphere flux/4 pi", SphereFlux(c.cs, c.cx, 0, 0, c.r, 64)/(4*math.Pi), c.inside, 1e-9)
	}
	one := []Charge{{1, 0, 0}}
	f := CubeFlux(one, -1, -1, -1, 2, 64)
	for k := range f {
		near(t, "face of the cube about the charge", f[k]/(4*math.Pi), 1.0/6, 1e-9)
	}
	f = CubeFlux(one, 0, 0, 0, 1, 64)
	for k := range f {
		want := 0.0
		if k%2 == 1 {
			want = 1.0 / 24
		}
		near(t, "face of the cube with the charge at a corner", f[k]/(4*math.Pi), want, 1e-9)
	}
}

func TestDipole(t *testing.T) {
	dip := []Charge{{1, 0.5, 0}, {-1, -0.5, 0}}
	ea, _, _ := Field(dip, 5, 0, 0)
	near(t, "axis ratio at 5d", ea*125/2, math.Pow(0.99, -2), 1e-12)
	eb, _, _ := Field(dip, 0, 5, 0)
	near(t, "bisector ratio at 5d", -eb*125, math.Pow(1.01, -1.5), 1e-12)
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"maps.csv", "lines.csv", "curves.csv", "equipotentials.csv", "dipole.csv",
		"flux.csv", "summary.json"} {
		if st, err := os.Stat(filepath.Join(dir, name)); err != nil || st.Size() == 0 {
			t.Errorf("%s: %v", name, err)
		}
	}
	for _, name := range []string{"maps.csv", "lines.csv", "curves.csv", "equipotentials.csv", "dipole.csv",
		"flux.csv"} {
		f, err := os.Open(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		r := csv.NewReader(f)
		r.Comment = '#'
		if _, err := r.ReadAll(); err != nil {
			t.Errorf("%s: %v", name, err)
		}
		f.Close()
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	if s.FluxError > 1e-9 || s.CircleError > 1e-6 || math.Abs(s.Slope100+3) > 1e-3 || math.Abs(s.SlopeNear+2) > 0.1 {
		t.Errorf("summary: flux %.1e, circle %.1e, slopes %.4f and %.4f", s.FluxError, s.CircleError, s.Slope100,
			s.SlopeNear)
	}
	if math.Abs(s.AxisRatio5-1.020) > 0.0005 || math.Abs(s.BisectRatio5-0.985) > 0.0005 {
		t.Errorf("dipole at 5d: %.4f and %.4f, want 1.020 and 0.985", s.AxisRatio5, s.BisectRatio5)
	}
	for _, m := range s.Maps {
		if m.Lost != 0 || m.Crossings != 0 {
			t.Errorf("map %s: %d lines stopped short, %d pairs cross", m.Name, m.Lost, m.Crossings)
		}
	}
	for _, bad := range [][]string{{"-charges", "2@1"}, {"-charges", "1@0,0 1@0,0"}, {"-per-unit", "0"},
		{"-per-unit", "2.5"}, {"-step", "1"}, {"-quad", "2"}} {
		if err := run(append(bad, "-out", dir), io.Discard); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}

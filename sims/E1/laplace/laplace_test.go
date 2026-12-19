package main

import (
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// With the exact values on the fixed nodes, the error of the five-point formula falls as h^2 on the coaxial
// cylinders; with staircase conductors it is larger, and C comes within a few per cent of 2 pi eps0/ln(b/a).
func TestCoaxExactCase(t *testing.T) {
	var prev float64
	for _, n := range []int{20, 40, 80} {
		e, _, sw := Coax(n, 0.25, 0.9, true)
		es, c, _ := Coax(n, 0.25, 0.9, false)
		t.Logf("n %d: error %.3e (exact nodes, %d sweeps), %.3e (staircase), C/C_exact %.4f", n, e, sw, es, c)
		if prev > 0 {
			if p := math.Log2(prev / e); p < 1.7 || p > 2.8 {
				t.Errorf("n %d: order %.2f of the error, want about 2", n, p)
			}
		}
		prev = e
		if n == 80 && (e > 3e-4 || es > 0.06 || math.Abs(c-1) > 0.05) {
			t.Errorf("n 80: errors %.3e and %.3e and C/C_exact %.4f, want at most 3e-4, 0.06 and 5%% off", e, es, c)
		}
	}
}

// Marching squares on phi = x^2 + y^2 gives one closed line on the circle r = 1.
func TestContourCircle(t *testing.T) {
	g := NewGrid(-2, 2, -2, 2, 0.05, false)
	for j := range g.Ny {
		for i := range g.Nx {
			g.Phi[g.K(i, j)] = g.X(i)*g.X(i) + g.Y(j)*g.Y(j)
		}
	}
	ls := g.Contour(1, Box{-2, 2, -2, 2})
	if len(ls) != 1 || ls[0][0] != ls[0][len(ls[0])-1] {
		t.Fatalf("want one closed line, got %d lines", len(ls))
	}
	for _, p := range ls[0] {
		if d := math.Abs(math.Hypot(p.X, p.Y) - 1); d > 1e-3 {
			t.Fatalf("point %v is %.2e off the circle", p, d)
		}
	}
}

// The field lines of the coaxial cylinders are radial.
func TestTraceRadial(t *testing.T) {
	g := NewGrid(-1, 1, -1, 1, 0.025, false)
	for j := range g.Ny {
		for i := range g.Nx {
			r := math.Hypot(g.X(i), g.Y(j))
			g.Phi[g.K(i, j)] = -math.Log(math.Max(r, 1e-3))
		}
	}
	none := func(p, q Pt) (Pt, bool) { return Pt{}, false }
	for _, a := range []float64{0.3, 1.2, 2.5, 4} {
		l := g.Trace(Pt{0.3 * math.Cos(a), 0.3 * math.Sin(a)}, 1, 0.0125, 1000, Box{-0.9, 0.9, -0.9, 0.9}, none)
		end := l[len(l)-1]
		if math.Hypot(end.X, end.Y) < 0.85 || math.Abs(math.Remainder(math.Atan2(end.Y, end.X)-a, 2*math.Pi)) > 2e-3 {
			t.Errorf("the line from the angle %g ends at %v, off the ray", a, end)
		}
	}
}

// The method of moments for two strips in free space: C d/(eps0 w) for w = d (about 2.12), and Palmer's form for
// w = 100 d, where it holds to better than 1 part in 1000.
func TestStrips(t *testing.T) {
	r1, r100 := Strips(1, 400), Strips(100, 400)
	t.Logf("w = d: %.5f; w = 100 d: %.5f (Palmer %.5f)", r1, r100, Palmer(100))
	if r1 < 2.10 || r1 > 2.13 {
		t.Errorf("w = d: ratio %.5f, want 2.10 to 2.13", r1)
	}
	if math.Abs(r100-Palmer(100)) > 1e-3 {
		t.Errorf("w = 100 d: ratio %.5f, Palmer %.5f", r100, Palmer(100))
	}
	if math.Abs(Strips(3, 400)-Strips(3, 200)) > 1e-3 {
		t.Errorf("w = 3 d: the ratio changes by more than 1e-3 from 200 to 400 panels")
	}
}

// The grid in a growing box agrees with the method of moments for the free-space ratio of w = d.
func TestGridAgreesWithMoments(t *testing.T) {
	f := FreeRatio(1, [3]float64{0.1, 0.05, 0.025})
	m := Strips(1, 400)
	t.Logf("w = d: grid %.5f (steps %v, order %.2f; boxes %v, order %.2f), moments %.5f",
		f.Ratio, f.ByStep, f.OrderH, f.ByBox, f.OrderL, m)
	if math.Abs(f.Ratio/m-1) > 0.005 {
		t.Errorf("grid %.5f, moments %.5f: more than 0.5%% apart", f.Ratio, m)
	}
}

// Gauss's law on the grid: the plates carry +Q and -Q, and the flux of E through an equipotential round the sharp
// conductor is its charge. The field is larger at the tip than at the round back.
func TestGaussAndTip(t *testing.T) {
	c := NewCapacitor(3, 1, 6, 0.05)
	if qp, qm := c.G.Charge(0.5), c.G.Charge(-0.5); math.Abs(qp+qm) > 1e-6*qp {
		t.Errorf("plate charges %.8f and %.8f, want opposite", qp, qm)
	}
	s := NewSharp(NewDrop(Pt{0, 0}, 1, Pt{2.6, 0}), 6, 0.05)
	ring := s.Ring(0.95)
	e := s.Surface(ring)
	flux, back, tip, minX := 0.0, 0.0, 0.0, math.Inf(1)
	for k := 1; k < len(ring); k++ {
		flux += (e[k] + e[k-1]) / 2 * math.Hypot(ring[k].X-ring[k-1].X, ring[k].Y-ring[k-1].Y)
		tip = math.Max(tip, e[k])
		if ring[k].X < minX {
			minX, back = ring[k].X, e[k]
		}
	}
	q := s.G.Charge(1)
	t.Logf("flux %.4f, charge %.4f, E %.3f at the tip, %.3f at the back", flux, q, tip, back)
	if math.Abs(flux/q-1) > 0.03 {
		t.Errorf("flux %.4f through the equipotential, charge %.4f: more than 3%% apart", flux, q)
	}
	if ring[0].Y != 0 || ring[0].X < 2.6 || tip/back < 1.5 {
		t.Errorf("the ring starts at %v, E tip/back %.2f; want the start on the axis past the tip, and at least 1.5", ring[0], tip/back)
	}
}

// The command writes its files with their headers, and refuses a step that puts the plates off the grid.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-h", "0.1", "-free", "1", "-panels", "100", "-coax", "40", "-lines", "8", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, head := range map[string]string{"coax.csv": "n,h,", "strips.csv": "w_over_d,moments,", "free.csv": "w_over_d,r_h1,",
		"compare.csv": "w_over_d,given,", "cap-equi.csv": "level,line,x,y", "cap-lines.csv": "line,x,y", "cap-faces.csv": "x,inner,outer",
		"sharp-equi.csv": "level,line,x,y", "sharp-lines.csv": "line,x,y", "sharp-surface.csv": "s,x,y,e"} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		ls := strings.Split(string(b), "\n")
		if !strings.HasPrefix(ls[0], "# laplace") || !strings.HasPrefix(ls[1], head) || len(ls) < 4 {
			t.Errorf("%s: header %q %q", name, ls[0], ls[1])
		}
	}
	var s Summary
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(b, &s); err != nil || len(s.Compare) != 3 || s.Cap.Lines < 6 || s.Sharp.Lines != 8 {
		t.Errorf("summary: %v, %d comparisons, %d and %d lines", err, len(s.Compare), s.Cap.Lines, s.Sharp.Lines)
	}
	if err := run([]string{"-h", "0.03", "-out", dir}, io.Discard); err == nil {
		t.Error("h = 0.03 was taken")
	}
}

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

// The path of the integration lies on the exact orbit r = p / (1 + e cos(gamma theta)) of the Binet equation.
func TestPathIsTheExactOrbit(t *testing.T) {
	for _, c := range []struct{ e, c float64 }{{0.5, 0.05}, {0.2, 0.2}, {0.7, 0.01}} {
		o := NewOrbit(c.e, c.c)
		res := o.Run(10, 40000, 100)
		t.Logf("e %g, c %g: orbit to %.2e, energy to %.2e, L to %.2e", c.e, c.c, res.MaxOrbit, res.MaxEnergy, res.MaxL)
		if res.MaxOrbit > 1e-5 {
			t.Errorf("e %g, c %g: r differs from the exact orbit by %.3e, want at most 1e-5", c.e, c.c, res.MaxOrbit)
		}
		if res.MaxEnergy > 1e-6 {
			t.Errorf("e %g, c %g: energy error %.3e, want at most 1e-6", c.e, c.c, res.MaxEnergy)
		}
		if res.MaxL > 1e-11 {
			t.Errorf("e %g, c %g: angular momentum error %.3e, want rounding error", c.e, c.c, res.MaxL)
		}
	}
}

// The perihelion turns by 2 pi (1/gamma - 1) in each orbit, and comes back after the radial period. Verlet adds a
// small turn of its own, about 5e-7 rad in each orbit with 20000 steps (it goes as the square of the step): over 12
// orbits that is 3e-5 of the turn of the 1/r^3 term.
func TestPerihelionAdvance(t *testing.T) {
	o := NewOrbit(0.5, 0.05)
	res := o.Run(12, 20000, 1000)
	if len(res.Peri) != 12 {
		t.Fatalf("%d perihelia, want 12", len(res.Peri))
	}
	for i, th := range res.Peri {
		n := float64(i + 1)
		if d := math.Abs(th - 2*math.Pi*n/o.Gamma); d > 1e-5 {
			t.Errorf("perihelion %d at %.9f rad, exact %.9f (difference %.2e)", i+1, th, 2*math.Pi*n/o.Gamma, d)
		}
		if d := math.Abs(res.PeriT[i]-n*o.Period()) / o.Period(); d > 1e-5 {
			t.Errorf("perihelion %d at t = %.9f, want %.9f", i+1, res.PeriT[i], n*o.Period())
		}
	}
	// For c = 0.05 the advance is 9.35 degrees in each orbit.
	if a := o.Advance() * deg; math.Abs(a-9.3522) > 1e-3 {
		t.Errorf("advance %.5f degrees, want 9.3522", a)
	}
}

// With c = 0 the force is Newton's: the ellipse closes and does not turn, but for the small turn of Verlet.
func TestKeplerClosed(t *testing.T) {
	o := NewOrbit(0.5, 0)
	res := o.Run(5, 20000, 1000)
	for i, th := range res.Peri {
		if d := math.Abs(th - 2*math.Pi*float64(i+1)); d > 1e-5 {
			t.Errorf("perihelion %d turned by %.2e rad, want 0", i+1, d)
		}
	}
}

// The command writes the three files that the figure reads.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-orbits", "3", "-steps", "10000", "-every", "50", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, want := range map[string]struct {
		head string
		rows int
	}{"perihelia.csv": {"n,t,theta_deg,exact_deg,advance_deg", 3}, "path.csv": {"t,theta_deg,x,y", 0}} {
		text, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		lines := strings.Split(strings.TrimSpace(string(text)), "\n")
		if !strings.HasPrefix(lines[0], "# precession -e 0.5 -c 0.05 ") || lines[1] != want.head ||
			(want.rows > 0 && len(lines) != want.rows+2) || len(lines) < 3 {
			t.Errorf("%s: first lines %q, %q and %d lines", name, lines[0], lines[1], len(lines))
		}
	}
	var sum Summary
	text, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(text, &sum); err != nil {
		t.Fatal(err)
	}
	if sum.Orbits != 3 || math.Abs(sum.Advance-9.3522) > 1e-3 || !(sum.MaxPeri < 1e-3) {
		t.Errorf("summary %+v", sum)
	}
	if err := run([]string{"-c", "1.5", "-out", dir}, io.Discard); err == nil {
		t.Error("c = 1.5 gives no error")
	}
}

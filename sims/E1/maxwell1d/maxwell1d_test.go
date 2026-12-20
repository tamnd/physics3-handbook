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
		t.Errorf("%s: got %.10g, want %.10g (tolerance %.1e)", what, got, want, tol)
	}
}

func gauss(w float64) func(float64) float64 {
	return func(s float64) float64 { return math.Exp(-(s / w) * (s / w)) }
}

func TestConstants(t *testing.T) {
	// 1/sqrt(eps0 mu0) of CODATA 2018 is the exact c to the digits of the two values
	near(t, "c0", C0(), 299792458, 0.01)
}

func TestExactShift(t *testing.T) {
	// with c0 dt = dz the method of Yee moves a pulse in vacuum by one cell in each step, with no error
	g := NewGrid(400, 1e-3, 1, nil, nil)
	f := gauss(10e-3)
	g.SetPulse(f, 0.1)
	for g.Steps < 150 {
		g.Advance()
	}
	worst := 0.0
	for i := range g.E {
		worst = math.Max(worst, math.Abs(g.E[i]-f(float64(i-150)*1e-3-0.1)))
	}
	if worst > 1e-12 {
		t.Errorf("courant 1: the pulse differs from the shifted start by %.1e V/m", worst)
	}
}

func TestInvariant(t *testing.T) {
	// with conducting ends the energy of Yee's method stays constant, in vacuum and with a slab
	for _, s := range []float64{0.5, 0.99} {
		g := NewGrid(600, 1e-3, s, func(z float64) float64 {
			if z > 0.4 {
				return 4
			}
			return 1
		}, func(z float64) float64 {
			if z > 0.5 {
				return 2
			}
			return 1
		})
		g.SetPulse(gauss(20e-3), 0.15)
		w0 := g.Invariant()
		for g.Steps < 3000 {
			g.Advance()
			if d := math.Abs(g.Invariant()-w0) / w0; d > 1e-12 {
				t.Fatalf("courant %g, step %d: the invariant changed by %.1e", s, g.Steps, d)
			}
		}
		// the plain energy is close to it
		near(t, "plain energy", g.Energy(0, g.N)/w0, 1, 0.01)
	}
}

func TestSpeed(t *testing.T) {
	c := config{n: 1600, dz: 1e-3, s: 0.5, slab: 900, z0: 300, width: 30, snaps: []int{600, 1260, 2400}}
	c.pulse = func(x float64) float64 { return math.Exp(-math.Pow(x/(c.width*c.dz), 2)) }
	for _, m := range [][2]float64{{1, 1}, {4, 1}, {1, 4}, {2, 2}, {9, 1}} {
		r := c.speed(m[0], m[1])
		near(t, "speed over c0/sqrt(eps mu)", r.Ratio, 1, 2e-4)
	}
}

func TestSlab(t *testing.T) {
	c := config{n: 1600, dz: 1e-3, s: 0.5, slab: 900, z0: 300, width: 30, snaps: []int{600, 1260, 2400}}
	c.pulse = func(x float64) float64 { return math.Exp(-math.Pow(x/(c.width*c.dz), 2)) }
	c.firstSteps = int((float64(c.slab) - c.z0) / c.s)
	for _, m := range [][2]float64{{4, 1}, {1, 4}, {2, 2}, {9, 1}} {
		r, _ := c.slabRun(m[0], m[1], nil, nil)
		near(t, "r", r.R, r.RExact, 0.01)
		near(t, "t", r.T, r.TExact, 0.01)
		near(t, "width ratio", r.Width, r.WidthF, 0.01)
		near(t, "energy back", r.EnergyR, r.RExact*r.RExact, 0.005)
		near(t, "energy back + energy in", r.EnergyR+r.EnergyT, 1, 1e-3)
		// the pulse in the slab is shorter (w cells), and on the grid it is slower by about (1 - s^2)/(8 w^2), with
		// s the courant number in the slab: 1.2e-3 for eps 9, where w = 10
		w := c.width * r.WidthF
		sl := c.s * r.WidthF
		near(t, "speed in the slab", r.Speed/r.SpeedF, 1-(1-sl*sl)/(8*w*w), 1e-4)
	}
	// the slab of the figure: -1/3 back and 2/3 in
	r, t2 := Reflection(1, 1, 4, 1)
	near(t, "r for eps 4", r, -1.0/3, 1e-15)
	near(t, "t for eps 4", t2, 2.0/3, 1e-15)
}

func TestDispersion(t *testing.T) {
	for _, s := range []float64{0.5, 1} {
		for _, cells := range []float64{10, 40} {
			near(t, "phase speed", standing(cells, s), PhaseSpeed(cells, s), 1e-6)
		}
	}
	near(t, "courant 1", PhaseSpeed(7, 1), 1, 1e-14)
	// slower for short waves and small steps
	if !(PhaseSpeed(10, 0.5) < PhaseSpeed(20, 0.5) && PhaseSpeed(20, 0.5) < PhaseSpeed(20, 0.9)) {
		t.Error("the phase speed should grow with the cells to the wavelength and with the courant number")
	}
}

func TestStability(t *testing.T) {
	for _, s := range []float64{0.5, 0.9, 1} {
		if r := stability(s); r.MaxE > 1.0000001 {
			t.Errorf("courant %g: |E| grew to %.3g", s, r.MaxE)
		}
	}
	for _, s := range []float64{1.001, 1.01, 1.1} {
		r := stability(s)
		near(t, "growth per step", r.Growth/r.Expected, 1, 2e-3)
		if r.MaxE < 1e3 {
			t.Errorf("courant %g: |E| grew only to %.3g", s, r.MaxE)
		}
	}
}

func TestOpenEnds(t *testing.T) {
	c := config{n: 800, dz: 1e-3, s: 0.5, slab: 900, z0: 300, width: 30}
	c.pulse = func(x float64) float64 { return math.Exp(-math.Pow(x/(c.width*c.dz), 2)) }
	if left := c.openEnds(1); left > 1e-20 {
		t.Errorf("courant 1: %.1e of the energy stays", left)
	}
	if left := c.openEnds(0.5); left > 1e-5 {
		t.Errorf("courant 0.5: %.1e of the energy stays", left)
	}
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"snapshots.csv", "energy.csv", "media.csv", "slabs.csv", "dispersion.csv",
		"stability.csv"} {
		f, err := os.Open(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		r := csv.NewReader(f)
		r.Comment = '#'
		rows, err := r.ReadAll()
		f.Close()
		if err != nil || len(rows) < 2 {
			t.Errorf("%s: %d rows, %v", name, len(rows), err)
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
	f := s.Figure
	near(t, "figure r", f.R, -1.0/3, 0.01)
	near(t, "figure t", f.T, 2.0/3, 0.01)
	near(t, "figure width", f.Width, 0.5, 0.01)
	near(t, "vacuum speed", s.VacSpeed/299792458, 1, 2e-4)
	near(t, "transmitted peak", s.TPeakAt, s.TPeakAtF, 3e-3)
	near(t, "reflected peak", s.RPeakAt, s.RPeakAtF, 3e-3)
	for _, bad := range [][]string{{"-courant", "1.2"}, {"-n", "50"}, {"-snap", "600,500"}, {"-snap", "800"},
		{"-z0", "50"}, {"-eps", "0.5"}, {"-snap", "600,1260,4000"}} {
		if err := run(append(bad, "-out", dir), io.Discard); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}

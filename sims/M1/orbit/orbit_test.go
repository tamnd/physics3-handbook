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

// The test of the issue: velocity Verlet keeps the energy and the angular momentum to 1 part in 10^8 over 1000
// orbits. The orbit has the eccentricity of Mercury (0.2) and 40000 steps for each orbit. The energy error of
// Verlet goes as the square of the step, and is largest at periapsis: it is about 6e-9 here, 2.7e-7 for e = 0.5 with
// 20000 steps.
func TestVerletConservesOver1000Orbits(t *testing.T) {
	const m1, m2, a, e = 1.0, 0.1, 1.0, 0.2
	s := Kepler(m1, m2, a, e)
	drift := Run(&s, Verlet, Period(m1, m2, a), 1000, 40000)
	var de, dl float64
	for _, d := range drift {
		de = math.Max(de, math.Max(math.Abs(d.EMin), math.Abs(d.EMax)))
		dl = math.Max(dl, d.LMax)
	}
	t.Logf("1000 orbits: energy to %.2e, angular momentum to %.2e", de, dl)
	if de > 1e-8 {
		t.Errorf("energy error %.3e, want at most 1e-8", de)
	}
	if dl > 1e-8 {
		t.Errorf("angular momentum error %.3e, want at most 1e-8", dl)
	}
	// The energy error of Verlet oscillates and does not grow: the last orbit is no worse than the tenth.
	last, tenth := drift[len(drift)-1], drift[9]
	if math.Abs(last.EMin) > 1.5*math.Abs(tenth.EMin)+1e-12 {
		t.Errorf("the energy error grows: %.3e at orbit 10, %.3e at orbit 1000", tenth.EMin, last.EMin)
	}
	// The momentum starts at zero, and each step keeps it: the two forces are equal and opposite.
	if p := s.Momentum(); p.Norm() > 1e-12 {
		t.Errorf("the total momentum is %v, want 0", p)
	}
}

// Kepler's third law: the body comes back to periapsis after T = 2 pi sqrt(a^3 / (G M)).
func TestPeriodIsKeplersThirdLaw(t *testing.T) {
	for _, c := range []struct{ m1, m2, a, e float64 }{{1, 0.1, 1, 0.5}, {1, 1, 2, 0.2}, {3, 0.001, 0.5, 0.8}} {
		s := Kepler(c.m1, c.m2, c.a, c.e)
		T := Period(c.m1, c.m2, c.a)
		const steps = 100000
		h := T / steps
		// The relative position turns through 2 pi in one period: find the time when the angle passes 2 pi.
		angle, prev, tm := 0.0, s.R[1].Sub(s.R[0]), 0.0
		for i := 1; angle < 2*math.Pi; i++ {
			Verlet(&s, h)
			d := s.R[1].Sub(s.R[0])
			da := math.Atan2(prev.Cross(d), prev.Dot(d))
			if angle+da >= 2*math.Pi {
				tm = (float64(i-1) + (2*math.Pi-angle)/da) * h
			}
			angle, prev = angle+da, d
		}
		if rel := math.Abs(tm-T) / T; rel > 1e-6 {
			t.Errorf("m1 %g, m2 %g, a %g, e %g: period %.9g, Kepler %.9g (relative error %.2e)", c.m1, c.m2, c.a, c.e,
				tm, T, rel)
		}
	}
}

// The start: periapsis at a(1 - e), the energy -G m1 m2 / 2a and the angular momentum of the relative orbit.
func TestKeplerStart(t *testing.T) {
	const m1, m2, a, e = 2.0, 0.5, 1.5, 0.3
	s := Kepler(m1, m2, a, e)
	if r := s.R[1].Sub(s.R[0]).Norm(); math.Abs(r-a*(1-e)) > 1e-15 {
		t.Errorf("periapsis %g, want %g", r, a*(1-e))
	}
	if E := s.Energy(); math.Abs(E+m1*m2/(2*a)) > 1e-14 {
		t.Errorf("energy %g, want %g", E, -m1*m2/(2*a))
	}
	mu := m1 * m2 / (m1 + m2)
	if L := s.AngularMomentum(); math.Abs(L-mu*math.Sqrt((m1+m2)*a*(1-e*e))) > 1e-14 {
		t.Errorf("angular momentum %g, want %g", L, mu*math.Sqrt((m1+m2)*a*(1-e*e)))
	}
}

// Euler does not keep the energy: the orbit gains energy at each turn, so its error grows from orbit to orbit.
func TestEulerDrifts(t *testing.T) {
	const m1, m2, a, e = 1.0, 0.1, 1.0, 0.5
	s := Kepler(m1, m2, a, e)
	drift := Run(&s, Euler, Period(m1, m2, a), 10, 20000)
	if !(drift[9].EMax > 5*drift[0].EMax && drift[0].EMax > 1e-4) {
		t.Errorf("Euler: energy error %.3e after one orbit and %.3e after ten, want a clear growth",
			drift[0].EMax, drift[9].EMax)
	}
}

// Track gives one closed orbit: the last point is the first, to the phase error of Verlet (4e-6 for e = 0.5 with
// 20000 steps).
func TestTrackCloses(t *testing.T) {
	const m1, m2, a, e = 1.0, 0.1, 1.0, 0.5
	pts := Track(Kepler(m1, m2, a, e), Verlet, Period(m1, m2, a), 20000, 200)
	if len(pts) != 201 {
		t.Fatalf("%d points, want 201", len(pts))
	}
	for i := range 2 {
		if d := pts[200][i].Sub(pts[0][i]).Norm(); d > 1e-5 {
			t.Errorf("body %d is %.2e from its start after one period", i+1, d)
		}
	}
}

// The command writes the three files that a figure program reads: CSV with a comment line and a header, and JSON.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-orbits", "3", "-steps", "2000", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, want := range map[string]struct {
		head string
		rows int
	}{"drift.csv": {"orbit,de_min,de_max,dl_max", 3}, "track.csv": {"t,x1,y1,x2,y2", 201}} {
		text, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		lines := strings.Split(strings.TrimSpace(string(text)), "\n")
		if !strings.HasPrefix(lines[0], "# orbit -m1 1 ") || lines[1] != want.head || len(lines) != want.rows+2 {
			t.Errorf("%s: first lines %q, %q and %d lines, want the comment, %q and %d rows", name, lines[0], lines[1],
				len(lines), want.head, want.rows)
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
	if sum.Orbits != 3 || sum.Method != "verlet" || !(sum.MaxEnergy > 0 && sum.MaxEnergy < 1e-5) {
		t.Errorf("summary %+v", sum)
	}
	if err := run([]string{"-method", "leapfrog", "-out", dir}, io.Discard); err == nil {
		t.Error("an unknown method gives no error")
	}
}

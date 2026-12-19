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

const gmEarth, rLEO, rGEO = 3.986e14, 6678e3, 42164e3

// The plan gives the numbers of the example ex:hohmann-geo of M1, Chapter 12, to the digits that the text gives.
func TestPlanIsTheExample(t *testing.T) {
	p := NewPlan(gmEarth, rLEO, rGEO)
	for _, c := range []struct {
		name      string
		got, want float64
		tol       float64
	}{
		{"v_c at LEO, km/s", p.V1 / 1e3, 7.726, 5e-4},
		{"v_c at GEO, km/s", p.V2 / 1e3, 3.075, 5e-4},
		{"a_t, km", p.A / 1e3, 24421, 0.5},
		{"v_P, km/s", p.VP / 1e3, 10.1516, 5e-5},
		{"v_A, km/s", p.VA / 1e3, 1.608, 5e-4},
		{"dv1, km/s", p.DV1 / 1e3, 2.426, 5e-4},
		{"dv2, km/s", p.DV2 / 1e3, 1.467, 5e-4},
		{"dv1 + dv2, km/s", (p.DV1 + p.DV2) / 1e3, 3.893, 5e-4},
		{"t, s", p.T, 18990, 0.5},
		{"t, h", p.T / 3600, 5.3, 0.05},
	} {
		if math.Abs(c.got-c.want) > c.tol {
			t.Errorf("%s: %.6g, want %g", c.name, c.got, c.want)
		}
	}
}

// The integration flies the plan: the first burn takes the satellite to r2 at the apogee, after half the period of
// the ellipse, and the second burn of the plan makes the orbit circular. With 100000 steps (0.19 s each) the energy
// error of Verlet is about 4e-8, largest near the perigee, and the apogee is 2 m from r2.
func TestFlightFollowsThePlan(t *testing.T) {
	p := NewPlan(gmEarth, rLEO, rGEO)
	f := p.Fly(100000, 1000)
	t.Logf("apogee %.6f km, time %.4f s, va %.6f m/s, dv2 %.6f m/s, energy to %.2e, round to %.2e", f.RA/1e3, f.TA,
		f.VA, f.DV2, f.MaxEnergy, (f.RMax-f.RMin)/f.RA)
	if d := math.Abs(f.RA-p.R2) / p.R2; d > 1e-6 {
		t.Errorf("apogee at %.6f km, want %.6f km (relative error %.2e)", f.RA/1e3, p.R2/1e3, d)
	}
	if d := math.Abs(f.TA-p.T) / p.T; d > 1e-6 {
		t.Errorf("transfer time %.4f s, want %.4f s (relative error %.2e)", f.TA, p.T, d)
	}
	if d := math.Abs(f.VA-p.VA) / p.VA; d > 1e-6 {
		t.Errorf("speed at the apogee %.6f m/s, want %.6f m/s", f.VA, p.VA)
	}
	if d := math.Abs(f.DV2-p.DV2) / p.DV2; d > 1e-5 {
		t.Errorf("second burn %.6f m/s, want %.6f m/s", f.DV2, p.DV2)
	}
	if f.MaxEnergy > 1e-7 {
		t.Errorf("energy error %.2e on the transfer, want at most 1e-7", f.MaxEnergy)
	}
	if d := (f.RMax - f.RMin) / f.RA; d > 1e-6 {
		t.Errorf("the last orbit is not circular: (rmax - rmin)/r = %.2e", d)
	}
}

// The path has the three phases, and the transfer ends on the far side of the Earth at (-r2, 0).
func TestPath(t *testing.T) {
	p := NewPlan(gmEarth, rLEO, rGEO)
	f := p.Fly(10000, 100)
	var n [4]int
	var end Point
	for _, q := range f.Path {
		n[q.Phase]++
		if q.Phase == 2 {
			end = q
		}
	}
	if n[1] != 101 || n[3] != 100 || n[2] < 100 {
		t.Errorf("points in the phases: %v", n)
	}
	if math.Abs(end.R.X+p.R2) > 1e-4*p.R2 || math.Abs(end.R.Y) > 1e-4*p.R2 {
		t.Errorf("the transfer ends at %v, want (-r2, 0)", end.R)
	}
}

// The command writes the two files that the figure reads.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-steps", "20000", "-every", "200", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	text, err := os.ReadFile(filepath.Join(dir, "path.csv"))
	if err != nil {
		t.Fatal(err)
	}
	lines := strings.Split(strings.TrimSpace(string(text)), "\n")
	if !strings.HasPrefix(lines[0], "# hohmann -gm 3.986e+14 ") || lines[1] != "phase,t,x,y" || len(lines) < 300 {
		t.Errorf("path.csv: first lines %q, %q and %d lines", lines[0], lines[1], len(lines))
	}
	var sum Summary
	if text, err = os.ReadFile(filepath.Join(dir, "summary.json")); err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(text, &sum); err != nil {
		t.Fatal(err)
	}
	if math.Abs(sum.DV1-2425.77) > 0.01 || math.Abs(sum.SimRA-rGEO) > 200 {
		t.Errorf("summary %+v", sum)
	}
	if err := run([]string{"-r2", "1e6", "-out", dir}, io.Discard); err == nil {
		t.Error("r2 < r1 gives no error")
	}
}

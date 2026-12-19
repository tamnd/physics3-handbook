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

// The pendulum of the Pantheon in Paris: L = 67 m, g = 9.81 m/s^2, latitude 48.85 degrees.
var paris = Pendulum{W0: math.Sqrt(9.81 / 67), Wz: Sidereal * math.Sin(48.85/deg)}

// The integration follows the exact solution z = exp(-i Omega_z t) (A cos(wt) + i (Omega_z A / w) sin(wt)). The
// phase error of RK4 with 200 steps for each period grows by about 3e-6 rad in each period.
func TestRK4FollowsTheExactSolution(t *testing.T) {
	T0 := 2 * math.Pi / paris.W0
	_, err := paris.Run(3, 3600, T0/200, nil)
	t.Logf("one hour: %.2e of the amplitude", err)
	if err > 1e-3 {
		t.Errorf("one hour: the path is %.2e of the amplitude from the exact solution, want at most 1e-3", err)
	}
	// with the rotation 200 times larger, over 8 periods
	fast := Pendulum{W0: paris.W0, Wz: 200 * paris.Wz}
	if _, err := fast.Run(3, 8*T0, T0/200, nil); err > 1e-4 {
		t.Errorf("8 periods, factor 200: %.2e of the amplitude from the exact solution", err)
	}
	// the exact solution starts at rest at (A, 0)
	if s := paris.Exact(3, 0); s != (State{3, 0, 0, 0}) {
		t.Errorf("exact solution at t = 0: %+v", s)
	}
}

// The plane of the swing turns clockwise at Omega sin(phi): 11.33 degrees per hour in Paris, 15.04 at the pole and
// 0 at the equator. The angle at each turning point is Omega_z t.
func TestPlaneTurnsAtOmegaSinPhi(t *testing.T) {
	for _, c := range []struct{ lat, rate float64 }{{48.85, 11.326}, {90, 15.041}, {0, 0}, {-33.9, -8.389}} {
		p := Pendulum{W0: paris.W0, Wz: Sidereal * math.Sin(c.lat/deg)}
		T0 := 2 * math.Pi / p.W0
		turns, _ := p.Run(3, 6*3600, T0/200, nil)
		var worst float64
		for _, tp := range turns {
			worst = math.Max(worst, math.Abs(tp.Angle-p.Wz*tp.T))
		}
		last := turns[len(turns)-1]
		rate := last.Angle / last.T * deg * 3600
		t.Logf("latitude %g: %d turning points in 6 h, %.4f degrees per hour, angle to %.2e rad", c.lat, len(turns),
			rate, worst)
		if math.Abs(rate-c.rate) > 1e-3 || worst > 1e-6 {
			t.Errorf("latitude %g: %.5f degrees per hour, want %g; angle error %.2e rad", c.lat, rate, c.rate, worst)
		}
	}
}

// A bob let go from rest stops at each turning point, also in the turning frame of the ground: the path has cusps,
// not loops. Two turning points come in each period.
func TestCusps(t *testing.T) {
	fast := Pendulum{W0: paris.W0, Wz: 200 * paris.Wz}
	T0 := 2 * math.Pi / paris.W0
	turns, _ := fast.Run(3, 8*T0, T0/200, nil)
	if len(turns) != 16 {
		t.Errorf("%d turning points in 8 periods, want 16", len(turns))
	}
	for _, tp := range turns {
		if v := tp.Speed / (fast.W0 * 3); v > 1e-3 {
			t.Errorf("speed %.2e of the largest speed at the turning point at t = %.2f s", v, tp.T)
		}
		if r := math.Hypot(tp.X, tp.Y); math.Abs(r-3) > 1e-4 {
			t.Errorf("turning point at %.6f m from the centre, want the amplitude 3 m", r)
		}
	}
}

// The command writes the three files that the figure reads.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-hours", "2.1", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, want := range map[string]struct {
		head string
		rows int
	}{"path.csv": {"t,x,y", 8*200 + 1}, "turn.csv": {"t_h,angle_deg,exact_deg", 9}} {
		text, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		lines := strings.Split(strings.TrimSpace(string(text)), "\n")
		if !strings.HasPrefix(lines[0], "# foucault -length 67 ") || lines[1] != want.head || len(lines) != want.rows+2 {
			t.Errorf("%s: first lines %q, %q and %d lines, want %d rows", name, lines[0], lines[1], len(lines),
				want.rows)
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
	if math.Abs(sum.Period-16.42) > 0.005 || math.Abs(sum.Rate-11.326) > 1e-3 || math.Abs(sum.SimRate-sum.Rate) > 1e-4 ||
		math.Abs(sum.Pole-15.041) > 1e-3 {
		t.Errorf("summary %+v", sum)
	}
	if err := run([]string{"-amp", "20", "-out", dir}, io.Discard); err == nil {
		t.Error("an amplitude of 20 m on 67 m gives no error")
	}
}

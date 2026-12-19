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

// The ball of the example: a bowling ball, R = 0.11 m, mu_k = 0.10, on a slope of 10 degrees, v0 = 3.0 m/s.
var bowling = Ball{M: 7, R: 0.11, Theta: 10 * math.Pi / 180, Mu: 0.10, G: 9.81}

func runTo(b Ball, v0, tend, h float64) (end, at State, stopped bool) {
	s := State{V: v0}
	for i := 0; i < int(math.Round(tend/h)); i++ {
		if a, ok := b.Step(&s, h); ok {
			at, stopped = a, true
		}
	}
	return s, at, stopped
}

// The slip stops at t* = v0 / (g (3.5 mu_k cos(theta) - sin(theta))), 1.79 s for the example, with the speed,
// the distance and the slide of the formulas.
func TestEndOfSlip(t *testing.T) {
	for _, c := range []struct {
		b      Ball
		v0, ts float64
	}{{bowling, 3, 1.788}, {Ball{M: 1, R: 0.05, Theta: 0, Mu: 0.2, G: 9.81}, 8, 1.165}, {Ball{M: 2, R: 0.2,
		Theta: 0.3, Mu: 0.5, G: 9.81}, 2, 0.148}} {
		ts, vs, xs, slide := c.b.Exact(c.v0)
		_, at, ok := runTo(c.b, c.v0, 3*ts, 1e-3)
		if !ok {
			t.Fatalf("theta %g: the slip did not stop", c.b.Theta)
		}
		t.Logf("theta %.3f, mu %g: t* %.6f (formula %.6f), v* %.6f, x* %.6f, slide %.6f", c.b.Theta, c.b.Mu, at.T,
			ts, at.V, at.X, at.Slide)
		if math.Abs(ts-c.ts) > 5e-4 {
			t.Errorf("formula t* = %.5f, want %g", ts, c.ts)
		}
		for _, q := range []struct {
			name      string
			got, want float64
		}{{"t*", at.T, ts}, {"v*", at.V, vs}, {"x*", at.X, xs}, {"slide", at.Slide, slide}} {
			if math.Abs(q.got-q.want) > 1e-9*math.Max(1, math.Abs(q.want)) {
				t.Errorf("theta %g: %s = %.12g, formula %.12g", c.b.Theta, q.name, q.got, q.want)
			}
		}
		if math.Abs(at.V-at.W*c.b.R) > 1e-12 {
			t.Errorf("at t* the gap v - omega R is %.2e", at.V-at.W*c.b.R)
		}
	}
}

// After t* the ball rolls with dv/dt = (5/7) g sin(theta) and v = omega R.
func TestRolling(t *testing.T) {
	end, at, _ := runTo(bowling, 3, 3, 1e-3)
	a := (end.V - at.V) / (end.T - at.T)
	if want := 5.0 / 7 * 9.81 * math.Sin(bowling.Theta); math.Abs(a-want) > 1e-9 {
		t.Errorf("rolling acceleration %.9f, want %.9f", a, want)
	}
	if math.Abs(end.V-end.W*bowling.R) > 1e-12 || end.Slide != at.Slide {
		t.Errorf("the ball slips after t*: v - omega R = %.2e, slide %g then %g", end.V-end.W*bowling.R, at.Slide,
			end.Slide)
	}
}

// The energy lost is the work of friction over the distance that the contact point slides, mu_k m g cos(theta)
// times the slide, not times the distance of the centre: K + U + loss stays at its value at the start.
func TestEnergy(t *testing.T) {
	end, at, _ := runTo(bowling, 3, 3, 1e-3)
	e0 := 0.5 * bowling.M * 9
	for _, s := range []State{at, end} {
		kt, kr, u := bowling.Energy(s)
		if gap := kt + kr + u + bowling.Loss(s) - e0; math.Abs(gap) > 1e-9 {
			t.Errorf("t = %.3f: K + U + loss - E0 = %.2e J", s.T, gap)
		}
	}
	if math.Abs(at.Slide-at.X) < 1 {
		t.Errorf("the slide %.3f m should be much less than the distance %.3f m of the centre", at.Slide, at.X)
	}
}

// The command writes the two files that the figure reads, and refuses a slope too steep for the ball to roll.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	text, err := os.ReadFile(filepath.Join(dir, "motion.csv"))
	if err != nil {
		t.Fatal(err)
	}
	lines := strings.Split(strings.TrimSpace(string(text)), "\n")
	if !strings.HasPrefix(lines[0], "# slip-roll -m 7 ") || lines[1] != "t,x,v,wr,slide,kt,kr,u,loss" ||
		len(lines) != 303 {
		t.Errorf("motion.csv: first lines %q, %q and %d lines", lines[0], lines[1], len(lines))
	}
	var sum Summary
	if text, err = os.ReadFile(filepath.Join(dir, "summary.json")); err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(text, &sum); err != nil {
		t.Fatal(err)
	}
	if math.Abs(sum.TStar-1.788) > 5e-4 || math.Abs(sum.TStar-sum.ETStar) > 1e-9 || sum.MaxGap > 1e-6 {
		t.Errorf("summary %+v", sum)
	}
	if err := run([]string{"-theta", "30", "-out", dir}, io.Discard); err == nil {
		t.Error("mu_k = 0.1 on 30 degrees gives no error")
	}
}

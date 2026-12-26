// The tests of the three faults of F5 Chapter 1, sections 4 and 5: the errors that the text prints, and which
// tests of package fall each fault passes or fails.
package faults

import (
	"math"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F5/fall"
)

const gn = 9.80665 // m/s²

// The errors of ex:gop-tolerance for h = 20 m and dt = 0.01 s.
func TestErrors(t *testing.T) {
	exact := fall.FallTime(20, gn)
	cases := []struct {
		name string
		land func(h, g, dt float64) float64
		want float64 // s
	}{
		{"A", LandA, 0.010380},
		{"B", LandB, 0.004655},
		{"C", LandC, -0.005000},
	}
	for _, c := range cases {
		if e := c.land(20, gn, 0.01) - exact; math.Abs(e-c.want) > 5e-7 {
			t.Errorf("version %s: error %.7f s, want %.6f s", c.name, e, c.want)
		}
	}
}

// Version C passes the convergence test of TestOrder: its six ratios lie from 1.993 to 2.004.
func TestSwappedPassesOrder(t *testing.T) {
	exact := fall.FallTime(20, gn)
	dt := 0.1
	prev := LandC(20, gn, dt) - exact
	lo, hi := 10.0, 0.0
	for i := 0; i < 6; i++ {
		dt /= 2
		e := LandC(20, gn, dt) - exact
		r := prev / e
		lo, hi = math.Min(lo, r), math.Max(hi, r)
		prev = e
	}
	if math.Abs(lo-1.993) > 5e-4 || math.Abs(hi-2.004) > 5e-4 {
		t.Errorf("ratios from %.4f to %.4f, want 1.993 to 2.004", lo, hi)
	}
}

// Version C fails the window of TestBound at its first case, h = 0.8 m and dt = 0.2 s, where it lands
// 0.099981 s early.
func TestSwappedFailsWindow(t *testing.T) {
	h, dt := 0.8, 0.2
	e := LandC(h, gn, dt) - fall.FallTime(h, gn)
	if math.Abs(e+0.099981) > 5e-7 || e >= dt/2 {
		t.Errorf("version C: error %.7f s, want -0.099981 s, outside the window", e)
	}
}

// Version A fails the convergence test: its error jumps with the place of the ground inside the last step.
func TestTruncatedFailsOrder(t *testing.T) {
	exact := fall.FallTime(20, gn)
	r := (LandA(20, gn, 0.1) - exact) / (LandA(20, gn, 0.05) - exact)
	if math.Abs(r-2.646) > 5e-4 {
		t.Errorf("version A: first ratio %.4f, want 2.646", r)
	}
}

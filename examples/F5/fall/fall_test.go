// The tests of F5 Chapter 1, sections 4 and 5: the exact fall, a tolerance from the error of the method, a table
// of cases, the convergence test, a regression test and a benchmark.
package fall

import (
	"fmt"
	"math"
	"testing"
)

const gn = 9.80665 // m/s², the standard acceleration of free fall

// region exact
func TestFallTime(t *testing.T) {
	got := FallTime(20, gn)
	want := 2.019620 // s, from sqrt(2 × 20/9.80665)
	if math.Abs(got-want) > 5e-7 {
		t.Errorf("FallTime(20, gn) = %.7f s, want %.6f s", got, want)
	}
}

// endregion

func TestImpactSpeed(t *testing.T) {
	if got := ImpactSpeed(20, gn); math.Abs(got-19.805706) > 5e-7 {
		t.Errorf("ImpactSpeed(20, gn) = %.7f m/s, want 19.805706 m/s", got)
	}
}

// region tolerance
func TestLand(t *testing.T) {
	dt := 0.01 // s
	got, want := Land(20, gn, dt), FallTime(20, gn)
	if math.Abs(got-want) > dt {
		t.Errorf("Land(20, gn, %g) = %.6f s, want %.6f s within %g s",
			dt, got, want, dt)
	}
}

// endregion

// region table
func TestLandTable(t *testing.T) {
	cases := []struct {
		name  string
		h, dt float64 // m, s
	}{
		{"table", 0.8, 0.001},
		{"window", 5, 0.01},
		{"tower", 56, 0.01},
		{"long step", 20, 0.1},
	}
	for _, c := range cases {
		got, want := Land(c.h, gn, c.dt), FallTime(c.h, gn)
		if math.Abs(got-want) > c.dt {
			t.Errorf("%s: Land = %.6f s, want %.6f s within %g s",
				c.name, got, want, c.dt)
		}
	}
}

// endregion

// region convergence
func TestOrder(t *testing.T) {
	exact := FallTime(20, gn)
	dt := 0.1
	prev := Land(20, gn, dt) - exact
	for i := 0; i < 6; i++ {
		dt /= 2
		e := Land(20, gn, dt) - exact
		if r := prev / e; math.Abs(r-2) > 0.1 {
			t.Errorf("at dt = %g s the error fell by %.3f, want 2", dt, r)
		}
		prev = e
	}
}

// endregion

// The numbers of the text: the landing of the 20 m drop with three steps, the errors and their ratio to dt,
// which lies between 1/2 and 1/2 + dt/(8T).
func TestNumbers(t *testing.T) {
	cases := []struct{ dt, land, err, ratio float64 }{
		{0.1, 2.069716, 0.050096, 0.500962},
		{0.01, 2.024620, 0.005000, 0.500004},
		{0.001, 2.020120, 0.000500, 0.500036},
	}
	exact := FallTime(20, gn)
	for _, c := range cases {
		got := Land(20, gn, c.dt)
		e := got - exact
		if math.Abs(got-c.land) > 5e-7 || math.Abs(e-c.err) > 5e-7 || math.Abs(e/c.dt-c.ratio) > 5e-7 {
			t.Errorf("dt = %g s: land %.7f s, error %.7f s, ratio %.6f; want %g, %g, %g",
				c.dt, got, e, e/c.dt, c.land, c.err, c.ratio)
		}
	}
}

func TestPath(t *testing.T) {
	s, err := Path(20, gn, 0.1)
	if err != nil {
		t.Fatal(err)
	}
	last := s[len(s)-1]
	if last.Y > 0 || s[len(s)-2].Y <= 0 {
		t.Errorf("the path ends at y = %g m after y = %g m", last.Y, s[len(s)-2].Y)
	}
	// the Euler heights at the grid points: h - g t (t - dt)/2
	for _, p := range s {
		if want := 20 - gn*p.T*(p.T-0.1)/2; math.Abs(p.Y-want) > 1e-9 {
			t.Errorf("y(%g) = %.12f m, want %.12f m", p.T, p.Y, want)
		}
	}
	if _, err := Path(20, gn, 0); err != ErrStep {
		t.Errorf("Path with dt = 0 gave %v, want ErrStep", err)
	}
	if _, err := Path(-1, gn, 0.1); err != ErrHeight {
		t.Errorf("Path with h = -1 gave %v, want ErrHeight", err)
	}
}

// The bound of section 4: the error of the landing lies between dt/2 and dt/2 + dt²/(8T), where T is the exact
// time, because the broken line of the steps runs below the parabola through the grid points.
func TestBound(t *testing.T) {
	for _, h := range []float64{0.8, 5, 20, 56} {
		T := FallTime(h, gn)
		for dt := 0.2; dt > 1e-4; dt *= 0.37 {
			e := Land(h, gn, dt) - T
			if e < dt/2-1e-12 || e > dt/2+dt*dt/(8*T)+1e-12 {
				t.Errorf("h = %g m, dt = %g s: error %.6f s outside [%.6f, %.6f]",
					h, dt, e, dt/2, dt/2+dt*dt/(8*T))
			}
		}
	}
}

// region regression
// TestLateLanding keeps the case that exposed the swapped update order
// of version C, so that the fault cannot come back unnoticed.
func TestLateLanding(t *testing.T) {
	h, dt := 0.8, 0.2 // m, s
	if e := Land(h, gn, dt) - FallTime(h, gn); e < dt/2 {
		t.Errorf("Land(%g, gn, %g) lands %.6f s after T, want at least %g s",
			h, dt, e, dt/2)
	}
}

// endregion

// region bench
func BenchmarkLand(b *testing.B) {
	for _, dt := range []float64{0.1, 0.01, 0.001, 0.0001} {
		b.Run(fmt.Sprint(dt), func(b *testing.B) {
			for b.Loop() {
				Land(20, gn, dt)
			}
		})
	}
}

// endregion

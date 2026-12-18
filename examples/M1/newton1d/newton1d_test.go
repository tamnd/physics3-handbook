package newton1d

import (
	"math"
	"testing"
)

// A constant force F0 on a mass m: x = x0 + v0 t + F0 t^2/(2m), v = v0 + F0 t/m.
func TestConstantForce(t *testing.T) {
	const m, f0 = 2.0, 6.0
	f := func(t, x, v float64) float64 { return f0 }
	s0 := State{T: 0, X: 1, V: -2}
	const h, n = 0.1, 50
	tEnd := h * n
	xe := s0.X + s0.V*tEnd + f0*tEnd*tEnd/(2*m)
	ve := s0.V + f0*tEnd/m
	// The midpoint method is exact for a constant force, apart from rounding.
	mid := Run(Midpoint, f, m, s0, h, n)
	last := mid[n]
	if math.Abs(last.X-xe) > 1e-12 || math.Abs(last.V-ve) > 1e-12 {
		t.Errorf("midpoint: x = %g, v = %g, want %g, %g", last.X, last.V, xe, ve)
	}
	// Euler's method gets v exactly; x falls behind by F0 t h/(2m).
	eu := Run(Euler, f, m, s0, h, n)
	last = eu[n]
	if math.Abs(last.V-ve) > 1e-12 {
		t.Errorf("euler: v = %g, want %g", last.V, ve)
	}
	lag := f0 * tEnd * h / (2 * m)
	if math.Abs((xe-last.X)-lag) > 1e-12 {
		t.Errorf("euler: x lags by %g, want %g", xe-last.X, lag)
	}
}

// Linear drag F = F0 - b v from rest: v = vt (1 - e^{-t/tau}) with tau = m/b and vt = F0/b,
// and x = vt (t - tau (1 - e^{-t/tau})).
func exactDrag(f0, b, m, t float64) (x, v float64) {
	tau := m / b
	vt := f0 / b
	e := math.Exp(-t / tau)
	return vt * (t - tau*(1-e)), vt * (1 - e)
}

func errorsAt(step func(Force, float64, State, float64) State, h float64) (ex, ev float64) {
	const m, f0, b, tEnd = 70.0, 700.0, 70.0, 2.0
	f := func(t, x, v float64) float64 { return f0 - b*v }
	n := int(math.Round(tEnd / h))
	s := Run(step, f, m, State{}, h, n)[n]
	xe, ve := exactDrag(f0, b, m, tEnd)
	return math.Abs(s.X - xe), math.Abs(s.V - ve)
}

func TestLinearDrag(t *testing.T) {
	// Both methods converge to the exact solution.
	ex, ev := errorsAt(Midpoint, 0.001)
	if ex > 1e-5 || ev > 1e-5 {
		t.Errorf("midpoint, h = 0.001: errors %g, %g", ex, ev)
	}
	ex, ev = errorsAt(Euler, 0.001)
	if ex > 1e-2 || ev > 1e-2 {
		t.Errorf("euler, h = 0.001: errors %g, %g", ex, ev)
	}
}

func TestOrder(t *testing.T) {
	// When h is halved, the error of Euler's method falls by 2 and that of the midpoint method by 4.
	_, e1 := errorsAt(Euler, 0.02)
	_, e2 := errorsAt(Euler, 0.01)
	if r := e1 / e2; r < 1.9 || r > 2.1 {
		t.Errorf("euler: error ratio %g, want about 2", r)
	}
	_, m1 := errorsAt(Midpoint, 0.02)
	_, m2 := errorsAt(Midpoint, 0.01)
	if r := m1 / m2; r < 3.8 || r > 4.2 {
		t.Errorf("midpoint: error ratio %g, want about 4", r)
	}
}

// One Euler step by hand, the one the text prints: m = 70 kg, F = 700 N - (70 N s/m) v,
// from rest with h = 0.1 s gives v = 1.0 m/s and x = 0.
func TestHandStep(t *testing.T) {
	f := func(t, x, v float64) float64 { return 700 - 70*v }
	s := Euler(f, 70, State{}, 0.1)
	if math.Abs(s.V-1.0) > 1e-12 || s.X != 0 || math.Abs(s.T-0.1) > 1e-15 {
		t.Errorf("one step: %+v", s)
	}
	s = Euler(f, 70, s, 0.1)
	if math.Abs(s.V-1.9) > 1e-12 || math.Abs(s.X-0.1) > 1e-12 {
		t.Errorf("two steps: %+v", s)
	}
}

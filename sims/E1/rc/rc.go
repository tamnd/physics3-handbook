package main

import "math"

// Source is a source voltage that stays the same inside each step of the integration: the program places the steps
// so that a switching time falls on a step boundary, and reads the source at the middle of the step.
type Source interface {
	V(t float64) float64
	// Edges gives the switching times in [0, t) and the value after each one; the value before the first is V(0-).
	Edges(t float64) []Edge
	// Unit is a time that each switching time is a whole multiple of.
	Unit() float64
}

// Edge is a switching time of a source and the value after it.
type Edge struct{ T, V float64 }

// StepSource is the voltage V0 from t = 0 on (the charge), or V0 before t = 0 and 0 after (the discharge).
type StepSource struct {
	V0   float64
	Down bool
}

func (s StepSource) V(t float64) float64 {
	if (t >= 0) != s.Down {
		return s.V0
	}
	return 0
}
func (s StepSource) Edges(t float64) []Edge { return nil }
func (s StepSource) Unit() float64          { return math.Inf(1) }

// SquareSource is V0 in the first half of each period P and 0 in the second half.
type SquareSource struct{ V0, P float64 }

func (s SquareSource) V(t float64) float64 {
	if math.Mod(t, s.P) < s.P/2 {
		return s.V0
	}
	return 0
}

func (s SquareSource) Edges(t float64) []Edge {
	var e []Edge
	for k := 1; float64(k)*s.P/2 < t; k++ {
		v := s.V0
		if k%2 == 1 {
			v = 0
		}
		e = append(e, Edge{float64(k) * s.P / 2, v})
	}
	return e
}
func (s SquareSource) Unit() float64 { return s.P / 2 }

// Circuit is a source in series with a resistor R and a capacitor C.
type Circuit struct {
	R, C float64
	Src  Source
}

// Tau is the time constant RC.
func (c Circuit) Tau() float64 { return c.R * c.C }

// State is the charge Q on the capacitor, the energy ER turned to heat in the resistor and the energy ES that the
// source gave, from the start.
type State struct{ Q, ER, ES float64 }

// deriv gives dQ/dt = I = (Vs - Q/C)/R, the power I^2 R in the resistor and the power Vs I of the source.
func (c Circuit) deriv(vs float64, s State) State {
	i := (vs - s.Q/c.C) / c.R
	return State{i, i * i * c.R, vs * i}
}

func add(s, d State, h float64) State { return State{s.Q + h*d.Q, s.ER + h*d.ER, s.ES + h*d.ES} }

// RK4 is one step of the length h from the time t, with the source at the middle of the step.
func (c Circuit) RK4(t float64, s State, h float64) State {
	vs := c.Src.V(t + h/2)
	k1 := c.deriv(vs, s)
	k2 := c.deriv(vs, add(s, k1, h/2))
	k3 := c.deriv(vs, add(s, k2, h/2))
	k4 := c.deriv(vs, add(s, k3, h))
	return State{s.Q + h/6*(k1.Q+2*k2.Q+2*k3.Q+k4.Q), s.ER + h/6*(k1.ER+2*k2.ER+2*k3.ER+k4.ER),
		s.ES + h/6*(k1.ES+2*k2.ES+2*k3.ES+k4.ES)}
}

// Euler is one step of Euler's method, for the comparison of the errors.
func (c Circuit) Euler(t float64, s State, h float64) State {
	return add(s, c.deriv(c.Src.V(t+h/2), s), h)
}

// Run integrates from s0 at t = 0 to the time t with n steps of RK4 (or of Euler's method), and calls each at the
// start and after each step.
func (c Circuit) Run(s0 State, t float64, n int, euler bool, each func(t float64, s State)) State {
	h := t / float64(n)
	s := s0
	if each != nil {
		each(0, s)
	}
	for k := 0; k < n; k++ {
		if euler {
			s = c.Euler(float64(k)*h, s, h)
		} else {
			s = c.RK4(float64(k)*h, s, h)
		}
		if each != nil {
			each(float64(k+1)*h, s)
		}
	}
	return s
}

// Exact gives the capacitor voltage at the time t from vc0 at t = 0: on each piece where the source is a constant
// Vs, Vc = Vs + (Vc(t0) - Vs) exp(-(t - t0)/RC).
func (c Circuit) Exact(vc0, t float64) float64 {
	tau := c.Tau()
	vc, t0, vs := vc0, 0.0, c.Src.V(0)
	for _, e := range c.Src.Edges(t) {
		vc = vs + (vc-vs)*math.Exp(-(e.T-t0)/tau)
		t0, vs = e.T, e.V
	}
	return vs + (vc-vs)*math.Exp(-(t-t0)/tau)
}

// SquareLimits gives the lowest and the highest capacitor voltage of the steady state under the square wave of the
// height V0 and the period P: Vmax = V0/(1 + x) and Vmin = V0 x/(1 + x), with x = exp(-P/(2RC)).
func SquareLimits(v0, p, tau float64) (lo, hi float64) {
	x := math.Exp(-p / (2 * tau))
	return v0 * x / (1 + x), v0 / (1 + x)
}

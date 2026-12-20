package main

import "math"

// State is the position x, the velocity v and the work W done against the drag since the start, all per unit mass.
type State struct{ X, V, W float64 }

// Model is a mass on a spring with the angular frequency W0, a drag Drag(v) (an acceleration, opposite to v, smooth
// at v = 0) and a dry friction of the size Mu (an acceleration, the same when the mass moves and when it is at rest).
type Model struct {
	W0   float64
	Drag func(v float64) float64
	Mu   float64
}

// Linear is the drag -gamma v.
func Linear(gamma float64) func(float64) float64 {
	return func(v float64) float64 { return -gamma * v }
}

// Quadratic is the drag -c v |v|.
func Quadratic(c float64) func(float64) float64 {
	return func(v float64) float64 { return -c * v * math.Abs(v) }
}

// deriv gives dx/dt = v, dv/dt = -w0^2 x + drag(v) - mu sgn and dW/dt = -(drag(v) - mu sgn) v, with the sign sgn of
// the velocity fixed for the step.
func (m Model) deriv(s State, sgn float64) State {
	f := -m.Mu * sgn
	if m.Drag != nil {
		f += m.Drag(s.V)
	}
	return State{s.V, -m.W0*m.W0*s.X + f, -f * s.V}
}

// rk4 takes one step h with the sign sgn of the dry friction.
func (m Model) rk4(s State, sgn, h float64) State {
	add := func(a, b State, k float64) State { return State{a.X + k*b.X, a.V + k*b.V, a.W + k*b.W} }
	k1 := m.deriv(s, sgn)
	k2 := m.deriv(add(s, k1, h/2), sgn)
	k3 := m.deriv(add(s, k2, h/2), sgn)
	k4 := m.deriv(add(s, k3, h), sgn)
	return State{s.X + h/6*(k1.X+2*k2.X+2*k3.X+k4.X), s.V + h/6*(k1.V+2*k2.V+2*k3.V+k4.V),
		s.W + h/6*(k1.W+2*k2.W+2*k3.W+k4.W)}
}

// Turn is a turning point, where v = 0.
type Turn struct {
	T, X float64
}

func sign(x float64) float64 {
	switch {
	case x > 0:
		return 1
	case x < 0:
		return -1
	}
	return 0
}

// Run moves the mass from s for n steps of the size h. It gives the states at the step ends (n + 1 of them, with s
// first) and the turning points. A step in which v changes sign is cut at the turning point, found by bisection to
// round-off, so that the dry friction has one sign in each part. At a turning point the mass stays at rest when the
// spring force is not larger than the dry friction.
func (m Model) Run(s State, h float64, n int) ([]State, []Turn) {
	out := make([]State, 0, n+1)
	out = append(out, s)
	var turns []Turn
	stuck := false
	for k := range n {
		t0 := float64(k) * h
		left := h
		for left > 0 && !stuck {
			sgn := sign(s.V)
			if sgn == 0 {
				if m.W0*m.W0*math.Abs(s.X) <= m.Mu {
					stuck = true
					break
				}
				sgn = -sign(s.X)
				if sgn == 0 {
					stuck = true
					break
				}
			}
			e := m.rk4(s, sgn, left)
			if sign(e.V) == sgn {
				s, left = e, 0
				break
			}
			// v reaches zero inside the step: find the time by bisection.
			lo, hi := 0.0, left
			for range 200 {
				mid := (lo + hi) / 2
				if mid == lo || mid == hi {
					break
				}
				if sign(m.rk4(s, sgn, mid).V) == sgn {
					lo = mid
				} else {
					hi = mid
				}
			}
			e = m.rk4(s, sgn, hi)
			e.V = 0
			turns = append(turns, Turn{t0 + (h - left) + hi, e.X})
			s, left = e, left-hi
		}
		if stuck {
			s.V = 0
		}
		out = append(out, s)
	}
	return out, turns
}

// Energy is v^2/2 + w0^2 x^2/2, per unit mass.
func (m Model) Energy(s State) float64 { return (s.V*s.V + m.W0*m.W0*s.X*s.X) / 2 }

// Osc is the linear damped oscillator x” + gamma x' + w0^2 x = 0.
type Osc struct{ W0, Gamma float64 }

// Q is the quality factor w0/gamma.
func (o Osc) Q() float64 { return o.W0 / o.Gamma }

// Wd is the angular frequency sqrt(w0^2 - gamma^2/4) of weak damping, and zero otherwise.
func (o Osc) Wd() float64 { return math.Sqrt(math.Max(0, o.W0*o.W0-o.Gamma*o.Gamma/4)) }

// Roots gives the two roots of s^2 + gamma s + w0^2 = 0 as (re, im) pairs.
func (o Osc) Roots() (re1, im1, re2, im2 float64) {
	d := o.Gamma*o.Gamma/4 - o.W0*o.W0
	if d < 0 {
		w := math.Sqrt(-d)
		return -o.Gamma / 2, w, -o.Gamma / 2, -w
	}
	q := math.Sqrt(d)
	return -o.Gamma/2 + q, 0, -o.Gamma/2 - q, 0
}

// SlowRate is the decay rate of the slowest part of the motion: gamma/2 for weak damping, w0 at critical damping,
// gamma/2 - sqrt(gamma^2/4 - w0^2) for strong damping. It is largest, w0, at critical damping.
func (o Osc) SlowRate() float64 {
	re1, _, _, _ := o.Roots()
	return -re1
}

// critical reports whether gamma is 2 w0 to round-off.
func (o Osc) critical() bool { return math.Abs(o.Gamma-2*o.W0) <= 1e-12*o.W0 }

// Exact gives x and v at the time t for the start x0, v0.
func (o Osc) Exact(x0, v0, t float64) (x, v float64) {
	g := o.Gamma
	switch {
	case o.critical():
		w := o.W0
		c := v0 + w*x0
		e := math.Exp(-w * t)
		return e * (x0 + c*t), e * (c - w*(x0+c*t))
	case g < 2*o.W0:
		wd := o.Wd()
		b := (v0 + g*x0/2) / wd
		e := math.Exp(-g * t / 2)
		sn, cs := math.Sincos(wd * t)
		u := x0*cs + b*sn
		return e * u, e * (-g/2*u + wd*(-x0*sn+b*cs))
	}
	s1, _, s2, _ := o.Roots()
	a := (v0 - s2*x0) / (s1 - s2)
	b := x0 - a
	e1, e2 := math.Exp(s1*t), math.Exp(s2*t)
	return a*e1 + b*e2, a*s1*e1 + b*s2*e2
}

// Settle is the time after which |x| stays below tol |x0| for the start x0, v0: the last time at which
// |x| = tol |x0|, from the exact motion, found on a grid of w0 t steps of 2 pi/2000 and then by bisection.
func (o Osc) Settle(x0, v0, tol float64) float64 {
	lim := tol * math.Abs(x0)
	// |x| <= (|x0| + (|v0| + (gamma + w0) |x0|) t) e^{-rate t} holds in each regime.
	r := o.SlowRate()
	c := math.Abs(v0) + (o.Gamma+o.W0)*math.Abs(x0)
	tmax := 1 / o.W0
	for (math.Abs(x0)+c*tmax)*math.Exp(-r*tmax) > lim/10 {
		tmax *= 1.5
	}
	f := func(t float64) float64 { x, _ := o.Exact(x0, v0, t); return math.Abs(x) - lim }
	dt := 2 * math.Pi / o.W0 / 2000
	t := tmax
	for t > 0 && f(t) < 0 {
		t -= dt
	}
	if t <= 0 {
		return 0
	}
	lo, hi := t, t+dt
	for range 100 {
		mid := (lo + hi) / 2
		if mid == lo || mid == hi {
			break
		}
		if f(mid) >= 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

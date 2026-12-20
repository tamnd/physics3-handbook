package main

import "math"

// Rod is a metal rod of mass M that slides without friction on two rails a distance L apart, in a uniform field B
// at a right angle to the plane of the rails. The rails are joined at one end through a resistor R and a battery of
// emf E0, and a constant force F pushes the rod along the rails. The current in the circuit is
//
//	I = (E0 - Sign B L v)/R,
//
// and the field pushes the rod with the force B L I. Sign = 1 is Faraday's law with its real sign (Lenz's rule);
// Sign = -1 is the law with the other sign, which the program uses to show that the energy check fails.
type Rod struct {
	M, B, L, R float64
	F, E0      float64
	Sign       float64
}

// State is the position and the speed of the rod, and the integrals that the energy check needs: the heat in R, the
// work of the push F, the energy from the battery E0 and the charge that has gone round the circuit.
type State struct {
	X, V, Heat, Work, Supplied, Q float64
}

// Tau is the time constant m R/(B^2 L^2).
func (r Rod) Tau() float64 { return r.M * r.R / (r.B * r.B * r.L * r.L) }

// Terminal is the speed F R/(B^2 L^2) + E0/(B L), where the forces on the rod cancel (for Sign = 1).
func (r Rod) Terminal() float64 { return r.F*r.R/(r.B*r.B*r.L*r.L) + r.E0/(r.B*r.L) }

// Current is the current at the speed v.
func (r Rod) Current(v float64) float64 { return (r.E0 - r.Sign*r.B*r.L*v) / r.R }

func (r Rod) deriv(s State) State {
	i := r.Current(s.V)
	return State{
		X:        s.V,
		V:        (r.F + r.B*r.L*i) / r.M,
		Heat:     i * i * r.R,
		Work:     r.F * s.V,
		Supplied: r.E0 * i,
		Q:        i,
	}
}

func (s State) add(d State, h float64) State {
	return State{s.X + h*d.X, s.V + h*d.V, s.Heat + h*d.Heat, s.Work + h*d.Work, s.Supplied + h*d.Supplied,
		s.Q + h*d.Q}
}

// Step moves the state by h with the classical fourth-order Runge-Kutta method, or with Euler's method.
func (r Rod) Step(s State, h float64, euler bool) State {
	k1 := r.deriv(s)
	if euler {
		return s.add(k1, h)
	}
	k2 := r.deriv(s.add(k1, h/2))
	k3 := r.deriv(s.add(k2, h/2))
	k4 := r.deriv(s.add(k3, h))
	return State{
		s.X + h/6*(k1.X+2*k2.X+2*k3.X+k4.X),
		s.V + h/6*(k1.V+2*k2.V+2*k3.V+k4.V),
		s.Heat + h/6*(k1.Heat+2*k2.Heat+2*k3.Heat+k4.Heat),
		s.Work + h/6*(k1.Work+2*k2.Work+2*k3.Work+k4.Work),
		s.Supplied + h/6*(k1.Supplied+2*k2.Supplied+2*k3.Supplied+k4.Supplied),
		s.Q + h/6*(k1.Q+2*k2.Q+2*k3.Q+k4.Q),
	}
}

// Run moves the rod from the speed v0 at x = 0 to the time t in n equal steps and calls f (if it is not nil) at
// t = 0 and after each step. It returns the last state.
func (r Rod) Run(v0, t float64, n int, euler bool, f func(t float64, s State)) State {
	s := State{V: v0}
	h := t / float64(n)
	if f != nil {
		f(0, s)
	}
	for k := 1; k <= n; k++ {
		s = r.Step(s, h, euler)
		if f != nil {
			f(float64(k)*h, s)
		}
	}
	return s
}

// Kinetic is the kinetic energy of the rod at the speed v.
func (r Rod) Kinetic(v float64) float64 { return r.M * v * v / 2 }

// Imbalance is K + heat - K0 - work - supplied: zero when the energy is conserved.
func (r Rod) Imbalance(v0 float64, s State) float64 {
	return r.Kinetic(s.V) + s.Heat - r.Kinetic(v0) - s.Work - s.Supplied
}

// Exact is the exact state at the time t from the speed v0 at x = 0. With lambda = Sign/tau and c = Sign v_t, the
// speed is v = c + (v0 - c) e^{-lambda t}. The current is then alpha + beta e^{-lambda t}, and the heat, the work,
// the energy from the battery and the charge are integrals of exponentials.
func (r Rod) Exact(v0, t float64) State {
	lam := r.Sign / r.Tau()
	c := r.Sign * r.Terminal()
	d := v0 - c
	e := math.Exp(-lam * t)
	g1 := -math.Expm1(-lam*t) / lam         // the integral of e^{-lambda t}
	g2 := -math.Expm1(-2*lam*t) / (2 * lam) // the integral of e^{-2 lambda t}
	x := c*t + d*g1
	alpha := (r.E0 - r.Sign*r.B*r.L*c) / r.R
	beta := -r.Sign * r.B * r.L * d / r.R
	return State{
		X:        x,
		V:        c + d*e,
		Heat:     r.R * (alpha*alpha*t + 2*alpha*beta*g1 + beta*beta*g2),
		Work:     r.F * x,
		Supplied: r.E0 * (alpha*t + beta*g1),
		Q:        alpha*t + beta*g1,
	}
}

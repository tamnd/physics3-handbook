package main

import "math"

// Top is a heavy symmetric top on a fixed pivot: the mass M, the centre of mass at the distance L from the pivot
// on the axis, the moment of inertia I3 about the axis and I1 about a line through the pivot at right angles to the
// axis, and the gravity G. The Euler angles are theta (the tilt of the axis from the upward vertical), phi (the
// turn of the axis about the vertical: the precession) and psi (the turn of the body about its axis: the spin).
type Top struct {
	M, L, I1, I3, G float64
}

// State is the place and the motion: theta, phi, psi and their rates.
type State struct {
	Th, Ph, Ps    float64
	DTh, DPh, DPs float64
}

// Omega3 is the spin about the axis, psi' + phi' cos(theta).
func (tp Top) Omega3(s State) float64 { return s.DPs + s.DPh*math.Cos(s.Th) }

// PPhi is the angular momentum about the vertical, I1 phi' sin^2(theta) + I3 omega3 cos(theta).
func (tp Top) PPhi(s State) float64 {
	sn := math.Sin(s.Th)
	return tp.I1*s.DPh*sn*sn + tp.I3*tp.Omega3(s)*math.Cos(s.Th)
}

// PPsi is the angular momentum about the axis, I3 omega3.
func (tp Top) PPsi(s State) float64 { return tp.I3 * tp.Omega3(s) }

// Energy is (1/2) I1 (theta'^2 + phi'^2 sin^2(theta)) + (1/2) I3 omega3^2 + M g L cos(theta).
func (tp Top) Energy(s State) float64 {
	sn, w := math.Sin(s.Th), tp.Omega3(s)
	return tp.I1*(s.DTh*s.DTh+s.DPh*s.DPh*sn*sn)/2 + tp.I3*w*w/2 + tp.M*tp.G*tp.L*math.Cos(s.Th)
}

// accel gives the second derivatives of theta, phi and psi from Lagrange's equations of L = T - M g L cos(theta).
// The program does not put the two conserved momenta into the equations, so that the tests can check that the
// integration keeps them.
func (tp Top) accel(s State) (ath, aph, aps float64) {
	sn, cs := math.Sin(s.Th), math.Cos(s.Th)
	w := tp.Omega3(s)
	ath = (tp.I1*s.DPh*s.DPh*sn*cs - tp.I3*w*s.DPh*sn + tp.M*tp.G*tp.L*sn) / tp.I1
	aph = s.DTh * (tp.I3*w - 2*tp.I1*s.DPh*cs) / (tp.I1 * sn)
	aps = -aph*cs + s.DPh*s.DTh*sn // omega3 stays the same
	return
}

func (tp Top) deriv(s State) State {
	a, b, c := tp.accel(s)
	return State{s.DTh, s.DPh, s.DPs, a, b, c}
}

func add(s, d State, h float64) State {
	return State{s.Th + h*d.Th, s.Ph + h*d.Ph, s.Ps + h*d.Ps, s.DTh + h*d.DTh, s.DPh + h*d.DPh, s.DPs + h*d.DPs}
}

// Step is one RK4 step of the length h.
func (tp Top) Step(s State, h float64) State {
	k1 := tp.deriv(s)
	k2 := tp.deriv(add(s, k1, h/2))
	k3 := tp.deriv(add(s, k2, h/2))
	k4 := tp.deriv(add(s, k3, h))
	return State{
		s.Th + h/6*(k1.Th+2*k2.Th+2*k3.Th+k4.Th), s.Ph + h/6*(k1.Ph+2*k2.Ph+2*k3.Ph+k4.Ph),
		s.Ps + h/6*(k1.Ps+2*k2.Ps+2*k3.Ps+k4.Ps), s.DTh + h/6*(k1.DTh+2*k2.DTh+2*k3.DTh+k4.DTh),
		s.DPh + h/6*(k1.DPh+2*k2.DPh+2*k3.DPh+k4.DPh), s.DPs + h/6*(k1.DPs+2*k2.DPs+2*k3.DPs+k4.DPs),
	}
}

// Bounds gives the two tilts between which the axis nods, for the top let go at rest in phi at theta0 with the
// spin omega3. With u = cos(theta), a = I3 omega3/I1 and alpha = 2 M g L/I1, energy and p_phi give
// u'^2 = (u0 - u) (alpha (1 - u^2) - a^2 (u0 - u)): the axis turns back at u0 and at the root u1 < u0 of
// alpha u^2 - a^2 u + a^2 u0 - alpha = 0.
func (tp Top) Bounds(theta0, omega3 float64) (float64, float64) {
	u0 := math.Cos(theta0)
	a := tp.I3 * omega3 / tp.I1
	al := 2 * tp.M * tp.G * tp.L / tp.I1
	a2 := a * a
	u1 := (a2 - math.Sqrt(a2*a2-4*al*(a2*u0-al))) / (2 * al)
	return theta0, math.Acos(u1)
}

// Slow is the rate of slow precession M g L/(I3 omega3).
func (tp Top) Slow(omega3 float64) float64 { return tp.M * tp.G * tp.L / (tp.I3 * omega3) }

// Run integrates from s for the time t with the step h, and calls each(s, t) at the start and after each step.
func (tp Top) Run(s State, t, h float64, each func(State, float64)) State {
	n := int(math.Round(t / h))
	each(s, 0)
	for i := 1; i <= n; i++ {
		s = tp.Step(s, h)
		each(s, float64(i)*h)
	}
	return s
}

// Release is the state of the top let go at the tilt theta0 with the spin omega3 and the precession rate dphi0.
func Release(theta0, omega3, dphi0 float64) State {
	return State{Th: theta0, DPh: dphi0, DPs: omega3 - dphi0*math.Cos(theta0)}
}

// Quad gives the period of the nodding and the mean precession rate of the top let go at rest in phi at theta0 with
// the spin omega3, from the integrals over one swing of u = cos(theta) from u0 to u1 and back. With
// u'^2 = alpha (u0 - u) (u - u1) (u2 - u) and u = u1 + (u0 - u1) sin^2(chi), dt = 2 dchi/sqrt(alpha (u2 - u)), and
// phi' = a (u0 - u)/(1 - u^2). Simpson's rule on chi in [0, pi/2] with n intervals gives the two integrals.
func (tp Top) Quad(theta0, omega3 float64, n int) (period, mean float64) {
	u0 := math.Cos(theta0)
	a := tp.I3 * omega3 / tp.I1
	al := 2 * tp.M * tp.G * tp.L / tp.I1
	a2 := a * a
	sq := math.Sqrt(a2*a2 - 4*al*(a2*u0-al))
	u1, u2 := (a2-sq)/(2*al), (a2+sq)/(2*al)
	if n%2 == 1 {
		n++
	}
	var st, sp float64
	for i := 0; i <= n; i++ {
		chi := math.Pi / 2 * float64(i) / float64(n)
		s := math.Sin(chi)
		u := u1 + (u0-u1)*s*s
		dt := 2 / math.Sqrt(al*(u2-u))
		w := 2.0
		switch {
		case i == 0 || i == n:
			w = 1
		case i%2 == 1:
			w = 4
		}
		st += w * dt
		sp += w * dt * a * (u0 - u) / (1 - u*u)
	}
	hs := math.Pi / 2 / float64(n) / 3
	return 2 * st * hs, sp / st
}

// Track is what Measure finds.
type Track struct {
	Period   float64 // the mean time between the cusps
	Mean     float64 // the turn of phi up to the last cusp over its time
	Cusps    int     // the number of whole periods
	ThetaMax float64 // the largest tilt
	ThetaMin float64 // the smallest tilt
	MaxE     float64 // the largest drift of the energy over I3 omega3^2/2
	MaxPPhi  float64 // the largest drift of p_phi over I3 omega3
	MaxPPsi  float64 // the largest relative drift of p_psi
}

// Measure integrates from s0 for the given number of periods of the nodding, with the step period/steps, where
// period is a first estimate of the period. It finds the cusps, the times where theta' changes from - to + (the
// axis is at its highest), by linear interpolation between the steps, and checks the three conserved quantities.
func (tp Top) Measure(s0 State, period float64, periods, steps int) Track {
	h := period / float64(steps)
	e0, pp0, ps0 := tp.Energy(s0), tp.PPhi(s0), tp.PPsi(s0)
	w0 := tp.Omega3(s0)
	scaleE, scaleL := tp.I3*w0*w0/2, tp.I3*w0
	tr := Track{ThetaMax: s0.Th, ThetaMin: s0.Th}
	var tLast, phLast float64
	prev, t := s0, 0.0
	limit := int(float64(periods)*float64(steps)*1.2) + steps
	for i := 0; i < limit && tr.Cusps < periods; i++ {
		s := tp.Step(prev, h)
		t += h
		tr.ThetaMax = math.Max(tr.ThetaMax, s.Th)
		tr.ThetaMin = math.Min(tr.ThetaMin, s.Th)
		tr.MaxE = math.Max(tr.MaxE, math.Abs(tp.Energy(s)-e0)/scaleE)
		tr.MaxPPhi = math.Max(tr.MaxPPhi, math.Abs(tp.PPhi(s)-pp0)/scaleL)
		tr.MaxPPsi = math.Max(tr.MaxPPsi, math.Abs(tp.PPsi(s)-ps0)/math.Abs(ps0))
		if prev.DTh < 0 && s.DTh >= 0 {
			f := prev.DTh / (prev.DTh - s.DTh)
			tLast = t - h + f*h
			phLast = prev.Ph + f*(s.Ph-prev.Ph)
			tr.Cusps++
		}
		prev = s
	}
	if tr.Cusps > 0 {
		tr.Period = tLast / float64(tr.Cusps)
		tr.Mean = (phLast - s0.Ph) / tLast
	}
	return tr
}

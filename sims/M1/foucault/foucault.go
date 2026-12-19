// The model and the integrator of the Foucault simulation: a pendulum with small swings, seen in the frame of the
// ground at the latitude phi. The x axis points east, y north and z up. Only the vertical part of the rotation of
// the Earth, Omega_z = Omega sin(phi), acts on the swing in the horizontal plane:
//
//	x'' = -w0^2 x + 2 Omega_z y'
//	y'' = -w0^2 y - 2 Omega_z x'
//
// with w0 = sqrt(g/L). The pull of gravity and the tension give -w0^2 r, and the rest is the Coriolis force.
package main

import "math"

// Pendulum is the model: w0 = sqrt(g/L) and Omega_z = Omega sin(phi).
type Pendulum struct {
	W0, Wz float64
}

// State is the position and the velocity of the bob in the horizontal plane.
type State struct{ X, Y, VX, VY float64 }

// deriv gives the time derivative of s.
func (p Pendulum) deriv(s State) State {
	w2 := p.W0 * p.W0
	return State{s.VX, s.VY, -w2*s.X + 2*p.Wz*s.VY, -w2*s.Y - 2*p.Wz*s.VX}
}

func (s State) add(d State, h float64) State {
	return State{s.X + h*d.X, s.Y + h*d.Y, s.VX + h*d.VX, s.VY + h*d.VY}
}

// RK4 moves the state by one step h of the classical Runge-Kutta method of order 4.
func (p Pendulum) RK4(s State, h float64) State {
	k1 := p.deriv(s)
	k2 := p.deriv(s.add(k1, h/2))
	k3 := p.deriv(s.add(k2, h/2))
	k4 := p.deriv(s.add(k3, h))
	return State{
		s.X + h/6*(k1.X+2*k2.X+2*k3.X+k4.X),
		s.Y + h/6*(k1.Y+2*k2.Y+2*k3.Y+k4.Y),
		s.VX + h/6*(k1.VX+2*k2.VX+2*k3.VX+k4.VX),
		s.VY + h/6*(k1.VY+2*k2.VY+2*k3.VY+k4.VY),
	}
}

// Exact is the solution for the bob let go from rest at (A, 0). With z = x + iy the equations are
// d2z/dt2 = -w0^2 z - 2i Omega_z dz/dt. Put z = exp(-i Omega_z t) u: then d2u/dt2 = -(w0^2 + Omega_z^2) u, an
// oscillator of frequency w = sqrt(w0^2 + Omega_z^2), with u = A and du/dt = i Omega_z A at t = 0. So
// u = A cos(wt) + i (Omega_z A / w) sin(wt): an ellipse, very thin, that turns clockwise at the rate Omega_z.
func (p Pendulum) Exact(a, t float64) State {
	w := math.Hypot(p.W0, p.Wz)
	c, s := math.Cos(w*t), math.Sin(w*t)
	u := complex(a*c, p.Wz*a/w*s)
	du := complex(-a*w*s, p.Wz*a*c)
	rot := complex(math.Cos(p.Wz*t), -math.Sin(p.Wz*t))
	z := rot * u
	dz := rot * (du - complex(0, p.Wz)*u)
	return State{real(z), imag(z), real(dz), imag(dz)}
}

// Turn is one turning point of the swing, where the bob is farthest from the centre: the time, the position, the
// speed there, and the angle of the plane of the swing, turned clockwise from the start (radians, not reduced).
type Turn struct {
	T, X, Y, Speed, Angle float64
}

// Run integrates the bob let go from rest at (a, 0) for the time `span` with the step h. It calls keep for each
// step (if keep is not nil) and gives back the turning points: the steps where r.v changes sign from + to -, with
// the fraction f of the step from a linear interpolation of r.v, and the state there from a step of RK4 of f h.
// The plane of the swing is a line, so its angle is the angle of the position reduced to half a turn and then made
// continuous.
func (p Pendulum) Run(a, span, h float64, keep func(t float64, s State)) (turns []Turn, maxErr float64) {
	s := State{X: a}
	if keep != nil {
		keep(0, s)
	}
	n := int(math.Round(span / h))
	prev := 0.0
	for i := 1; i <= n; i++ {
		s0 := s
		s = p.RK4(s, h)
		t := float64(i) * h
		if keep != nil {
			keep(t, s)
		}
		e := p.Exact(a, t)
		maxErr = math.Max(maxErr, math.Hypot(s.X-e.X, s.Y-e.Y)/a)
		d0, d1 := s0.X*s0.VX+s0.Y*s0.VY, s.X*s.VX+s.Y*s.VY
		if d0 > 0 && d1 <= 0 {
			f := d0 / (d0 - d1)
			q := p.RK4(s0, f*h)
			x, y, vx, vy := q.X, q.Y, q.VX, q.VY
			ang := -math.Atan2(y, x) // clockwise from +x
			// the plane is a line: bring the angle within a quarter turn of the last one
			ang -= math.Pi * math.Round((ang-prev)/math.Pi)
			prev = ang
			turns = append(turns, Turn{T: (float64(i-1) + f) * h, X: x, Y: y, Speed: math.Hypot(vx, vy), Angle: ang})
		}
	}
	return turns, maxErr
}

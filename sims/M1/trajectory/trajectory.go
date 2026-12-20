package main

import "math"

// Law is the law of the drag.
type Law int

const (
	Vacuum    Law = iota // no drag
	Linear               // a = g - (g/vt) v
	Quadratic            // a = g - (g/vt^2) |v| v
)

func (l Law) String() string {
	return [...]string{"vacuum", "linear", "quadratic"}[l]
}

// Air is the model of the motion: the law of the drag, the terminal speed Vt and the size G of the acceleration of
// gravity, which points down (-y).
type Air struct {
	Law Law
	Vt  float64
	G   float64
}

// State is the position and the velocity at the time T.
type State struct {
	T, X, Y, Vx, Vy float64
}

// Accel is the acceleration at the velocity (vx, vy).
func (a Air) Accel(vx, vy float64) (float64, float64) {
	var k float64
	switch a.Law {
	case Linear:
		k = a.G / a.Vt
	case Quadratic:
		k = a.G / (a.Vt * a.Vt) * math.Hypot(vx, vy)
	}
	return -k * vx, -a.G - k*vy
}

// Step moves the state forward by dt with the fourth-order Runge-Kutta method.
func (a Air) Step(s State, dt float64) State {
	ax1, ay1 := a.Accel(s.Vx, s.Vy)
	vx2, vy2 := s.Vx+0.5*dt*ax1, s.Vy+0.5*dt*ay1
	ax2, ay2 := a.Accel(vx2, vy2)
	vx3, vy3 := s.Vx+0.5*dt*ax2, s.Vy+0.5*dt*ay2
	ax3, ay3 := a.Accel(vx3, vy3)
	vx4, vy4 := s.Vx+dt*ax3, s.Vy+dt*ay3
	ax4, ay4 := a.Accel(vx4, vy4)
	return State{
		T:  s.T + dt,
		X:  s.X + dt/6*(s.Vx+2*vx2+2*vx3+vx4),
		Y:  s.Y + dt/6*(s.Vy+2*vy2+2*vy3+vy4),
		Vx: s.Vx + dt/6*(ax1+2*ax2+2*ax3+ax4),
		Vy: s.Vy + dt/6*(ay1+2*ay2+2*ay3+ay4),
	}
}

// lerp is the state a fraction q of the way from s to n.
func lerp(s, n State, q float64) State {
	return State{s.T + q*(n.T-s.T), s.X + q*(n.X-s.X), s.Y + q*(n.Y-s.Y), s.Vx + q*(n.Vx-s.Vx), s.Vy + q*(n.Vy-s.Vy)}
}

// Flight is the result of one throw.
type Flight struct {
	Path  []State // the states at every `every` steps, the top is not in it, the landing is the last
	Top   State   // the top of the path, where vy = 0 (the start if the body is thrown down or dropped)
	Land  State   // the state at y = 0
	Steps int
}

// Range is the horizontal distance to the landing point.
func (f Flight) Range() float64 { return f.Land.X }

// LandAngle is the angle of the velocity below the horizontal at the landing, in degrees.
func (f Flight) LandAngle() float64 { return math.Atan2(-f.Land.Vy, f.Land.Vx) * 180 / math.Pi }

// LandSpeed is the speed at the landing.
func (f Flight) LandSpeed() float64 { return math.Hypot(f.Land.Vx, f.Land.Vy) }

// Fly throws a body from (0, h0) at the speed v0 and the angle theta (degrees above the horizontal) and steps it with
// the step dt until it falls below y = 0. The landing and the top are found by linear interpolation inside the last
// step. Every `every` steps the state goes into the path (every <= 0 keeps only the start and the landing).
func (a Air) Fly(v0, theta, h0, dt float64, every int) Flight {
	th := theta * math.Pi / 180
	s := State{0, 0, h0, v0 * math.Cos(th), v0 * math.Sin(th)}
	f := Flight{Path: []State{s}, Top: s}
	for i := 1; ; i++ {
		n := a.Step(s, dt)
		if s.Vy > 0 && n.Vy <= 0 {
			f.Top = lerp(s, n, s.Vy/(s.Vy-n.Vy))
		}
		if n.Y < 0 && n.Vy < 0 {
			f.Land = lerp(s, n, s.Y/(s.Y-n.Y))
			f.Land.Y = 0
			f.Path = append(f.Path, f.Land)
			f.Steps = i
			return f
		}
		s = n
		if every > 0 && i%every == 0 {
			f.Path = append(f.Path, s)
		}
	}
}

// BestAngle finds the launch angle in degrees between lo and hi that gives the largest range on level ground, by a
// golden-section search to the width tol.
func (a Air) BestAngle(v0, dt, lo, hi, tol float64) float64 {
	r := func(th float64) float64 { return a.Fly(v0, th, 0, dt, 0).Range() }
	k := (math.Sqrt(5) - 1) / 2
	c, d := hi-k*(hi-lo), lo+k*(hi-lo)
	fc, fd := r(c), r(d)
	for hi-lo > tol {
		if fc > fd {
			hi, d, fd = d, c, fc
			c = hi - k*(hi-lo)
			fc = r(c)
		} else {
			lo, c, fc = c, d, fd
			d = lo + k*(hi-lo)
			fd = r(d)
		}
	}
	return (lo + hi) / 2
}

// TerminalSpeed is the terminal speed sqrt(2 m g/(C_D rho A)) of a ball of mass m and diameter d.
func TerminalSpeed(m, d, cd, rho, g float64) float64 {
	return math.Sqrt(2 * m * g / (cd * rho * math.Pi * d * d / 4))
}

// LinearExact is the position at the time t under linear drag, from (0, 0) with the velocity (vx, vy).
func LinearExact(vx, vy, vt, g, t float64) (float64, float64) {
	e := 1 - math.Exp(-g*t/vt)
	return vx * vt / g * e, vt/g*(vy+vt)*e - vt*t
}

// LinearRange is the exact range on level ground under linear drag, from the root of y(t) = 0 by bisection.
func LinearRange(v0, theta, vt, g float64) float64 {
	th := theta * math.Pi / 180
	vx, vy := v0*math.Cos(th), v0*math.Sin(th)
	y := func(t float64) float64 { _, y := LinearExact(vx, vy, vt, g, t); return y }
	lo := vt / g * math.Log(1+vy/vt) // the top
	hi := 2 * lo
	for y(hi) > 0 {
		hi *= 2
	}
	for i := 0; i < 200 && hi-lo > 1e-15*hi; i++ {
		if m := (lo + hi) / 2; y(m) > 0 {
			lo = m
		} else {
			hi = m
		}
	}
	x, _ := LinearExact(vx, vy, vt, g, (lo+hi)/2)
	return x
}

// LinearRangeApprox is the range to first order in v0/vt, v0^2 sin 2 theta/g (1 - 4 v0 sin theta/(3 vt)).
func LinearRangeApprox(v0, theta, vt, g float64) float64 {
	th := theta * math.Pi / 180
	return v0 * v0 * math.Sin(2*th) / g * (1 - 4*v0*math.Sin(th)/(3*vt))
}

// FallTime is the time to fall the height h from rest under quadratic drag: y = (vt^2/g) ln cosh(g t/vt).
func FallTime(h, vt, g float64) float64 {
	return vt / g * math.Acosh(math.Exp(g*h/(vt*vt)))
}

// FallSpeed is the speed after a fall of y from rest under quadratic drag: v^2 = vt^2 (1 - e^{-2 g y/vt^2}).
func FallSpeed(y, vt, g float64) float64 {
	return vt * math.Sqrt(1-math.Exp(-2*g*y/(vt*vt)))
}

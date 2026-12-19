// The model and the integrator of the precession simulation: a body in the plane pulled to a fixed centre by the
// force F = -k/r^2 - c/r^3 for each unit of mass, in units where k = 1 and the angular momentum L = 1.
package main

import "math"

// Vec is a vector in the plane.
type Vec struct{ X, Y float64 }

func (a Vec) Add(b Vec) Vec       { return Vec{a.X + b.X, a.Y + b.Y} }
func (a Vec) Scale(k float64) Vec { return Vec{k * a.X, k * a.Y} }
func (a Vec) Dot(b Vec) float64   { return a.X*b.X + a.Y*b.Y }
func (a Vec) Cross(b Vec) float64 { return a.X*b.Y - a.Y*b.X }
func (a Vec) Norm() float64       { return math.Hypot(a.X, a.Y) }

// Orbit is the exact orbit of the force -k/r^2 - c/r^3 with k = 1 and L = 1. The Binet equation is
// d2u/dtheta2 + gamma^2 u = 1 with u = 1/r and gamma^2 = 1 - c, so r = p / (1 + e cos(gamma theta)) with p = gamma^2: an
// ellipse that turns by 2 pi (1/gamma - 1) in each radial period.
type Orbit struct {
	E, C  float64 // the eccentricity and the strength c of the 1/r^3 term (c < 1)
	Gamma float64 // sqrt(1 - c)
	P     float64 // gamma^2
}

// NewOrbit gives the orbit of eccentricity e and strength c.
func NewOrbit(e, c float64) Orbit {
	g := math.Sqrt(1 - c)
	return Orbit{E: e, C: c, Gamma: g, P: g * g}
}

// R is the exact radius at the angle theta (in radians, counted on from the first perihelion, not reduced).
func (o Orbit) R(theta float64) float64 { return o.P / (1 + o.E*math.Cos(o.Gamma*theta)) }

// Advance is the turn of the perihelion in one radial period: 2 pi (1/gamma - 1), in radians.
func (o Orbit) Advance() float64 { return 2 * math.Pi * (1/o.Gamma - 1) }

// Period is the time of one radial period, from perihelion to perihelion. With dt = r^2 dtheta / L and
// phi = gamma theta, T = (p^2 / gamma) times the integral of dphi / (1 + e cos phi)^2 over one turn, which is
// 2 pi / (1 - e^2)^(3/2). With p = gamma^2 this is T = 2 pi a^(3/2) for a = p / (1 - e^2), as for Kepler.
func (o Orbit) Period() float64 {
	a := o.P / (1 - o.E*o.E)
	return 2 * math.Pi * math.Pow(a, 1.5)
}

// Body is the position and the velocity of the body. acc keeps the acceleration at R for the next step of Verlet.
type Body struct {
	R, V Vec
	acc  Vec
	ok   bool
}

// Start gives the body at the perihelion p/(1 + e) on the x axis, with the speed L/r along y.
func (o Orbit) Start() Body {
	rp := o.P / (1 + o.E)
	return Body{R: Vec{rp, 0}, V: Vec{0, 1 / rp}}
}

// Accel is the acceleration -(1/r^2 + c/r^3) along r.
func (o Orbit) Accel(r Vec) Vec {
	d := r.Norm()
	return r.Scale(-(1/d + o.C/(d*d)) / (d * d))
}

// Energy is v^2/2 - 1/r - c/(2 r^2) for each unit of mass.
func (o Orbit) Energy(b Body) float64 {
	d := b.R.Norm()
	return 0.5*b.V.Dot(b.V) - 1/d - o.C/(2*d*d)
}

// Verlet moves the body by one step h of velocity Verlet: a half kick, a drift and a half kick.
func (o Orbit) Verlet(b *Body, h float64) {
	if !b.ok {
		b.acc, b.ok = o.Accel(b.R), true
	}
	b.V = b.V.Add(b.acc.Scale(h / 2))
	b.R = b.R.Add(b.V.Scale(h))
	b.acc = o.Accel(b.R)
	b.V = b.V.Add(b.acc.Scale(h / 2))
}

// Point is one sample of the path: the time, the position and the angle theta counted on from the start, not reduced
// to one turn.
type Point struct {
	T, Theta float64
	R        Vec
}

// Result is the output of a run: the path, the angle and the time of each perihelion after the start, and the
// largest relative errors of the energy, of L and of the radius against the exact orbit.
type Result struct {
	Path                      []Point
	Peri, PeriT               []float64
	MaxEnergy, MaxL, MaxOrbit float64
}

// Run integrates `orbits` radial periods with `steps` steps for each, and keeps every `every`-th point of the path.
// A perihelion is a step where r.v changes sign from - to +; the angle and the time there come from a linear
// interpolation of r.v over the step.
func (o Orbit) Run(orbits, steps, every int) Result {
	b := o.Start()
	h := o.Period() / float64(steps)
	e0, l0 := o.Energy(b), b.R.Cross(b.V)
	res := Result{Path: []Point{{0, 0, b.R}}}
	theta, t := 0.0, 0.0
	for i := 1; len(res.Peri) < orbits; i++ {
		prev, s0 := b.R, b.R.Dot(b.V)
		o.Verlet(&b, h)
		dth := math.Atan2(prev.Cross(b.R), prev.Dot(b.R))
		s1 := b.R.Dot(b.V)
		if s0 < 0 && s1 >= 0 {
			f := s0 / (s0 - s1)
			res.Peri = append(res.Peri, theta+f*dth)
			res.PeriT = append(res.PeriT, t+f*h)
		}
		theta, t = theta+dth, t+h
		res.MaxEnergy = math.Max(res.MaxEnergy, math.Abs((o.Energy(b)-e0)/e0))
		res.MaxL = math.Max(res.MaxL, math.Abs(b.R.Cross(b.V)-l0)/l0)
		rr := o.R(theta)
		res.MaxOrbit = math.Max(res.MaxOrbit, math.Abs(b.R.Norm()-rr)/rr)
		if i%every == 0 {
			res.Path = append(res.Path, Point{t, theta, b.R})
		}
	}
	return res
}

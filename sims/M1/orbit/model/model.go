// Package model is the model and the integrators of the orbit simulation: two bodies that attract by Newton's law
// of gravitation, in the plane, in units where G = 1. The command in the folder above writes the data of the
// figures with it, and the WebAssembly bundle of M1 (sims/web/M1) runs it in the moving figures of the site.
package model

import "math"

// Vec is a vector in the plane.
type Vec struct{ X, Y float64 }

func (a Vec) Add(b Vec) Vec       { return Vec{a.X + b.X, a.Y + b.Y} }
func (a Vec) Sub(b Vec) Vec       { return Vec{a.X - b.X, a.Y - b.Y} }
func (a Vec) Scale(k float64) Vec { return Vec{k * a.X, k * a.Y} }
func (a Vec) Dot(b Vec) float64   { return a.X*b.X + a.Y*b.Y }
func (a Vec) Cross(b Vec) float64 { return a.X*b.Y - a.Y*b.X }
func (a Vec) Norm() float64       { return math.Hypot(a.X, a.Y) }

// System is two bodies: their masses, positions and velocities. acc keeps the accelerations at R for the next step
// of Verlet, when ok is true.
type System struct {
	M   [2]float64
	R   [2]Vec
	V   [2]Vec
	acc [2]Vec
	ok  bool
}

// Kepler gives two bodies of masses m1 and m2 whose relative orbit has the semi-major axis a and the eccentricity
// e. They start at periapsis on the x axis, and their centre of mass is at rest at the origin.
func Kepler(m1, m2, a, e float64) System {
	M := m1 + m2
	rp := a * (1 - e)
	vp := math.Sqrt(M * (1 + e) / rp) // vis-viva at periapsis, with G = 1
	r := Vec{rp, 0}
	v := Vec{0, vp}
	return System{
		M: [2]float64{m1, m2},
		R: [2]Vec{r.Scale(-m2 / M), r.Scale(m1 / M)},
		V: [2]Vec{v.Scale(-m2 / M), v.Scale(m1 / M)},
	}
}

// Period is the period of the relative orbit by Kepler's third law: T = 2 pi sqrt(a^3 / (G M)).
func Period(m1, m2, a float64) float64 {
	return 2 * math.Pi * math.Sqrt(a*a*a/(m1+m2))
}

// Accel gives the accelerations of the two bodies.
func (s *System) Accel() [2]Vec {
	d := s.R[1].Sub(s.R[0])
	r := d.Norm()
	f := d.Scale(1 / (r * r * r)) // the pull on body 0 for unit masses
	return [2]Vec{f.Scale(s.M[1]), f.Scale(-s.M[0])}
}

// Energy is the kinetic energy plus the potential energy -G m1 m2 / r.
func (s *System) Energy() float64 {
	k := 0.5 * (s.M[0]*s.V[0].Dot(s.V[0]) + s.M[1]*s.V[1].Dot(s.V[1]))
	return k - s.M[0]*s.M[1]/s.R[1].Sub(s.R[0]).Norm()
}

// AngularMomentum is the total angular momentum about the origin (the z component).
func (s *System) AngularMomentum() float64 {
	return s.M[0]*s.R[0].Cross(s.V[0]) + s.M[1]*s.R[1].Cross(s.V[1])
}

// Momentum is the total momentum.
func (s *System) Momentum() Vec {
	return s.V[0].Scale(s.M[0]).Add(s.V[1].Scale(s.M[1]))
}

// Step moves the system by one step h.
type Step func(s *System, h float64)

// Verlet is one step of velocity Verlet: a half kick, a drift and a half kick. It is symplectic and time reversible,
// so the energy error stays bounded, and it keeps the angular momentum of a central force to rounding error.
// The accelerations at the end of a step are those at the start of the next, so each step computes them once.
func Verlet(s *System, h float64) {
	if !s.ok {
		s.acc, s.ok = s.Accel(), true
	}
	for i := range 2 {
		s.V[i] = s.V[i].Add(s.acc[i].Scale(h / 2))
		s.R[i] = s.R[i].Add(s.V[i].Scale(h))
	}
	s.acc = s.Accel()
	for i := range 2 {
		s.V[i] = s.V[i].Add(s.acc[i].Scale(h / 2))
	}
}

// Euler is one step of the explicit Euler method, for comparison: its energy error grows at each orbit.
func Euler(s *System, h float64) {
	a := s.Accel()
	for i := range 2 {
		s.R[i] = s.R[i].Add(s.V[i].Scale(h))
		s.V[i] = s.V[i].Add(a[i].Scale(h))
	}
	s.ok = false
}

// Drift is the record of one orbit: the least and the largest relative error of the energy in the orbit, and the
// largest relative error of the angular momentum.
type Drift struct {
	Orbit      int
	EMin, EMax float64
	LMax       float64
}

// Run integrates the system for `orbits` periods T with `steps` steps for each period, and gives back one Drift for
// each orbit and the relative errors at the end. The errors are relative to the values at the start.
func Run(s *System, step Step, T float64, orbits, steps int) []Drift {
	h := T / float64(steps)
	e0, l0 := s.Energy(), s.AngularMomentum()
	out := make([]Drift, 0, orbits)
	for k := 1; k <= orbits; k++ {
		d := Drift{Orbit: k, EMin: math.Inf(1), EMax: math.Inf(-1)}
		for range steps {
			step(s, h)
			de := (s.Energy() - e0) / math.Abs(e0)
			d.EMin, d.EMax = math.Min(d.EMin, de), math.Max(d.EMax, de)
			d.LMax = math.Max(d.LMax, math.Abs(s.AngularMomentum()-l0)/math.Abs(l0))
		}
		out = append(out, d)
	}
	return out
}

// Track gives n+1 points of each body over one period T, from a copy of the system, with `steps` steps for the
// period (steps must be a multiple of n).
func Track(s System, step Step, T float64, steps, n int) [][2]Vec {
	h := T / float64(steps)
	pts := [][2]Vec{s.R}
	for i := 1; i <= steps; i++ {
		step(&s, h)
		if i%(steps/n) == 0 {
			pts = append(pts, s.R)
		}
	}
	return pts
}

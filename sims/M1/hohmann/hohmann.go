// The model and the integrator of the Hohmann simulation: a satellite in the plane of its orbit about the Earth,
// pulled by the force -GM m / r^2, in SI units (metres and seconds).
package main

import "math"

// Vec is a vector in the plane.
type Vec struct{ X, Y float64 }

func (a Vec) Add(b Vec) Vec       { return Vec{a.X + b.X, a.Y + b.Y} }
func (a Vec) Scale(k float64) Vec { return Vec{k * a.X, k * a.Y} }
func (a Vec) Dot(b Vec) float64   { return a.X*b.X + a.Y*b.Y }
func (a Vec) Cross(b Vec) float64 { return a.X*b.Y - a.Y*b.X }
func (a Vec) Norm() float64       { return math.Hypot(a.X, a.Y) }
func (a Vec) Unit() Vec           { return a.Scale(1 / a.Norm()) }

// Plan is the Hohmann transfer from the circular orbit of radius R1 to the circular orbit of radius R2, by the
// vis-viva equation v^2 = GM (2/r - 1/a).
type Plan struct {
	GM, R1, R2 float64
	V1, V2     float64 // the speeds on the two circular orbits, sqrt(GM/r)
	A          float64 // the semi-major axis of the transfer ellipse, (R1 + R2)/2
	VP, VA     float64 // the speeds at the perigee and at the apogee of the transfer ellipse
	DV1, DV2   float64 // the two burns, VP - V1 and V2 - VA
	T          float64 // the time of the transfer, half the period of the ellipse: pi sqrt(A^3/GM)
}

// NewPlan computes the transfer from r1 to r2 about a body of parameter gm.
func NewPlan(gm, r1, r2 float64) Plan {
	p := Plan{GM: gm, R1: r1, R2: r2, A: (r1 + r2) / 2}
	p.V1, p.V2 = math.Sqrt(gm/r1), math.Sqrt(gm/r2)
	p.VP = math.Sqrt(gm * (2/r1 - 1/p.A))
	p.VA = math.Sqrt(gm * (2/r2 - 1/p.A))
	p.DV1, p.DV2 = p.VP-p.V1, p.V2-p.VA
	p.T = math.Pi * math.Sqrt(p.A*p.A*p.A/gm)
	return p
}

// Sat is the position and the velocity of the satellite. acc keeps the acceleration at R for the next step of
// Verlet.
type Sat struct {
	R, V Vec
	acc  Vec
	ok   bool
}

// Accel is the acceleration -GM r / |r|^3.
func Accel(gm float64, r Vec) Vec {
	d := r.Norm()
	return r.Scale(-gm / (d * d * d))
}

// Energy is v^2/2 - GM/r for each unit of mass.
func Energy(gm float64, s Sat) float64 { return 0.5*s.V.Dot(s.V) - gm/s.R.Norm() }

// Verlet moves the satellite by one step h of velocity Verlet: a half kick, a drift and a half kick.
func Verlet(gm float64, s *Sat, h float64) {
	if !s.ok {
		s.acc, s.ok = Accel(gm, s.R), true
	}
	s.V = s.V.Add(s.acc.Scale(h / 2))
	s.R = s.R.Add(s.V.Scale(h))
	s.acc = Accel(gm, s.R)
	s.V = s.V.Add(s.acc.Scale(h / 2))
}

// Burn adds dv to the speed, along the velocity.
func (s *Sat) Burn(dv float64) { s.V = s.V.Add(s.V.Unit().Scale(dv)) }

// Point is one sample of the path: the time, the phase (1 the first circular orbit, 2 the transfer, 3 the last
// circular orbit) and the position.
type Point struct {
	T     float64
	Phase int
	R     Vec
}

// Flight is the result of a run.
type Flight struct {
	Path      []Point
	TA        float64 // the time from the first burn to the apogee, found by the integration
	RA        float64 // the radius at the apogee
	VA        float64 // the speed at the apogee, before the second burn
	DV2       float64 // the second burn that makes the orbit circular: sqrt(GM/RA) - VA
	MaxEnergy float64 // the largest relative error of the energy on the transfer
	RMin      float64 // the least and the largest radius on the last circular orbit
	RMax      float64
}

// Fly integrates the plan: one turn of the first circular orbit, the first burn at the point (R1, 0), the
// transfer to the apogee, the second burn there, and one turn of the last orbit. Each part has `steps` steps;
// every `every`-th point goes into the path. The apogee is the step where r.v changes sign from + to -; the time,
// the radius and the speed there come from an interpolation over the step.
func (p Plan) Fly(steps, every int) Flight {
	f := Flight{RMin: math.Inf(1)}
	gm := p.GM
	// one turn of the first circular orbit, from (R1, 0) back to it
	s := Sat{R: Vec{p.R1, 0}, V: Vec{0, p.V1}}
	t1 := 2 * math.Pi * p.R1 / p.V1
	h := t1 / float64(steps)
	f.Path = append(f.Path, Point{0, 1, s.R})
	for i := 1; i <= steps; i++ {
		Verlet(gm, &s, h)
		if i%every == 0 {
			f.Path = append(f.Path, Point{float64(i) * h, 1, s.R})
		}
	}
	// the first burn, at (R1, 0) with the exact state of the circular orbit, then the transfer
	s = Sat{R: Vec{p.R1, 0}, V: Vec{0, p.V1}}
	s.Burn(p.DV1)
	e0 := Energy(gm, s)
	h = p.T / float64(steps)
	f.Path = append(f.Path, Point{0, 2, s.R})
	for i := 1; ; i++ {
		prev := s
		s0 := s.R.Dot(s.V)
		Verlet(gm, &s, h)
		s1 := s.R.Dot(s.V)
		f.MaxEnergy = math.Max(f.MaxEnergy, math.Abs((Energy(gm, s)-e0)/e0))
		if s0 > 0 && s1 <= 0 {
			x := s0 / (s0 - s1)
			f.TA = (float64(i-1) + x) * h
			// the apogee: integrate again from the state before the step, over the fraction x of the step
			a := prev
			Verlet(gm, &a, x*h)
			s = a
			f.RA, f.VA = s.R.Norm(), s.V.Norm()
			f.Path = append(f.Path, Point{f.TA, 2, s.R})
			break
		}
		if i%every == 0 {
			f.Path = append(f.Path, Point{float64(i) * h, 2, s.R})
		}
	}
	// the second burn, then one turn of the last orbit
	f.DV2 = math.Sqrt(gm/f.RA) - f.VA
	s.Burn(f.DV2)
	t3 := 2 * math.Pi * f.RA / math.Sqrt(gm/f.RA)
	h = t3 / float64(steps)
	for i := 1; i <= steps; i++ {
		Verlet(gm, &s, h)
		r := s.R.Norm()
		f.RMin, f.RMax = math.Min(f.RMin, r), math.Max(f.RMax, r)
		if i%every == 0 {
			f.Path = append(f.Path, Point{f.TA + float64(i)*h, 3, s.R})
		}
	}
	return f
}

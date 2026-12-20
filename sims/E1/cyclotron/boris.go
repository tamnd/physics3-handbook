package main

import "math"

// Vec is a vector in space.
type Vec struct{ X, Y, Z float64 }

func (a Vec) Add(b Vec) Vec       { return Vec{a.X + b.X, a.Y + b.Y, a.Z + b.Z} }
func (a Vec) Sub(b Vec) Vec       { return Vec{a.X - b.X, a.Y - b.Y, a.Z - b.Z} }
func (a Vec) Scale(k float64) Vec { return Vec{k * a.X, k * a.Y, k * a.Z} }
func (a Vec) Dot(b Vec) float64   { return a.X*b.X + a.Y*b.Y + a.Z*b.Z }
func (a Vec) Cross(b Vec) Vec     { return Vec{a.Y*b.Z - a.Z*b.Y, a.Z*b.X - a.X*b.Z, a.X*b.Y - a.Y*b.X} }
func (a Vec) Norm() float64       { return math.Sqrt(a.Dot(a)) }
func (a Vec) Perp(b Vec) Vec      { return a.Sub(b.Scale(a.Dot(b) / b.Dot(b))) } // a less its part along b

// circle gives the centre and the radius of the circle through three points.
func circle(a, b, c Vec) (Vec, float64) {
	ab, ac := b.Sub(a), c.Sub(a)
	n := ab.Cross(ac)
	n2 := n.Dot(n)
	o := ac.Cross(n).Scale(ab.Dot(ab)).Add(n.Cross(ab).Scale(ac.Dot(ac))).Scale(1 / (2 * n2))
	return a.Add(o), o.Norm()
}

// Particle is a charge Q of mass M in the uniform fields E and B.
type Particle struct {
	Q, M float64
	E, B Vec
}

// Omega is the cyclotron angular frequency q B/m.
func (p Particle) Omega() float64 { return p.Q * p.B.Norm() / p.M }

// Drift is the E x B drift velocity, E x B/B^2.
func (p Particle) Drift() Vec { return p.E.Cross(p.B).Scale(1 / p.B.Dot(p.B)) }

// Boris advances the position x (at the step n) and the velocity v (at the step n - 1/2) by one step h: half the
// electric kick, the turn about B, the other half of the kick, then the drift of the position. The turn is by the
// angle 2 atan(omega h/2) in place of omega h, and it keeps the speed.
func (p Particle) Boris(x, v Vec, h float64) (Vec, Vec) {
	k := p.Q / p.M * h / 2
	vm := v.Add(p.E.Scale(k))
	t := p.B.Scale(k)
	s := t.Scale(2 / (1 + t.Dot(t)))
	vp := vm.Add(vm.Add(vm.Cross(t)).Cross(s))
	v = vp.Add(p.E.Scale(k))
	return x.Add(v.Scale(h)), v
}

// BorisAngle is the angle by which one step turns the velocity about B, 2 atan(omega h/2).
func BorisAngle(omega, h float64) float64 { return 2 * math.Atan(omega*h/2) }

// Sample is a point of a path: the time, the position and the velocity of the half step after it.
type Sample struct {
	T    float64
	X, V Vec
}

// Run takes n steps of the length h from the position x0 with the velocity v0 at the half step before the start.
func (p Particle) Run(x0, v0 Vec, h float64, n int) []Sample {
	out := make([]Sample, 0, n+1)
	x, v := x0, v0
	for k := 0; k <= n; k++ {
		xn, vn := p.Boris(x, v, h)
		out = append(out, Sample{float64(k) * h, x, vn})
		x, v = xn, vn
	}
	return out
}

// Gyration measures a path in a field with no part of E along B: the radius of the circle through each three
// successive positions (projected across B), the turn of the velocity in each step, and the centre of the circle
// of the velocities, which is the drift velocity. It gives the mean and the largest spread of the radius.
type Gyration struct {
	Radius, RadiusSpread float64
	Angle                float64 // the mean turn of the velocity in each step
	Drift                Vec     // the centre of the velocity circle
	DriftSpread          float64
}

func (p Particle) Measure(path []Sample) Gyration {
	b := p.B.Scale(1 / p.B.Norm())
	var g Gyration
	lo, hi := math.Inf(1), math.Inf(-1)
	dlo, dhi := math.Inf(1), math.Inf(-1)
	var ang float64
	vd := p.Drift()
	n := 0
	for i := 2; i < len(path); i++ {
		// positions less the drift, across B
		x := func(j int) Vec { return path[j].X.Sub(vd.Scale(path[j].T)).Perp(b) }
		_, r := circle(x(i-2), x(i-1), x(i))
		lo, hi = math.Min(lo, r), math.Max(hi, r)
		g.Radius += r
		c, _ := circle(path[i-2].V.Perp(b), path[i-1].V.Perp(b), path[i].V.Perp(b))
		g.Drift = g.Drift.Add(c)
		d := c.Sub(vd).Norm()
		dlo, dhi = math.Min(dlo, d), math.Max(dhi, d)
		u0, u1 := path[i-1].V.Sub(vd).Perp(b), path[i].V.Sub(vd).Perp(b)
		ang += math.Atan2(u0.Cross(u1).Dot(b), u0.Dot(u1))
		n++
	}
	g.Radius /= float64(n)
	g.RadiusSpread = hi - lo
	g.Drift = g.Drift.Scale(1 / float64(n))
	g.DriftSpread = dhi
	g.Angle = math.Abs(ang) / float64(n)
	return g
}

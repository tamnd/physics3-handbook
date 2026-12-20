package main

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Collide1D returns the velocities after a collision on a line of the masses m1 and m2 with the velocities u1 and u2
// and the coefficient of restitution e (M1, Chapter 7, eq:collision-e). e = 1 is elastic and e = 0 is sticky.
func Collide1D(m1, m2, u1, u2, e float64) (v1, v2 float64) {
	M := m1 + m2
	v1 = (m1*u1 + m2*u2 - e*m2*(u1-u2)) / M
	v2 = (m1*u1 + m2*u2 + e*m1*(u1-u2)) / M
	return
}

// CM returns the velocity of the centre of mass and the reduced mass of two bodies.
func CM(m1, m2, u1, u2 float64) (vcm, mu float64) {
	return (m1*u1 + m2*u2) / (m1 + m2), m1 * m2 / (m1 + m2)
}

// Vec is a vector in the plane.
type Vec struct{ X, Y float64 }

func (a Vec) Add(b Vec) Vec            { return Vec{a.X + b.X, a.Y + b.Y} }
func (a Vec) Sub(b Vec) Vec            { return Vec{a.X - b.X, a.Y - b.Y} }
func (a Vec) Scale(k float64) Vec      { return Vec{k * a.X, k * a.Y} }
func (a Vec) Dot(b Vec) float64        { return a.X*b.X + a.Y*b.Y }
func (a Vec) Norm() float64            { return math.Hypot(a.X, a.Y) }
func (a Vec) Angle() float64           { return math.Atan2(a.Y, a.X) * 180 / math.Pi }
func (a Vec) Cross(b Vec) float64      { return a.X*b.Y - a.Y*b.X }
func (a Vec) Unit() Vec                { return a.Scale(1 / a.Norm()) }
func polar(r, deg float64) Vec         { s, c := math.Sincos(deg * math.Pi / 180); return Vec{r * c, r * s} }
func kinetic(m float64, v Vec) float64 { return 0.5 * m * v.Dot(v) }

// Smooth returns the velocities after a collision of two smooth discs or balls whose line of centres, from body 1 to
// body 2, is along n. The component of the relative velocity along n reverses and is multiplied by e; the component
// across n does not change.
func Smooth(m1, m2 float64, u1, u2, n Vec, e float64) (Vec, Vec) {
	n = n.Unit()
	un := u2.Sub(u1).Dot(n) // negative when the bodies approach
	j := (1 + e) * m1 * m2 / (m1 + m2) * un
	return u1.Add(n.Scale(j / m1)), u2.Sub(n.Scale(j / m2))
}

// Hit is the collision of body 1, with the speed v along x, with body 2 at rest, for smooth discs of the sum of radii
// d and the impact parameter b (b/d from 0 to 1, body 2 below the path of body 1). It returns the velocities in the lab
// after the collision.
func Hit(m1, m2, v, bd, e float64) (Vec, Vec) {
	// At contact the centre of body 2 is at the distance d from the centre of body 1, at the angle alpha below the
	// direction of motion, with sin(alpha) = b/d (eq:contact-angle).
	alpha := math.Asin(bd)
	n := Vec{math.Cos(alpha), -math.Sin(alpha)}
	return Smooth(m1, m2, Vec{v, 0}, Vec{}, n, e)
}

// CMAngle is the scattering angle in the centre-of-mass frame of an elastic hit of smooth discs, theta' = 180 - 2
// alpha with sin(alpha) = b/d (eq:hard-disc-angle), in degrees.
func CMAngle(bd float64) float64 { return 180 - 2*math.Asin(bd)*180/math.Pi }

// LabAngle is the lab angle of body 1 for the angle thp (degrees) in the centre-of-mass frame of an elastic collision
// with body 2 at rest (eq:lab-scattering-angle).
func LabAngle(thp, m1, m2 float64) float64 {
	s, c := math.Sincos(thp * math.Pi / 180)
	return math.Atan2(s, c+m1/m2) * 180 / math.Pi
}

// Box is a gas of equal smooth hard discs of mass 1 in a square box of side L whose edges wrap around. The motion is
// event-driven: the discs move in straight lines to the next contact of a pair, and that pair collides by Smooth.
type Box struct {
	L, R, E float64 // side, radius of a disc, coefficient of restitution
	X, V    []Vec
	T       float64
	N       int // the number of collisions so far
}

// NewBox puts n discs at random places that do not overlap, all with the speed v0 in random directions.
func NewBox(n int, r, e, L, v0 float64, seed uint64) (*Box, error) {
	if float64(n)*math.Pi*r*r > 0.5*L*L {
		return nil, errors.New("the discs cover more than half of the box")
	}
	rng := rand.New(rand.NewPCG(seed, 0x636f6c6c696465))
	b := &Box{L: L, R: r, E: e}
	for tries := 0; len(b.X) < n; tries++ {
		if tries > 1000000 {
			return nil, errors.New("no room for the discs")
		}
		p := Vec{L * rng.Float64(), L * rng.Float64()}
		ok := true
		for _, q := range b.X {
			if b.sep(p, q).Norm() < 2.2*r {
				ok = false
				break
			}
		}
		if ok {
			b.X = append(b.X, p)
		}
	}
	for range n {
		b.V = append(b.V, polar(v0, 360*rng.Float64()))
	}
	return b, nil
}

// sep is the nearest image of q - p.
func (b *Box) sep(p, q Vec) Vec {
	d := q.Sub(p)
	d.X -= b.L * math.Round(d.X/b.L)
	d.Y -= b.L * math.Round(d.Y/b.L)
	return d
}

// contact is the time to the contact of the discs i and j, or +Inf. It looks at the nearest image of the pair and its
// eight neighbours, so it is right for times in which a disc moves less than the side of the box.
func (b *Box) contact(i, j int) float64 {
	dv := b.V[j].Sub(b.V[i])
	vv := dv.Dot(dv)
	if vv == 0 {
		return math.Inf(1)
	}
	d0 := b.sep(b.X[i], b.X[j])
	s2 := 4 * b.R * b.R
	best := math.Inf(1)
	for sx := -1.0; sx <= 1; sx++ {
		for sy := -1.0; sy <= 1; sy++ {
			r := d0.Add(Vec{sx * b.L, sy * b.L})
			bb := r.Dot(dv)
			if bb >= 0 {
				continue
			}
			disc := bb*bb - vv*(r.Dot(r)-s2)
			if disc <= 0 {
				continue
			}
			t := math.Max(0, (-bb-math.Sqrt(disc))/vv)
			best = math.Min(best, t)
		}
	}
	return best
}

// Step moves the discs to the next collision and makes it. It returns the pair and the kinetic energy that the
// collision turns into other forms.
func (b *Box) Step() (int, int, float64, error) {
	bi, bj, bt := -1, -1, math.Inf(1)
	for i := range b.X {
		for j := i + 1; j < len(b.X); j++ {
			if t := b.contact(i, j); t < bt {
				bi, bj, bt = i, j, t
			}
		}
	}
	if bi < 0 {
		return 0, 0, 0, errors.New("no more collisions")
	}
	for k := range b.X {
		p := b.X[k].Add(b.V[k].Scale(bt))
		b.X[k] = Vec{math.Mod(math.Mod(p.X, b.L)+b.L, b.L), math.Mod(math.Mod(p.Y, b.L)+b.L, b.L)}
	}
	b.T += bt
	k0 := kinetic(1, b.V[bi]) + kinetic(1, b.V[bj])
	b.V[bi], b.V[bj] = Smooth(1, 1, b.V[bi], b.V[bj], b.sep(b.X[bi], b.X[bj]), b.E)
	b.N++
	return bi, bj, k0 - kinetic(1, b.V[bi]) - kinetic(1, b.V[bj]), nil
}

// Momentum and Kinetic are the totals over the discs.
func (b *Box) Momentum() Vec {
	var p Vec
	for _, v := range b.V {
		p = p.Add(v)
	}
	return p
}

func (b *Box) Kinetic() float64 {
	k := 0.0
	for _, v := range b.V {
		k += kinetic(1, v)
	}
	return k
}

// Closest is the least distance between the centres of two discs, over all pairs.
func (b *Box) Closest() float64 {
	m := math.Inf(1)
	for i := range b.X {
		for j := i + 1; j < len(b.X); j++ {
			m = math.Min(m, b.sep(b.X[i], b.X[j]).Norm())
		}
	}
	return m
}

// Package model is the model of the gasbox simulation: smooth hard discs in a box with hard walls. It gives the
// pressure on the walls and the distribution of the speeds. The command in the folder above writes the data of the
// figures with it, and the WebAssembly bundle of T1 (sims/web/T1) runs it.
//
// The discs have the mass 1, the box has the side 1, and the mean energy of a disc is 1. A gas in a plane has the
// energy k T for each molecule, so k T = 1. There is no time step: the program goes from one hit to the next, and in
// between all discs run along straight lines.
package model

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Box is the box with its discs. Rad is the radius of a disc, and Time the time since the start. Push is the momentum
// that the walls have taken up, Hits the number of hits on the walls and Pairs that of hits between two discs.
type Box struct {
	Rad          float64
	X, Y, VX, VY []float64
	Time, Push   float64
	Hits, Pairs  int

	at   []float64 // the time of the next hit of each disc
	with []int     // the other disc of that hit, or a wall
}

// The walls, as partners of a hit.
const (
	wallX = -1
	wallY = -2
)

// ErrArgs says that a box cannot have the given numbers, ErrWork that a run was too long.
var (
	ErrArgs = errors.New("bad arguments")
	ErrWork = errors.New("too many hits")
)

// New fills a box with n discs that cover the fraction phi of its area. They start on a square lattice, all with the
// same speed, the root of 2, in directions picked by lot.
func New(n int, phi float64, seed uint64) (*Box, error) {
	if n < 1 || !(phi > 0) {
		return nil, ErrArgs
	}
	r := math.Sqrt(phi / (float64(n) * math.Pi))
	m := int(math.Ceil(math.Sqrt(float64(n))))
	gap := (1 - 2*r) / float64(m)
	if gap <= 2*r {
		return nil, ErrArgs
	}
	b := &Box{Rad: r, at: make([]float64, n), with: make([]int, n)}
	rng := rand.New(rand.NewPCG(seed, 14))
	for i := range n {
		a := 2 * math.Pi * rng.Float64()
		b.X = append(b.X, r+gap*(float64(i%m)+0.5))
		b.Y = append(b.Y, r+gap*(float64(i/m)+0.5))
		b.VX = append(b.VX, math.Sqrt2*math.Cos(a))
		b.VY = append(b.VY, math.Sqrt2*math.Sin(a))
	}
	b.plan()
	return b, nil
}

// plan finds the next hit of every disc.
func (b *Box) plan() {
	for i := range b.X {
		b.next(i)
	}
}

// Reverse turns all the velocities round.
func (b *Box) Reverse() {
	for i := range b.X {
		b.VX[i], b.VY[i] = -b.VX[i], -b.VY[i]
	}
	b.plan()
}

// next finds the first hit of the disc i with a wall or with another disc.
func (b *Box) next(i int) {
	t, who := math.Inf(1), wallX
	try := func(x, v float64, w int) {
		var d float64
		switch {
		case v > 0:
			d = (1 - b.Rad - x) / v
		case v < 0:
			d = (b.Rad - x) / v
		default:
			return
		}
		if d = math.Max(d, 0); d < t {
			t, who = d, w
		}
	}
	try(b.X[i], b.VX[i], wallX)
	try(b.Y[i], b.VY[i], wallY)
	xi, yi, ui, wi := b.X[i], b.Y[i], b.VX[i], b.VY[i]
	d2 := 4 * b.Rad * b.Rad
	for j := range b.X {
		x, y, u, w := b.X[j]-xi, b.Y[j]-yi, b.VX[j]-ui, b.VY[j]-wi
		rv := x*u + y*w
		if rv >= 0 { // the pair moves apart; this leaves out j = i too
			continue
		}
		vv, c := u*u+w*w, x*x+y*y-d2
		q := rv*rv - vv*c
		if q < 0 {
			continue
		}
		if d := math.Max(c/(-rv+math.Sqrt(q)), 0); d < t {
			t, who = d, j
		}
	}
	b.at[i], b.with[i] = b.Time+t, who
}

// Run moves the discs on by the time dt. It stops with ErrWork after more than most hits.
func (b *Box) Run(dt float64, most int) error {
	end := b.Time + dt
	for n := 0; ; n++ {
		i := 0
		for k, t := range b.at {
			if t < b.at[i] {
				i = k
			}
		}
		if b.at[i] >= end {
			b.move(end - b.Time)
			b.Time = end
			return nil
		}
		if n >= most {
			return ErrWork
		}
		b.move(b.at[i] - b.Time)
		b.Time = b.at[i]
		j := b.with[i]
		switch j {
		case wallX:
			b.Push += 2 * math.Abs(b.VX[i])
			b.VX[i] = -b.VX[i]
			b.Hits++
		case wallY:
			b.Push += 2 * math.Abs(b.VY[i])
			b.VY[i] = -b.VY[i]
			b.Hits++
		default:
			b.kick(i, j)
			b.Pairs++
		}
		for k, w := range b.with {
			if k == i || w == i || (j >= 0 && (k == j || w == j)) {
				b.next(k)
			}
		}
	}
}

func (b *Box) move(t float64) {
	for i := range b.X {
		b.X[i] += b.VX[i] * t
		b.Y[i] += b.VY[i] * t
	}
}

// kick is an elastic hit of two smooth discs of equal mass: they trade the parts of their velocities along the line
// of their centres.
func (b *Box) kick(i, j int) {
	x, y := b.X[j]-b.X[i], b.Y[j]-b.Y[i]
	r2 := x*x + y*y
	k := ((b.VX[j]-b.VX[i])*x + (b.VY[j]-b.VY[i])*y) / r2
	b.VX[i] += k * x
	b.VY[i] += k * y
	b.VX[j] -= k * x
	b.VY[j] -= k * y
}

// Energy is the mean energy of a disc, which is k T.
func (b *Box) Energy() float64 {
	var e float64
	for i := range b.X {
		e += b.VX[i]*b.VX[i] + b.VY[i]*b.VY[i]
	}
	return e / (2 * float64(len(b.X)))
}

// Speeds gives the speeds of the discs.
func (b *Box) Speeds() []float64 {
	out := make([]float64, len(b.X))
	for i := range out {
		out[i] = math.Hypot(b.VX[i], b.VY[i])
	}
	return out
}

// Reset sets the count of the walls back to zero, and gives the time from which it runs.
func (b *Box) Reset() float64 {
	b.Push, b.Hits, b.Pairs = 0, 0, 0
	return b.Time
}

// Z is p A/(N k T) from the push on the walls since the time from. The centre of a disc moves in a square of the side
// s = 1 - 2 Rad. The area A is s^2, and the force is taken on the length s of each of the four walls.
func (b *Box) Z(from float64) float64 {
	s := 1 - 2*b.Rad
	p := b.Push / ((b.Time - from) * 4 * s)
	return p * s * s / (float64(len(b.X)) * b.Energy())
}

// Fraction is the part of the area s^2 that the discs cover.
func (b *Box) Fraction() float64 {
	s := 1 - 2*b.Rad
	return float64(len(b.X)) * math.Pi * b.Rad * b.Rad / (s * s)
}

// Henderson is p A/(N k T) of a wide gas of hard discs that cover the fraction phi of the area, by the formula of
// Henderson (1975). It is 1 + 2 phi + ... for a thin gas.
func Henderson(phi float64) float64 { return (1 + phi*phi/8) / ((1 - phi) * (1 - phi)) }

// Law is the part of the discs with a speed below v, in a gas in a plane at the temperature kt: 1 - e^(-v^2/2kT).
func Law(v, kt float64) float64 { return -math.Expm1(-v * v / (2 * kt)) }

// Density is the Maxwell-Boltzmann distribution of the speeds in a plane, (v/kT) e^(-v^2/2kT).
func Density(v, kt float64) float64 { return v / kt * math.Exp(-v*v/(2*kt)) }

// ChiSquare sorts the speeds into bins of equal chance under the law of the plane, and gives chi^2 of the counts, with
// bins - 1 degrees of freedom.
func ChiSquare(speeds []float64, kt float64, bins int) float64 {
	n := make([]float64, bins)
	for _, v := range speeds {
		n[min(int(Law(v, kt)*float64(bins)), bins-1)]++
	}
	want := float64(len(speeds)) / float64(bins)
	var c float64
	for _, k := range n {
		c += (k - want) * (k - want) / want
	}
	return c
}

// Spread is the mean of v^4 over the square of the mean of v^2. It is 1 when all speeds are the same and 2 for the
// Maxwell-Boltzmann law in a plane.
func Spread(speeds []float64) float64 {
	var a, b float64
	for _, v := range speeds {
		a += v * v
		b += v * v * v * v
	}
	n := float64(len(speeds))
	return b / n / (a / n * a / n)
}

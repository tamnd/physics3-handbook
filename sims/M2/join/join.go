package main

import "math"

// Line is a string made of pieces with different masses per length under one tension T, stepped by the leapfrog
// scheme with the Courant number 1 in each piece: the cell of a piece with the wave speed c is h = c k, for the time
// step k. Node j has the position X[j]. The spring between the nodes j and j + 1 has the impedance Z[j] = T/c =
// sqrt(T mu) of its piece, so its stiffness is T/h = Z[j]/k, and node j has the mass k (Z[j-1] + Z[j])/2. Node j
// can have a dashpot B[j] (the force -B[j] dy/dt), and a fixed node stays at y = 0.
//
// With these masses the update of node j is
//
//	y_j^{n+1} = (2 (Zl y_{j-1}^n + Zr y_{j+1}^n) + (B_j - Zl - Zr) y_j^{n-1})/(Zl + Zr + B_j),
//
// with Zl and Zr the impedances on each side (0 past an end). Inside a piece it is y_{j-1} + y_{j+1} - y_j^{n-1},
// which moves any shape one cell in each step with no error. At a join it splits a pulse into the reflected and the
// transmitted pulses of the exact solution, and a dashpot at an end reflects (Z - B)/(Z + B) of the pulse.
type Line struct {
	K     float64   // the time step
	X     []float64 // the positions of the nodes
	Z     []float64 // the impedance of each spring, len(X) - 1
	B     []float64 // the dashpot at each node
	Fixed []bool
}

// Piece is a part of a Line: its mass per length and its number of cells.
type Piece struct {
	Mu    float64
	Cells int
}

// NewLine joins the pieces under the tension T with the time step k, from x = 0.
func NewLine(T, k float64, pieces []Piece) Line {
	l := Line{K: k, X: []float64{0}}
	for _, p := range pieces {
		z, h := math.Sqrt(T*p.Mu), math.Sqrt(T/p.Mu)*k
		x0 := l.X[len(l.X)-1]
		for i := 1; i <= p.Cells; i++ {
			l.Z = append(l.Z, z)
			l.X = append(l.X, x0+float64(i)*h)
		}
	}
	l.B = make([]float64, len(l.X))
	l.Fixed = make([]bool, len(l.X))
	return l
}

func (l Line) sides(j int) (zl, zr float64) {
	if j > 0 {
		zl = l.Z[j-1]
	}
	if j < len(l.Z) {
		zr = l.Z[j]
	}
	return zl, zr
}

// Step returns the next level from the levels prev and cur, and the energy taken by the dashpots in the step.
func (l Line) Step(prev, cur []float64) ([]float64, float64) {
	next := make([]float64, len(cur))
	lost := 0.0
	for j := range cur {
		if l.Fixed[j] {
			continue
		}
		zl, zr := l.sides(j)
		s := 0.0
		if j > 0 {
			s += zl * cur[j-1]
		}
		if j < len(l.Z) {
			s += zr * cur[j+1]
		}
		b := l.B[j]
		next[j] = (2*s + (b-zl-zr)*prev[j]) / (zl + zr + b)
		if b > 0 {
			v := (next[j] - prev[j]) / (2 * l.K)
			lost += b * v * v * l.K
		}
	}
	return next, lost
}

// Energy is the energy of the scheme between the levels a (time n) and b (time n + 1) on the nodes from j0 to j1
// and the springs between them:
//
//	E = sum_j (m_j/2) ((b_j - a_j)/k)^2 + sum_j (Z_j/(2k)) (b_{j+1} - b_j)(a_{j+1} - a_j).
//
// On the whole line, E plus the energy taken by the dashpots stays constant to round-off.
func (l Line) Energy(a, b []float64, j0, j1 int) (kin, pot float64) {
	k := l.K
	for j := j0; j <= j1; j++ {
		zl, zr := l.sides(j)
		v := (b[j] - a[j]) / k
		kin += k * (zl + zr) / 4 * v * v
	}
	for j := j0; j < j1; j++ {
		pot += l.Z[j] / (2 * k) * (b[j+1] - b[j]) * (a[j+1] - a[j])
	}
	return kin, pot
}

// Reflect is the reflection coefficient (Z1 - Z2)/(Z1 + Z2) at a join from the impedance Z1 to Z2, and Transmit the
// transmission coefficient 2 Z1/(Z1 + Z2).
func Reflect(z1, z2 float64) float64  { return (z1 - z2) / (z1 + z2) }
func Transmit(z1, z2 float64) float64 { return 2 * z1 / (z1 + z2) }

// Layer is the size of the reflection of a harmonic wave from a layer of impedance z2 between z1 and z3, with the
// phase delta = 2 pi d/lambda2 across the layer: abs((r12 + r23 e^{2 i delta})/(1 + r12 r23 e^{2 i delta})).
func Layer(z1, z2, z3, delta float64) float64 {
	r12, r23 := Reflect(z1, z2), Reflect(z2, z3)
	c, s := math.Cos(2*delta), math.Sin(2*delta)
	nr, ni := r12+r23*c, r23*s
	dr, di := 1+r12*r23*c, r12*r23*s
	return math.Sqrt((nr*nr + ni*ni) / (dr*dr + di*di))
}

// Gauss is a pulse of height 1 and width w (in cells) at x0.
func Gauss(x0, w float64) func(float64) float64 {
	return func(x float64) float64 { d := (x - x0) / w; return math.Exp(-d * d / 2) }
}

// Burst is a tone of the period p (in cells) with a raised-cosine rise of ramp cells at each end and a flat part of
// flat cells, from the cell a.
func Burst(a, p, ramp, flat float64) func(float64) float64 {
	return func(x float64) float64 {
		u := x - a
		if u <= 0 || u >= 2*ramp+flat {
			return 0
		}
		e := 1.0
		if u < ramp {
			e = (1 - math.Cos(math.Pi*u/ramp)) / 2
		} else if u > ramp+flat {
			e = (1 - math.Cos(math.Pi*(2*ramp+flat-u)/ramp)) / 2
		}
		return e * math.Sin(2*math.Pi*u/p)
	}
}

// Amplitude is the size of the sine wave of the period p cells in y[j0:j0+m p], by projection on the cosine and the
// sine.
func Amplitude(y []float64, j0, p, m int) float64 {
	c, s := 0.0, 0.0
	n := m * p
	for j := j0; j < j0+n; j++ {
		ph := 2 * math.Pi * float64(j) / float64(p)
		c += y[j] * math.Cos(ph)
		s += y[j] * math.Sin(ph)
	}
	return 2 / float64(n) * math.Hypot(c, s)
}

// Start returns the levels at the times 0 and k of a shape f (a function of the node index) that moves to the right
// by one cell in each step.
func Start(n int, f func(float64) float64) (y0, y1 []float64) {
	y0, y1 = make([]float64, n), make([]float64, n)
	for j := range y0 {
		y0[j] = f(float64(j))
		y1[j] = f(float64(j - 1))
	}
	return y0, y1
}

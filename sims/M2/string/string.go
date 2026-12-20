package main

import "math"

// End is the condition at one end of the string.
type End int

const (
	Fixed End = iota // y = 0
	Free             // no vertical force: dy/dx = 0
)

func (e End) String() string {
	if e == Free {
		return "free"
	}
	return "fixed"
}

// String is a uniform string of length L with the wave speed C, on a grid of N cells, stepped by the leapfrog scheme
//
//	y_j^{n+1} = 2 y_j^n - y_j^{n-1} + r^2 (y_{j+1}^n - 2 y_j^n + y_{j-1}^n),
//
// with the Courant number r = C k/h, the cell h = L/N and the time step k. A free end has half a cell of mass and the
// force T (y_1 - y_0)/h from its one spring, so its update has 2 r^2 (y_1 - y_0).
type String struct {
	N           int
	L, C, R     float64 // length, wave speed and Courant number
	Left, Right End
}

// H is the cell L/N, and K the time step R H/C.
func (s String) H() float64 { return s.L / float64(s.N) }
func (s String) K() float64 { return s.R * s.H() / s.C }

// X is the position of node j.
func (s String) X(j int) float64 { return float64(j) * s.H() }

// lap is r^2 times the second difference at each node, with the end conditions.
func (s String) lap(y []float64, out []float64) {
	r2 := s.R * s.R
	n := s.N
	for j := 1; j < n; j++ {
		out[j] = r2 * (y[j+1] - 2*y[j] + y[j-1])
	}
	out[0], out[n] = 0, 0
	if s.Left == Free {
		out[0] = 2 * r2 * (y[1] - y[0])
	}
	if s.Right == Free {
		out[n] = 2 * r2 * (y[n-1] - y[n])
	}
}

// Step returns the next level from the levels prev and cur.
func (s String) Step(prev, cur []float64) []float64 {
	next := make([]float64, len(cur))
	s.lap(cur, next)
	for j := range next {
		next[j] += 2*cur[j] - prev[j]
	}
	s.clamp(next)
	return next
}

func (s String) clamp(y []float64) {
	if s.Left == Fixed {
		y[0] = 0
	}
	if s.Right == Fixed {
		y[s.N] = 0
	}
}

// Start returns the first level from the shape y0 and the velocity v0 by the Taylor step
// y^1 = y^0 + k v0 + (1/2) r^2 (second difference of y^0). With v0 = 0 and r = 1 it is exact.
func (s String) Start(y0, v0 []float64) []float64 {
	y1 := make([]float64, len(y0))
	s.lap(y0, y1)
	for j := range y1 {
		y1[j] = y0[j] + s.K()*v0[j] + y1[j]/2
	}
	s.clamp(y1)
	return y1
}

// Energy is the energy of the scheme between the levels a (time n) and b (time n + 1), per unit tension and
// with mu = T/C^2:
//
//	E = sum_j w_j (mu/2) ((b_j - a_j)/k)^2 h + sum_j (T/2) (b_{j+1} - b_j)(a_{j+1} - a_j)/h,
//
// with w = 1/2 at a free end. The scheme keeps it to round-off when R <= 1. It returns the kinetic and the potential
// parts, with T = 1.
func (s String) Energy(a, b []float64) (kin, pot float64) {
	h, k := s.H(), s.K()
	mu := 1 / (s.C * s.C)
	for j := 0; j <= s.N; j++ {
		w := 1.0
		if j == 0 || j == s.N {
			w = 0.5
		}
		v := (b[j] - a[j]) / k
		kin += w * mu / 2 * v * v * h
	}
	for j := 0; j < s.N; j++ {
		pot += (b[j+1] - b[j]) * (a[j+1] - a[j]) / (2 * h)
	}
	return kin, pot
}

// Extend gives the value at any x of the shape f on [0, L] continued past the ends: as an odd function about a fixed
// end and as an even function about a free end, with the period 2L (both ends alike) or 4L (one of each). With
// this F, (F(x - C t) + F(x + C t))/2 solves the wave equation with the end conditions for a start at rest.
func Extend(f func(float64) float64, L float64, left, right End) func(float64) float64 {
	return func(x float64) float64 {
		sign := 1.0
		for x < 0 || x > L {
			if x < 0 {
				x = -x
				if left == Fixed {
					sign = -sign
				}
			} else {
				x = 2*L - x
				if right == Fixed {
					sign = -sign
				}
			}
		}
		return sign * f(x)
	}
}

// Gauss is a pulse of height 1 and width w at x0.
func Gauss(x0, w float64) func(float64) float64 {
	return func(x float64) float64 { d := (x - x0) / w; return math.Exp(-d * d / 2) }
}

// Pluck is the triangle of height a with its corner at p on [0, L].
func Pluck(a, p, L float64) func(float64) float64 {
	return func(x float64) float64 {
		if x <= p {
			return a * x / p
		}
		return a * (L - x) / (L - p)
	}
}

// PluckCoef is the coefficient b_n of sin(n pi x/L) in the triangle of height a at p:
// 2 a L^2 sin(n pi p/L)/(n^2 pi^2 p (L - p)).
func PluckCoef(n int, a, p, L float64) float64 {
	fn := float64(n)
	return 2 * a * L * L * math.Sin(fn*math.Pi*p/L) / (fn * fn * math.Pi * math.Pi * p * (L - p))
}

// ModeOmega is the angular frequency of mode n of the scheme with fixed ends:
// (2/k) asin(r sin(n pi/(2N))). It is n pi C/L when r = 1.
func (s String) ModeOmega(n int) float64 {
	return 2 / s.K() * math.Asin(s.R*math.Sin(float64(n)*math.Pi/(2*float64(s.N))))
}

// Growth is the factor by which the mode n with fixed ends grows in each step when r sin(n pi/(2N)) > 1:
// |a| + sqrt(a^2 - 1) with a = 1 - 2 r^2 sin^2(n pi/(2N)). It is 1 when the mode does not grow.
func (s String) Growth(n int) float64 {
	q := s.R * math.Sin(float64(n)*math.Pi/(2*float64(s.N)))
	a := 1 - 2*q*q
	if a >= -1 {
		return 1
	}
	return -a + math.Sqrt(a*a-1)
}

// Sample gives f at the nodes.
func (s String) Sample(f func(float64) float64) []float64 {
	y := make([]float64, s.N+1)
	for j := range y {
		y[j] = f(s.X(j))
	}
	return y
}

// ModeEnergy is the energy of mode n in the shape y at rest, with fixed ends and T = 1: (L/4) (n pi/L)^2 b_n^2,
// with b_n = (2/L) times the integral of y sin(n pi x/L) by the trapezoid rule.
func (s String) ModeEnergy(y []float64, n int) float64 {
	b := 0.0
	for j := 1; j < s.N; j++ {
		b += y[j] * math.Sin(float64(n)*math.Pi*s.X(j)/s.L)
	}
	b *= 2 * s.H() / s.L
	kn := float64(n) * math.Pi / s.L
	return s.L / 4 * kn * kn * b * b
}

// StaticEnergy is the energy (T/2) times the integral of (dy/dx)^2 of the shape y at rest, with T = 1. It is exact
// for a shape that is straight between the nodes.
func (s String) StaticEnergy(y []float64) float64 {
	e := 0.0
	for j := 0; j < s.N; j++ {
		d := y[j+1] - y[j]
		e += d * d
	}
	return e / (2 * s.H())
}

// Travel is the exact motion of the shape f that moves to the right at the speed C at t = 0, with the ends left and
// right: (Y(x - C t) + Y(x + C t))/2 - (E(x + C t) - E(x - C t))/2, where Y is f continued past the ends as Extend
// does and E is f continued with the other parity at each end (the velocity -C f' continued, then integrated).
// Away from the ends it is f(x - C t).
func Travel(f func(float64) float64, L, C float64, left, right End) func(x, t float64) float64 {
	y := Extend(f, L, left, right)
	e := Extend(f, L, 1-left, 1-right)
	return func(x, t float64) float64 {
		return (y(x-C*t)+y(x+C*t))/2 - (e(x+C*t)-e(x-C*t))/2
	}
}

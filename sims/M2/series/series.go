package main

import "math"

// The shapes are on the string 0 <= x <= 1 with fixed ends, and each is the sine series
// f(x) = sum_n b_n sin(n pi x), with b_n = 2 times the integral of f(x) sin(n pi x) from 0 to 1.

// Square is the square wave: 1 on 0 < x < 1, continued as an odd function, so it jumps by 2 at x = 0 and x = 1.
func Square(x float64) float64 {
	if x <= 0 || x >= 1 {
		return 0
	}
	return 1
}

// SquareCoef is b_n of the square wave: 4/(n pi) for odd n and 0 for even n.
func SquareCoef(n int) float64 {
	if n%2 == 0 {
		return 0
	}
	return 4 / (float64(n) * math.Pi)
}

// Pluck is the triangle of height 1 with its corner at p.
func Pluck(p float64) func(float64) float64 {
	return func(x float64) float64 {
		if x <= 0 || x >= 1 {
			return 0
		}
		if x < p {
			return x / p
		}
		return (1 - x) / (1 - p)
	}
}

// PluckCoef is b_n of the pluck at p: 2 sin(n pi p)/(n^2 pi^2 p (1 - p)).
func PluckCoef(p float64) func(int) float64 {
	return func(n int) float64 {
		k := float64(n) * math.Pi
		return 2 * math.Sin(k*p) / (k * k * p * (1 - p))
	}
}

// StrikeCoef is the sine coefficient of the velocity of a string at rest struck by a flat hammer of width w at p,
// which gives the speed 1 to 0 < abs(x - p) < w/2: (4/(n pi)) sin(n pi p) sin(n pi w/2).
func StrikeCoef(p, w float64) func(int) float64 {
	return func(n int) float64 {
		k := float64(n) * math.Pi
		return 4 / k * math.Sin(k*p) * math.Sin(k*w/2)
	}
}

// Partial is the partial sum of the series with the coefficients b up to the harmonic n, at x.
func Partial(b func(int) float64, n int, x float64) float64 {
	s := 0.0
	for m := 1; m <= n; m++ {
		if c := b(m); c != 0 {
			s += c * math.Sin(float64(m)*math.Pi*x)
		}
	}
	return s
}

// GibbsPeak is the first maximum of the partial sum of the square wave up to the odd harmonic n. The derivative of
// the partial sum is 2 sin((n + 1) pi x)/sin(pi x), so the maximum is at x = 1/(n + 1). It returns x and the value.
func GibbsPeak(n int) (x, y float64) {
	x = 1 / float64(n+1)
	return x, Partial(SquareCoef, n, x)
}

// Si is the sine integral, the integral of sin(t)/t from 0 to x, by its power series.
func Si(x float64) float64 {
	s, term := 0.0, x
	for k := 0; k < 60; k++ {
		s += term / float64(2*k+1)
		term *= -x * x / float64((2*k+2)*(2*k+3))
	}
	return s
}

// GibbsLimit is the limit of the overshoot as a fraction of the jump: (2 Si(pi)/pi - 1)/2 = 0.0894899.
func GibbsLimit() float64 { return (2*Si(math.Pi)/math.Pi - 1) / 2 }

// SumSquares is the sum of b_n^2 for n from 1 to N. By Parseval's identity it tends to 2 times the integral of f^2.
func SumSquares(b func(int) float64, n int) float64 {
	s := 0.0
	for m := 1; m <= n; m++ {
		c := b(m)
		s += c * c
	}
	return s
}

// RMSError is the root mean square of f minus its partial sum up to the harmonic n, on 0 < x < 1, by the midpoint
// rule with m points.
func RMSError(f func(float64) float64, b func(int) float64, n, m int) float64 {
	s := 0.0
	for i := 0; i < m; i++ {
		x := (float64(i) + 0.5) / float64(m)
		d := f(x) - Partial(b, n, x)
		s += d * d
	}
	return math.Sqrt(s / float64(m))
}

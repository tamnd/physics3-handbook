// Package spline builds curves through tabulated points: the interpolating polynomial in the form of Lagrange,
// equally spaced and Chebyshev nodes, and the natural cubic spline with its first derivative.
// It is the code of the second half of F5 Chapter 4.
package spline

import (
	"math"
	"sort"
)

// region lagrange

// Lagrange returns the value at x of the polynomial of degree n-1 through the
// n points (xs[i], ys[i]). The nodes xs must be distinct.
func Lagrange(xs, ys []float64, x float64) float64 {
	s := 0.0
	for i := range xs {
		l := 1.0 // the basis polynomial of node i, 1 at xs[i] and 0 at the others
		for j := range xs {
			if j != i {
				l *= (x - xs[j]) / (xs[i] - xs[j])
			}
		}
		s += ys[i] * l
	}
	return s
}

// endregion

// region nodes

// Equal returns n equally spaced nodes from a to b, both ends included.
func Equal(a, b float64, n int) []float64 {
	xs := make([]float64, n)
	for k := range xs {
		xs[k] = a + (b-a)*float64(k)/float64(n-1)
	}
	return xs
}

// Chebyshev returns the n Chebyshev nodes on [a, b] in increasing order. They
// are the projections onto the axis of n equally spaced points on a half
// circle, and they crowd towards the ends.
func Chebyshev(a, b float64, n int) []float64 {
	xs := make([]float64, n)
	for k := range xs {
		c := math.Cos(math.Pi * float64(2*(n-1-k)+1) / float64(2*n))
		xs[k] = (a+b)/2 + (b-a)/2*c
	}
	return xs
}

// endregion

// region natural

// Spline is a natural cubic spline: a cubic on each interval between nodes,
// with continuous first and second derivatives, and a second derivative of 0
// at both ends.
type Spline struct {
	x, y, m []float64 // the nodes, the values and the second derivatives there
}

// Natural builds the natural cubic spline through the points (x[i], y[i]).
// The nodes x must increase, and there must be at least two.
func Natural(x, y []float64) *Spline {
	n := len(x) - 1
	m := make([]float64, n+1)
	// Row i of the system, for i = 1 to n-1, is
	// h[i-1] m[i-1] + 2(h[i-1] + h[i]) m[i] + h[i] m[i+1] = 6(d[i] - d[i-1]),
	// with h[i] = x[i+1] - x[i] and d[i] = (y[i+1] - y[i])/h[i], and m[0] = m[n] = 0.
	// Elimination down the diagonal, then back substitution.
	diag := make([]float64, n+1)
	rhs := make([]float64, n+1)
	for i := 1; i < n; i++ {
		hl, hr := x[i]-x[i-1], x[i+1]-x[i]
		diag[i] = 2 * (hl + hr)
		rhs[i] = 6 * ((y[i+1]-y[i])/hr - (y[i]-y[i-1])/hl)
		if i > 1 {
			w := hl / diag[i-1]
			diag[i] -= w * hl
			rhs[i] -= w * rhs[i-1]
		}
	}
	for i := n - 1; i >= 1; i-- {
		m[i] = (rhs[i] - (x[i+1]-x[i])*m[i+1]) / diag[i]
	}
	return &Spline{x, y, m}
}

// piece returns the index k of the interval [x[k], x[k+1]] that holds t, its
// length h and the weights A = (x[k+1] - t)/h and B = (t - x[k])/h.
func (s *Spline) piece(t float64) (k int, h, a, b float64) {
	k = sort.SearchFloat64s(s.x, t) - 1
	k = max(0, min(k, len(s.x)-2))
	h = s.x[k+1] - s.x[k]
	a = (s.x[k+1] - t) / h
	return k, h, a, 1 - a
}

// At returns the value of the spline at t.
func (s *Spline) At(t float64) float64 {
	k, h, a, b := s.piece(t)
	return a*s.y[k] + b*s.y[k+1] + ((a*a*a-a)*s.m[k]+(b*b*b-b)*s.m[k+1])*h*h/6
}

// Slope returns the first derivative of the spline at t.
func (s *Spline) Slope(t float64) float64 {
	k, h, a, b := s.piece(t)
	return (s.y[k+1]-s.y[k])/h - (3*a*a-1)*h*s.m[k]/6 + (3*b*b-1)*h*s.m[k+1]/6
}

// endregion

// region weights

// SlopeWeights returns the weights w for which Slope(t) is the sum of w[i] y[i],
// for every natural spline on the nodes x. A spline is linear in its values, so
// w[i] is the slope at t of the spline through 1 at node i and 0 at the others.
func SlopeWeights(x []float64, t float64) []float64 {
	w := make([]float64, len(x))
	e := make([]float64, len(x))
	for i := range x {
		e[i] = 1
		w[i] = Natural(x, e).Slope(t)
		e[i] = 0
	}
	return w
}

// endregion

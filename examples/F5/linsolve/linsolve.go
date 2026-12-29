// Package linsolve solves linear systems for F5 Chapter 8: Gaussian elimination with and without row exchanges,
// the LU factors for many right sides, the tridiagonal solver, norms and the condition number, and the DC model of
// a power grid.
package linsolve

import (
	"errors"
	"math"
	"math/cmplx"
)

// ErrSingular is returned when a pivot is exactly zero, so that elimination cannot go on.
var ErrSingular = errors.New("linsolve: zero pivot, the matrix is singular")

func clone(a [][]float64) [][]float64 {
	m := make([][]float64, len(a))
	for i := range a {
		m[i] = append([]float64(nil), a[i]...)
	}
	return m
}

// region elim
// Solve returns the solution of A x = b by Gaussian elimination with partial pivoting. A and b are not changed.
func Solve(a [][]float64, b []float64) ([]float64, error) {
	return eliminate(a, b, true)
}

// SolveNoPivot does the same without row exchanges: it fails at a zero pivot and goes on through a tiny one.
func SolveNoPivot(a [][]float64, b []float64) ([]float64, error) {
	return eliminate(a, b, false)
}

func eliminate(a [][]float64, b []float64, pivot bool) ([]float64, error) {
	n := len(b)
	m, x := clone(a), append([]float64(nil), b...)
	for k := 0; k < n; k++ {
		if pivot { // bring up the row with the largest |m[i][k]| on or below the diagonal
			p := k
			for i := k + 1; i < n; i++ {
				if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
					p = i
				}
			}
			m[k], m[p] = m[p], m[k]
			x[k], x[p] = x[p], x[k]
		}
		if m[k][k] == 0 {
			return nil, ErrSingular
		}
		for i := k + 1; i < n; i++ { // subtract l times row k from row i
			l := m[i][k] / m[k][k]
			for j := k; j < n; j++ {
				m[i][j] -= l * m[k][j]
			}
			x[i] -= l * x[k]
		}
	}
	for i := n - 1; i >= 0; i-- { // back substitution
		s := x[i]
		for j := i + 1; j < n; j++ {
			s -= m[i][j] * x[j]
		}
		x[i] = s / m[i][i]
	}
	return x, nil
}

// endregion

// region lu
// LU holds the factors of P A = L U in one matrix: U on and above the diagonal, and below it the multipliers l of
// L, whose diagonal is 1. Row i of P A is row Perm[i] of A.
type LU struct {
	M    [][]float64
	Perm []int
}

// Factor does the elimination of Solve once, with partial pivoting, and keeps the multipliers.
func Factor(a [][]float64) (*LU, error) {
	n := len(a)
	m, perm := clone(a), make([]int, n)
	for i := range perm {
		perm[i] = i
	}
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
				p = i
			}
		}
		m[k], m[p] = m[p], m[k]
		perm[k], perm[p] = perm[p], perm[k]
		if m[k][k] == 0 {
			return nil, ErrSingular
		}
		for i := k + 1; i < n; i++ {
			m[i][k] /= m[k][k]
			for j := k + 1; j < n; j++ {
				m[i][j] -= m[i][k] * m[k][j]
			}
		}
	}
	return &LU{m, perm}, nil
}

// Solve solves A x = b with the factors: L y = P b forward, then U x = y backward. It costs about 2N² operations.
func (f *LU) Solve(b []float64) []float64 {
	n := len(b)
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		s := b[f.Perm[i]]
		for j := 0; j < i; j++ {
			s -= f.M[i][j] * x[j]
		}
		x[i] = s
	}
	for i := n - 1; i >= 0; i-- {
		s := x[i]
		for j := i + 1; j < n; j++ {
			s -= f.M[i][j] * x[j]
		}
		x[i] = s / f.M[i][i]
	}
	return x
}

// endregion

// region tridiag
// Tridiag solves lo[i] x[i-1] + di[i] x[i] + up[i] x[i+1] = r[i] for i = 0, ..., n-1 (lo[0] and up[n-1] are not
// used) in about 8n operations. It eliminates without row exchanges, which is safe when each |di[i]| is at least
// |lo[i]| + |up[i]|, as for a ladder of resistors.
func Tridiag(lo, di, up, r []float64) []float64 {
	n := len(di)
	c, d := make([]float64, n), make([]float64, n)
	c[0], d[0] = up[0]/di[0], r[0]/di[0]
	for i := 1; i < n; i++ {
		w := di[i] - lo[i]*c[i-1]
		if i < n-1 {
			c[i] = up[i] / w
		}
		d[i] = (r[i] - lo[i]*d[i-1]) / w
	}
	x := make([]float64, n)
	x[n-1] = d[n-1]
	for i := n - 2; i >= 0; i-- {
		x[i] = d[i] - c[i]*x[i+1]
	}
	return x
}

// endregion

// region cond
// NormInf is the largest |x[i]|.
func NormInf(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s = math.Max(s, math.Abs(v))
	}
	return s
}

// MatNormInf is the largest sum of |a[i][j]| along a row, the norm that goes with NormInf.
func MatNormInf(a [][]float64) float64 {
	s := 0.0
	for _, row := range a {
		r := 0.0
		for _, v := range row {
			r += math.Abs(v)
		}
		s = math.Max(s, r)
	}
	return s
}

// Cond returns the condition number ||A|| ||A⁻¹|| in the norm MatNormInf. It finds the inverse column by column
// from the LU factors, which costs about three times as much as the factors; libraries estimate it more cheaply.
func Cond(a [][]float64) (float64, error) {
	f, err := Factor(a)
	if err != nil {
		return math.Inf(1), err
	}
	n := len(a)
	inv := make([][]float64, n)
	for i := range inv {
		inv[i] = make([]float64, n)
	}
	e := make([]float64, n)
	for j := 0; j < n; j++ {
		e[j] = 1
		col := f.Solve(e)
		e[j] = 0
		for i := 0; i < n; i++ {
			inv[i][j] = col[i]
		}
	}
	return MatNormInf(a) * MatNormInf(inv), nil
}

// Hilbert returns the n×n Hilbert matrix, h[i][j] = 1/(i + j + 1) counting from 0.
func Hilbert(n int) [][]float64 {
	h := make([][]float64, n)
	for i := range h {
		h[i] = make([]float64, n)
		for j := range h[i] {
			h[i][j] = 1 / float64(i+j+1)
		}
	}
	return h
}

// endregion

// MatVec returns A x.
func MatVec(a [][]float64, x []float64) []float64 {
	y := make([]float64, len(a))
	for i, row := range a {
		for j, v := range row {
			y[i] += v * x[j]
		}
	}
	return y
}

// region grid
// Branch is a line or a transformer of a grid between the buses From and To (counted from 0), with the resistance
// R, the reactance X and the charging B in per-unit, and the ratio Tap of a transformer (1 for a line).
type Branch struct {
	From, To int
	R, X, B  float64
	Tap      float64
}

// DCMatrix returns the matrix of the DC model of a grid of n buses: the power that leaves bus i is
// sum over j of B[i][j] theta[j], with 1/(X Tap) for each branch, as in MATPOWER. Each row sums to 0.
func DCMatrix(n int, br []Branch) [][]float64 {
	b := make([][]float64, n)
	for i := range b {
		b[i] = make([]float64, n)
	}
	for _, e := range br {
		y := 1 / (e.X * e.Tap)
		b[e.From][e.From] += y
		b[e.To][e.To] += y
		b[e.From][e.To] -= y
		b[e.To][e.From] -= y
	}
	return b
}

// DCFlow is the power from From to To in the DC model, for the angles theta in radians.
func DCFlow(e Branch, theta []float64) float64 {
	return (theta[e.From] - theta[e.To]) / (e.X * e.Tap)
}

// ACFlow is the real power that enters the branch at From, for the voltages v (size) and theta (angle in radians)
// of a solved AC power flow, with the pi model of MATPOWER for lines and transformers.
func ACFlow(e Branch, v, theta []float64) float64 {
	vf := cmplx.Rect(v[e.From], theta[e.From])
	vt := cmplx.Rect(v[e.To], theta[e.To])
	y := 1 / complex(e.R, e.X)
	i := (y+complex(0, e.B/2))/complex(e.Tap*e.Tap, 0)*vf - y/complex(e.Tap, 0)*vt
	return real(vf * cmplx.Conj(i))
}

// endregion

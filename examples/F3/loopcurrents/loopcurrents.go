// Package loopcurrents solves the loop equations of a resistor network, an
// example of F3 Chapter 10 (sec:mtx-elimination and the problem
// exr:mtx-go-solver). Solve does Gaussian elimination with the choice of the
// largest pivot in each column, and back substitution; Residual puts the
// answer back into the system.
package loopcurrents

import (
	"errors"
	"math"
)

// ErrSingular reports a system with no single answer: a pivot is zero.
var ErrSingular = errors.New("loopcurrents: the matrix is singular")

// Solve returns the solution x of A x = b for a square matrix A, given by
// its rows. It does not change A or b.
func Solve(A [][]float64, b []float64) ([]float64, error) {
	n := len(b)
	m := make([][]float64, n)
	for i := range m {
		m[i] = append(append([]float64{}, A[i]...), b[i])
	}
	// region solve
	for k := 0; k < n; k++ {
		p := k // the row with the largest entry in column k
		for i := k + 1; i < n; i++ {
			if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
				p = i
			}
		}
		if m[p][k] == 0 {
			return nil, ErrSingular
		}
		m[k], m[p] = m[p], m[k]
		for i := k + 1; i < n; i++ { // clear column k below the pivot
			f := m[i][k] / m[k][k]
			for j := k; j <= n; j++ {
				m[i][j] -= f * m[k][j]
			}
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- { // back substitution, from the last row up
		s := m[i][n]
		for j := i + 1; j < n; j++ {
			s -= m[i][j] * x[j]
		}
		x[i] = s / m[i][i]
	}
	// endregion
	return x, nil
}

// Residual returns b - A x: zero for an exact answer, and the size of the
// rounding errors for an answer from Solve.
func Residual(A [][]float64, b, x []float64) []float64 {
	r := make([]float64, len(b))
	for i, row := range A {
		r[i] = b[i]
		for j, a := range row {
			r[i] -= a * x[j]
		}
	}
	return r
}

// Opening returns the matrix and the data of the five-loop network of
// fig:mtx-opening, with the resistances in kΩ and the voltage in V, so that
// the loop currents come out in mA.
func Opening() ([][]float64, []float64) {
	A := [][]float64{
		{6.7, -1.0, 0, -4.7, 0},
		{-1.0, 5.4, -2.2, 0, 0},
		{0, -2.2, 10.5, -6.8, -1.5},
		{-4.7, 0, -6.8, 14.8, -3.3},
		{0, 0, -1.5, -3.3, 4.8},
	}
	return A, []float64{0, 0, 0, 0, 9.0}
}

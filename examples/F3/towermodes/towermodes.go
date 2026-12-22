// Package towermodes finds the modes of a tower of equal floors, an example
// of F3 Chapter 11 (the problem exr:eig-go-tower). A tower of n floors of
// mass m on storeys of stiffness k has the stiffness matrix k K, where K has
// 2 on the diagonal (1 for the top floor) and -1 next to it. The squares of
// the angular frequencies are the eigenvalues of K times k/m. The package
// finds them by the rotations of Jacobi, which turn the matrix one plane at a
// time until it is diagonal.
package towermodes

import (
	"math"
	"sort"
)

// Tower returns the n by n matrix K of a tower of n equal floors, fixed to
// the ground below floor 1 and free above floor n.
func Tower(n int) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = 2
		if i > 0 {
			a[i][i-1] = -1
		}
		if i < n-1 {
			a[i][i+1] = -1
		}
	}
	a[n-1][n-1] = 1
	return a
}

// Jacobi returns the eigenvalues of the symmetric matrix a, smallest first,
// and the eigenvectors as the columns of v. It does not change a. It sweeps
// over the entries off the diagonal and sets each to zero with one plane
// rotation, until the largest of them is below tol times the size of a.
func Jacobi(a [][]float64, tol float64) (vals []float64, v [][]float64, sweeps int) {
	n := len(a)
	b := make([][]float64, n)
	v = make([][]float64, n)
	var size float64
	for i := range a {
		b[i] = append([]float64(nil), a[i]...)
		v[i] = make([]float64, n)
		v[i][i] = 1
		for _, x := range a[i] {
			size = math.Max(size, math.Abs(x))
		}
	}
	for sweeps = 0; sweeps < 100; sweeps++ {
		var off float64
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off = math.Max(off, math.Abs(b[p][q]))
			}
		}
		if off <= tol*size {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if b[p][q] == 0 {
					continue
				}
				// region rotate
				// The angle that sets b[p][q] to zero: tan 2t = 2 b_pq / (b_qq - b_pp).
				t := 0.5 * math.Atan2(2*b[p][q], b[q][q]-b[p][p])
				c, s := math.Cos(t), math.Sin(t)
				for k := 0; k < n; k++ { // the columns p and q
					bp, bq := b[k][p], b[k][q]
					b[k][p], b[k][q] = c*bp-s*bq, s*bp+c*bq
				}
				for k := 0; k < n; k++ { // the rows p and q
					bp, bq := b[p][k], b[q][k]
					b[p][k], b[q][k] = c*bp-s*bq, s*bp+c*bq
				}
				for k := 0; k < n; k++ {
					vp, vq := v[k][p], v[k][q]
					v[k][p], v[k][q] = c*vp-s*vq, s*vp+c*vq
				}
				// endregion
			}
		}
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(i, j int) bool { return b[idx[i]][idx[i]] < b[idx[j]][idx[j]] })
	vals = make([]float64, n)
	w := make([][]float64, n)
	for k := range w {
		w[k] = make([]float64, n)
	}
	for j, i := range idx {
		vals[j] = b[i][i]
		for k := 0; k < n; k++ {
			w[k][j] = v[k][i]
		}
	}
	return vals, w, sweeps
}

// Frequencies returns the mode frequencies in hertz, lowest first, of a
// tower of n floors of mass m (kg) on storeys of stiffness k (N/m).
func Frequencies(n int, m, k float64) []float64 {
	vals, _, _ := Jacobi(Tower(n), 1e-14)
	f := make([]float64, n)
	for i, l := range vals {
		f[i] = math.Sqrt(l*k/m) / (2 * math.Pi)
	}
	return f
}

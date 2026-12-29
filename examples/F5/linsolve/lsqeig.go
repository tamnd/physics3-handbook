package linsolve

import "math"

// region normal
// NormalEquations returns the c that makes |A c - y| smallest by solving the normal equations Aᵀ A c = Aᵀ y with
// Solve. It also returns Aᵀ A, whose condition number is about the square of that of A.
func NormalEquations(a [][]float64, y []float64) ([]float64, [][]float64, error) {
	n := len(a[0])
	g, h := make([][]float64, n), make([]float64, n)
	for j := range g {
		g[j] = make([]float64, n)
		for k := range g[j] {
			for i := range a {
				g[j][k] += a[i][j] * a[i][k]
			}
		}
		for i := range a {
			h[j] += a[i][j] * y[i]
		}
	}
	c, err := Solve(g, h)
	return c, g, err
}

// endregion

// region qr
// QRSolve returns the c that makes |A c - y| smallest, for A with more rows than columns, by Householder
// reflections. Reflection k sends column k, from row k down, to a multiple of the unit vector, and keeps every
// length. After all of them, A has become R, square and upper triangular above rows of zeros, and y has become
// Qᵀ y. QRSolve then solves R c = (Qᵀ y)[:n] backward, and returns R as well.
func QRSolve(a [][]float64, y []float64) ([]float64, [][]float64, error) {
	m, n := len(a), len(a[0])
	r, b := clone(a), append([]float64(nil), y...)
	v := make([]float64, m)
	for k := 0; k < n; k++ {
		s := 0.0
		for i := k; i < m; i++ {
			s += r[i][k] * r[i][k]
		}
		if s == 0 {
			return nil, nil, ErrSingular
		}
		alpha := -math.Copysign(math.Sqrt(s), r[k][k]) // the sign that avoids a cancellation in v[k]
		for i := k; i < m; i++ {
			v[i] = r[i][k]
		}
		v[k] -= alpha
		vv := s - r[k][k]*r[k][k] + v[k]*v[k]
		reflect := func(col func(i int) *float64) { // x -> x - 2 v (v·x)/(v·v), rows k to m-1
			d := 0.0
			for i := k; i < m; i++ {
				d += v[i] * *col(i)
			}
			d *= 2 / vv
			for i := k; i < m; i++ {
				*col(i) -= d * v[i]
			}
		}
		for j := k; j < n; j++ {
			reflect(func(i int) *float64 { return &r[i][j] })
		}
		reflect(func(i int) *float64 { return &b[i] })
	}
	c := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := b[i]
		for j := i + 1; j < n; j++ {
			s -= r[i][j] * c[j]
		}
		c[i] = s / r[i][i]
	}
	return c, r[:n], nil
}

// endregion

// region power
// Power applies the symmetric matrix A to x again and again, and scales x to length 1 after each step. Its
// estimate of the eigenvalue of largest size is the Rayleigh quotient xᵀ A x. It stops when two estimates in a
// row agree to tol in relative size, or after max steps, and returns the estimate, x and the number of steps.
func Power(a [][]float64, x []float64, tol float64, max int) (float64, []float64, int) {
	x = unit(x)
	lam := math.Inf(1)
	for k := 1; k <= max; k++ {
		y := MatVec(a, x)
		est := dot(x, y)
		x = unit(y)
		if math.Abs(est-lam) <= tol*math.Abs(est) {
			return est, x, k
		}
		lam = est
	}
	return lam, x, max
}

// InverseIter does the same with (A - shift I)⁻¹, from one LU factoring and one solve per step. It finds the
// eigenvalue of A nearest to the shift, and its vector.
func InverseIter(a [][]float64, shift float64, x []float64, tol float64, max int) (float64, []float64, int, error) {
	s := clone(a)
	for i := range s {
		s[i][i] -= shift
	}
	f, err := Factor(s)
	if err != nil {
		return 0, nil, 0, err
	}
	x = unit(x)
	lam := math.Inf(1)
	for k := 1; k <= max; k++ {
		x = unit(f.Solve(x))
		est := dot(x, MatVec(a, x))
		if math.Abs(est-lam) <= tol*math.Abs(est) {
			return est, x, k, nil
		}
		lam = est
	}
	return lam, x, max, nil
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func unit(x []float64) []float64 {
	n := math.Sqrt(dot(x, x))
	y := make([]float64, len(x))
	for i := range x {
		y[i] = x[i] / n
	}
	return y
}

// endregion

// region jacobi
// Jacobi makes the symmetric A diagonal by plane rotations. A sweep visits every entry above the diagonal once and
// turns the plane of its row and column by the angle that sets it to zero. Jacobi stops after the first sweep that
// leaves the entries off the diagonal below tol times the size of A, in the root of the sum of squares. It returns
// the diagonal, the eigenvectors as the columns of v, and the number of sweeps.
func Jacobi(a [][]float64, tol float64) ([]float64, [][]float64, int) {
	n := len(a)
	b, v := clone(a), make([][]float64, n)
	size := 0.0
	for i := range v {
		v[i] = make([]float64, n)
		v[i][i] = 1
		for j := range b[i] {
			size += b[i][j] * b[i][j]
		}
	}
	size = math.Sqrt(size)
	sweeps := 0
	for ; sweeps < 100; sweeps++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += 2 * b[p][q] * b[p][q]
			}
		}
		if math.Sqrt(off) <= tol*size {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if b[p][q] == 0 {
					continue
				}
				// tan t solves t² + 2θ t - 1 = 0 with θ = (b_qq - b_pp)/(2 b_pq); the smaller root keeps |angle| <= 45°
				th := (b[q][q] - b[p][p]) / (2 * b[p][q])
				t := math.Copysign(1, th) / (math.Abs(th) + math.Sqrt(th*th+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ { // columns p and q
					bp, bq := b[k][p], b[k][q]
					b[k][p], b[k][q] = c*bp-s*bq, s*bp+c*bq
				}
				for k := 0; k < n; k++ { // rows p and q
					bp, bq := b[p][k], b[q][k]
					b[p][k], b[q][k] = c*bp-s*bq, s*bp+c*bq
				}
				b[p][q], b[q][p] = 0, 0
				for k := 0; k < n; k++ {
					vp, vq := v[k][p], v[k][q]
					v[k][p], v[k][q] = c*vp-s*vq, s*vp+c*vq
				}
			}
		}
	}
	d := make([]float64, n)
	for i := range d {
		d[i] = b[i][i]
	}
	return d, v, sweeps
}

// endregion

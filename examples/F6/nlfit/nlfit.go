// Package nlfit fits models that are not linear in their parameters by least squares (F6 Chapter 3). It takes
// steps of the Gauss-Newton method and of the Levenberg-Marquardt method, which damps them, and it gives the
// covariance of the fitted parameters from the curvature of the chi-square at its minimum. The derivatives of the
// model are taken by central differences, so a model is any Go function of x and the parameters.
package nlfit

import (
	"errors"
	"math"
	"math/rand/v2"
)

// region model
// Model returns the value of a model at x for the parameters p.
type Model func(x float64, p []float64) float64

// Data are readings Y at the points X with the standard uncertainties U.
// With U nil every reading has the uncertainty 1, as in the problems of
// NIST, which give no uncertainties.
type Data struct{ X, Y, U []float64 }

// Residuals returns r_i = (y_i - f(x_i)) / u_i.
func Residuals(f Model, d Data, p []float64) []float64 {
	r := make([]float64, len(d.X))
	for i, x := range d.X {
		r[i] = d.Y[i] - f(x, p)
		if d.U != nil {
			r[i] /= d.U[i]
		}
	}
	return r
}

// Chi2 returns the sum of the squared residuals.
func Chi2(f Model, d Data, p []float64) float64 {
	s := 0.0
	for _, v := range Residuals(f, d, p) {
		s += v * v
	}
	return s
}

// endregion

// region jacobian
// Jacobian returns J_ij, the derivative of the model value f(x_i) / u_i
// with respect to the parameter p_j, by central differences. The step is
// the cube root of the rounding error, 6e-6, times the size of p_j.
func Jacobian(f Model, d Data, p []float64) [][]float64 {
	J := make([][]float64, len(d.X))
	for i := range J {
		J[i] = make([]float64, len(p))
	}
	q := append([]float64(nil), p...)
	for j := range p {
		h := 6e-6 * math.Abs(p[j])
		if h == 0 {
			h = 6e-6
		}
		for i, x := range d.X {
			q[j] = p[j] + h
			up := f(x, q)
			q[j] = p[j] - h
			down := f(x, q)
			J[i][j] = (up - down) / (2 * h)
			if d.U != nil {
				J[i][j] /= d.U[i]
			}
		}
		q[j] = p[j]
	}
	return J
}

// endregion

// region step
// Step returns the step delta that solves
// (J^T J + lambda diag(J^T J)) delta = J^T r. With lambda = 0 it is the
// step of Gauss-Newton: the least-squares fit of the straight-line model
// f + J delta to the residuals r.
func Step(J [][]float64, r []float64, lambda float64) ([]float64, error) {
	m := len(J[0])
	A := make([][]float64, m)
	g := make([]float64, m)
	for a := 0; a < m; a++ {
		A[a] = make([]float64, m)
		for i := range J {
			g[a] += J[i][a] * r[i]
			for b := 0; b < m; b++ {
				A[a][b] += J[i][a] * J[i][b]
			}
		}
	}
	for a := 0; a < m; a++ {
		A[a][a] *= 1 + lambda
	}
	return Solve(A, g)
}

// endregion

// Solve solves A x = b by Gaussian elimination with partial pivoting. It
// changes neither A nor b.
func Solve(A [][]float64, b []float64) ([]float64, error) {
	m := len(b)
	M := make([][]float64, m)
	for i := range M {
		M[i] = append(append([]float64(nil), A[i]...), b[i])
	}
	for c := 0; c < m; c++ {
		k := c
		for i := c + 1; i < m; i++ {
			if math.Abs(M[i][c]) > math.Abs(M[k][c]) {
				k = i
			}
		}
		if M[k][c] == 0 || math.IsNaN(M[k][c]) {
			return nil, errors.New("nlfit: singular matrix")
		}
		M[c], M[k] = M[k], M[c]
		for i := c + 1; i < m; i++ {
			q := M[i][c] / M[c][c]
			for j := c; j <= m; j++ {
				M[i][j] -= q * M[c][j]
			}
		}
	}
	x := make([]float64, m)
	for i := m - 1; i >= 0; i-- {
		s := M[i][m]
		for j := i + 1; j < m; j++ {
			s -= M[i][j] * x[j]
		}
		x[i] = s / M[i][i]
	}
	return x, nil
}

// Result is the end of a fit: the parameters P, their chi-square, the
// number of steps taken, and the path of the parameters from the start.
// For LM, Lambdas[k] is the lambda of step k+1, and Refused counts the
// steps that were tried and refused.
type Result struct {
	P         []float64
	Chi2      float64
	Steps     int
	Converged bool
	Path      [][]float64
	Lambdas   []float64
	Refused   int
}

// small reports whether no parameter moved by more than tol times its size.
// The fits use tol = 1e-8, the square root of the rounding error of a
// float64: near a minimum the chi-square changes with the square of a
// step, so it cannot tell apart two points closer than that.
func small(delta, p []float64, tol float64) bool {
	for j := range p {
		if math.Abs(delta[j]) > tol*(math.Abs(p[j])+tol) {
			return false
		}
	}
	return true
}

// region gn
// GaussNewton takes up to max steps of Gauss-Newton from p0. Each step is
// taken whatever it does to the chi-square. The fit has converged when a
// step moves no parameter by more than 1e-8 of its size.
func GaussNewton(f Model, d Data, p0 []float64, max int) Result {
	p := append([]float64(nil), p0...)
	res := Result{Path: [][]float64{append([]float64(nil), p...)}}
	for res.Steps < max {
		delta, err := Step(Jacobian(f, d, p), Residuals(f, d, p), 0)
		if err != nil {
			break
		}
		res.Steps++
		for j := range p {
			p[j] += delta[j]
		}
		res.Path = append(res.Path, append([]float64(nil), p...))
		if small(delta, p, 1e-8) {
			res.Converged = true
			break
		}
	}
	res.P, res.Chi2 = p, Chi2(f, d, p)
	return res
}

// endregion

// region lm
// LM fits by the Levenberg-Marquardt method from p0. A step that lowers
// the chi-square is taken, and lambda falls tenfold; a step that raises
// it is refused, and lambda grows tenfold. The fit has converged when a
// step, taken or refused, would move no parameter by more than 1e-8 of
// its size. It gives up after 1000 steps taken, or when lambda passes
// 1e20 without a step that lowers the chi-square.
func LM(f Model, d Data, p0 []float64) Result {
	p := append([]float64(nil), p0...)
	lambda, chi2 := 1e-3, Chi2(f, d, p)
	res := Result{Path: [][]float64{append([]float64(nil), p...)}}
	for res.Steps < 1000 && !res.Converged && lambda < 1e20 {
		J, r := Jacobian(f, d, p), Residuals(f, d, p)
		for lambda < 1e20 {
			delta, err := Step(J, r, lambda)
			if err != nil {
				lambda *= 10
				continue
			}
			if small(delta, p, 1e-8) {
				res.Converged = true
				break
			}
			q := make([]float64, len(p))
			for j := range p {
				q[j] = p[j] + delta[j]
			}
			c := Chi2(f, d, q)
			if c >= chi2 || math.IsNaN(c) {
				lambda *= 10
				res.Refused++
				continue
			}
			p, chi2 = q, c
			res.Steps++
			res.Path = append(res.Path, append([]float64(nil), p...))
			res.Lambdas = append(res.Lambdas, lambda)
			lambda /= 10
			break
		}
	}
	res.P, res.Chi2 = p, chi2
	return res
}

// endregion

// region cov
// Covariance returns the covariance matrix of the fitted parameters,
// (J^T J)^-1, the inverse of half the curvature of the chi-square. With
// scale true it is multiplied by chi2/(n - m), the residual variance, as
// for readings whose uncertainty is not known.
func Covariance(f Model, d Data, p []float64, scale bool) ([][]float64, error) {
	J := Jacobian(f, d, p)
	m := len(p)
	A := make([][]float64, m)
	for a := range A {
		A[a] = make([]float64, m)
		for i := range J {
			for b := 0; b < m; b++ {
				A[a][b] += J[i][a] * J[i][b]
			}
		}
	}
	s2 := 1.0
	if scale {
		s2 = Chi2(f, d, p) / float64(len(d.X)-m)
	}
	V, err := Inverse(A)
	if err != nil {
		return nil, err
	}
	for a := range V {
		for b := range V[a] {
			V[a][b] *= s2
		}
	}
	return V, nil
}

// endregion

// Correlation returns the correlation V_ab / sqrt(V_aa V_bb).
func Correlation(V [][]float64, a, b int) float64 {
	return V[a][b] / math.Sqrt(V[a][a]*V[b][b])
}

// region models
// Decay is A exp(-t/tau) with p = (A, tau).
func Decay(t float64, p []float64) float64 { return p[0] * math.Exp(-t/p[1]) }

// Lorentz is the resonance curve H / (1 + (2(f - f0)/Gamma)^2) with
// p = (H, f0, Gamma): height H at f0, half of it at f0 -+ Gamma/2.
func Lorentz(f float64, p []float64) float64 {
	z := 2 * (f - p[1]) / p[2]
	return p[0] / (1 + z*z)
}

// DampedSine is A exp(-t/tau) cos(omega t + phi) with
// p = (A, tau, omega, phi).
func DampedSine(t float64, p []float64) float64 {
	return p[0] * math.Exp(-t/p[1]) * math.Cos(p[2]*t+p[3])
}

// Eckerle4 is the model of the NIST problem Eckerle4, a Gaussian line of
// area b1 sqrt(2 pi), width b2 and centre b3: (b1/b2) exp(-((x-b3)/b2)^2/2).
func Eckerle4(x float64, b []float64) float64 {
	z := (x - b[2]) / b[1]
	return b[0] / b[1] * math.Exp(-z*z/2)
}

// endregion

// Simulate returns readings of the model f at the points x with the
// parameters p, each with a Gaussian error of standard deviation u.
func Simulate(f Model, p, x []float64, u float64, r *rand.Rand) Data {
	d := Data{X: x, Y: make([]float64, len(x)), U: make([]float64, len(x))}
	for i, xi := range x {
		d.Y[i] = f(xi, p) + u*r.NormFloat64()
		d.U[i] = u
	}
	return d
}

// region loglin
// LogDecay fits A exp(-t/tau) by the old trick: a straight line through
// the points (t, ln y), every point with the same weight. The points with
// y <= 0 have no logarithm and are left out; used counts the others.
func LogDecay(d Data) (A, tau float64, used int) {
	var n, st, sz, stt, stz float64
	for i, t := range d.X {
		if d.Y[i] <= 0 {
			continue
		}
		z := math.Log(d.Y[i])
		n++
		st += t
		sz += z
		stt += t * t
		stz += t * z
	}
	slope := (n*stz - st*sz) / (n*stt - st*st)
	return math.Exp((sz - slope*st) / n), -1 / slope, int(n)
}

// endregion

// region curv
// Curvature returns the matrix of the second derivatives of chi2/2 at p
// by central differences of the chi-square, with the steps of Jacobian
// made larger, 1e-4 of each parameter, as second differences need. It is
// J^T J plus a term with the residuals and the second derivatives of the
// model, which Covariance leaves out.
func Curvature(f Model, d Data, p []float64) [][]float64 {
	m := len(p)
	h := make([]float64, m)
	for j := range p {
		h[j] = 1e-4 * math.Abs(p[j])
		if h[j] == 0 {
			h[j] = 1e-4
		}
	}
	at := func(da, db float64, a, b int) float64 {
		q := append([]float64(nil), p...)
		q[a] += da
		q[b] += db
		return Chi2(f, d, q) / 2
	}
	H := make([][]float64, m)
	for a := 0; a < m; a++ {
		H[a] = make([]float64, m)
		for b := 0; b < m; b++ {
			H[a][b] = (at(h[a], h[b], a, b) - at(h[a], -h[b], a, b) -
				at(-h[a], h[b], a, b) + at(-h[a], -h[b], a, b)) / (4 * h[a] * h[b])
		}
	}
	return H
}

// endregion

// Inverse returns the inverse of the matrix A.
func Inverse(A [][]float64) ([][]float64, error) {
	m := len(A)
	V := make([][]float64, m)
	for a := range V {
		V[a] = make([]float64, m)
	}
	for b := 0; b < m; b++ {
		e := make([]float64, m)
		e[b] = 1
		col, err := Solve(A, e)
		if err != nil {
			return nil, err
		}
		for a := 0; a < m; a++ {
			V[a][b] = col[a]
		}
	}
	return V, nil
}

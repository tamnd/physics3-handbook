// Package eigen solves boundary-value and eigenvalue problems of second-order differential equations on an
// interval: shooting with RK4 and the secant method, finite differences with a tridiagonal solver, and the
// eigenvalues of a symmetric tridiagonal matrix by Sturm counts and bisection, with inverse iteration for the
// vectors, and the fourth-order equation of a clamped beam by shooting. It is the code of F5 Chapter 9.
package eigen

import (
	"errors"
	"math"
)

// The constants of CODATA 2022.
const (
	Hbar      = 1.054571817e-34  // J s
	ElectronV = 1.602176634e-19  // J
	ElectronM = 9.1093837139e-31 // kg
)

// region shoot

// Rhs gives the second derivative of y as a function of x, y and y'.
type Rhs func(x, y, yp float64) float64

// Shoot starts at x = a with y = ya and the slope y' = s, and integrates
// the equation whose second derivative f gives to x = b, in n steps of RK4.
// It returns y and y' at b.
func Shoot(f Rhs, a, b, ya, s float64, n int) (yb, ypb float64) {
	h := (b - a) / float64(n)
	x, y, p := a, ya, s
	for i := 0; i < n; i++ {
		k1y, k1p := p, f(x, y, p)
		k2y, k2p := p+h/2*k1p, f(x+h/2, y+h/2*k1y, p+h/2*k1p)
		k3y, k3p := p+h/2*k2p, f(x+h/2, y+h/2*k2y, p+h/2*k2p)
		k4y, k4p := p+h*k3p, f(x+h, y+h*k3y, p+h*k3p)
		y += h / 6 * (k1y + 2*k2y + 2*k3y + k4y)
		p += h / 6 * (k1p + 2*k2p + 2*k3p + k4p)
		x = a + float64(i+1)*h
	}
	return y, p
}

// endregion

// region secant

// Secant finds a zero of g from the two first guesses s0 and s1. It stops
// when a step is shorter than tol, and returns the zero and the number of
// steps.
func Secant(g func(float64) float64, s0, s1, tol float64, maxit int) (float64, int, error) {
	g0, g1 := g(s0), g(s1)
	for k := 1; k <= maxit; k++ {
		if g1 == g0 {
			return s1, k, errors.New("eigen: the secant is flat")
		}
		s0, s1, g0 = s1, s1-g1*(s1-s0)/(g1-g0), g1
		g1 = g(s1)
		if math.Abs(s1-s0) < tol {
			return s1, k, nil
		}
	}
	return s1, maxit, errors.New("eigen: no convergence")
}

// endregion

// region levels

// Levels scans e from lo to hi in steps of de for changes of sign of the
// miss g(e), and halves each bracket it finds until it is shorter than tol.
// It returns the zeros in increasing order.
func Levels(g func(float64) float64, lo, hi, de, tol float64) []float64 {
	var out []float64
	e0, g0 := lo, g(lo)
	for e0 < hi {
		e1 := math.Min(e0+de, hi)
		g1 := g(e1)
		if g0*g1 < 0 {
			a, b, ga := e0, e1, g0
			for b-a > tol {
				m := a + (b-a)/2
				gm := g(m)
				if ga*gm <= 0 {
					b = m
				} else {
					a, ga = m, gm
				}
			}
			out = append(out, a+(b-a)/2)
		}
		e0, g0 = e1, g1
	}
	return out
}

// endregion

// region tridiag

// Tridiag solves the tridiagonal system with the sub-diagonal a, the
// diagonal b and the super-diagonal c for the right side d, by elimination
// without row exchanges. Row i reads a[i] x[i-1] + b[i] x[i] + c[i] x[i+1] =
// d[i]; a[0] and c[n-1] are not used. The inputs are left unchanged.
func Tridiag(a, b, c, d []float64) ([]float64, error) {
	n := len(b)
	cp, x := make([]float64, n), make([]float64, n)
	piv := b[0]
	for i := 0; i < n; i++ {
		if i > 0 {
			piv = b[i] - a[i]*cp[i-1]
		}
		if piv == 0 {
			return nil, errors.New("eigen: zero pivot")
		}
		if i < n-1 {
			cp[i] = c[i] / piv
		}
		x[i] = d[i]
		if i > 0 {
			x[i] -= a[i] * x[i-1]
		}
		x[i] /= piv
	}
	for i := n - 2; i >= 0; i-- {
		x[i] -= cp[i] * x[i+1]
	}
	return x, nil
}

// endregion

// region fin

// Fin solves the equation of a fin, whose second derivative is μ²θ, on
// [0, L], with θ(0) = θb at the base and θ'(L) = 0 at the tip, by central
// differences on n intervals. The tip row uses a ghost point at L + h with
// θ = θ(L - h). It returns θ at the n + 1 points.
func Fin(mu, l, thb float64, n int) ([]float64, error) {
	h := l / float64(n)
	a, b, c, d := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
	for i := range b { // the unknown i is θ at x = (i+1)h
		a[i], b[i], c[i] = 1, -(2 + mu*mu*h*h), 1
	}
	d[0] = -thb // θ0 = θb moves to the right side
	a[n-1] = 2  // the ghost point doubles the left neighbour of the tip
	th, err := Tridiag(a, b, c, d)
	if err != nil {
		return nil, err
	}
	return append([]float64{thb}, th...), nil
}

// endregion

// region sturm

// Count returns the number of eigenvalues below x of the symmetric
// tridiagonal matrix with the diagonal d and the off-diagonal e, where e[i]
// joins rows i and i+1. It counts the negative pivots of the elimination of
// the matrix minus x (Sylvester's law of inertia). A zero pivot is moved to a
// tiny positive number, as if x were a little lower.
func Count(d, e []float64, x float64) int {
	n := 0
	q := 1.0
	for i := range d {
		if i == 0 {
			q = d[0] - x
		} else {
			q = d[i] - x - e[i-1]*e[i-1]/q
		}
		if q == 0 {
			q = 1e-300
		}
		if q < 0 {
			n++
		}
	}
	return n
}

// Eigenvalue returns the eigenvalue k, counted upwards from 0, of the
// symmetric tridiagonal matrix (d, e), by bisection on Count between the
// Gershgorin bounds, until the bracket is as short as float64 allows.
func Eigenvalue(d, e []float64, k int) float64 {
	lo, hi := math.Inf(1), math.Inf(-1)
	for i := range d {
		r := 0.0
		if i > 0 {
			r += math.Abs(e[i-1])
		}
		if i < len(d)-1 {
			r += math.Abs(e[i])
		}
		lo, hi = math.Min(lo, d[i]-r), math.Max(hi, d[i]+r)
	}
	for {
		m := lo + (hi-lo)/2
		if m <= lo || m >= hi {
			return m
		}
		if Count(d, e, m) > k {
			hi = m
		} else {
			lo = m
		}
	}
}

// endregion

// region vector

// Vector returns the eigenvector of the symmetric tridiagonal matrix (d, e)
// for the eigenvalue lam, scaled to the length 1, by three steps of inverse
// iteration, with the sign that makes its first part positive. The start
// 1 + i/n has a part along every eigenvector, the odd ones of a symmetric
// well too. The shift is moved off lam by a part in 10^10 so that the matrix
// is not exactly singular.
func Vector(d, e []float64, lam float64) []float64 {
	n := len(d)
	s := lam + 1e-10*math.Max(1, math.Abs(lam))
	a, b, c := make([]float64, n), make([]float64, n), make([]float64, n)
	for i := range d {
		b[i] = d[i] - s
		if i > 0 {
			a[i] = e[i-1]
		}
		if i < n-1 {
			c[i] = e[i]
		}
	}
	x := make([]float64, n)
	for i := range x {
		x[i] = 1 + float64(i)/float64(n)
	}
	for it := 0; it < 3; it++ {
		y, err := Tridiag(a, b, c, x)
		if err != nil {
			return nil
		}
		norm := 0.0
		for _, v := range y {
			norm += v * v
		}
		norm = math.Sqrt(norm)
		for i := range y {
			x[i] = y[i] / norm
		}
	}
	for _, v := range x {
		if v != 0 {
			if v < 0 {
				for i := range x {
					x[i] = -x[i]
				}
			}
			break
		}
	}
	return x
}

// endregion

// region schrodinger

// Hamiltonian returns the diagonal and the off-diagonal of the matrix of
// -c times the second derivative of ψ, plus V(x) ψ, on the n points
// x_i = a + i h, for i from 1 to n, with h = (b - a)/(n + 1) and ψ = 0 at a
// and b. With c = ħ²/(2m) the eigenvalues are energies.
func Hamiltonian(v func(float64) float64, c, a, b float64, n int) (d, e []float64, h float64) {
	h = (b - a) / float64(n+1)
	d, e = make([]float64, n), make([]float64, n-1)
	for i := range d {
		d[i] = 2*c/(h*h) + v(a+float64(i+1)*h)
		if i < n-1 {
			e[i] = -c / (h * h)
		}
	}
	return d, e, h
}

// endregion

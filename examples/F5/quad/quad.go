// Package quad computes integrals: the composite trapezoid and Simpson rules, Romberg's table, Gauss-Legendre
// rules with their nodes and weights, and the running integral of a table of samples. It is the code of F5
// Chapter 5.
package quad

import "math"

// region rules

// Trapezoid returns the composite trapezoid rule for the integral of f over
// [a, b] with n panels of width h = (b - a)/n: h times the sum of the values,
// with the two end values counted half.
func Trapezoid(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := (f(a) + f(b)) / 2
	for i := 1; i < n; i++ {
		s += f(a + float64(i)*h)
	}
	return h * s
}

// Simpson returns the composite Simpson rule with n panels, n even: the
// weights h/3 times 1, 4, 2, 4, ..., 2, 4, 1.
func Simpson(f func(float64) float64, a, b float64, n int) float64 {
	if n%2 != 0 {
		panic("quad: Simpson needs an even number of panels")
	}
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for i := 1; i < n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(a+float64(i)*h)
	}
	return h * s / 3
}

// endregion

// region romberg

// Romberg returns the first rows of Romberg's table. Row i starts with the
// trapezoid rule with 2^i panels; the entry j of the row removes the term in
// h^(2j) of the error: T[i][j] = T[i][j-1] + (T[i][j-1] - T[i-1][j-1])/(4^j - 1).
// Each row reuses the values of the row above and adds only the new midpoints.
func Romberg(f func(float64) float64, a, b float64, rows int) [][]float64 {
	t := make([][]float64, rows)
	h := b - a
	t[0] = []float64{h * (f(a) + f(b)) / 2}
	for i := 1; i < rows; i++ {
		h /= 2
		s := 0.0
		for k := 1; k < 1<<i; k += 2 {
			s += f(a + float64(k)*h)
		}
		t[i] = make([]float64, i+1)
		t[i][0] = t[i-1][0]/2 + h*s
		p := 1.0
		for j := 1; j <= i; j++ {
			p *= 4
			t[i][j] = t[i][j-1] + (t[i][j-1]-t[i-1][j-1])/(p-1)
		}
	}
	return t
}

// endregion

// region legendre

// Legendre returns P_n(x) and its derivative from the recurrence
// (k+1) P_{k+1} = (2k+1) x P_k - k P_{k-1}, for |x| < 1.
func Legendre(n int, x float64) (p, dp float64) {
	p0, p1 := 1.0, x
	if n == 0 {
		return 1, 0
	}
	for k := 1; k < n; k++ {
		p0, p1 = p1, (float64(2*k+1)*x*p1-float64(k)*p0)/float64(k+1)
	}
	return p1, float64(n) * (x*p1 - p0) / (x*x - 1)
}

// GaussNodes returns the n nodes and weights of the Gauss-Legendre rule on
// [-1, 1]. The nodes are the roots of P_n, found by Newton's method from the
// guesses cos(π(k + 3/4)/(n + 1/2)); the weights are 2/((1 - x²) P_n'(x)²).
func GaussNodes(n int) (x, w []float64) {
	x, w = make([]float64, n), make([]float64, n)
	for k := range n {
		r := math.Cos(math.Pi * (float64(k) + 0.75) / (float64(n) + 0.5))
		for range 100 {
			p, dp := Legendre(n, r)
			step := p / dp
			r -= step
			if math.Abs(step) < 1e-15 {
				break
			}
		}
		_, dp := Legendre(n, r)
		x[k], w[k] = r, 2/((1-r*r)*dp*dp)
	}
	return x, w
}

// Gauss returns the n-point Gauss-Legendre rule for the integral of f over
// [a, b], with the nodes mapped from [-1, 1] by x = (a + b)/2 + (b - a) t/2.
func Gauss(f func(float64) float64, a, b float64, n int) float64 {
	t, w := GaussNodes(n)
	c, r := (a+b)/2, (b-a)/2
	s := 0.0
	for k := range n {
		s += w[k] * f(c+r*t[k])
	}
	return r * s
}

// endregion

// region running

// Running returns the running integral of samples y taken every dt by the
// trapezoid rule: out[0] = 0 and out[i] = out[i-1] + dt (y[i-1] + y[i])/2.
func Running(y []float64, dt float64) []float64 {
	out := make([]float64, len(y))
	for i := 1; i < len(y); i++ {
		out[i] = out[i-1] + dt*(y[i-1]+y[i])/2
	}
	return out
}

// endregion

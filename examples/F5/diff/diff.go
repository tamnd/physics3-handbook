// Package diff estimates derivatives from values of a function: the forward, backward and central differences, the
// central second difference, the step that balances truncation against round-off, Richardson extrapolation and the
// order of a method from three steps. It reads the split times of a sprint for the opening of the chapter.
// It is the code of F5 Chapter 4.
package diff

import "math"

// U is the unit round-off of float64, 2^-53: a correctly rounded result is within U times its size.
const U = 0x1p-53

// region diffs

// Forward returns the forward difference (f(x+h) - f(x))/h, an estimate of f'(x)
// whose error is of order h. It divides by the step between the two floats
// that it uses, which can differ a little from h.
func Forward(f func(float64) float64, x, h float64) float64 {
	xp := x + h
	return (f(xp) - f(x)) / (xp - x)
}

// Backward returns the backward difference (f(x) - f(x-h))/h, with an error of
// order h.
func Backward(f func(float64) float64, x, h float64) float64 {
	xm := x - h
	return (f(x) - f(xm)) / (x - xm)
}

// Central returns the central difference (f(x+h) - f(x-h))/(2h), with an error
// of order h².
func Central(f func(float64) float64, x, h float64) float64 {
	xp, xm := x+h, x-h
	return (f(xp) - f(xm)) / (xp - xm)
}

// endregion

// region second

// Second returns the central second difference (f(x+h) - 2f(x) + f(x-h))/h²,
// an estimate of the second derivative with an error of order h².
func Second(f func(float64) float64, x, h float64) float64 {
	return (f(x+h) - 2*f(x) + f(x-h)) / (h * h)
}

// endregion

// region beststep

// BestForward returns the step 2√(U|f|/|f2|) at which the forward difference
// has the smallest bound h|f2|/2 + 2U|f|/h on its error, and that bound. Here
// f and f2 are the function and its second derivative at x.
func BestForward(f, f2 float64) (h, e float64) {
	h = 2 * math.Sqrt(U*math.Abs(f)/math.Abs(f2))
	return h, h*math.Abs(f2)/2 + 2*U*math.Abs(f)/h
}

// BestCentral returns the step (3U|f|/|f3|)^(1/3) at which the central
// difference has the smallest bound h²|f3|/6 + U|f|/h on its error, and that
// bound. Here f and f3 are the function and its third derivative at x.
func BestCentral(f, f3 float64) (h, e float64) {
	h = math.Cbrt(3 * U * math.Abs(f) / math.Abs(f3))
	return h, h*h*math.Abs(f3)/6 + U*math.Abs(f)/h
}

// endregion

// region richardson

// Richardson returns the table of Richardson extrapolation of the central
// difference. Row i starts with the central difference at the step h/2^i, and
// the entry in column j removes the term in h^(2j):
// T[i][j] = T[i][j-1] + (T[i][j-1] - T[i-1][j-1])/(4^j - 1).
func Richardson(f func(float64) float64, x, h float64, n int) [][]float64 {
	t := make([][]float64, n)
	for i := range t {
		t[i] = make([]float64, i+1)
		t[i][0] = Central(f, x, h)
		for j := 1; j <= i; j++ {
			q := math.Pow(4, float64(j)) - 1
			t[i][j] = t[i][j-1] + (t[i][j-1]-t[i-1][j-1])/q
		}
		h /= 2
	}
	return t
}

// endregion

// region order

// Order estimates the order p of a method from its results a, b and c at the
// steps h, h/2 and h/4, as the base-2 logarithm of (a - b)/(b - c).
func Order(a, b, c float64) float64 {
	return math.Log2((a - b) / (b - c))
}

// endregion

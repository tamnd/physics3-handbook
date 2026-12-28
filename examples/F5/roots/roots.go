// Package roots solves f(x) = 0 for a function of one variable: bisection, Newton's method, the secant method and
// a safe mix of bisection and secant steps. It finds a minimum by the golden section, and it solves the equations of
// physics of the chapter: Wien's law, the point L1, the levels of a finite well and the angle of a hanging weight.
// It is the code of F5 Chapter 3.
package roots

import (
	"errors"
	"math"
)

// ErrBracket reports an interval whose ends do not give f opposite signs.
var ErrBracket = errors.New("roots: f(a) and f(b) have the same sign")

// ErrNoConvergence reports a method that did not meet its tolerance in the steps it was allowed.
var ErrNoConvergence = errors.New("roots: no convergence")

// ErrFlat reports a step that would divide by a zero slope.
var ErrFlat = errors.New("roots: zero slope")

// region bisect

// Bisect halves the bracket [a, b] until it is no longer than tol, and returns
// its midpoint and the number of halvings. f(a) and f(b) must differ in sign.
func Bisect(f func(float64) float64, a, b, tol float64) (float64, int, error) {
	if a > b {
		a, b = b, a
	}
	fa, fb := f(a), f(b)
	switch {
	case fa == 0:
		return a, 0, nil
	case fb == 0:
		return b, 0, nil
	case (fa > 0) == (fb > 0):
		return 0, 0, ErrBracket
	}
	n := 0
	for b-a > tol {
		m := a + (b-a)/2
		if m <= a || m >= b {
			break // no float64 left between a and b
		}
		fm := f(m)
		n++
		if fm == 0 {
			return m, n, nil
		}
		if (fm > 0) == (fa > 0) {
			a, fa = m, fm
		} else {
			b = m
		}
	}
	return a + (b-a)/2, n, nil
}

// endregion

// region newton

// Newton starts at x and steps to the zero of the tangent, x - f(x)/f'(x),
// until a step is no larger than tol. It returns the last x and the number
// of steps, and gives up after maxSteps.
func Newton(f, df func(float64) float64, x, tol float64, maxSteps int) (float64, int, error) {
	for n := 1; n <= maxSteps; n++ {
		d := df(x)
		if d == 0 {
			return x, n - 1, ErrFlat
		}
		dx := f(x) / d
		x -= dx
		if math.Abs(dx) <= tol {
			return x, n, nil
		}
	}
	return x, maxSteps, ErrNoConvergence
}

// endregion

// region secant

// Secant steps to the zero of the line through the last two points, until
// a step is no larger than tol, and gives up after maxSteps.
func Secant(f func(float64) float64, x0, x1, tol float64, maxSteps int) (float64, int, error) {
	f0, f1 := f(x0), f(x1)
	for n := 1; n <= maxSteps; n++ {
		if f1 == f0 {
			return x1, n - 1, ErrFlat
		}
		dx := f1 * (x1 - x0) / (f1 - f0)
		x0, f0 = x1, f1
		x1 -= dx
		f1 = f(x1)
		if math.Abs(dx) <= tol {
			return x1, n, nil
		}
	}
	return x1, maxSteps, ErrNoConvergence
}

// endregion

// region safe

// Safe keeps a bracket [a, b] of the root, as Bisect does, but tries a secant
// step through the last two points first. It takes the midpoint instead when
// the secant step leaves the bracket or when the last two steps have not
// halved it. A secant step shorter than tol/2 is lengthened to tol/2, so that
// it can land on the far side of the root. Safe returns the last point when
// the bracket is no longer than tol, with the number of evaluations of f
// after the two ends.
func Safe(f func(float64) float64, a, b, tol float64) (float64, int, error) {
	if a > b {
		a, b = b, a
	}
	fa, fb := f(a), f(b)
	switch {
	case fa == 0:
		return a, 0, nil
	case fb == 0:
		return b, 0, nil
	case (fa > 0) == (fb > 0):
		return 0, 0, ErrBracket
	}
	x0, f0, x1, f1 := a, fa, b, fb     // the last two points
	w2, w1 := math.Inf(1), math.Inf(1) // the bracket two steps and one step ago
	for n := 1; n <= 200; n++ {
		w := b - a
		x := a + w/2
		if f1 != f0 {
			d := -f1 * (x1 - x0) / (f1 - f0)
			if math.Abs(d) < tol/2 {
				d = math.Copysign(tol/2, d)
			}
			if s := x1 + d; s > a && s < b && w <= w2/2 {
				x = s
			}
		}
		fx := f(x)
		if fx == 0 {
			return x, n, nil
		}
		if (fx > 0) == (fa > 0) {
			a, fa = x, fx
		} else {
			b = x
		}
		x0, f0, x1, f1 = x1, f1, x, fx
		w2, w1 = w1, w
		if b-a <= tol {
			return x, n, nil
		}
	}
	return x1, 200, ErrNoConvergence
}

// endregion

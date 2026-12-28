package roots

import "math"

// region golden

// invPhi is 1/φ = (√5 - 1)/2, the fraction of the bracket that each step of Golden keeps.
const invPhi = 0.6180339887498949

// Golden finds a minimum of f in [a, b] by the golden section. It keeps two
// inner points, c = b - (b-a)/φ and d = a + (b-a)/φ, and drops the part of
// the bracket beyond the higher of the two. The point that stays is an inner
// point of the new bracket in the right place, so each step costs one
// evaluation of f. Golden stops when the bracket is no longer than tol, or
// after 200 steps, and returns the midpoint and the number of steps.
func Golden(f func(float64) float64, a, b, tol float64) (float64, int) {
	if a > b {
		a, b = b, a
	}
	c, d := b-invPhi*(b-a), a+invPhi*(b-a)
	fc, fd := f(c), f(d)
	n := 0
	for ; n < 200 && b-a > tol; n++ {
		if fc < fd { // a minimum lies in [a, d]
			b, d, fd = d, c, fc
			c = b - invPhi*(b-a)
			fc = f(c)
		} else { // a minimum lies in [c, b]
			a, c, fc = c, d, fd
			d = a + invPhi*(b-a)
			fd = f(d)
		}
	}
	return a + (b-a)/2, n
}

// endregion

// region lj

// LJ is the Lennard-Jones potential V(r) = 4[(1/r)^12 - (1/r)^6] in units of
// its depth ε, with r in units of σ, and LJ1 and LJ2 are its first and second
// derivatives.
func LJ(r float64) float64 {
	s := math.Pow(r, -6)
	return 4 * (s*s - s)
}

// LJ1 is dV/dr = 24(r^-7 - 2 r^-13).
func LJ1(r float64) float64 {
	return 24 * (math.Pow(r, -7) - 2*math.Pow(r, -13))
}

// LJ2 is d²V/dr² = 24(26 r^-14 - 7 r^-8).
func LJ2(r float64) float64 {
	return 24 * (26*math.Pow(r, -14) - 7*math.Pow(r, -8))
}

// endregion

// The loss of digits when two close numbers are subtracted, for F5 Chapter 2, section 4: 1 - cos x, the roots of
// a quadratic and the gain of potential energy in a small climb, each written two ways.
package floats

import "math"

// region onecos
// OneMinusCos returns 1 - cos x as it is written. For small x the two
// terms are close, and the difference keeps few correct digits.
func OneMinusCos(x float64) float64 {
	return 1 - math.Cos(x)
}

// OneMinusCosHalf returns the same number as 2 sin^2(x/2), which has
// no subtraction.
func OneMinusCosHalf(x float64) float64 {
	s := math.Sin(x / 2)
	return 2 * s * s
}

// endregion

// region roots
// RootsSchool returns the roots of a x^2 + b x + c by the formula of
// school, (-b ± sqrt(b^2 - 4ac)) / 2a, for b^2 > 4ac.
func RootsSchool(a, b, c float64) (x1, x2 float64) {
	d := math.Sqrt(b*b - 4*a*c)
	return (-b + d) / (2 * a), (-b - d) / (2 * a)
}

// Roots returns the same roots for b^2 > 4ac, a != 0 and c != 0. The
// larger root comes from a sum of two terms of one sign, and the
// smaller from the product of the roots, x1 x2 = c/a.
func Roots(a, b, c float64) (large, small float64) {
	q := -(b + math.Copysign(math.Sqrt(b*b-4*a*c), b)) / 2
	return q / a, c / q
}

// endregion

// region climb
// ClimbDiff returns the gain of potential energy per kilogram, in J/kg,
// of a lift by h from the radius r, as the difference of two
// potentials. gm is the gravitational parameter G M.
func ClimbDiff(gm, r, h float64) float64 {
	return gm/r - gm/(r+h)
}

// Climb returns the same gain as gm h / (r (r + h)), with no
// subtraction of close numbers.
func Climb(gm, r, h float64) float64 {
	return gm * h / (r * (r + h))
}

// endregion

// Reduced units, for F5 Chapter 2, section 5: the period of a pendulum in units of sqrt(L/g), and the
// Lennard-Jones potential of argon in units of sigma and epsilon.
package floats

import "math"

// region period
// Period returns the period of a pendulum with the amplitude theta0 (in
// radians, below pi), in units of sqrt(L/g). It uses the mean of Gauss:
// T = 2 pi / M(1, cos(theta0/2)).
func Period(theta0 float64) float64 {
	a, b := 1.0, math.Cos(theta0/2)
	for math.Abs(a-b) > 1e-15*a {
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	return 2 * math.Pi / a
}

// endregion

// region lj
// LJ returns the Lennard-Jones potential 4 (r^-12 - r^-6) at the
// distance r, in units of epsilon, with r in units of sigma.
func LJ(r float64) float64 {
	s6 := 1 / (r * r * r * r * r * r)
	return 4 * (s6*s6 - s6)
}

// endregion

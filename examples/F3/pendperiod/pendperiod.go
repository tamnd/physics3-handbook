// Package pendperiod computes the period of a pendulum at any amplitude,
// an example of F3 Chapter 2 (the problem exr:ser-go-period). It gives the
// exact ratio T/T0 by the arithmetic-geometric mean, the same ratio by the
// midpoint rule on the period integral, and the series in the amplitude.
package pendperiod

import "math"

// Ratio returns T/T0, the period of a pendulum released at the amplitude
// theta0 (in radians, below pi) divided by its small-swing period. It uses
// T/T0 = 1/AGM(1, cos(theta0/2)).
func Ratio(theta0 float64) float64 {
	// region agm
	a, b := 1.0, math.Cos(theta0/2)
	for n := 0; n < 100 && math.Abs(a-b) > 1e-15*a; n++ {
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	return 1 / a
	// endregion
}

// Midpoint returns T/T0 from the integral of 1/sqrt(1 - k^2 sin^2 phi) over
// phi from 0 to pi/2, times 2/pi, by the midpoint rule with n points.
func Midpoint(theta0 float64, n int) float64 {
	k := math.Sin(theta0 / 2)
	var s float64
	for i := 0; i < n; i++ {
		phi := (float64(i) + 0.5) * math.Pi / 2 / float64(n)
		u := k * math.Sin(phi)
		s += 1 / math.Sqrt(1-u*u)
	}
	return s / float64(n)
}

// Series2 returns the series of T/T0 to the first correction,
// 1 + theta0^2/16.
func Series2(theta0 float64) float64 {
	return 1 + theta0*theta0/16
}

// Series4 returns the series of T/T0 to the second correction,
// 1 + theta0^2/16 + 11 theta0^4/3072.
func Series4(theta0 float64) float64 {
	t2 := theta0 * theta0
	return 1 + t2/16 + 11*t2*t2/3072
}

// Limit returns the amplitude in degrees, between 0 and 179, at which the
// series s falls short of the exact ratio by the fraction frac. It halves
// the interval 60 times; the error grows with the amplitude.
func Limit(s func(float64) float64, frac float64) float64 {
	lo, hi := 0.0, 179.0
	for i := 0; i < 60; i++ {
		mid := (lo + hi) / 2
		t := mid * math.Pi / 180
		if 1-s(t)/Ratio(t) < frac {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo
}

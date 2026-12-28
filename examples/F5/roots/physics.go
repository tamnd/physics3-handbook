package roots

import "math"

// The SI fixes h, c, k and e exactly; the mass of the electron is the CODATA 2022 value.
const (
	PlanckH   = 6.62607015e-34   // J s
	LightC    = 299792458        // m/s
	BoltzK    = 1.380649e-23     // J/K
	ElectronV = 1.602176634e-19  // J
	ElectronM = 9.1093837139e-31 // kg
	AU        = 149597870700     // m, IAU 2012
	SunEarth  = 328900.56        // the mass of the Sun over that of the Earth and the Moon, JPL
)

// region wien

// WienX solves x = 5(1 - e^-x), the peak of the Planck spectrum per unit of
// wavelength with x = hc/(λkT), by Newton's method from x = 5.
func WienX() (float64, int) {
	f := func(x float64) float64 { return x - 5*(1-math.Exp(-x)) }
	df := func(x float64) float64 { return 1 - 5*math.Exp(-x) }
	x, n, _ := Newton(f, df, 5, 1e-15, 50)
	return x, n
}

// endregion

// region l1

// L1 returns the distance r of the Lagrange point L1 from the smaller body,
// in units of the distance between the two bodies, for the mass ratio
// mu = m/(M + m). It is the root in (0, 1) of the balance of the two pulls
// and the centrifugal force in the frame that turns with the bodies,
//
// (1-mu)/(1-r)² - mu/r² - (1-mu-r) = 0,
//
// found by Safe in the bracket [(mu/3)^(1/3)/2, 2(mu/3)^(1/3)] for mu < 0.01.
func L1(mu float64) (float64, int, error) {
	f := func(r float64) float64 {
		return (1-mu)/((1-r)*(1-r)) - mu/(r*r) - (1 - mu - r)
	}
	h := math.Cbrt(mu / 3) // Hill's estimate
	return Safe(f, h/2, 2*h, 1e-15)
}

// endregion

// region well

// WellLevels returns the roots ξ in (0, z0) of the matching conditions of a
// finite square well of strength z0 = a√(2mV0)/ħ, in order: the even states,
// ξ tan ξ = η, and the odd ones, -ξ cot ξ = η, with η = √(z0² - ξ²). The poles
// of tan and cot are taken out first: the even condition is written as
// ξ sin ξ - η cos ξ = 0 and the odd one as ξ cos ξ + η sin ξ = 0. Each root
// lies in its own quarter period, [kπ/2, (k+1)π/2] for k = 0, 1, 2, ...,
// cut at z0, and is found there by Safe.
func WellLevels(z0 float64) []float64 {
	var xs []float64
	for k := 0; float64(k)*math.Pi/2 < z0; k++ {
		f := func(x float64) float64 {
			eta := math.Sqrt(math.Max(z0*z0-x*x, 0))
			if k%2 == 0 {
				return x*math.Sin(x) - eta*math.Cos(x)
			}
			return x*math.Cos(x) + eta*math.Sin(x)
		}
		lo, hi := float64(k)*math.Pi/2, math.Min(float64(k+1)*math.Pi/2, z0)
		if x, _, err := Safe(f, lo, hi, 1e-14); err == nil && x > 0 && x < z0 {
			xs = append(xs, x)
		}
	}
	return xs
}

// endregion

// region hang

// HangAngle returns the angle θ from the vertical of a weight of mass m on a
// string of length l from a point O, pulled by a second string that runs to a
// small pulley at the height of O, a distance d from it, and carries a weight
// of mass mm. The torques about O balance when
//
// m sin θ · s(θ) = mm · d cos θ,   s(θ) = √(d² - 2dl sin θ + l²),
//
// with s the length of string from the weight to the pulley. For d ≠ l the
// two sides differ in sign at θ = 0 and θ = π/2, and Safe finds the root
// between.
func HangAngle(m, l, mm, d float64) (float64, int, error) {
	f := func(t float64) float64 {
		s := math.Sqrt(d*d - 2*d*l*math.Sin(t) + l*l)
		return m*math.Sin(t)*s - mm*d*math.Cos(t)
	}
	return Safe(f, 0, math.Pi/2, 1e-12)
}

// endregion

package roots

import "math"

// The orbit of comet 2P/Encke, JPL Small-Body Database, orbit solution of 2026-12-21.
const (
	EnckeE      = 0.8470857651429065  // the eccentricity
	EnckeA      = 2.218211618280462   // the semi-major axis, au
	EnckePeriod = 1206.709940576615   // the period, days
	EnckeTp     = 2460240.06755187962 // the time of perihelion, Julian date (TDB), 22 October 2023
)

// region kepler

// Kepler solves Kepler's equation E - e sin E = M for the eccentric anomaly E
// by Newton's method, for 0 <= e < 1. M is first brought into [-π, π], and
// the start is E = M + e sin M for e < 0.8 and E = π (with the sign of M)
// above. It returns E for the M it was given and the number of steps.
func Kepler(m, e float64) (float64, int) {
	k := math.Round(m / (2 * math.Pi))
	m -= 2 * math.Pi * k // now -π <= m <= π
	x := m + e*math.Sin(m)
	if e >= 0.8 {
		x = math.Copysign(math.Pi, m)
	}
	f := func(x float64) float64 { return x - e*math.Sin(x) - m }
	df := func(x float64) float64 { return 1 - e*math.Cos(x) }
	x, n, _ := Newton(f, df, x, 1e-14, 50)
	return x + 2*math.Pi*k, n
}

// endregion

// MeanAnomaly is the mean anomaly of Encke, in radians, at the Julian date jd.
func MeanAnomaly(jd float64) float64 {
	return 2 * math.Pi * (jd - EnckeTp) / EnckePeriod
}

// Position gives the distance from the Sun (au) and the true anomaly (radians)
// for the eccentric anomaly E of an orbit with semi-major axis a and eccentricity e.
func Position(bigE, a, e float64) (r, nu float64) {
	r = a * (1 - e*math.Cos(bigE))
	nu = 2 * math.Atan2(math.Sqrt(1+e)*math.Sin(bigE/2), math.Sqrt(1-e)*math.Cos(bigE/2))
	return r, nu
}

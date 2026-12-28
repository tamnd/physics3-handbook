package rk4

import "math"

// region pendulum

// Pendulum returns the right side of the pendulum, d²θ/dt² = -(g/l) sin θ,
// written as two equations of first order for the state (θ, ω):
// dθ/dt = ω and dω/dt = -(g/l) sin θ. The parameter w2 is g/l.
func Pendulum(w2 float64) Func {
	return func(t float64, y, dy []float64) {
		dy[0] = y[1]
		dy[1] = -w2 * math.Sin(y[0])
	}
}

// endregion

// region kepler

// Kepler returns the right side of the motion of a comet about the Sun by itself,
// in the plane of the orbit, for the state (x, y, vx, vy):
// d²r/dt² = -mu r/|r|³, with mu = GM of the Sun.
func Kepler(mu float64) Func {
	return func(t float64, y, dy []float64) {
		r2 := y[0]*y[0] + y[1]*y[1]
		s := -mu / (r2 * math.Sqrt(r2))
		dy[0], dy[1] = y[2], y[3]
		dy[2], dy[3] = s*y[0], s*y[1]
	}
}

// endregion

// Encke returns the parameter mu of the Sun in au³/day², the state of comet
// 2P/Encke at perihelion on a Kepler orbit with the semi-major axis and
// eccentricity of the orbit solution of JPL (2.2182116 au, 0.8470858), and
// the period of that orbit in days.
func Encke() (mu float64, y0 []float64, period float64) {
	mu = gmAU(GM["sun"])
	a, e := 2.2182116, 0.8470858
	q := a * (1 - e)
	return mu, []float64{q, 0, 0, math.Sqrt(mu * (1 + e) / q)}, 2 * math.Pi * math.Sqrt(a*a*a/mu)
}

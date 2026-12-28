// Package verlet integrates Hamiltonian systems with the energy H = |p|²/2 + V(q), for unit masses, so that the
// momentum p is the velocity: Euler's method, symplectic Euler and the leapfrog, with velocity Verlet for long runs.
// It also gives the matrix of one step for the oscillator, and the planet about a fixed Sun. It is the code of F5
// Chapter 7.
package verlet

import "math"

// region types

// Accel writes the acceleration -dV/dq at q into a, which has the length of q.
type Accel func(q, a []float64)

// Method takes one step of the length h from (q, p), in place.
type Method func(acc Accel, q, p []float64, h float64)

// endregion

// region euler

// Euler moves q and p together, each with its slope at the start of the
// step: q + h p and p + h a(q).
func Euler(acc Accel, q, p []float64, h float64) {
	a := make([]float64, len(q))
	acc(q, a)
	for i := range q {
		q[i] += h * p[i]
		p[i] += h * a[i]
	}
}

// SymplecticEuler kicks p with the force at the old q, and then drifts q
// with the new p.
func SymplecticEuler(acc Accel, q, p []float64, h float64) {
	a := make([]float64, len(q))
	acc(q, a)
	for i := range p {
		p[i] += h * a[i]
	}
	for i := range q {
		q[i] += h * p[i]
	}
}

// endregion

// region leapfrog

// Leapfrog kicks p for half a step, drifts q for a whole step with the new
// p, and kicks p for the other half with the force at the new q.
func Leapfrog(acc Accel, q, p []float64, h float64) {
	a := make([]float64, len(q))
	acc(q, a)
	for i := range p {
		p[i] += h / 2 * a[i]
	}
	for i := range q {
		q[i] += h * p[i]
	}
	acc(q, a)
	for i := range p {
		p[i] += h / 2 * a[i]
	}
}

// endregion

// region run

// Run takes n leapfrog steps in place. The half kick that ends one step and
// the half kick that starts the next use the same force, so each step costs
// one evaluation of the acceleration. This form is velocity Verlet.
func Run(acc Accel, q, p []float64, h float64, n int) {
	a := make([]float64, len(q))
	acc(q, a)
	for k := 0; k < n; k++ {
		for i := range p {
			p[i] += h / 2 * a[i]
		}
		for i := range q {
			q[i] += h * p[i]
		}
		acc(q, a)
		for i := range p {
			p[i] += h / 2 * a[i]
		}
	}
}

// endregion

// region matrix

// Oscillator is the acceleration -q of the oscillator H = (p² + q²)/2.
func Oscillator(q, a []float64) {
	for i := range q {
		a[i] = -q[i]
	}
}

// Matrix returns the matrix of one step of m on the oscillator. Its columns
// are the images of the states (q, p) = (1, 0) and (0, 1).
func Matrix(m Method, h float64) [2][2]float64 {
	var out [2][2]float64
	for j, s := range [2][2]float64{{1, 0}, {0, 1}} {
		q, p := []float64{s[0]}, []float64{s[1]}
		m(Oscillator, q, p, h)
		out[0][j], out[1][j] = q[0], p[0]
	}
	return out
}

// Det returns the determinant of a 2 by 2 matrix.
func Det(m [2][2]float64) float64 {
	return m[0][0]*m[1][1] - m[0][1]*m[1][0]
}

// endregion

// region pendulum

// Pendulum is the acceleration -sin q of the pendulum H = p²/2 - cos q, in
// units where the small swings have the angular frequency 1.
func Pendulum(q, a []float64) {
	a[0] = -math.Sin(q[0])
}

// PendulumEnergy returns H = p²/2 - cos q.
func PendulumEnergy(q, p float64) float64 {
	return p*p/2 - math.Cos(q)
}

// PendulumShadow returns the energy of the pendulum corrected by the first
// term of the shadow Hamiltonian of the leapfrog with the step h:
// H + h² (p² cos q / 12 - sin² q / 24).
func PendulumShadow(q, p, h float64) float64 {
	s := math.Sin(q)
	return PendulumEnergy(q, p) + h*h*(p*p*math.Cos(q)/12-s*s/24)
}

// endregion

// region kepler

// GM is the gravitational parameter of the Sun in au³/yr², 4π² by Kepler's
// third law in years and astronomical units.
const GM = 4 * math.Pi * math.Pi

// Kepler is the acceleration -GM q/|q|³ of a planet about a fixed Sun, with q
// in au and the acceleration in au/yr².
func Kepler(q, a []float64) {
	r2 := q[0]*q[0] + q[1]*q[1]
	s := -GM / (r2 * math.Sqrt(r2))
	a[0], a[1] = s*q[0], s*q[1]
}

// Energy returns the energy of the planet per unit mass, |p|²/2 - GM/|q|.
func Energy(q, p []float64) float64 {
	return (p[0]*p[0]+p[1]*p[1])/2 - GM/math.Hypot(q[0], q[1])
}

// Axis returns the semi-major axis -GM/(2E) of the orbit with the energy E.
func Axis(e float64) float64 {
	return -GM / (2 * e)
}

// endregion

// region perihelion

// Perihelion returns the direction of the perihelion of the orbit through
// (q, p), in radians. It is the angle of the Laplace-Runge-Lenz vector
// (p_y l - GM q_x/r, -p_x l - GM q_y/r), with l = q_x p_y - q_y p_x.
func Perihelion(q, p []float64) float64 {
	l := q[0]*p[1] - q[1]*p[0]
	r := math.Hypot(q[0], q[1])
	return math.Atan2(-p[0]*l-GM*q[1]/r, p[1]*l-GM*q[0]/r)
}

// endregion

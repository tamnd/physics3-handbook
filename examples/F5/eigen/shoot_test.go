package eigen

import (
	"fmt"
	"math"
)

// region cable

// The sag of a cable between two towers 300 m apart at the same height,
// with k = 1/1500 per metre. The unknown is the slope at the left tower.
func Example_cable() {
	// y'' = k √(1 + y'²), y(0) = y(L) = 0
	k, l := 1.0/1500, 300.0
	f := func(x, y, yp float64) float64 { return k * math.Sqrt(1+yp*yp) }
	miss := func(s float64) float64 {
		yb, _ := Shoot(f, 0, l, 0, s, 100)
		return yb
	}
	fmt.Printf("miss at s = 0: %.3f m, at s = -0.2: %.3f m\n", miss(0), miss(-0.2))
	s, n, _ := Secant(miss, 0, -0.2, 1e-12, 50)
	fmt.Printf("s = %.12f after %d steps, exact %.12f\n", s, n, -math.Sinh(k*l/2))
	ym, _ := Shoot(f, 0, l/2, 0, s, 50)
	fmt.Printf("sag %.4f m, exact %.4f m, parabola %.4f m\n", -ym, (math.Cosh(k*l/2)-1)/k, k*l*l/8)
	// Output:
	// miss at s = 0: 30.100 m, at s = -0.2: -29.705 m
	// s = -0.100166750020 after 5 steps, exact -0.100166750020
	// sag 7.5063 m, exact 7.5063 m, parabola 7.5000 m
}

// endregion

// region boxshoot

// The levels of a box, shot from the left wall with the slope 1; the
// unknown is the energy ε.
func Example_boxShoot() {
	// ψ'' = -εψ on [0, 1], ψ(0) = ψ(1) = 0
	end := func(n int) func(float64) float64 {
		return func(eps float64) float64 {
			f := func(x, y, yp float64) float64 { return -eps * y }
			yb, _ := Shoot(f, 0, 1, 0, 1, n)
			return yb
		}
	}
	for _, eps := range []float64{9, 10} {
		fmt.Printf("eps = %2.0f: psi(1) = %+.6f\n", eps, end(100)(eps))
	}
	fmt.Printf("levels up to 100: %.6f\n", Levels(end(100), 1, 100, 1, 1e-12))
	for _, n := range []int{10, 20, 40} {
		e1, _, _ := Secant(end(n), 9, 10, 1e-13, 50)
		fmt.Printf("%2d steps: eps1 - pi^2 = %.2e\n", n, e1-math.Pi*math.Pi)
	}
	// Output:
	// eps =  9: psi(1) = +0.047040
	// eps = 10: psi(1) = -0.006541
	// levels up to 100: [9.869605 39.478428 88.826556]
	// 10 steps: eps1 - pi^2 = 1.55e-03
	// 20 steps: eps1 - pi^2 = 9.93e-05
	// 40 steps: eps1 - pi^2 = 6.25e-06
}

// endregion

// region harmonic

// The harmonic well in its own units, shot from x = -6 with ψ = 0 and a
// tiny slope, to x = 6 in 1200 steps.
func Example_harmonicShoot() {
	// ψ'' = (x² - ε)ψ
	end := func(eps float64) float64 {
		f := func(x, y, yp float64) float64 { return (x*x - eps) * y }
		yb, _ := Shoot(f, -6, 6, 0, 1e-6, 1200)
		return yb
	}
	for _, eps := range []float64{0.9, 1, 1.1} {
		fmt.Printf("eps = %.1f: psi(6) = %+.1e\n", eps, end(eps))
	}
	fmt.Printf("levels up to 8: %.9f\n", Levels(end, 0.1, 8, 0.05, 1e-13))
	// Output:
	// eps = 0.9: psi(6) = +6.9e+06
	// eps = 1.0: psi(6) = +5.7e-03
	// eps = 1.1: psi(6) = -4.3e+06
	// levels up to 8: [1.000000000 3.000000002 5.000000007 7.000000018]
}

// endregion

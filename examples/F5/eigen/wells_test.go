package eigen

import (
	"fmt"
	"math"
)

// squareLevels returns the two lowest levels of a square well of depth v0 and
// width w from the matching conditions of Chapter 3, without their poles,
// for the constant c = ħ²/(2m).
func squareLevels(v0, w, c float64) (e0, e1 float64) {
	a := w / 2
	z0 := a * math.Sqrt(v0/c)
	eta := func(x float64) float64 { return math.Sqrt(z0*z0 - x*x) }
	even := Levels(func(x float64) float64 { return x*math.Sin(x) - eta(x)*math.Cos(x) }, 1e-9, z0, 0.01, 1e-14)
	odd := Levels(func(x float64) float64 { return x*math.Cos(x) + eta(x)*math.Sin(x) }, 1e-9, z0, 0.01, 1e-14)
	return -v0 + c*math.Pow(even[0]/a, 2), -v0 + c*math.Pow(odd[0]/a, 2)
}

// region jump

// The square well of the LED without the field, on grids whose points fall
// on the walls. On a wall point V takes the value outside, 0, or the mean of
// the two sides, -v0/2.
func Example_jump() {
	c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
	v0, w := 0.5, 3.0
	e0, _ := squareLevels(v0, w, c)
	wall := func(onWall float64) func(float64) float64 {
		return func(z float64) float64 {
			switch d := math.Abs(z) - w/2; {
			case math.Abs(d) < 1e-9:
				return onWall
			case d < 0:
				return -v0
			}
			return 0
		}
	}
	fmt.Printf("matching: %.6f eV\n", e0)
	for _, n := range []int{200, 400, 800, 1600} { // intervals on [-10, 10] nm
		d, e, h := Hamiltonian(wall(0), c, -10, 10, n-1)
		dm, em, _ := Hamiltonian(wall(-v0/2), c, -10, 10, n-1)
		narrow, _ := squareLevels(v0, w-h, c)
		fmt.Printf("h = %.4f nm: V = 0 %+.3e, mean %+.3e eV; width w - h %+.3e eV\n", h,
			Eigenvalue(d, e, 0)-e0, Eigenvalue(dm, em, 0)-e0, narrow-e0)
	}
	// Output:
	// matching: -0.389829 eV
	// h = 0.1000 nm: V = 0 +4.878e-03, mean +1.347e-04 eV; width w - h +5.090e-03 eV
	// h = 0.0500 nm: V = 0 +2.452e-03, mean +3.374e-05 eV; width w - h +2.503e-03 eV
	// h = 0.0250 nm: V = 0 +1.229e-03, mean +8.440e-06 eV; width w - h +1.241e-03 eV
	// h = 0.0125 nm: V = 0 +6.150e-04, mean +2.110e-06 eV; width w - h +6.182e-04 eV
}

// endregion

// region harmonic

// The ground level of the harmonic well -ψ" + x²ψ = εψ, whose levels are
// ε = 2n + 1, on grids from -6 to 6 with the step h.
func Example_harmonicGrid() {
	v := func(x float64) float64 { return x * x }
	eps := func(h float64) float64 {
		d, e, _ := Hamiltonian(v, 1, -6, 6, int(math.Round(12/h))-1)
		return Eigenvalue(d, e, 0)
	}
	for _, h := range []float64{0.1, 0.05, 0.025} {
		fmt.Printf("h = %.3f: %.9f, error %.3e, -h^2/16 = %.3e\n", h, eps(h), eps(h)-1, -h*h/16)
	}
	r := (4*eps(0.05) - eps(0.1)) / 3
	fmt.Printf("Richardson from 0.1 and 0.05: %.9f\n", r)
	fmt.Printf("h = 0.0025: %.9f\n", eps(0.0025))
	// Output:
	// h = 0.100: 0.999374609, error -6.254e-04, -h^2/16 = -6.250e-04
	// h = 0.050: 0.999843726, error -1.563e-04, -h^2/16 = -1.563e-04
	// h = 0.025: 0.999960936, error -3.906e-05, -h^2/16 = -3.906e-05
	// Richardson from 0.1 and 0.05: 1.000000098
	// h = 0.0025: 0.999999609
}

// endregion

// region quartic

// The levels of the quartic well -ψ" + x⁴ψ = εψ, which has no formula, on
// grids from -5 to 5, with Richardson's step from h to h/2.
func Example_quartic() {
	v := func(x float64) float64 { return x * x * x * x }
	lev := func(h float64, k int) float64 {
		d, e, _ := Hamiltonian(v, 1, -5, 5, int(math.Round(10/h))-1)
		return Eigenvalue(d, e, k)
	}
	for k := 0; k < 4; k++ {
		a, b := lev(0.01, k), lev(0.005, k)
		wkb := math.Pow((float64(k)+0.5)*math.Pi/1.748038, 4.0/3)
		fmt.Printf("n = %d: h = 0.01 %.7f, 0.005 %.7f, Richardson %.9f; WKB %.4f\n", k, a, b, (4*b-a)/3, wkb)
	}
	// Output:
	// n = 0: h = 0.01 1.0603503, 0.005 1.0603591, Richardson 1.060362090; WKB 0.8671
	// n = 1: h = 0.01 3.7995882, 0.005 3.7996518, Richardson 3.799673030; WKB 3.7519
	// n = 2: h = 0.01 7.4554110, 0.005 7.4556262, Richardson 7.455697939; WKB 7.4140
	// n = 3: h = 0.01 11.6440720, 0.005 11.6445771, Richardson 11.644745514; WKB 11.6115
}

// endregion

// region spurious

// The well of the LED with the field of 1.2 MV/cm laid over the whole box
// from -10 to 10 nm instead of only the well. The lowest eigenvalues belong
// to states held against the wall of the box at -10 nm, where the tilt has
// brought V below the floor of the well; <z> tells where each state sits.
func Example_spurious() {
	c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
	v0, w, f := 0.5, 3.0, 1.2
	v := func(z float64) float64 {
		u := 0.1 * f * z
		if math.Abs(z) < w/2 {
			u -= v0
		}
		return u
	}
	d, e, h := Hamiltonian(v, c, -10, 10, 3999)
	for k := 0; k < 4; k++ {
		lam := Eigenvalue(d, e, k)
		psi := Vector(d, e, lam)
		z := 0.0
		for i, p := range psi {
			z += p * p * (-10 + float64(i+1)*h)
		}
		fmt.Printf("level %d: %.4f eV, <z> = %+.2f nm\n", k, lam, z)
	}
	// Output:
	// level 0: -0.8610 eV, <z> = -8.12 nm
	// level 1: -0.6073 eV, <z> = -6.70 nm
	// level 2: -0.4326 eV, <z> = -1.42 nm
	// level 3: -0.3915 eV, <z> = -4.83 nm
}

// endregion

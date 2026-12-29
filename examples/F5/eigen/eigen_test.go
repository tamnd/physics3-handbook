package eigen

import (
	"fmt"
	"math"
)

// region box

// The levels of a box on a grid of 10 inner points: the matrix of minus the
// second derivative, with ψ = 0 at both walls, against the levels (kπ)² of
// the box.
func Example_box() {
	n := 10
	h := 1 / float64(n+1)
	d, e := make([]float64, n), make([]float64, n-1)
	for i := range d {
		d[i] = 2 / (h * h)
		if i < n-1 {
			e[i] = -1 / (h * h)
		}
	}
	for k := 0; k < n; k++ {
		lam := Eigenvalue(d, e, k)
		exact := math.Pow(float64(k+1)*math.Pi, 2)
		fmt.Printf("k = %2d: %8.3f, exact %8.3f, ratio %.3f\n", k+1, lam, exact, lam/exact)
	}
	u := Vector(d, e, Eigenvalue(d, e, 0))
	fmt.Printf("ground state: %.4f\n", u[:5])
	// Output:
	// k =  1:    9.803, exact    9.870, ratio 0.993
	// k =  2:   38.417, exact   39.478, ratio 0.973
	// k =  3:   83.524, exact   88.826, ratio 0.940
	// k =  4:  141.470, exact  157.914, ratio 0.896
	// k =  5:  207.560, exact  246.740, ratio 0.841
	// k =  6:  276.440, exact  355.306, ratio 0.778
	// k =  7:  342.530, exact  483.611, ratio 0.708
	// k =  8:  400.476, exact  631.655, ratio 0.634
	// k =  9:  445.583, exact  799.438, ratio 0.557
	// k = 10:  474.197, exact  986.960, ratio 0.480
	// ground state: [0.1201 0.2305 0.3223 0.3879 0.4221]
}

// endregion

// region boxerror

// The error of the lowest level of the box against the step h, with the
// leading term -π⁴h²/12.
func Example_boxError() {
	for _, n := range []int{10, 20, 40, 80, 160} {
		h := 1 / float64(n+1)
		d, e := make([]float64, n), make([]float64, n-1)
		for i := range d {
			d[i] = 2 / (h * h)
			if i < n-1 {
				e[i] = -1 / (h * h)
			}
		}
		err := Eigenvalue(d, e, 0) - math.Pi*math.Pi
		fmt.Printf("n = %3d, h = %.5f: error %.4e, -pi^4 h^2/12 = %.4e\n", n, h, err, -math.Pow(math.Pi, 4)*h*h/12)
	}
	// Output:
	// n =  10, h = 0.09091: error -6.6904e-02, -pi^4 h^2/12 = -6.7086e-02
	// n =  20, h = 0.04762: error -1.8393e-02, -pi^4 h^2/12 = -1.8407e-02
	// n =  40, h = 0.02439: error -4.8280e-03, -pi^4 h^2/12 = -4.8289e-03
	// n =  80, h = 0.01235: error -1.2372e-03, -pi^4 h^2/12 = -1.2372e-03
	// n = 160, h = 0.00621: error -3.1316e-04, -pi^4 h^2/12 = -3.1316e-04
}

// endregion

// region well

// The levels of an electron in a well of In0.16Ga0.84N 3 nm wide in GaN,
// 0.5 eV deep, with the effective mass 0.18 mₑ, on 3999 points from -10 to
// 10 nm, without a field and in the field of 1.2 MV/cm.
func Example_tiltedWell() {
	c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
	v0, w := 0.5, 3.0
	// the matching conditions of the square well, without the poles, for F = 0
	a := w / 2
	z0 := a * math.Sqrt(v0/c)
	eta := func(x float64) float64 { return math.Sqrt(z0*z0 - x*x) }
	even := Levels(func(x float64) float64 { return x*math.Sin(x) - eta(x)*math.Cos(x) }, 1e-9, z0, 0.01, 1e-13)
	odd := Levels(func(x float64) float64 { return x*math.Cos(x) + eta(x)*math.Sin(x) }, 1e-9, z0, 0.01, 1e-13)
	fmt.Printf("z0 = %.4f, matching: %.4f, %.4f eV\n", z0, -v0+c*math.Pow(even[0]/a, 2), -v0+c*math.Pow(odd[0]/a, 2))
	for _, f := range []float64{0, 1.2} { // MV/cm, that is 0.1 V/nm
		v := func(z float64) float64 {
			if math.Abs(z) < w/2 {
				return -v0 + 0.1*f*z
			}
			return 0
		}
		d, e, _ := Hamiltonian(v, c, -10, 10, 3999)
		fmt.Printf("F = %.1f MV/cm: %.4f, %.4f eV; next %.4f eV\n", f, Eigenvalue(d, e, 0), Eigenvalue(d, e, 1),
			Eigenvalue(d, e, 2))
	}
	// Output:
	// z0 = 2.3054, matching: -0.3898, -0.1055 eV
	// F = 0.0 MV/cm: -0.3896, -0.1048 eV; next 0.0251 eV
	// F = 1.2 MV/cm: -0.4063, -0.0954 eV; next 0.0250 eV
}

// endregion

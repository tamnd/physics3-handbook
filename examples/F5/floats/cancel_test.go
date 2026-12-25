// The tests of F5 Chapter 2, section 4: three subtractions of close numbers and the forms that avoid them.
package floats

import (
	"fmt"
	"math"
	"testing"
)

// region onecosexample
func Example_oneMinusCos() {
	for _, x := range []float64{1e-5, 1e-7, 1e-8} {
		fmt.Printf("%g %.10e %.10e\n", x, OneMinusCos(x), OneMinusCosHalf(x))
	}
	// Output:
	// 1e-05 5.0000004137e-11 5.0000000000e-11
	// 1e-07 4.9960036108e-15 5.0000000000e-15
	// 1e-08 0.0000000000e+00 5.0000000000e-17
}

// endregion

// TestOneMinusCos compares both forms with the series x^2/2 - x^4/24 + x^6/720,
// which is exact to double precision for x below 0.01.
func TestOneMinusCos(t *testing.T) {
	eps := math.Ldexp(1, -52)
	for x := 1e-9; x < 1e-2; x *= 1.7 {
		want := x * x / 2 * (1 - x*x/12*(1-x*x/30))
		if r := math.Abs(OneMinusCosHalf(x)-want) / want; r > 2*eps {
			t.Errorf("OneMinusCosHalf(%g): relative error %.3g", x, r)
		}
		// the form as written: an error near eps/x^2, never much more
		if r := math.Abs(OneMinusCos(x)-want) / want; r > 2*eps/(x*x) {
			t.Errorf("OneMinusCos(%g): relative error %.3g above 2 eps/x^2", x, r)
		}
	}
}

// region rootsexample
func ExampleRoots() {
	fmt.Println(RootsSchool(1, -1e8, 1))
	fmt.Println(Roots(1, -1e8, 1))
	// Output:
	// 1e+08 7.450580596923828e-09
	// 1e+08 1e-08
}

// endregion

// TestRoots checks the sum and the product of the roots, -b/a and c/a,
// for quadratics whose roots are far apart and close together.
func TestRoots(t *testing.T) {
	cases := [][3]float64{{1, -1e8, 1}, {1, 1e8, 1}, {2, -3, 1}, {1, -2.000001, 1}, {-1, 5, 7}, {1e-3, 1e5, -2}}
	for _, q := range cases {
		a, b, c := q[0], q[1], q[2]
		l, s := Roots(a, b, c)
		if !near(l+s, -b/a, 1e-15) || !near(l*s, c/a, 1e-15) {
			t.Errorf("Roots(%g, %g, %g) = %.17g, %.17g", a, b, c, l, s)
		}
	}
}

func near(x, y, rel float64) bool { return math.Abs(x-y) <= rel*math.Abs(y) }

// region climbexample
func Example_climb() {
	gm, r := 3.986004418e14, 6.371e6 // m^3/s^2 and m, for the Earth
	for _, h := range []float64{1, 1e-3, 1e-6} {
		fmt.Printf("%g %.10g %.10g\n", h, ClimbDiff(gm, r, h), Climb(gm, r, h))
	}
	// Output:
	// 1 9.820248947 9.820248946
	// 0.001 0.009820252657 0.009820250486
	// 1e-06 9.819865227e-06 9.820250487e-06
}

// endregion

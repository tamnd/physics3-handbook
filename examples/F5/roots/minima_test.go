// The tests of F5 Chapter 3, section 4: the numbers that the text prints for minima.
package roots

import (
	"fmt"
	"math"
	"testing"
)

// rmin is the minimum of the Lennard-Jones potential, 2^(1/6) in units of σ.
var rmin = math.Pow(2, 1.0/6)

// region goldenexample
func ExampleGolden() {
	fmt.Printf("r_m = %.16f, V''(r_m) = %.6f\n", rmin, LJ2(rmin))
	for _, tol := range []float64{1e-4, 1e-8, 1e-12} {
		r, n := Golden(LJ, 1, 2, tol)
		fmt.Printf("tol %g: r = %.16f after %d steps, error %9.2e\n", tol, r, n, r-rmin)
	}
	// Output:
	// r_m = 1.1224620483093730, V''(r_m) = 57.146438
	// tol 0.0001: r = 1.1224454386712108 after 20 steps, error -1.66e-05
	// tol 1e-08: r = 1.1224620502261531 after 39 steps, error  1.92e-09
	// tol 1e-12: r = 1.1224620497030204 after 58 steps, error  1.39e-09
}

// endregion

// region ljnewton
func ExampleNewton_minimum() {
	for _, r0 := range []float64{1, 1.3} {
		r := r0
		for n := 1; n <= 7; n++ {
			r -= LJ1(r) / LJ2(r) // Newton's step on V'
			fmt.Printf("%d %.16f %9.2e\n", n, r, r-rmin)
		}
	}
	// Output:
	// 1 1.0526315789473684 -6.98e-02
	// 2 1.0934930712316753 -2.90e-02
	// 3 1.1161217779234613 -6.34e-03
	// 4 1.1221046301778574 -3.57e-04
	// 5 1.1224608568004029 -1.19e-06
	// 6 1.1224620482960928 -1.33e-11
	// 7 1.1224620483093728 -2.22e-16
	// 1 1.7718811920854813  6.49e-01
	// 2 2.0409416814190484  9.18e-01
	// 3 2.3397950754404495  1.22e+00
	// 4 2.6776245715554037  1.56e+00
	// 5 3.0619397304838962  1.94e+00
	// 6 3.5002737290340633  2.38e+00
	// 7 4.0007798721385175  2.88e+00
}

// endregion

func TestGolden(t *testing.T) {
	// a parabola: the minimum at 0.3 is found to the square root of the gap at f(0.3) = 1
	f := func(x float64) float64 { return 1 + (x-0.3)*(x-0.3) }
	if x, _ := Golden(f, 2, -1, 1e-12); math.Abs(x-0.3) > 2e-8 {
		t.Errorf("Golden(parabola) = %v", x)
	}
	// each step keeps 1/φ of the bracket
	if _, n := Golden(f, -1, 2, 3.01*math.Pow(invPhi, 30)); n != 30 {
		t.Errorf("steps = %d, want 30", n)
	}
	// the floor: V cannot tell r from r_m within √(2·2^-54/V''(r_m)) = 1.39e-9
	if r, _ := Golden(LJ, 1, 2, 0); math.Abs(r-rmin) > 2e-9 {
		t.Errorf("Golden(LJ) = %v", r)
	}
}

func TestNewtonMinimum(t *testing.T) {
	r, _, err := Newton(LJ1, LJ2, 1, 1e-15, 50)
	if err != nil || math.Abs(r-rmin) > 4e-16 || LJ2(r) <= 0 {
		t.Errorf("Newton(V') from 1 = %v, %v", r, err)
	}
	// beyond the inflection at (26/7)^(1/6) = 1.2445 the steps run outward
	if r, _, err := Newton(LJ1, LJ2, 1.3, 1e-15, 50); err == nil || r < 100 {
		t.Errorf("Newton(V') from 1.3 = %v, %v", r, err)
	}
}

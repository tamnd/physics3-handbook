// The tests of F5 Chapter 2, section 5: the period of a pendulum and the Lennard-Jones potential in reduced units.
package floats

import (
	"fmt"
	"math"
	"testing"
)

// region periodexample
func ExamplePeriod() {
	for _, deg := range []float64{10, 90, 170} {
		fmt.Printf("%3.0f %.4f\n", deg, Period(deg*math.Pi/180))
	}
	// Output:
	//  10 6.2952
	//  90 7.4163
	// 170 15.3270
}

// endregion

// TestPeriod compares Period with the series 2 pi (1 + a^2/16 + 11 a^4/3072)
// for small amplitudes a.
func TestPeriod(t *testing.T) {
	for _, a := range []float64{1e-4, 0.01, 0.05} {
		want := 2 * math.Pi * (1 + a*a/16 + 11*a*a*a*a/3072)
		if got := Period(a); !near(got, want, 1e-9) {
			t.Errorf("Period(%g) = %.15g, series %.15g", a, got, want)
		}
	}
}

func TestLJ(t *testing.T) {
	rmin := math.Pow(2, 1.0/6)
	if LJ(1) != 0 || !near(LJ(rmin), -1, 1e-15) || LJ(rmin*0.999) < LJ(rmin) || LJ(rmin*1.001) < LJ(rmin) {
		t.Errorf("LJ(1) = %g, LJ(2^(1/6)) = %.17g", LJ(1), LJ(rmin))
	}
}

// region argon
func Example_argon() {
	const u, kB = 1.66053906660e-27, 1.380649e-23 // kg, J/K
	m, eps, sigma := 39.948*u, 120*kB, 0.34e-9    // argon: kg, J, m
	fmt.Printf("tau = %.4g s\n", sigma*math.Sqrt(m/eps))
	r := float32(0.38e-9) // a distance in metres, in float32
	r6 := r * r * r * r * r * r
	fmt.Println(r6, 1/(r6*r6), LJ(0.38/0.34))
	// Output:
	// tau = 2.151e-12 s
	// 0 +Inf -0.9993172807181516
}

// endregion

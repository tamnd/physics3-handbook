// The tests of F5 Chapter 3, sections 5 and 6: the roots of physics and the lab.
package roots

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"
)

// region wienexample
func ExampleWienX() {
	x, n := WienX()
	c2 := PlanckH * LightC / BoltzK // hc/k, m K
	fmt.Printf("x = %.15f after %d steps\n", x, n)
	fmt.Printf("hc/k = %.10e m K, b = hc/(xk) = %.10e m K\n", c2, c2/x)
	g := 5.0
	for k := 1; k <= 4; k++ {
		g = 5 * (1 - math.Exp(-g)) // the fixed-point iteration
		fmt.Printf("%d %.15f %9.2e\n", k, g, g-x)
	}
	// Output:
	// x = 4.965114231744277 after 4 steps
	// hc/k = 1.4387768775e-02 m K, b = hc/(xk) = 2.8977719552e-03 m K
	// 1 4.966310265004573  1.20e-03
	// 2 4.965155931341398  4.17e-05
	// 3 4.965115686436428  1.45e-06
	// 4 4.965114282492292  5.07e-08
}

// endregion

// region l1example
func ExampleL1() {
	mu := 1 / (SunEarth + 1)
	r, n, _ := L1(mu)
	h := math.Cbrt(mu / 3)
	fmt.Printf("mu = %.6e\n", mu)
	fmt.Printf("Hill: r = %.10f, %.0f km\n", h, h*AU/1e3)
	fmt.Printf("root: r = %.10f, %.0f km, %d evaluations\n", r, r*AU/1e3, n)
	// Output:
	// mu = 3.040423e-06
	// Hill: r = 0.0100447147, 1502668 km
	// root: r = 0.0100109772, 1497621 km, 10 evaluations
}

// endregion

// region wellexample
func ExampleWellLevels() {
	const a, v0 = 0.5e-9, 2.0 // the half width (m) and the depth (eV)
	hbar := PlanckH / (2 * math.Pi)
	z0 := a * math.Sqrt(2*ElectronM*v0*ElectronV) / hbar
	inf := hbar * hbar / (2 * ElectronM * a * a) / ElectronV // eV, times ξ² for the infinite well
	fmt.Printf("z0 = %.6f, %d levels\n", z0, int(math.Ceil(2*z0/math.Pi)))
	for k, x := range WellLevels(z0) {
		xi := float64(k+1) * math.Pi / 2 // the infinite well
		fmt.Printf("xi = %.6f: %.6f eV above the bottom (infinite well %.6f eV)\n", x, v0*x*x/(z0*z0), inf*xi*xi)
	}
	// Output:
	// z0 = 3.622626, 3 levels
	// xi = 1.225652: 0.228938 eV above the bottom (infinite well 0.376030 eV)
	// xi = 2.412735: 0.887160 eV above the bottom (infinite well 1.504121 eV)
	// xi = 3.450811: 1.814786 eV above the bottom (infinite well 3.384271 eV)
}

// endregion

func TestWellLevels(t *testing.T) {
	for _, z0 := range []float64{0.1, 1, 1.57, 1.58, 3.1, 3.2, 8, 20} {
		xs := WellLevels(z0)
		if n := int(math.Ceil(2 * z0 / math.Pi)); len(xs) != n {
			t.Errorf("z0 = %g: %d levels, want %d", z0, len(xs), n)
		}
		for k, x := range xs {
			eta := math.Sqrt(z0*z0 - x*x)
			r := x*math.Tan(x) - eta // even
			if k%2 == 1 {
				r = -x/math.Tan(x) - eta // odd
			}
			if math.Abs(r) > 1e-9*(1+z0) {
				t.Errorf("z0 = %g, level %d: residual %g", z0, k, r)
			}
		}
	}
}

// The lab: a weight of 200 g on a string of 0.500 m, a pulley 0.800 m away.
const labM, labL, labD = 0.200, 0.500, 0.800

// labMasses are the second weights of the lab, kg, and labReadings the
// simulated readings of the angle, degrees, made by TestLabReadings.
var (
	labMasses   = []float64{0.050, 0.100, 0.150, 0.200, 0.250}
	labReadings = []float64{14.0, 29.5, 49.0, 63.0, 68.5}
)

// TestLabReadings checks that the readings of the lab are the angles of
// HangAngle with a normal error of 1° added, from a generator with a fixed
// seed, rounded to 0.5° as on a protractor. They are simulated, not measured.
func TestLabReadings(t *testing.T) {
	rng := rand.New(rand.NewPCG(6, 2027))
	for i, mm := range labMasses {
		th, _, _ := HangAngle(labM, labL, mm, labD)
		r := math.Round(2*(th*180/math.Pi+rng.NormFloat64())) / 2
		if r != labReadings[i] {
			t.Errorf("M = %g kg: reading %.1f, table %.1f", mm, r, labReadings[i])
		}
	}
}

// region hangexample
func ExampleHangAngle() {
	deg := 180 / math.Pi
	for i, mm := range labMasses {
		th, _, _ := HangAngle(labM, labL, mm, labD)
		flat := math.Atan(mm/labM) * deg // a horizontal pull
		fmt.Printf("M = %3.0f g: %7.4f° (tan = M/m: %6.3f°), reading %4.1f°\n", mm*1e3, th*deg, flat, labReadings[i])
	}
	// how the angle at M = 100 g moves with each input
	th, _, _ := HangAngle(labM, labL, 0.1, labD)
	for _, p := range []struct {
		name        string
		m, l, mm, d float64
	}{{"m + 1 g", labM + 0.001, labL, 0.1, labD}, {"M + 1 g", labM, labL, 0.101, labD},
		{"l + 2 mm", labM, labL + 0.002, 0.1, labD}, {"d + 2 mm", labM, labL, 0.1, labD + 0.002}} {
		t2, _, _ := HangAngle(p.m, p.l, p.mm, p.d)
		fmt.Printf("%-9s %+8.4f°\n", p.name, (t2-th)*deg)
	}
	// Output:
	// M =  50 g: 13.4019° (tan = M/m: 14.036°), reading 14.0°
	// M = 100 g: 29.6338° (tan = M/m: 26.565°), reading 29.5°
	// M = 150 g: 47.6805° (tan = M/m: 36.870°), reading 49.0°
	// M = 200 g: 61.6924° (tan = M/m: 45.000°), reading 63.0°
	// M = 250 g: 69.4129° (tan = M/m: 51.340°), reading 68.5°
	// m + 1 g    -0.1755°
	// M + 1 g    +0.3534°
	// l + 2 mm   -0.0151°
	// d + 2 mm   +0.0092°
}

// endregion

// TestHangScale checks that only the ratio of the masses matters: a scale
// that reads both masses 1 percent high leaves the angle as it was.
func TestHangScale(t *testing.T) {
	a, _, _ := HangAngle(labM, labL, 0.1, labD)
	b, _, _ := HangAngle(1.01*labM, labL, 1.01*0.1, labD)
	if math.Abs(a-b) > 1e-12 {
		t.Errorf("angle moved by %g rad", b-a)
	}
}

package eigen

import (
	"fmt"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
	"strings"
	"testing"
)

// region rulerfit

// rulerFit fits the line 1/sqrt(f) = (L + delta)/sqrt(K) to the free lengths
// l, in cm, and the tones f, in Hz, by least squares, and returns K in Hz cm²,
// the clamp offset delta in cm, and their standard errors from the scatter
// about the line.
func rulerFit(l, f []float64) (k, delta, dk, ddelta float64) {
	n := float64(len(l))
	var sx, sy, sxx, sxy float64
	for i := range l {
		y := 1 / math.Sqrt(f[i])
		sx, sy, sxx, sxy = sx+l[i], sy+y, sxx+l[i]*l[i], sxy+l[i]*y
	}
	dd := n*sxx - sx*sx
	s := (n*sxy - sx*sy) / dd // the slope 1/sqrt(K)
	c := (sy - s*sx) / n      // the intercept delta/sqrt(K)
	var r2, sl float64
	for i := range l {
		r := 1/math.Sqrt(f[i]) - s*l[i] - c
		r2 += r * r
	}
	sig := math.Sqrt(r2 / (n - 2)) // the scatter of 1/sqrt(f) about the line
	k, delta = 1/(s*s), c/s
	for i := range l {
		sl += (l[i] + delta) * (l[i] + delta)
	}
	// the errors of the slope and the intercept are correlated; for delta
	// = c/s they combine into the sum of (L + delta)²
	dk = 2 * k * sig * math.Sqrt(n/dd) / s
	ddelta = sig / s * math.Sqrt(sl/dd)
	return k, delta, dk, ddelta
}

// endregion

// region rulersimulate

// Example_rulerSimulate makes the SIMULATED readings of the lab: a ruler with
// K = 7800 Hz cm² that the clamp lets move as if it were 0.4 cm longer, set
// to free lengths read to 0.5 mm, and its tone read from the phone to
// 0.5 percent.
func Example_rulerSimulate() {
	rng := rand.New(rand.NewPCG(9, 2033))
	const k, delta = 7800.0, 0.4
	fmt.Print("L (cm), f (Hz):")
	for l := 5.0; l <= 12; l++ {
		lt := l + 0.05*rng.NormFloat64()
		f := k / ((lt + delta) * (lt + delta)) * (1 + 0.005*rng.NormFloat64())
		fmt.Printf(" %.0f %.1f,", l, f)
	}
	fmt.Println()
	// Output:
	// L (cm), f (Hz): 5 265.9, 6 189.1, 7 139.6, 8 108.1, 9 89.2, 10 72.2, 11 59.2, 12 50.6,
}

// endregion

// region rulerlab

// Example_rulerLab fits the SIMULATED readings of Example_rulerSimulate. The
// product f L² would be K for an ideal clamp; it creeps up with L because the
// clamp adds delta to every length. From K the thickness of the ruler
// follows, with the E and rho of stainless steel and b1 = 1.8751.
func Example_rulerLab() {
	l := []float64{5, 6, 7, 8, 9, 10, 11, 12}                          // cm
	f := []float64{265.9, 189.1, 139.6, 108.1, 89.2, 72.2, 59.2, 50.6} // Hz
	fmt.Print("f L^2 (Hz cm^2):")
	for i := range l {
		fmt.Printf(" %.0f", f[i]*l[i]*l[i])
	}
	fmt.Println()
	k, delta, dk, dd := rulerFit(l, f)
	fmt.Printf("K = %.0f +- %.0f Hz cm^2, delta = %.2f +- %.2f cm\n", k, dk, delta, dd)
	const e, rho, b1 = 193e9, 7930.0, 1.8751040687
	t := k * 1e-4 * 2 * math.Pi / (b1 * b1 * math.Sqrt(e/(12*rho)))
	fmt.Printf("thickness from K: %.3f mm\n", 1000*t)
	fmt.Printf("predicted at 20 cm: %.1f Hz\n", k/((20+delta)*(20+delta)))
	// Output:
	// f L^2 (Hz cm^2): 6648 6808 6840 6918 7225 7220 7163 7286
	// K = 7820 +- 126 Hz cm^2, delta = 0.44 +- 0.07 cm
	// thickness from K: 0.981 mm
	// predicted at 20 cm: 18.7 Hz
}

// endregion

// region myruler

// TestMyRuler fits your own readings of lab:bvp-ruler-tones. Run it from the
// folder examples as
//
//	RULER_L="5 6 7 8 9 10 11 12" RULER_F="265.9 189.1 139.6 108.1 89.2 72.2 59.2 50.6" \
//	    go test ./F5/eigen -run TestMyRuler -v
//
// RULER_L holds the free lengths in cm and RULER_F the tones in Hz, in the
// same order; at least three of each. RULER_T, the thickness of the ruler in
// mm, may be added to compare K with the formula for stainless steel. Without
// RULER_L the test is skipped.
func TestMyRuler(t *testing.T) {
	if os.Getenv("RULER_L") == "" {
		t.Skip("set RULER_L and RULER_F to your readings")
	}
	nums := func(name string) []float64 {
		var x []float64
		for _, s := range strings.Fields(os.Getenv(name)) {
			v, err := strconv.ParseFloat(s, 64)
			if err != nil || v <= 0 {
				t.Fatalf("%s: %q is not a positive number", name, s)
			}
			x = append(x, v)
		}
		return x
	}
	l, f := nums("RULER_L"), nums("RULER_F")
	if len(l) != len(f) || len(l) < 3 {
		t.Fatalf("RULER_L and RULER_F must hold the same number of readings, at least 3; they hold %d and %d",
			len(l), len(f))
	}
	k, delta, dk, dd := rulerFit(l, f)
	var b strings.Builder
	fmt.Fprintf(&b, "K = %.0f +- %.0f Hz cm^2, delta = %.2f +- %.2f cm\n", k, dk, delta, dd)
	for i := range l {
		fit := k / ((l[i] + delta) * (l[i] + delta))
		fmt.Fprintf(&b, "L = %5.1f cm: f = %7.1f Hz, line %7.1f Hz (%+.1f percent)\n", l[i], f[i], fit,
			100*(f[i]/fit-1))
	}
	if os.Getenv("RULER_T") != "" {
		th := nums("RULER_T")[0] * 1e-3
		const e, rho, b1 = 193e9, 7930.0, 1.8751040687
		kt := b1 * b1 / (2 * math.Pi) * th * math.Sqrt(e/(12*rho)) * 1e4
		fmt.Fprintf(&b, "formula for steel %.2f mm thick: K = %.0f Hz cm^2\n", 1000*th, kt)
	}
	t.Log("\n" + b.String())
}

// endregion

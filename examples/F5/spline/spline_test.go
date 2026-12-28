package spline

import (
	"fmt"
	"math"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F5/diff"
)

// runge is the function of Runge, 1/(1 + 25x²).
func runge(x float64) float64 { return 1 / (1 + 25*x*x) }

// worst returns the largest |f - g| on 2001 equally spaced points of [-1, 1].
func worst(f, g func(float64) float64) float64 {
	e := 0.0
	for i := 0; i <= 2000; i++ {
		x := -1 + float64(i)/1000
		e = max(e, math.Abs(f(x)-g(x)))
	}
	return e
}

// region rungeexample
func ExampleLagrange() {
	fmt.Println("n   equal     Chebyshev  spline")
	for _, n := range []int{5, 9, 13, 17, 21} {
		xe, xc := Equal(-1, 1, n), Chebyshev(-1, 1, n)
		ye, yc := make([]float64, n), make([]float64, n)
		for i := range n {
			ye[i], yc[i] = runge(xe[i]), runge(xc[i])
		}
		pe := func(x float64) float64 { return Lagrange(xe, ye, x) }
		pc := func(x float64) float64 { return Lagrange(xc, yc, x) }
		fmt.Printf("%2d  %.2e  %.2e  %.2e\n", n, worst(runge, pe), worst(runge, pc), worst(runge, Natural(xe, ye).At))
	}
	// Output:
	// n   equal     Chebyshev  spline
	//  5  4.38e-01  4.02e-01  2.79e-01
	//  9  1.05e+00  1.71e-01  5.61e-02
	// 13  3.66e+00  6.92e-02  6.91e-03
	// 17  1.44e+01  3.26e-02  3.75e-03
	// 21  5.98e+01  1.53e-02  3.18e-03
}

// endregion

// region sprintexample
func ExampleSpline_Slope() {
	x, t, err := diff.Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
	if err != nil {
		fmt.Println(err)
		return
	}
	s := Natural(x, t)
	for xx := 10.0; xx <= 100; xx += 10 {
		fmt.Printf("%.0f m: %.2f m/s\n", xx, 1/s.Slope(xx))
	}
	top, at := 0.0, 0.0
	for k := 0; k <= 1000; k++ { // every 0.1 m
		if v := 1 / s.Slope(float64(k)/10); v > top {
			top, at = v, float64(k)/10
		}
	}
	fmt.Printf("top speed %.2f m/s at %.1f m\n", top, at)
	// Output:
	// 10 m: 7.39 m/s
	// 20 m: 11.59 m/s
	// 30 m: 11.17 m/s
	// 40 m: 11.94 m/s
	// 50 m: 12.12 m/s
	// 60 m: 12.31 m/s
	// 70 m: 12.28 m/s
	// 80 m: 12.21 m/s
	// 90 m: 12.07 m/s
	// 100 m: 11.83 m/s
	// top speed 12.37 m/s at 64.6 m
}

// endregion

func TestNaturalExact(t *testing.T) {
	// A natural spline reproduces a straight line, and it passes through its points.
	x := []float64{0, 1, 2.5, 3, 5}
	y := make([]float64, len(x))
	for i := range x {
		y[i] = 2 - 3*x[i]
	}
	s := Natural(x, y)
	for _, v := range []float64{0, 0.3, 1, 2.7, 4.9, 5} {
		if d := math.Abs(s.At(v) - (2 - 3*v)); d > 1e-14 {
			t.Errorf("At(%v) is off by %v", v, d)
		}
		if d := math.Abs(s.Slope(v) + 3); d > 1e-14 {
			t.Errorf("Slope(%v) is off by %v", v, d)
		}
	}
	z := []float64{1, -2, 0.5, 4, 3}
	s = Natural(x, z)
	for i := range x {
		if d := math.Abs(s.At(x[i]) - z[i]); d > 1e-14 {
			t.Errorf("At(x[%d]) is off by %v", i, d)
		}
	}
}

func TestLagrangeExact(t *testing.T) {
	// The polynomial through four points of a cubic is that cubic.
	f := func(x float64) float64 { return 1 - x + 2*x*x*x }
	xs := Chebyshev(-2, 3, 4)
	ys := make([]float64, 4)
	for i := range xs {
		ys[i] = f(xs[i])
	}
	for _, v := range []float64{-2, -0.7, 0, 1.3, 3} {
		if d := math.Abs(Lagrange(xs, ys, v) - f(v)); d > 1e-12 {
			t.Errorf("Lagrange(%v) is off by %v", v, d)
		}
	}
}

// region weightsexample
func ExampleSlopeWeights() {
	x, t, err := diff.Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
	if err != nil {
		fmt.Println(err)
		return
	}
	s := Natural(x, t)
	for _, at := range []float64{50, 64.6} {
		w := SlopeWeights(x, at)
		sum := 0.0
		for _, wi := range w {
			sum += wi * wi
		}
		v := 1 / s.Slope(at)
		fmt.Printf("%.1f m: v = %.2f m/s, u(v) = %.2f m/s\n", at, v, v*v*0.02*math.Sqrt(sum))
	}
	fmt.Printf("weights at 50 m (1/m): %.4f\n", SlopeWeights(x, 50))
	// Output:
	// 50.0 m: v = 12.12 m/s, u(v) = 0.35 m/s
	// 64.6 m: v = 12.37 m/s, u(v) = 0.56 m/s
	// weights at 50 m (1/m): [-0.0002 0.0014 -0.0057 0.0215 -0.0804 0.0000 0.0804 -0.0215 0.0057 -0.0014 0.0002]
}

// endregion

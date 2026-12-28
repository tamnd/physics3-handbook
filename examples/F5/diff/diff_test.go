package diff

import (
	"fmt"
	"math"
	"strings"
	"testing"
)

// region sinexample
func ExampleCentral() {
	d := math.Cos(1) // the exact derivative of sin at 1
	fmt.Println("h       forward     central")
	for k := 1; k <= 12; k++ {
		h := math.Pow(10, -float64(k))
		ef := Forward(math.Sin, 1, h) - d
		ec := Central(math.Sin, 1, h) - d
		fmt.Printf("1e-%02d  %+.2e  %+.2e\n", k, ef, ec)
	}
	// Output:
	// h       forward     central
	// 1e-01  -4.29e-02  -9.00e-04
	// 1e-02  -4.22e-03  -9.00e-06
	// 1e-03  -4.21e-04  -9.01e-08
	// 1e-04  -4.21e-05  -9.00e-10
	// 1e-05  -4.21e-06  -1.17e-11
	// 1e-06  -4.21e-07  +4.22e-11
	// 1e-07  -4.21e-08  -2.10e-10
	// 1e-08  -1.08e-08  +2.87e-09
	// 1e-09  -1.03e-07  -7.32e-08
	// 1e-10  -1.03e-07  -1.03e-07
	// 1e-11  -1.21e-06  -1.21e-06
	// 1e-12  -1.16e-04  -3.03e-05
}

// endregion

// region secondexample
func ExampleSecond() {
	for k := 1; k <= 6; k++ {
		h := math.Pow(10, -float64(k))
		fmt.Printf("1e-%d  %+.2e\n", k, Second(math.Sin, 1, h)+math.Sin(1))
	}
	// Output:
	// 1e-1  +7.01e-04
	// 1e-2  +7.01e-06
	// 1e-3  +7.01e-08
	// 1e-4  +3.03e-09
	// 1e-5  +7.58e-07
	// 1e-6  -7.81e-05
}

// endregion

// region bestexample
func ExampleBestCentral() {
	d := math.Cos(1)
	h, e := BestForward(math.Sin(1), -math.Sin(1))
	fmt.Printf("forward: h = %.2e, bound %.2e, error %+.2e\n", h, e, Forward(math.Sin, 1, h)-d)
	h, e = BestCentral(math.Sin(1), -math.Cos(1))
	fmt.Printf("central: h = %.2e, bound %.2e, error %+.2e\n", h, e, Central(math.Sin, 1, h)-d)
	// Output:
	// forward: h = 2.11e-08, bound 1.77e-08, error -9.07e-09
	// central: h = 8.03e-06, bound 1.74e-11, error -8.40e-12
}

// endregion

// region richexample
func ExampleRichardson() {
	d := math.Cos(1)
	for _, row := range Richardson(math.Sin, 1, 0.4, 5) {
		s := make([]string, len(row))
		for j, v := range row {
			s[j] = fmt.Sprintf("%+.2e", v-d)
		}
		fmt.Println(strings.Join(s, "  "))
	}
	// Output:
	// -1.43e-02
	// -3.59e-03  -2.87e-05
	// -9.00e-04  -1.80e-06  -6.84e-09
	// -2.25e-04  -1.13e-07  -1.07e-10  -2.39e-13
	// -5.63e-05  -7.03e-09  -1.67e-12  -6.66e-16  +2.22e-16
}

// endregion

// region orderexample
func ExampleOrder() {
	for _, m := range []struct {
		name string
		d    func(func(float64) float64, float64, float64) float64
	}{{"forward", Forward}, {"central", Central}} {
		a, b, c := m.d(math.Sin, 1, 0.1), m.d(math.Sin, 1, 0.05), m.d(math.Sin, 1, 0.025)
		fmt.Printf("%s: %.6f %.6f %.6f, order %.3f\n", m.name, a, b, c, Order(a, b, c))
	}
	// Output:
	// forward: 0.497364 0.519045 0.529728, order 1.021
	// central: 0.539402 0.540077 0.540246, order 1.999
}

// endregion

// region splitsexample
func ExampleSplits() {
	x, t, err := Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
	if err != nil {
		fmt.Println(err)
		return
	}
	time := func(xx float64) float64 { return t[int(math.Round(xx/10))] } // t(x) at the marks
	for k := 0; k+1 < len(x); k++ {
		fmt.Printf("%.0f m: %.2f m/s\n", (x[k]+x[k+1])/2, (x[k+1]-x[k])/(t[k+1]-t[k]))
	}
	fmt.Printf("at 50 m: forward %.2f, backward %.2f, central %.2f m/s\n",
		1/Forward(time, 50, 10), 1/Backward(time, 50, 10), 1/Central(time, 50, 10))
	// Output:
	// 5 m: 5.77 m/s
	// 15 m: 10.00 m/s
	// 25 m: 11.11 m/s
	// 35 m: 11.63 m/s
	// 45 m: 12.05 m/s
	// 55 m: 12.20 m/s
	// 65 m: 12.35 m/s
	// 75 m: 12.20 m/s
	// 85 m: 12.20 m/s
	// 95 m: 11.90 m/s
	// at 50 m: forward 12.20, backward 12.05, central 12.12 m/s
}

// endregion

func TestOrders(t *testing.T) {
	d := math.Cos(1)
	for _, h := range []float64{0.1, 0.01, 0.001} {
		ef := (Forward(math.Sin, 1, h) - d) / (-h * math.Sin(1) / 2)
		ec := (Central(math.Sin, 1, h) - d) / (-h * h * math.Cos(1) / 6)
		es := (Second(math.Sin, 1, h) + math.Sin(1)) / (h * h * math.Sin(1) / 12)
		if math.Abs(ef-1) > 0.1 || math.Abs(ec-1) > 0.01 || math.Abs(es-1) > 0.01 {
			t.Errorf("h %g: error ratios %g %g %g, want 1", h, ef, ec, es)
		}
	}
}

func TestRichardsonExact(t *testing.T) {
	// one Richardson step makes the central difference exact for polynomials of degree 4
	f := func(x float64) float64 { return x * x * x * x }
	tb := Richardson(f, 0.5, 0.25, 2)
	if math.Abs(tb[1][1]-0.5) > 1e-15 {
		t.Errorf("Richardson on x^4 at 0.5: %g, want 0.5", tb[1][1])
	}
}

func TestSplitsMissing(t *testing.T) {
	if _, _, err := Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Nobody"); err == nil {
		t.Error("Splits found an athlete who did not run")
	}
}

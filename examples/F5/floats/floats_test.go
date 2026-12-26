// The tests of F5 Chapter 2, sections 1 and 2: the wrap of an integer, the checked conversion to 16 bits, the
// bits and the spacing of a float64, and the clock of the Patriot against the table of the GAO report.
package floats

import (
	"fmt"
	"math"
	"testing"
)

// region wrap
func Example_wrap() {
	var n int16 = math.MaxInt16 // 32767
	n++                         // no error: the count wraps
	fmt.Println(n)
	// Output:
	// -32768
}

// endregion

// region toint16test
func TestToInt16(t *testing.T) {
	cases := []struct {
		x    float64
		want int16
		ok   bool
	}{
		{32767.9, 32767, true},
		{-32768.5, -32768, true},
		{32768, 0, false},
		{1e5, 0, false},
		{math.NaN(), 0, false},
	}
	for _, c := range cases {
		got, err := ToInt16(c.x)
		if got != c.want || (err == nil) != c.ok {
			t.Errorf("ToInt16(%g) = %d, %v", c.x, got, err)
		}
	}
}

// endregion

// region partsexample
func ExampleParts() {
	s, e, f := Parts(0.1)
	fmt.Printf("sign %d, exponent %d, fraction %#x\n", s, e, f)
	fmt.Printf("%.55f\n", 0.1)
	// Output:
	// sign 0, exponent 1019, fraction 0x999999999999a
	// 0.1000000000000000055511151231257827021181583404541015625
}

// endregion

func TestValue(t *testing.T) {
	for _, x := range []float64{0.1, 1, -2.5, 1e8, 9.80665, -1e-300, math.MaxFloat64} {
		if got := Value(Parts(x)); got != x {
			t.Errorf("Value(Parts(%g)) = %g", x, got)
		}
	}
}

// region tenths
func Example_tenths() {
	a, b := 0.1, 0.2
	fmt.Println(a+b, a+b == 0.3)
	fmt.Println(0.1 + 0.2) // constants: exact sum, then one rounding
	// Output:
	// 0.30000000000000004 false
	// 0.3
}

// endregion

// region tentimes
func Example_tenTimes() {
	s := 0.0
	for i := 0; i < 10; i++ {
		s += 0.1
	}
	fmt.Println(s, s == 1, 1-s)
	// Output:
	// 0.9999999999999999 false 1.1102230246251565e-16
}

// endregion

// region spacingexample
func ExampleSpacing() {
	for _, x := range []float64{1, 1e8, 1e16, 0} {
		fmt.Println(x, Spacing(x))
	}
	// Output:
	// 1 2.220446049250313e-16
	// 1e+08 1.4901161193847656e-08
	// 1e+16 2
	// 0 5e-324
}

// endregion

func TestSpacing(t *testing.T) {
	eps := math.Ldexp(1, -52)
	for _, x := range []float64{1, 1.5, 3, 1e8, 9.80665, 1e-300, 1e300} {
		if r := Spacing(x) / x; r < eps/2 || r > eps {
			t.Errorf("Spacing(%g)/%g = %g, outside eps/2 to eps", x, x, r)
		}
	}
	if Spacing(1) != eps {
		t.Errorf("Spacing(1) = %g, want 2^-52", Spacing(1))
	}
	if big := 9007199254740992.0; big+1 != big { // 2^53
		t.Errorf("2^53 + 1 = %g, want 2^53", big+1)
	}
}

func TestRange(t *testing.T) {
	big := math.MaxFloat64
	if !math.IsInf(big*2, 1) || !math.IsNaN(math.Inf(1)-math.Inf(1)) || big+1 != big {
		t.Errorf("the ends of the range: %g %g %g", big*2, math.Inf(1)-math.Inf(1), big+1)
	}
	if tiny := math.SmallestNonzeroFloat64; tiny/2 != 0 || Spacing(0) != tiny {
		t.Errorf("the smallest subnormal: %g %g", tiny/2, Spacing(0))
	}
}

func TestChoppedTenth(t *testing.T) {
	v, e := ChoppedTenth(23)
	if v != 838860.0/8388608 || e != math.Ldexp(0.1, -20) {
		t.Errorf("ChoppedTenth(23) = %.17g, %.6g", v, e)
	}
}

// region gao
// TestDrift compares Drift with the inaccuracy of the table of
// Appendix II of the GAO report, printed to 0.0001 s.
func TestDrift(t *testing.T) {
	table := []struct{ hours, gao float64 }{
		{1, 0.0034}, {8, 0.0275}, {20, 0.0687},
		{48, 0.1648}, {72, 0.2472}, {100, 0.3433},
	}
	for _, r := range table {
		if got := Drift(r.hours, 23); math.Abs(got-r.gao) > 0.00005 {
			t.Errorf("Drift(%g, 23) = %.6f s, GAO %.4f s", r.hours, got, r.gao)
		}
	}
}

// endregion

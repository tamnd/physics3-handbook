// The tests of F5 Chapter 2, section 3: the plain and compensated sums of a million random numbers against the
// exact sum, and the sum of 1/k² in float32 forward and backward.
package sums

import (
	"fmt"
	"math"
	"math/big"
	"testing"
)

// run adds n numbers of the generator with the seed 1 and returns the
// errors of Plain and Kahan against the exact sum, the random-walk
// estimate sqrt(Σ g²/12) and the bound Σ g/2, where g is the gap
// above each partial sum of Plain after the first.
func run(n int) (plain, kahan, walk, bound float64) {
	g := SplitMix(1)
	xs := make([]float64, n)
	exact := new(big.Int)
	for i := range xs {
		m := g.Next() >> 11
		exact.Add(exact, new(big.Int).SetUint64(m))
		xs[i] = float64(m) / (1 << 53)
	}
	s := 0.0
	for i, x := range xs {
		s += x
		if i > 0 {
			gap := math.Nextafter(s, math.Inf(1)) - s
			walk += gap * gap / 12
			bound += gap / 2
		}
	}
	e := new(big.Float).SetPrec(256).SetInt(exact)
	e.SetMantExp(e, -53)
	diff := func(v float64) float64 {
		d := new(big.Float).SetPrec(256).SetFloat64(v)
		f, _ := d.Sub(d, e).Float64()
		return f
	}
	return diff(Plain(xs)), diff(Kahan(xs)), math.Sqrt(walk), bound
}

func near(a, b, rel float64) bool { return math.Abs(a-b) <= rel*math.Abs(b) }

// region million
func TestMillion(t *testing.T) {
	plain, kahan, walk, bound := run(1000000)
	if !near(plain, -1.148e-8, 1e-3) || !near(kahan, -1.743e-11, 1e-3) {
		t.Errorf("errors %.4g (plain), %.4g (Kahan)", plain, kahan)
	}
	if math.Abs(plain) > bound || math.Abs(kahan) > 5.9e-11 {
		t.Errorf("errors %.4g, %.4g outside %.4g, 5.9e-11", plain, kahan, bound)
	}
	if !near(walk, 1.247e-8, 1e-3) || !near(bound, 1.894e-5, 1e-3) {
		t.Errorf("estimate %.4g, bound %.4g", walk, bound)
	}
}

// endregion

func TestPlainKahan(t *testing.T) {
	xs := []float64{1, 1e-16, 1e-16, 1e-16, 1e-16}
	if Plain(xs) != 1 || Kahan(xs) != 1+4e-16 {
		t.Errorf("Plain %.17g, Kahan %.17g", Plain(xs), Kahan(xs))
	}
}

// region baselexample
func ExampleBasel32() {
	fmt.Printf("%.7f %.7f\n", Basel32(1000000, true), Basel32(1000000, false))
	// Output:
	// 1.6447253 1.6449330
}

// endregion

func TestBaselStall(t *testing.T) {
	var s float32
	k := 1
	for ; s+1/float32(k*k) != s; k++ {
		s += 1 / float32(k*k)
	}
	if k != 4097 || Basel32(4096, true) != s {
		t.Errorf("the forward sum stops at k = %d", k)
	}
}

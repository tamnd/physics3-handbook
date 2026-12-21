package discbeta

import (
	"math"
	"testing"
)

// (a) The grid gives 0.508 with 10 squares a side, and the error falls to
// about 4e-5 with 1000.
func TestGrid(t *testing.T) {
	for _, c := range []struct {
		n     int
		want  float64
		count int
	}{
		{10, 0.508, 80}, {100, 0.5003755, 7860}, {1000, 0.5000368, 785456},
	} {
		got, count := Grid(c.n)
		if math.Abs(got-c.want) > 6e-7 || count != c.count {
			t.Errorf("Grid(%d) = %.7f, %d, want %g, %d", c.n, got, count, c.want, c.count)
		}
	}
}

// (b) A million random points give the factor to within a few times
// 0.289/sqrt(N), the standard error for the N points that fall in the disc.
func TestMonteCarlo(t *testing.T) {
	got, count := MonteCarlo(1000000, 1)
	sd := math.Sqrt(1.0/12) / math.Sqrt(float64(count))
	if math.Abs(got-0.5) > 4*sd {
		t.Errorf("MonteCarlo(1e6) = %.5f, more than 4 standard errors from 0.5", got)
	}
}

// (c) The rings give 1/2 - 1/(4 n^2).
func TestRings(t *testing.T) {
	for _, n := range []int{1, 10, 100} {
		want := 0.5 - 0.25/float64(n*n)
		if got := Rings(n); math.Abs(got-want) > 1e-12 {
			t.Errorf("Rings(%d) = %.12f, want %.12f", n, got, want)
		}
	}
}

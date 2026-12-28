package wells

import (
	"fmt"
	"math"
	"testing"
)

// Four points in a box of 1 nm, ex:sst-four-points.
func TestFourPoints(t *testing.T) {
	const eps = Unit / 0.04
	r := math.Sqrt(5)
	for i, l := range []float64{(3 - r) / 2, (5 - r) / 2, (3 + r) / 2, (5 + r) / 2} {
		if got := Level(i+1, make([]float64, 4), eps, 0, 10); math.Abs(got-l*eps) > 1e-12 {
			t.Errorf("level %d = %.6f eV, want %.6f", i+1, got, l*eps)
		}
	}
}

// The numbers of tbl:sst-grid.
func TestSquareWell(t *testing.T) {
	for _, c := range []struct {
		h, edge float64
		n       int
		want    string
	}{
		{0.05, 10, 1, "1.093"}, {0.01, 10, 1, "0.991"}, {0.005, 10, 1, "0.976"},
		{0.05, 5, 1, "0.984"}, {0.01, 5, 1, "0.962"}, {0.005, 5, 1, "0.961"},
		{0.05, 5, 3, "7.822"}, {0.01, 5, 3, "7.945"}, {0.005, 5, 3, "7.949"},
	} {
		u := Grid(1, c.h, Square(0.5, 10, c.edge))
		if got := fmt.Sprintf("%.3f", Level(c.n, u, Unit/(c.h*c.h), 0, 10)); got != c.want {
			t.Errorf("h = %g nm, edge %g eV: level %d = %s eV, want %s", c.h, c.edge, c.n, got, c.want)
		}
	}
}

// Two wells of 0.5 nm with a barrier of 0.3 nm, tbl:sst-splitting.
func TestDoubleWell(t *testing.T) {
	one := Square(0.5, 10, 5)
	u := Grid(1.5, 0.0025, func(x float64) float64 { return math.Min(one(x-0.4), one(x+0.4)) })
	const eps = Unit / (0.0025 * 0.0025)
	even, odd := Level(1, u, eps, 0, 10), Level(2, u, eps, 0, 10)
	if math.Abs(even-0.9575) > 2e-4 || math.Abs(odd-0.9646) > 2e-4 || math.Abs(odd-even-0.0071) > 1e-4 {
		t.Errorf("the pair = %.5f, %.5f eV, want 0.9575 and 0.9646", even, odd)
	}
}

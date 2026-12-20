package holdforce

import (
	"math"
	"testing"
)

// (a) The two pulls of ex:vec-third-rope, 40 N at 0 degrees and 30 N at 120 degrees, need 36.06 N at 226.1 degrees.
// (c) Pulls of 10, 20, 30 and 15 N at 0, 90, 200 and 300 degrees need 11.17 N at 16.9 degrees.
func TestHold(t *testing.T) {
	for _, c := range []struct {
		f, deg      []float64
		size, angle float64
	}{
		{[]float64{40, 30}, []float64{0, 120}, 36.06, 226.1},
		{[]float64{10, 20, 30, 15}, []float64{0, 90, 200, 300}, 11.17, 16.9},
	} {
		s, a := Hold(c.f, c.deg)
		if math.Abs(s-c.size) > 0.005 || math.Abs(a-c.angle) > 0.05 {
			t.Errorf("Hold(%v, %v) = %.4f N at %.3f degrees, want %g N at %g degrees", c.f, c.deg, s, a, c.size, c.angle)
		}
	}
}

// (b) n equal pulls at equal angles close into a polygon: the holding force is zero to the rounding of the computer.
func TestStar(t *testing.T) {
	for _, n := range []int{3, 7, 100} {
		if s, _ := Hold(Star(n)); s > 1e-13 {
			t.Errorf("n = %d: the holding force is %g, want about 1e-16", n, s)
		}
	}
}

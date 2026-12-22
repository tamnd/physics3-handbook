package loopcurrents

import (
	"math"
	"testing"
)

// The loop currents of the opening network, in mA, as sec:mtx-elimination
// prints them, and a residual at the size of the rounding errors.
func TestOpening(t *testing.T) {
	A, b := Opening()
	x, err := Solve(A, b)
	if err != nil {
		t.Fatal(err)
	}
	want := []float64{3.589, 2.459, 4.406, 4.593, 6.409}
	for i, w := range want {
		if math.Abs(x[i]-w) > 6e-4 {
			t.Errorf("I%d = %.4f mA, want %g", i+1, x[i], w)
		}
	}
	for i, r := range Residual(A, b, x) {
		if math.Abs(r) > 1e-12 {
			t.Errorf("residual %d = %g", i+1, r)
		}
	}
}

// The ladder of three loops, eq:mtx-three-loop: 2.925, 1.35 and 0.45 mA.
func TestThreeLoops(t *testing.T) {
	A := [][]float64{{4, -2, 0}, {-2, 5, -2}, {0, -2, 6}}
	x, err := Solve(A, []float64{9, 0, 0})
	if err != nil {
		t.Fatal(err)
	}
	for i, w := range []float64{2.925, 1.35, 0.45} {
		if math.Abs(x[i]-w) > 1e-12 {
			t.Errorf("I%d = %.15g, want %g", i+1, x[i], w)
		}
	}
}

// A zero first pivot needs a swap of rows, and two parallel lines have no
// single answer.
func TestPivotAndSingular(t *testing.T) {
	x, err := Solve([][]float64{{0, 1}, {1, 1}}, []float64{2, 3})
	if err != nil || math.Abs(x[0]-1) > 1e-15 || math.Abs(x[1]-2) > 1e-15 {
		t.Errorf("Solve with a zero pivot = %v, %v; want [1 2]", x, err)
	}
	if _, err := Solve([][]float64{{1, 1}, {2, 2}}, []float64{2, 5}); err != ErrSingular {
		t.Errorf("Solve of parallel lines: err = %v, want ErrSingular", err)
	}
}

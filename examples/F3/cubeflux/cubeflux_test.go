package cubeflux

import (
	"math"
	"testing"
)

// (a) The faces and the small cubes give the same flux, to rounding, for
// every n, for a smooth field and for a point charge inside the cube.
func TestFacesCells(t *testing.T) {
	for _, f := range []Field{Cubic, Charge(0.13, 0.21, 0.37), Charge(1.5, 0.2, 0.1)} {
		for n := 1; n <= 24; n++ {
			a, b := Faces(f, n), Cells(f, n)
			if math.Abs(a-b) > 1e-11*(1+math.Abs(a)) {
				t.Errorf("Faces = %.15g and Cells = %.15g differ for n = %d", a, b, n)
			}
		}
	}
}

// (a) and (b) The field (x^3, y^3, z^3) has the flux 24 for every n, while the
// midpoint sum of its divergence is 24 - 24/n^2.
func TestCubic(t *testing.T) {
	for _, n := range []int{1, 2, 4, 8, 16, 32} {
		if got := Faces(Cubic, n); math.Abs(got-24) > 1e-11 {
			t.Errorf("Faces(Cubic, %d) = %.15g, want 24", n, got)
		}
		want := 24 - 24/float64(n*n)
		if got := Volume(CubicDiv, n); math.Abs(got-want) > 1e-11 {
			t.Errorf("Volume(CubicDiv, %d) = %.15g, want %.15g", n, got, want)
		}
	}
}

// (c) A charge inside gives 4 pi, with an error that falls as 1/n^2; a
// charge outside gives 0.
func TestCharge(t *testing.T) {
	in := Charge(0.13, 0.21, 0.37)
	for _, c := range []struct {
		n    int
		want float64
	}{
		{4, 12.76454}, {16, 12.57848}, {64, 12.56713},
	} {
		if got := Faces(in, c.n); math.Abs(got-c.want) > 1e-5 {
			t.Errorf("Faces(inside, %d) = %.6f, want %.5f", c.n, got, c.want)
		}
	}
	if got := Faces(in, 64); math.Abs(got-4*math.Pi) > 1e-3 {
		t.Errorf("Faces(inside, 64) = %.6f, want 4 pi within 1e-3", got)
	}
	if got := Faces(Charge(1.5, 0.2, 0.1), 64); math.Abs(got) > 3e-4 {
		t.Errorf("Faces(outside, 64) = %.6f, want 0 within 3e-4", got)
	}
}

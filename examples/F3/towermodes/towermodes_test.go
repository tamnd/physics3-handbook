package towermodes

import (
	"math"
	"testing"
)

// The tower of ex:eig-tower: the eigenvalues 0.198, 1.555 and 3.247.
func TestTowerEigenvalues(t *testing.T) {
	vals, _, _ := Jacobi(Tower(3), 1e-14)
	for i, want := range []float64{0.198062, 1.554958, 3.246980} {
		if math.Abs(vals[i]-want) > 1e-6 {
			t.Errorf("eigenvalue %d = %.6f, want %g", i+1, vals[i], want)
		}
	}
	// The trace is 5 and the determinant is 1.
	if s := vals[0] + vals[1] + vals[2]; math.Abs(s-5) > 1e-12 {
		t.Errorf("sum of eigenvalues = %g, want the trace 5", s)
	}
	if p := vals[0] * vals[1] * vals[2]; math.Abs(p-1) > 1e-12 {
		t.Errorf("product of eigenvalues = %g, want the determinant 1", p)
	}
}

// Each column of v is an eigenvector of K, of length 1, and the columns are
// at right angles.
func TestEigenvectors(t *testing.T) {
	a := Tower(5)
	vals, v, _ := Jacobi(a, 1e-14)
	for j := range vals {
		for i := range a {
			var ax float64
			for k := range a {
				ax += a[i][k] * v[k][j]
			}
			if math.Abs(ax-vals[j]*v[i][j]) > 1e-12 {
				t.Errorf("mode %d, row %d: Kx = %g, lambda x = %g", j+1, i+1, ax, vals[j]*v[i][j])
			}
		}
		for l := range vals {
			var d float64
			for k := range a {
				d += v[k][j] * v[k][l]
			}
			want := 0.0
			if j == l {
				want = 1
			}
			if math.Abs(d-want) > 1e-12 {
				t.Errorf("columns %d and %d: dot product %g, want %g", j+1, l+1, d, want)
			}
		}
	}
}

// (a) The frequencies of the tower of three floors, 0.200 kg on 800 N/m.
func TestThreeFloors(t *testing.T) {
	f := Frequencies(3, 0.200, 800)
	for i, want := range []float64{4.48, 12.55, 18.14} {
		if math.Abs(f[i]-want) > 0.005 {
			t.Errorf("f%d = %.3f Hz, want %g", i+1, f[i], want)
		}
	}
	if r := f[1] / f[0]; math.Abs(r-2.80) > 0.005 {
		t.Errorf("f2/f1 = %.3f, want 2.80", r)
	}
	if r := f[2] / f[0]; math.Abs(r-4.05) > 0.005 {
		t.Errorf("f3/f1 = %.3f, want 4.05", r)
	}
}

// (b) Ten floors: 1.50, 4.48 and 7.35 Hz, in the ratios 2.98 and 4.89, near
// the 1 : 3 : 5 of a shear wall.
func TestTenFloors(t *testing.T) {
	f := Frequencies(10, 0.200, 800)
	for i, want := range []float64{1.50, 4.48, 7.35} {
		if math.Abs(f[i]-want) > 0.005 {
			t.Errorf("f%d = %.3f Hz, want %g", i+1, f[i], want)
		}
	}
	if r := f[1] / f[0]; math.Abs(r-2.978) > 0.0005 {
		t.Errorf("f2/f1 = %.4f, want 2.978", r)
	}
	if r := f[2] / f[0]; math.Abs(r-4.889) > 0.0005 {
		t.Errorf("f3/f1 = %.4f, want 4.889", r)
	}
}

// The eigenvalues of the tower are known in closed form,
// 4 sin^2((2j-1) pi / (2(2n+1))), which the rotations must match.
func TestClosedForm(t *testing.T) {
	for _, n := range []int{2, 4, 10, 25} {
		vals, _, sweeps := Jacobi(Tower(n), 1e-14)
		if sweeps >= 100 {
			t.Errorf("n = %d: no convergence in 100 sweeps", n)
		}
		for j := 1; j <= n; j++ {
			s := math.Sin(float64(2*j-1) * math.Pi / float64(2*(2*n+1)))
			if want := 4 * s * s; math.Abs(vals[j-1]-want) > 1e-11 {
				t.Errorf("n = %d, j = %d: %.12f, want %.12f", n, j, vals[j-1], want)
			}
		}
	}
}

package linsolve

import (
	"fmt"
	"math"
	"os"
	"testing"
	"time"
)

// region zeropivot

// A zero pivot after the first step: without row exchanges the elimination stops, with them it goes on.
func Example_zeroPivot() {
	a := [][]float64{{1, 1, 1}, {1, 1, 2}, {1, 2, 2}}
	b := []float64{6, 9, 11}
	_, err := SolveNoPivot(a, b)
	fmt.Println("no exchanges:", err)
	x, _ := Solve(a, b)
	fmt.Println("partial pivoting:", x)
	// Output:
	// no exchanges: linsolve: zero pivot, the matrix is singular
	// partial pivoting: [1 2 3]
}

// endregion

// region smallpivot

// A tiny pivot: the multiplier 1e20 swamps the second row, and x comes out 0 instead of 1.
func Example_smallPivot() {
	a := [][]float64{{1e-20, 1}, {1, 1}}
	b := []float64{1, 2}
	x, _ := SolveNoPivot(a, b)
	fmt.Println("no exchanges:     x =", x[0], " y =", x[1])
	x, _ = Solve(a, b)
	fmt.Println("partial pivoting: x =", x[0], " y =", x[1])
	// Output:
	// no exchanges:     x = 0  y = 1
	// partial pivoting: x = 1  y = 1
}

// endregion

// region ladder

// ladder solves a ladder of N equal resistors in series, with one equal resistor from each node to the ground,
// driven at 1 V. It returns the input resistance in units of R and the voltage at the last node.
func ladder(n int) (rin, vlast float64) {
	lo, di, up, r := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
	for i := range di {
		lo[i], di[i], up[i] = -1, 3, -1
	}
	di[n-1] = 2 // the last node has no resistor beyond it
	r[0] = 1    // the source of 1 V pushes current into node 1 through the first resistor
	v := Tridiag(lo, di, up, r)
	return 1 / (1 - v[0]), v[n-1]
}

// The input resistance of the ladder tends to the golden ratio times R.
func Example_ladder() {
	for _, n := range []int{1, 2, 3, 4, 10, 1000000} {
		rin, _ := ladder(n)
		fmt.Printf("N = %7d  R_in/R = %.10f\n", n, rin)
	}
	fmt.Printf("golden ratio      %.10f\n", (1+math.Sqrt(5))/2)
	// Output:
	// N =       1  R_in/R = 2.0000000000
	// N =       2  R_in/R = 1.6666666667
	// N =       3  R_in/R = 1.6250000000
	// N =       4  R_in/R = 1.6190476190
	// N =      10  R_in/R = 1.6180339985
	// N = 1000000  R_in/R = 1.6180339887
	// golden ratio      1.6180339887
}

// endregion

// region hilbert

// Solve H x = H 1 for Hilbert matrices: the digits lost against log10 of the condition number.
func Example_hilbert() {
	fmt.Println(" n   log10 kappa   digits lost   residual")
	for n := 2; n <= 13; n++ {
		h := Hilbert(n)
		ones := make([]float64, n)
		for i := range ones {
			ones[i] = 1
		}
		b := MatVec(h, ones)
		x, _ := Solve(h, b)
		err, res := 0.0, 0.0
		hx := MatVec(h, x)
		for i := range x {
			err = math.Max(err, math.Abs(x[i]-1))
			res = math.Max(res, math.Abs(hx[i]-b[i]))
		}
		k, _ := Cond(h)
		lost := 16 + math.Log10(math.Max(err, 1e-16)) // 16 digits minus the digits still right
		fmt.Printf("%2d %10.1f %13.1f %12.0e\n", n, math.Log10(k), lost, res/NormInf(b))
	}
	// Output:
	// n   log10 kappa   digits lost   residual
	//  2        1.4           0.8        0e+00
	//  3        2.9           2.0        1e-16
	//  4        4.5           3.8        5e-17
	//  5        6.0           3.8        2e-16
	//  6        7.5           6.7        0e+00
	//  7        9.0           8.4        9e-17
	//  8       10.5           9.6        2e-16
	//  9       12.0          11.3        2e-16
	// 10       13.5          12.5        8e-17
	// 11       15.1          14.0        1e-16
	// 12       16.6          15.6        3e-16
	// 13       17.7          16.6        3e-16
}

// endregion

// region parallel

// The nearly parallel lines x + y = 2, x + 1.01 y = 2.01 of Volume F3: a change of 0.01 in one right side moves the
// crossing by 1, and the residual of the wrong answer is only 0.01.
func Example_nearlyParallel() {
	a := [][]float64{{1, 1}, {1, 1.01}}
	x, _ := Solve(a, []float64{2, 2.01})
	fmt.Printf("b = (2, 2.01): x = %.6f, y = %.6f\n", x[0], x[1])
	w, _ := Solve(a, []float64{2, 2})
	fmt.Printf("b = (2, 2):    x = %.6f, y = %.6f\n", w[0], w[1])
	aw := MatVec(a, w)
	fmt.Printf("residual of the second for the first b: %.6f\n", math.Max(math.Abs(aw[0]-2), math.Abs(aw[1]-2.01)))
	k, _ := Cond(a)
	fmt.Printf("kappa = %.2f\n", k)
	// Output:
	// b = (2, 2.01): x = 1.000000, y = 1.000000
	// b = (2, 2):    x = 2.000000, y = 0.000000
	// residual of the second for the first b: 0.010000
	// kappa = 404.01
}

// endregion

// region time

// TestTime times Solve for dense random matrices of size N and the tridiagonal solver for a long ladder. It runs
// only when LINSOLVE_TIME is set, since the times depend on the machine: LINSOLVE_TIME=1 go test -run Time -v
func TestTime(t *testing.T) {
	if os.Getenv("LINSOLVE_TIME") == "" {
		t.Skip("set LINSOLVE_TIME=1 to time the solvers")
	}
	seed := uint64(1)
	rnd := func() float64 { // a small linear congruential generator, so that the run needs no package
		seed = seed*6364136223846793005 + 1442695040888963407
		return float64(seed>>11)/float64(1<<53) - 0.5
	}
	for _, n := range []int{25, 50, 100, 200, 400, 800, 1600, 3200} {
		a, b := make([][]float64, n), make([]float64, n)
		for i := range a {
			a[i] = make([]float64, n)
			for j := range a[i] {
				a[i][j] = rnd()
			}
			b[i] = rnd()
		}
		best := math.Inf(1)
		for rep := 0; rep < 5; rep++ {
			t0 := time.Now()
			if _, err := Solve(a, b); err != nil {
				t.Fatal(err)
			}
			best = math.Min(best, time.Since(t0).Seconds())
			if best > 20 {
				break
			}
		}
		t.Logf("dense N = %5d  best time %.3e s  rate %.2f Gflop/s", n, best, 2*math.Pow(float64(n), 3)/3/best/1e9)
	}
	for _, n := range []int{1000, 10000, 100000, 1000000} {
		best := math.Inf(1)
		for rep := 0; rep < 5; rep++ {
			t0 := time.Now()
			ladder(n)
			best = math.Min(best, time.Since(t0).Seconds())
		}
		t.Logf("ladder N = %7d  best time %.3e s", n, best)
	}
}

// endregion

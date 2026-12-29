package linsolve

import (
	"fmt"
	"math"
	"sort"
)

// region threemasses
// Three equal masses between two walls, joined by four equal springs: the matrix of -k/m times the second
// difference. The power method from (1, 0, 0), step by step, against the largest eigenvalue 2 + √2.
func Example_threeMasses() {
	a := [][]float64{{2, -1, 0}, {-1, 2, -1}, {0, -1, 2}}
	x := []float64{1, 0, 0}
	for k := 0; k <= 5; k++ {
		y := MatVec(a, x)
		fmt.Printf("x%d = (%4.0f, %4.0f, %4.0f)   Rayleigh quotient %.4f\n", k, x[0], x[1], x[2], dot(x, y)/dot(x, x))
		x = y
	}
	fmt.Printf("2 + sqrt 2 = %.4f\n", 2+math.Sqrt2)
	// Output:
	// x0 = (   1,    0,    0)   Rayleigh quotient 2.0000
	// x1 = (   2,   -1,    0)   Rayleigh quotient 2.8000
	// x2 = (   5,   -4,    1)   Rayleigh quotient 3.1429
	// x3 = (  14,  -14,    6)   Rayleigh quotient 3.3084
	// x4 = (  42,  -48,   26)   Rayleigh quotient 3.3761
	// x5 = ( 132, -164,  100)   Rayleigh quotient 3.4009
	// 2 + sqrt 2 = 3.4142
}

// endregion

// chain returns the matrix M^(-1/2) K M^(-1/2) of n masses in a row between two walls, joined by n + 1 equal
// springs k, in units of k/M: all masses are M except the one in the middle, which is mu M. Its eigenvalues are
// omega² in units of k/M.
func chain(n int, mu float64) [][]float64 {
	m := make([]float64, n)
	for i := range m {
		m[i] = 1
	}
	m[n/2] = mu
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = 2 / m[i]
		if i > 0 {
			a[i][i-1] = -1 / math.Sqrt(m[i]*m[i-1])
			a[i-1][i] = a[i][i-1]
		}
	}
	return a
}

// region localmode
// A chain of 101 atoms, all silicon but the one in the middle, which is carbon. The power method finds the highest
// mode, which lies above the band of the pure chain. The top of the band, 4 k/M, is set to 520.2 per cm, the
// highest vibration of pure silicon (Parker, Feldman and Ashkin, 1967). The measured lines are those of Newman
// and Willis (1965).
func Example_localMode() {
	const mSi, top = 28.0855, 520.2
	start := make([]float64, 101)
	for i := range start {
		start[i] = 1 / float64(1+i%7) // any start with some of the highest mode in it
	}
	for _, c := range []struct {
		name    string
		m, meas float64
	}{{"12C", 12.0000, 607}, {"13C", 13.0034, 586}, {"14C", 14.0032, 572}} {
		mu := c.m / mSi
		lam, _, steps := Power(chain(101, mu), start, 1e-14, 10000)
		exact := 4 / (mu * (2 - mu)) // the local mode of an endless chain
		fmt.Printf("%s: lambda = %.12f in %3d steps, endless chain %.12f, %.0f per cm, measured %.0f\n",
			c.name, lam, steps, exact, top*math.Sqrt(lam/4), c.meas)
	}
	lam, _, steps := Power(chain(101, 1), start, 1e-14, 100000)
	fmt.Printf("pure chain: lambda = %.12f in %d steps, exact %.12f\n", lam, steps, 2+2*math.Cos(math.Pi/102))
	// Output:
	// 12C: lambda = 5.952588125316 in  47 steps, endless chain 5.952588125316, 635 per cm, measured 607
	// 13C: lambda = 5.620946934413 in  51 steps, endless chain 5.620946934413, 617 per cm, measured 586
	// 14C: lambda = 5.343380191793 in  57 steps, endless chain 5.343380191793, 601 per cm, measured 572
	// pure chain: lambda = 3.999051439396 in 13839 steps, exact 3.999051439427
}

// endregion

// region inverse
// Inverse iteration on the chain with carbon: one LU factoring of A - shift I, then one solve per step. A shift
// of 0 finds the lowest mode, a shift of 6 the local mode.
func Example_inverseIter() {
	a := chain(101, 12/28.0855)
	start := make([]float64, 101)
	for i := range start {
		start[i] = 1 / float64(1+i%7)
	}
	for _, shift := range []float64{0, 6} {
		lam, _, steps, err := InverseIter(a, shift, start, 1e-14, 1000)
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("shift %g: lambda = %.12f in %d steps\n", shift, lam, steps)
	}
	// Output:
	// shift 0: lambda = 0.000959303089 in 9 steps
	// shift 6: lambda = 5.952588125316 in 7 steps
}

// endregion

// region jacobi
// All 101 modes of the chain with carbon, by Jacobi rotations: the sweeps and the check against the
// pure chain, whose eigenvalues 2 - 2 cos(j pi/102) are known exactly.
func Example_jacobiChain() {
	for _, mu := range []float64{1, 12.0 / 28.0855} {
		d, _, sweeps := Jacobi(chain(101, mu), 1e-15)
		sort.Float64s(d)
		if mu == 1 {
			worst := 0.0
			for j := range d {
				worst = math.Max(worst, math.Abs(d[j]-(2-2*math.Cos(float64(j+1)*math.Pi/102))))
			}
			fmt.Printf("pure chain: %d sweeps, largest error of an eigenvalue %.0e\n", sweeps, worst)
		} else {
			fmt.Printf("with carbon: %d sweeps, top two %.6f and %.6f\n", sweeps, d[100], d[99])
		}
	}
	// Output:
	// pure chain: 11 sweeps, largest error of an eigenvalue 1e-13
	// with carbon: 10 sweeps, top two 5.952588 and 3.996207
}

// endregion

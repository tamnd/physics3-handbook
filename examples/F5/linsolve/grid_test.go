package linsolve

import (
	"encoding/csv"
	"fmt"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
	"strings"
)

const caseDir = "../../../data/F5/ieee14-grid/extract/"

// readTable reads a CSV file of numbers whose first row holds the names of the columns.
func readTable(name string) ([][]float64, error) {
	f, err := os.Open(caseDir + name)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, err
	}
	var t [][]float64
	for _, r := range rows[1:] {
		row := make([]float64, len(r))
		for j, s := range r {
			if row[j], err = strconv.ParseFloat(strings.TrimSpace(s), 64); err != nil {
				return nil, fmt.Errorf("%s: bad row %v", name, r)
			}
		}
		t = append(t, row)
	}
	return t, nil
}

// grid holds the IEEE 14-bus case: the branches, the net power into each bus in per-unit (generation minus load,
// on the base of 100 MW), and the voltages (size in per-unit, angle in radians) of the AC solution in the file.
type grid struct {
	br        []Branch
	p, vm, va []float64
}

func readGrid() (*grid, error) {
	bus, err := readTable("buses.csv") // bus,type,pd_mw,qd_mvar,gs_mw,bs_mvar,vm_pu,va_deg
	if err != nil {
		return nil, err
	}
	gen, err := readTable("gens.csv") // bus,pg_mw,qg_mvar
	if err != nil {
		return nil, err
	}
	brs, err := readTable("branches.csv") // from,to,r_pu,x_pu,b_pu,ratio
	if err != nil {
		return nil, err
	}
	n := len(bus)
	g := &grid{p: make([]float64, n), vm: make([]float64, n), va: make([]float64, n)}
	for i, r := range bus {
		g.p[i] = -r[2] / 100
		g.vm[i], g.va[i] = r[6], r[7]*math.Pi/180
	}
	for _, r := range gen {
		g.p[int(r[0])-1] += r[1] / 100
	}
	for _, r := range brs {
		tap := r[5]
		if tap == 0 { // a line: MATPOWER writes 0 for no transformer
			tap = 1
		}
		g.br = append(g.br, Branch{From: int(r[0]) - 1, To: int(r[1]) - 1, R: r[2], X: r[3], B: r[4], Tap: tap})
	}
	return g, nil
}

// reduce drops row and column 0, the bus whose angle is fixed at 0.
func reduce(b [][]float64) [][]float64 {
	r := make([][]float64, len(b)-1)
	for i := range r {
		r[i] = b[i+1][1:]
	}
	return r
}

// region singular

// With all 14 buses the matrix is singular: each row sums to 0, so adding one angle to every bus changes nothing.
// In floating point the last pivot comes out tiny instead of 0.
func Example_gridSingular() {
	g, err := readGrid()
	if err != nil {
		fmt.Println(err)
		return
	}
	b := DCMatrix(14, g.br)
	f, err := Factor(b)
	if err != nil {
		fmt.Println(err)
		return
	}
	swaps := 0
	for i, p := range f.Perm {
		if p != i {
			swaps++
		}
	}
	fmt.Printf("rows moved by pivoting: %d\n", swaps)
	fmt.Printf("first pivot %.2f, last pivot %.1e\n", f.M[0][0], f.M[13][13])
	k, _ := Cond(b)
	fmt.Printf("kappa of the full matrix: %.0e\n", k)
	k, _ = Cond(reduce(b))
	fmt.Printf("kappa with bus 1 fixed:   %.0f\n", k)
	// Output:
	// rows moved by pivoting: 0
	// first pivot 21.38, last pivot 9.8e-15
	// kappa of the full matrix: 1e+17
	// kappa with bus 1 fixed:   180
}

// endregion

// region grid

// The DC model of the IEEE 14-bus case against the AC solution stored in the file.
func Example_grid() {
	g, err := readGrid()
	if err != nil {
		fmt.Println(err)
		return
	}
	b := reduce(DCMatrix(14, g.br))
	th, err := Solve(b, g.p[1:])
	if err != nil {
		fmt.Println(err)
		return
	}
	theta := append([]float64{0}, th...)
	fmt.Println("bus  angle DC  angle AC (degrees)")
	for i := range theta {
		fmt.Printf("%3d %8.2f %8.2f\n", i+1, theta[i]*180/math.Pi, g.va[i]*180/math.Pi)
	}
	fmt.Println("branch   DC MW   AC MW")
	worst, sum := 0.0, 0.0
	for _, e := range g.br {
		dc, ac := 100*DCFlow(e, theta), 100*ACFlow(e, g.vm, g.va)
		fmt.Printf("%2d-%-2d %8.2f %8.2f\n", e.From+1, e.To+1, dc, ac)
		worst = math.Max(worst, math.Abs(dc-ac))
		sum += (dc - ac) * (dc - ac)
	}
	fmt.Printf("largest difference %.2f MW, rms %.2f MW\n", worst, math.Sqrt(sum/float64(len(g.br))))
	// Output:
	// bus  angle DC  angle AC (degrees)
	//   1     0.00     0.00
	//   2    -5.01    -4.98
	//   3   -12.95   -12.72
	//   4   -10.58   -10.33
	//   5    -9.09    -8.78
	//   6   -14.85   -14.22
	//   7   -13.91   -13.37
	//   8   -13.91   -13.36
	//   9   -15.69   -14.94
	//  10   -15.97   -15.10
	//  11   -15.62   -14.79
	//  12   -15.97   -15.07
	//  13   -16.14   -15.16
	//  14   -17.19   -16.04
	// branch   DC MW   AC MW
	//  1-2    147.84   156.80
	//  1-5     71.16    75.54
	//  2-3     70.01    73.21
	//  2-4     55.15    56.16
	//  2-5     40.97    41.53
	//  3-4    -24.19   -23.38
	//  4-5    -61.75   -61.10
	//  4-7     28.36    28.06
	//  4-9     16.55    16.05
	//  5-6     42.79    44.05
	//  6-11     6.73     7.34
	//  6-12     7.61     7.79
	//  6-13    17.25    17.93
	//  7-8     -0.00    -0.11
	//  7-9     28.36    27.93
	//  9-10     5.77     5.27
	//  9-14     9.64     9.40
	// 10-11    -3.23    -3.83
	// 12-13     1.51     1.71
	// 13-14     5.26     5.55
	// largest difference 8.97 MW, rms 2.41 MW
}

// endregion

// region sensitivity

// Factor once, then solve once for each bus: the share of 1 MW of extra load at that bus that the lines 1-2 and
// 1-5 carry. The extra power all comes from bus 1, so the two shares add up to 1.
func ExampleLU_sensitivity() {
	g, err := readGrid()
	if err != nil {
		fmt.Println(err)
		return
	}
	f, err := Factor(reduce(DCMatrix(14, g.br)))
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Println("bus  line 1-2  line 1-5   sum")
	for k := 1; k < 14; k++ {
		dp := make([]float64, 13)
		dp[k-1] = -1 // 1 per-unit more load at bus k+1; the model is linear, so the share does not depend on the size
		theta := append([]float64{0}, f.Solve(dp)...)
		s12, s15 := DCFlow(g.br[0], theta), DCFlow(g.br[1], theta)
		fmt.Printf("%3d %9.3f %9.3f %6.3f\n", k+1, s12, s15, s12+s15)
	}
	// Output:
	// bus  line 1-2  line 1-5   sum
	//   2     0.838     0.162  1.000
	//   3     0.747     0.253  1.000
	//   4     0.667     0.333  1.000
	//   5     0.611     0.389  1.000
	//   6     0.629     0.371  1.000
	//   7     0.657     0.343  1.000
	//   8     0.657     0.343  1.000
	//   9     0.652     0.348  1.000
	//  10     0.648     0.352  1.000
	//  11     0.639     0.361  1.000
	//  12     0.631     0.369  1.000
	//  13     0.632     0.368  1.000
	//  14     0.643     0.357  1.000
}

// endregion

// region rounding

// The case file prints each reactance to 4 or 5 decimals. Move each one at random by up to half a unit in its last
// decimal, 2000 times, and record the largest change of any DC flow.
func Example_gridRounding() {
	g, err := readGrid()
	if err != nil {
		fmt.Println(err)
		return
	}
	fh, err := os.Open(caseDir + "branches.csv")
	if err != nil {
		fmt.Println(err)
		return
	}
	rows, err := csv.NewReader(fh).ReadAll()
	fh.Close()
	if err != nil {
		fmt.Println(err)
		return
	}
	half, rel := make([]float64, len(g.br)), 0.0
	for i, r := range rows[1:] {
		s := strings.TrimSpace(r[3]) // x_pu as printed
		half[i] = 0.5 * math.Pow(10, -float64(len(s)-strings.Index(s, ".")-1))
		rel = math.Max(rel, half[i]/g.br[i].X)
	}
	flows := func(br []Branch) []float64 {
		f, err := Factor(reduce(DCMatrix(14, br)))
		if err != nil {
			return nil
		}
		theta := append([]float64{0}, f.Solve(g.p[1:])...)
		out := make([]float64, len(br))
		for i, e := range br {
			out[i] = 100 * DCFlow(e, theta)
		}
		return out
	}
	f0 := flows(g.br)
	rng := rand.New(rand.NewPCG(1, 2))
	br, worst := make([]Branch, len(g.br)), 0.0
	for k := 0; k < 2000; k++ {
		copy(br, g.br)
		for i := range br {
			br[i].X += half[i] * (2*rng.Float64() - 1)
		}
		for i, v := range flows(br) {
			worst = math.Max(worst, math.Abs(v-f0[i]))
		}
	}
	fmt.Printf("largest relative rounding of a reactance: %.1e\n", rel)
	fmt.Printf("bound from kappa = 180: %.0f percent\n", 180*rel*100)
	fmt.Printf("largest change of a flow in 2000 draws: %.3f MW\n", worst)
	// Output:
	// largest relative rounding of a reactance: 5.9e-04
	// bound from kappa = 180: 11 percent
	// largest change of a flow in 2000 draws: 0.004 MW
}

// endregion

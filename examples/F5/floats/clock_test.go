// The test of the lab of F5 Chapter 2, section 6: the four clocks after the hours of the table of the GAO report.
package floats

import "fmt"

// region clockexample
func ExampleClock() {
	for _, h := range []int{1, 8, 20, 48, 72, 100} {
		n := h * 36000 // tenths of a second
		p, c, s32, s64 := Clock(n)
		t := float64(n) / 10 // exact
		fmt.Printf("%3d %8.4f %8.5f %9.2f %10.2e\n", h, p-t, c-t, s32-t, s64-t)
	}
	// Output:
	//   1  -0.0034  0.00005      1.16  -2.18e-09
	//   8  -0.0275  0.00043    -74.88  -1.39e-07
	//  20  -0.0687  0.00107    520.84  -2.97e-07
	//  48  -0.1648  0.00257  -1275.22   5.57e-06
	//  72  -0.2472  0.00386  -6675.22   1.06e-05
	// 100  -0.3433  0.00536 -12975.22  -1.20e-05
}

// endregion

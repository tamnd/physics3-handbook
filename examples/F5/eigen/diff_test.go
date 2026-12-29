package eigen

import (
	"fmt"
	"math"
)

// region fin

// A pin fin of aluminium alloy on the heat sink of an LED: 5 mm across and
// 50 mm long, k = 200 W/(m K), in still air with α = 10 W/(m² K), its base
// 40 K above the air. The tip is taken as insulated.
func Example_fin() {
	k, alpha, dia, l, thb := 200.0, 10.0, 0.005, 0.05, 40.0
	mu := math.Sqrt(4 * alpha / (k * dia)) // per m
	exact := thb / math.Cosh(mu*l)
	fmt.Printf("mu = %.4f per m, mu L = %.4f, tip %.6f K\n", mu, mu*l, exact)
	prev := 0.0
	for _, n := range []int{5, 10, 20, 40, 80} {
		th, _ := Fin(mu, l, thb, n)
		err := th[n] - exact
		if prev == 0 {
			fmt.Printf("n = %2d: tip %.6f K, error %.3e K\n", n, th[n], err)
		} else {
			fmt.Printf("n = %2d: tip %.6f K, error %.3e K, ratio %.3f\n", n, th[n], err, prev/err)
		}
		prev = err
	}
	// Output:
	// mu = 6.3246 per m, mu L = 0.3162, tip 38.080076 K
	// n =  5: tip 38.080690 K, error 6.140e-04 K
	// n = 10: tip 38.080230 K, error 1.536e-04 K, ratio 3.998
	// n = 20: tip 38.080115 K, error 3.839e-05 K, ratio 4.000
	// n = 40: tip 38.080086 K, error 9.599e-06 K, ratio 4.000
	// n = 80: tip 38.080079 K, error 2.400e-06 K, ratio 4.000
}

// endregion

// region finround

// The same fin on finer and finer grids: the error of the tip falls as h²
// until rounding takes over.
func Example_finRounding() {
	mu, l, thb := math.Sqrt(40.0), 0.05, 40.0
	exact := thb / math.Cosh(mu*l)
	for _, n := range []int{10, 100, 1000, 10000, 100000, 1000000} {
		th, _ := Fin(mu, l, thb, n)
		h := l / float64(n)
		m2 := mu * mu * h * h
		stored := (2 + m2) - 2 // the part of the diagonal that carries μ²
		fmt.Printf("n = %7d: error %+.1e K, mu^2 h^2 = %.0e stored off by %+.1e\n", n, th[n]-exact, m2,
			(stored-m2)/m2)
	}
	// Output:
	// n =      10: error +1.5e-04 K, mu^2 h^2 = 1e-03 stored off by -1.1e-13
	// n =     100: error +1.5e-06 K, mu^2 h^2 = 1e-05 stored off by +6.6e-12
	// n =    1000: error +1.8e-08 K, mu^2 h^2 = 1e-07 stored off by -1.6e-09
	// n =   10000: error -1.5e-07 K, mu^2 h^2 = 1e-09 stored off by +8.3e-08
	// n =  100000: error -1.0e-07 K, mu^2 h^2 = 1e-11 stored off by +8.3e-08
	// n = 1000000: error +1.5e-03 K, mu^2 h^2 = 1e-13 stored off by -8.0e-04
}

// endregion

// region onesided

// The fin again, with the tip condition written as θ_n = θ_(n-1), a
// difference of the first order, instead of the ghost point.
func Example_finOneSided() {
	mu, l, thb := math.Sqrt(40.0), 0.05, 40.0
	exact := thb / math.Cosh(mu*l)
	for _, n := range []int{10, 20, 40, 80} {
		h := l / float64(n)
		a, b, c, d := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
		for i := range b {
			a[i], b[i], c[i] = 1, -(2 + mu*mu*h*h), 1
		}
		d[0] = -thb
		a[n-1], b[n-1] = 1, -1 // the last row says θ_n - θ_(n-1) = 0
		th, _ := Tridiag(a, b, c, d)
		fmt.Printf("n = %2d: tip error %.3e K\n", n, th[n-1]-exact)
	}
	// Output:
	// n = 10: tip error 1.853e-01 K
	// n = 20: tip error 9.241e-02 K
	// n = 40: tip error 4.614e-02 K
	// n = 80: tip error 2.305e-02 K
}

// endregion

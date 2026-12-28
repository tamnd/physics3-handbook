package rk4

import (
	"fmt"
	"math"
)

// region eulerorbit
func ExampleEuler_orbit() {
	mu, y0, p := Encke()
	fmt.Println("steps  h (days)  r after one period (au)")
	for _, n := range []int{1207, 4828, 19312, 77248} {
		y := Fixed(Euler, Kepler(mu), 0, y0, p/float64(n), n)
		fmt.Printf("%5d  %8.4f  %6.3f\n", n, p/float64(n), math.Hypot(y[0], y[1]))
	}
	// Output:
	// steps  h (days)  r after one period (au)
	//  1207    0.9998  12.089
	//  4828    0.2499   5.341
	// 19312    0.0625   2.138
	// 77248    0.0156   0.793
}

// endregion

// region oscillator
func ExampleStep() {
	osc := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -y[0] }
	fmt.Println("h       Euler error  ratio  midpoint error  ratio  RK4 error  ratio")
	var last [3]float64
	for _, h := range []float64{0.2, 0.1, 0.05, 0.025, 0.0125} {
		fmt.Printf("%6.4f", h)
		for i, m := range []Method{Euler, Midpoint, Step} {
			y := Fixed(m, osc, 0, []float64{1, 0}, h, int(math.Round(10/h)))
			e := y[0] - math.Cos(10)
			if h == 0.2 && i < 2 {
				fmt.Printf("  %10.3e       ", e)
			} else if h == 0.2 {
				fmt.Printf("  %10.3e", e)
			} else {
				fmt.Printf("  %10.3e  %5.2f", e, last[i]/e)
			}
			last[i] = e
		}
		fmt.Println()
	}
	// Output:
	// h       Euler error  ratio  midpoint error  ratio  RK4 error  ratio
	// 0.2000  -1.567e+00          2.957e-02         -5.294e-05
	// 0.1000  -5.698e-01   2.75   8.117e-03   3.64  -3.935e-06  13.45
	// 0.0500  -2.438e-01   2.34   2.142e-03   3.79  -2.649e-07  14.86
	// 0.0250  -1.130e-01   2.16   5.507e-04   3.89  -1.714e-08  15.46
	// 0.0125  -5.441e-02   2.08   1.396e-04   3.94  -1.089e-09  15.74
}

// endregion

// region rk4orbit
func ExampleStep_orbit() {
	mu, y0, p := Encke()
	fmt.Println("steps    h (days)  midpoint error (au)  RK4 error (au)")
	for _, n := range []int{1207, 2414, 4828, 9656, 19312} {
		h := p / float64(n)
		ym := Fixed(Midpoint, Kepler(mu), 0, y0, h, n)
		yr := Fixed(Step, Kepler(mu), 0, y0, h, n)
		fmt.Printf("%6d  %10.4f  %16.3e  %15.3e\n", n, h,
			math.Hypot(ym[0]-y0[0], ym[1]-y0[1]), math.Hypot(yr[0]-y0[0], yr[1]-y0[1]))
	}
	// Output:
	// steps    h (days)  midpoint error (au)  RK4 error (au)
	//   1207      0.9998         6.319e-01        5.379e-04
	//   2414      0.4999         1.952e-01        2.940e-05
	//   4828      0.2499         5.146e-02        1.708e-06
	//   9656      0.1250         1.311e-02        1.027e-07
	//  19312      0.0625         3.304e-03        6.292e-09
}

// endregion

// region steptol
func ExampleFixed() {
	mu, y0, p := Encke()
	a := 2.2182116
	for _, n := range []int{14100, 14200} {
		y := Fixed(Step, Kepler(mu), 0, y0, p/float64(n), n)
		e := math.Hypot(y[0]-y0[0], y[1]-y0[1])
		fmt.Printf("%d steps of %.4f days: error %.3e au, %.3e of a\n", n, p/float64(n), e, e/a)
	}
	// Output:
	// 14100 steps of 0.0856 days: error 2.231e-08 au, 1.006e-08 of a
	// 14200 steps of 0.0850 days: error 2.169e-08 au, 9.776e-09 of a
}

// endregion

// region double
func ExampleDouble() {
	mu, y0, _ := Encke()
	f := Kepler(mu)
	for _, h := range []float64{0.4, 0.2, 0.1} {
		fine := Fixed(Step, f, 0, y0, h/1000, 1000)
		two := Step(f, h/2, Step(f, 0, y0, h/2), h/2)
		_, est := Double(f, 0, y0, h)
		d := math.Sqrt((two[0]-fine[0])*(two[0]-fine[0]) + (two[1]-fine[1])*(two[1]-fine[1]) +
			(two[2]-fine[2])*(two[2]-fine[2]) + (two[3]-fine[3])*(two[3]-fine[3]))
		n := math.Sqrt(two[0]*two[0] + two[1]*two[1] + two[2]*two[2] + two[3]*two[3])
		fmt.Printf("h = %.1f days: estimate %.3e, true error %.3e\n", h, est, d/n)
	}
	// Output:
	// h = 0.4 days: estimate 8.231e-11, true error 8.222e-11
	// h = 0.2 days: estimate 2.574e-12, true error 2.573e-12
	// h = 0.1 days: estimate 8.044e-14, true error 8.053e-14
}

// endregion

// region solver
func ExampleSolver() {
	mu, y0, p := Encke()
	fmt.Println("tol      steps  lost  slopes  shortest  longest  error (au)")
	for _, tol := range []float64{1e-8, 1e-9, 1e-10, 1e-11, 1e-12} {
		s := Solver{F: Kepler(mu), Y: y0, H: 1, Tol: tol}
		lo, hi := math.Inf(1), 0.0
		for s.T < p {
			h := s.Advance(p)
			if s.T < p {
				lo, hi = min(lo, h), max(hi, h)
			}
		}
		fmt.Printf("%7.0e  %5d  %4d  %6d  %8.3f  %7.2f  %10.2e\n", tol, s.Steps, s.Lost, 12*(s.Steps+s.Lost), lo, hi,
			math.Hypot(s.Y[0]-y0[0], s.Y[1]-y0[1]))
	}
	// Output:
	// tol      steps  lost  slopes  shortest  longest  error (au)
	//   1e-08    101    13    1368     0.941    55.15    1.44e-05
	//   1e-09    158     5    1956     0.593    40.04    1.60e-06
	//   1e-10    250     2    3024     0.374    28.41    1.71e-07
	//   1e-11    396     2    4776     0.236    18.68    1.80e-08
	//   1e-12    627     3    7560     0.149    12.25    1.84e-09
}

// endregion

// region stiffeuler
func ExampleEuler_stiff() {
	l1, l2 := math.Ln2/(19.9*60), math.Ln2/163.47e-6
	f := func(t float64, y, dy []float64) {
		dy[0] = -l1 * y[0]
		dy[1] = l1*y[0] - l2*y[1]
	}
	fmt.Printf("rates %.4e and %.4e per s, limit 2/rate = %.4e s\n", l1, l2, 2/l2)
	for _, h := range []float64{0.40e-3, 0.46e-3, 0.48e-3, 0.60e-3} {
		y := Fixed(Euler, f, 0, []float64{1, 0}, h, 200)
		fmt.Printf("h = %.2f ms: 1 - h rate = %6.3f, Po after 200 steps %10.3e\n", 1000*h, 1-h*l2, y[1])
	}
	// Output:
	// rates 5.8053e-04 and 4.2402e+03 per s, limit 2/rate = 4.7167e-04 s
	// h = 0.40 ms: 1 - h rate = -0.696, Po after 200 steps  1.369e-07
	// h = 0.46 ms: 1 - h rate = -0.950, Po after 200 steps  1.369e-07
	// h = 0.48 ms: 1 - h rate = -1.035, Po after 200 steps -1.410e-04
	// h = 0.60 ms: 1 - h rate = -1.544, Po after 200 steps -7.464e+30
}

// endregion

// region stiffimplicit
func ExampleImplicit() {
	l1, l2 := math.Ln2/(19.9*60), math.Ln2/163.47e-6
	a := [2][2]float64{{-l1, 0}, {l1, -l2}}
	n1 := math.Exp(-l1 * 3600)
	n2 := l1 / (l2 - l1) * (n1 - math.Exp(-l2*3600))
	fmt.Printf("exact after 1 h: Bi %.5f, Po %.4e\n", n1, n2)
	for _, h := range []float64{1, 10, 60, 600} {
		y := [2]float64{1, 0}
		for range int(3600 / h) {
			y = Implicit(a, y, h)
		}
		fmt.Printf("h = %3.0f s: Bi %.5f (%+.2f%%), Po %.4e (%+.2f%%)\n", h, y[0], 100*(y[0]/n1-1), y[1],
			100*(y[1]/n2-1))
	}
	// Output:
	// exact after 1 h: Bi 0.12370, Po 1.6936e-08
	// h =   1 s: Bi 0.12378 (+0.06%), Po 1.6946e-08 (+0.06%)
	// h =  10 s: Bi 0.12445 (+0.61%), Po 1.7038e-08 (+0.61%)
	// h =  60 s: Bi 0.12818 (+3.62%), Po 1.7549e-08 (+3.62%)
	// h = 600 s: Bi 0.16644 (+34.55%), Po 2.2787e-08 (+34.55%)
}

// endregion

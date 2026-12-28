package quad

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"strconv"
)

// region trapexample
func ExampleTrapezoid() {
	fmt.Println(" n   trapezoid error  ratio  Simpson error  ratio")
	var et, es float64
	for _, n := range []int{4, 8, 16, 32, 64} {
		t := Trapezoid(math.Sin, 0, math.Pi, n) - 2
		s := Simpson(math.Sin, 0, math.Pi, n) - 2
		if n == 4 {
			fmt.Printf("%2d  %10.3e             %10.3e\n", n, t, s)
		} else {
			fmt.Printf("%2d  %10.3e  %9.2f  %10.3e  %6.2f\n", n, t, et/t, s, es/s)
		}
		et, es = t, s
	}
	// Output:
	// n   trapezoid error  ratio  Simpson error  ratio
	//  4  -1.039e-01              4.560e-03
	//  8  -2.577e-02       4.03   2.692e-04   16.94
	// 16  -6.430e-03       4.01   1.659e-05   16.22
	// 32  -1.607e-03       4.00   1.033e-06   16.06
	// 64  -4.016e-04       4.00   6.453e-08   16.01
}

// endregion

// region twostepexample
func ExampleTrapezoid_twoSteps() {
	for _, n := range []int{4, 8, 16} {
		t1 := Trapezoid(math.Sin, 0, math.Pi, n)
		t2 := Trapezoid(math.Sin, 0, math.Pi, 2*n)
		fmt.Printf("%2d and %2d panels: estimate %.4e, true error %.4e\n", n, 2*n, (t1-t2)/3, t2-2)
	}
	// Output:
	//  4 and  8 panels: estimate -2.6038e-02, true error -2.5768e-02
	//  8 and 16 panels: estimate -6.4462e-03, true error -6.4297e-03
	// 16 and 32 panels: estimate -1.6077e-03, true error -1.6066e-03
}

// endregion

// region rombergexample
func ExampleRomberg() {
	for i, row := range Romberg(math.Sin, 0, math.Pi, 6) {
		fmt.Printf("%2d", 1<<i)
		for _, v := range row {
			fmt.Printf("  %.10f", v)
		}
		fmt.Println()
	}
	// Output:
	//  1  0.0000000000
	//  2  1.5707963268  2.0943951024
	//  4  1.8961188979  2.0045597550  1.9985707318
	//  8  1.9742316019  2.0002691699  1.9999831309  2.0000055500
	// 16  1.9935703438  2.0000165910  1.9999997525  2.0000000163  1.9999999946
	// 32  1.9983933610  2.0000010334  1.9999999962  2.0000000001  2.0000000000  2.0000000000
}

// endregion

// region periodicexample
func ExampleTrapezoid_periodic() {
	f := func(x float64) float64 { return math.Exp(math.Cos(x)) }
	exact := 7.954926521012845 // 2π I_0(1)
	for _, n := range []int{4, 8, 12, 16} {
		fmt.Printf("%2d panels: trapezoid %10.3e, Simpson %10.3e\n", n,
			Trapezoid(f, 0, 2*math.Pi, n)-exact, Simpson(f, 0, 2*math.Pi, n)-exact)
	}
	// Output:
	//  4 panels: trapezoid  3.440e-02, Simpson -5.343e-01
	//  8 panels: trapezoid  1.252e-06, Simpson -1.146e-02
	// 12 panels: trapezoid  6.529e-12, Simpson -9.420e-05
	// 16 panels: trapezoid -8.882e-16, Simpson -4.172e-07
}

// endregion

// region nodesexample
func ExampleGaussNodes() {
	for n := 2; n <= 4; n++ {
		x, w := GaussNodes(n)
		fmt.Printf("n = %d:", n)
		for k := range n {
			fmt.Printf("  (%.6f, %.6f)", x[k], w[k])
		}
		fmt.Println()
	}
	// Output:
	// n = 2:  (0.577350, 1.000000)  (-0.577350, 1.000000)
	// n = 3:  (0.774597, 0.555556)  (0.000000, 0.888889)  (-0.774597, 0.555556)
	// n = 4:  (0.861136, 0.347855)  (0.339981, 0.652145)  (-0.339981, 0.652145)  (-0.861136, 0.347855)
}

// endregion

// region gaussexample
func ExampleGauss() {
	for n := 2; n <= 8; n += 2 {
		fmt.Printf("%d points: error %10.3e\n", n, Gauss(math.Sin, 0, math.Pi, n)-2)
	}
	// Output:
	// 2 points: error -6.418e-02
	// 4 points: error -1.577e-05
	// 6 points: error -5.227e-10
	// 8 points: error -4.219e-15
}

// endregion

// region pendulumexample
func Example_pendulum() {
	// The period P over the small-swing period P0 = 2π√(L/g) at the amplitude θ0
	// is (2/π) times the integral of 1/√(1 - k² sin²φ) over [0, π/2], k = sin(θ0/2).
	th0 := 170 * math.Pi / 180
	k := math.Sin(th0 / 2)
	f := func(p float64) float64 { return 1 / math.Sqrt(1-k*k*math.Sin(p)*math.Sin(p)) }
	// the exact value is 1 over the arithmetic-geometric mean of 1 and √(1 - k²)
	a, b := 1.0, math.Sqrt(1-k*k)
	for range 10 {
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	exact := 1 / a
	fmt.Printf("k = %.6f, P/P0 = %.10f\n", k, exact)
	for _, n := range []int{4, 8, 16, 32} {
		fmt.Printf("%2d panels: trapezoid %10.3e, Simpson %10.3e, Gauss %10.3e\n", n,
			2/math.Pi*Trapezoid(f, 0, math.Pi/2, n)-exact,
			2/math.Pi*Simpson(f, 0, math.Pi/2, n)-exact,
			2/math.Pi*Gauss(f, 0, math.Pi/2, n)-exact)
	}
	// Output:
	// k = 0.996195, P/P0 = 2.4393627197
	//  4 panels: trapezoid  3.818e-01, Simpson  4.787e-02, Gauss  1.129e-02
	//  8 panels: trapezoid  5.869e-02, Simpson -4.901e-02, Gauss  1.592e-03
	// 16 panels: trapezoid  2.473e-03, Simpson -1.627e-02, Gauss  1.630e-05
	// 32 panels: trapezoid  6.565e-06, Simpson -8.155e-04, Gauss -3.720e-11
}

// endregion

// region singularexample
func Example_pendulumSingular() {
	// The same ratio as (√2/π) times the integral of 1/√(cos θ - cos θ0) over
	// [0, θ0]: the integrand is infinite at θ0, so the midpoint rule is used.
	th0 := 170 * math.Pi / 180
	f := func(t float64) float64 { return 1 / math.Sqrt(math.Cos(t)-math.Cos(th0)) }
	exact := 2.4393627197
	for _, n := range []int{10, 100, 1000} {
		h := th0 / float64(n)
		s := 0.0
		for i := range n {
			s += f((float64(i) + 0.5) * h)
		}
		fmt.Printf("%4d points: midpoint %10.3e, Gauss %10.3e\n", n,
			math.Sqrt2/math.Pi*h*s-exact, math.Sqrt2/math.Pi*Gauss(f, 0, th0, n)-exact)
	}
	// Output:
	// 10 points: midpoint -3.680e-01, Gauss -1.551e-01
	//  100 points: midpoint -1.130e-01, Gauss -1.612e-02
	// 1000 points: midpoint -3.561e-02, Gauss -1.619e-03
}

// endregion

// region planckexample
func Example_planck() {
	// the integral of x³/(eˣ - 1) over [0, ∞) is π⁴/15
	f := func(x float64) float64 {
		if x == 0 {
			return 0
		}
		return x * x * x / math.Expm1(x)
	}
	exact := math.Pow(math.Pi, 4) / 15
	fmt.Printf("pi^4/15 = %.6f\n", exact)
	for _, top := range []float64{10, 20, 30} {
		fmt.Printf("cut at %2.0f, 20 points: error %10.3e\n", top, Gauss(f, 0, top, 20)-exact)
	}
	// x = u/(1 - u) maps [0, 1) onto [0, ∞), with dx = du/(1 - u)²
	g := func(u float64) float64 { return f(u/(1-u)) / ((1 - u) * (1 - u)) }
	for _, n := range []int{8, 16, 32} {
		fmt.Printf("substitution, %2d points: error %10.3e\n", n, Gauss(g, 0, 1, n)-exact)
	}
	// Output:
	// pi^4/15 = 6.493939
	// cut at 10, 20 points: error -6.202e-02
	// cut at 20, 20 points: error -1.922e-05
	// cut at 30, 20 points: error -4.340e-09
	// substitution,  8 points: error -3.293e-01
	// substitution, 16 points: error  5.937e-03
	// substitution, 32 points: error -2.960e-06
}

// endregion

// splitmix is a small generator of pseudo-random numbers (SplitMix64), so
// that the simulated noise is the same on every machine and in the figures.
type splitmix struct{ s uint64 }

func (g *splitmix) uniform() float64 {
	g.s += 0x9e3779b97f4a7c15
	z := g.s
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	z ^= z >> 31
	return (float64(z>>11) + 0.5) / (1 << 53) // in (0, 1)
}

// gauss returns a normal number with mean 0 and standard deviation 1, by the
// method of Box and Muller.
func (g *splitmix) gauss() float64 {
	u, v := g.uniform(), g.uniform()
	return math.Sqrt(-2*math.Log(u)) * math.Cos(2*math.Pi*v)
}

// region driftexample
func Example_drift() {
	// A simulated accelerometer at rest for an hour, read every 0.01 s, with
	// the offset 0.0163 m/s² and a random error of standard deviation 0.0314 m/s².
	const dt, b, sigma = 0.01, 0.0163, 0.0314
	g := splitmix{2026}
	a := make([]float64, 360001)
	for i := range a {
		a[i] = b + sigma*g.gauss()
	}
	v := Running(a, dt)
	x := Running(v, dt)
	fmt.Println("  t (s)   v (m/s)   b t    x (m)    b t²/2")
	for _, i := range []int{6000, 60000, 360000} {
		t := float64(i) * dt
		fmt.Printf("%6.0f  %7.3f  %6.3f  %8.0f  %8.0f\n", t, v[i], b*t, x[i], b*t*t/2)
	}
	// Output:
	// t (s)   v (m/s)   b t    x (m)    b t²/2
	//     60    0.983   0.978        28        29
	//    600    9.771   9.780      2920      2934
	//   3600   58.857  58.680    105830    105624
}

// endregion

// readPush returns the column a_mps2 of the simulated phone push, one
// acceleration every 0.01 s.
func readPush(path string) ([]float64, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, err
	}
	a := make([]float64, 0, len(rows))
	for _, r := range rows[1:] {
		v, err := strconv.ParseFloat(r[1], 64)
		if err != nil {
			return nil, err
		}
		a = append(a, v)
	}
	return a, nil
}

// region phoneexample
func Example_phonePush() {
	a, err := readPush("../../../data/F5/phone-push/extract/push.csv")
	if err != nil {
		fmt.Println(err)
		return
	}
	const dt = 0.01
	// the phone is at rest before 0.95 s and after 1.70 s
	var rest []float64
	for i, v := range a {
		if i < 95 || i >= 170 {
			rest = append(rest, v)
		}
	}
	n := float64(len(rest))
	off := 0.0
	for _, v := range rest {
		off += v
	}
	off /= n
	ss := 0.0
	for _, v := range rest {
		ss += (v - off) * (v - off)
	}
	sigma := math.Sqrt(ss / (n - 1))
	fmt.Printf("%d quiet readings: offset %.5f m/s², noise %.4f m/s², u(offset) %.5f m/s²\n",
		len(rest), off, sigma, sigma/math.Sqrt(n))
	// twice over the whole record, without and with the offset
	raw := Running(Running(a, dt), dt)
	b := make([]float64, len(a))
	for i := range a {
		b[i] = a[i] - off
	}
	v := Running(b, dt)
	x := Running(v, dt)
	fmt.Printf("whole record, raw:       x(1.70 s) = %.4f m, x(3.99 s) = %.4f m\n", raw[170], raw[399])
	fmt.Printf("whole record, corrected: x(1.70 s) = %.4f m, x(3.99 s) = %.4f m\n", x[170], x[399])
	// only the window of the motion, from rest to rest
	vw := Running(b[95:171], dt)
	xw := Running(vw, dt)
	T := 0.75
	ux := math.Hypot(sigma/math.Sqrt(n)*T*T/2, sigma*math.Sqrt(dt*T*T*T/3))
	fmt.Printf("window 0.95 s to 1.70 s: v = %.4f m/s at the end, x = %.4f m, u(x) = %.4f m\n",
		vw[len(vw)-1], xw[len(xw)-1], ux)
	// Output:
	// 325 quiet readings: offset 0.01626 m/s², noise 0.0314 m/s², u(offset) 0.00174 m/s²
	// whole record, raw:       x(1.70 s) = 0.3822 m, x(3.99 s) = 0.4860 m
	// whole record, corrected: x(1.70 s) = 0.3587 m, x(3.99 s) = 0.3565 m
	// window 0.95 s to 1.70 s: v = 0.0022 m/s at the end, x = 0.3627 m, u(x) = 0.0013 m
}

// endregion

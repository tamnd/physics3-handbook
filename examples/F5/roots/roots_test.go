// The tests of F5 Chapter 3, sections 1 to 3: the numbers that the text prints.
package roots

import (
	"errors"
	"fmt"
	"math"
	"testing"
)

// jan2027 is 1 January 2027, 0 h, as a Julian date.
const jan2027 = 2461406.5

// kepler2027 returns Kepler's equation for Encke on 1 January 2027 as
// f(E) = E - e sin E - M and its derivative, with M brought into [-π, π].
func kepler2027() (f, df func(float64) float64, m float64) {
	m = MeanAnomaly(jan2027)
	m -= 2 * math.Pi * math.Round(m/(2*math.Pi))
	e := EnckeE
	f = func(x float64) float64 { return x - e*math.Sin(x) - m }
	df = func(x float64) float64 { return 1 - e*math.Cos(x) }
	return f, df, m
}

// region bisectexample
func ExampleBisect() {
	f, _, m := kepler2027()
	fmt.Printf("M = %.6f\n", m)
	for _, tol := range []float64{1e-12, 0} {
		x, n, err := Bisect(f, -math.Pi, 0, tol)
		fmt.Printf("tol %g: E = %.15f after %d halvings, %v\n", tol, x, n, err)
	}
	// Output:
	// M = -0.209720
	// tol 1e-12: E = -0.841141184491239 after 42 halvings, <nil>
	// tol 0: E = -0.841141184491346 after 51 halvings, <nil>
}

// endregion

func TestBisect(t *testing.T) {
	f := func(x float64) float64 { return x*x - 2 }
	if x, _, _ := Bisect(f, 2, 1, 1e-15); math.Abs(x-math.Sqrt2) > 1e-15 {
		t.Errorf("Bisect(x²-2) = %v", x)
	}
	if _, _, err := Bisect(f, 2, 3, 1e-9); !errors.Is(err, ErrBracket) {
		t.Errorf("no sign change: err = %v", err)
	}
	if x, n, _ := Bisect(func(x float64) float64 { return x - 1 }, 1, 3, 1e-9); x != 1 || n != 0 {
		t.Errorf("root at an end: %v %d", x, n)
	}
	// a pole fools it: 1/x changes sign at 0 and has no root
	if x, _, err := Bisect(func(x float64) float64 { return 1 / x }, -1, 2, 1e-12); err != nil || math.Abs(x) > 1e-12 {
		t.Errorf("1/x: %v %v", x, err)
	}
}

// region newtonsqrt
func ExampleNewton_sqrt2() {
	x := 1.0
	for n := 1; n <= 5; n++ {
		x -= (x*x - 2) / (2 * x)
		fmt.Printf("%d %.16f %9.2e\n", n, x, x-math.Sqrt2)
	}
	// Output:
	// 1 1.5000000000000000  8.58e-02
	// 2 1.4166666666666667  2.45e-03
	// 3 1.4142156862745099  2.12e-06
	// 4 1.4142135623746899  1.59e-12
	// 5 1.4142135623730951  0.00e+00
}

// endregion

// region newtonkepler
func ExampleNewton_kepler() {
	f, df, _ := kepler2027()
	root, _, _ := Newton(f, df, -math.Pi, 0, 60)
	x := -math.Pi
	for n := 1; n <= 7; n++ {
		x -= f(x) / df(x)
		fmt.Printf("%d %.15f %10.3e\n", n, x, x-root)
	}
	// Output:
	// 1 -1.554296100111250 -7.132e-01
	// 2 -1.049636883766394 -2.085e-01
	// 3 -0.867555227366230 -2.641e-02
	// 4 -0.841635886720785 -4.947e-04
	// 5 -0.841141361903324 -1.774e-07
	// 6 -0.841141184491369 -2.276e-14
	// 7 -0.841141184491346  2.220e-16
}

// endregion

// region cycle
func ExampleNewton_cycle() {
	f := func(x float64) float64 { return x*x*x - 2*x + 2 }
	df := func(x float64) float64 { return 3*x*x - 2 }
	for _, x0 := range []float64{0, 0.1, -2} {
		x, n, err := Newton(f, df, x0, 1e-12, 50)
		fmt.Printf("from %4.1f: %.6f after %d steps, %v\n", x0, x, n, err)
	}
	// Output:
	// from  0.0: 0.000000 after 50 steps, roots: no convergence
	// from  0.1: 0.000000 after 50 steps, roots: no convergence
	// from -2.0: -1.769292 after 5 steps, <nil>
}

// endregion

func TestNewtonFlat(t *testing.T) {
	f := func(x float64) float64 { return x*x - 2 }
	df := func(x float64) float64 { return 2 * x }
	if _, _, err := Newton(f, df, 0, 1e-12, 10); !errors.Is(err, ErrFlat) {
		t.Errorf("start at a flat tangent: err = %v", err)
	}
}

// region keplerexample
func ExampleKepler() {
	for _, jd := range []float64{2460676.5, 2461041.5, jan2027} {
		bigE, n := Kepler(MeanAnomaly(jd), EnckeE)
		r, nu := Position(bigE, EnckeA, EnckeE)
		deg := func(x float64) float64 { return math.Mod(x*180/math.Pi+720, 360) }
		fmt.Printf("M %7.2f°  E %7.2f°  %d steps  r %.4f au  ν %7.2f°\n",
			deg(MeanAnomaly(jd)), deg(bigE), n, r, deg(nu))
	}
	// Output:
	// M  130.20°  E  152.56°  5 steps  r 3.8859 au  ν  171.96°
	// M  239.09°  E  212.80°  5 steps  r 3.7976 au  ν  189.68°
	// M  347.98°  E  311.81°  8 steps  r 0.9656 au  ν  245.51°
}

// endregion

func TestKepler(t *testing.T) {
	for _, e := range []float64{0, 0.5, 0.8, EnckeE, 0.99, 0.999} {
		worst := 0
		for i := -1000; i <= 1000; i++ {
			m := math.Pi * float64(i) / 1000
			x, n := Kepler(m, e)
			if r := x - e*math.Sin(x) - m; math.Abs(r) > 1e-14 {
				t.Errorf("e %v M %v: residual %v", e, m, r)
			}
			worst = max(worst, n)
		}
		if worst > 15 {
			t.Errorf("e %v: %d steps", e, worst)
		}
	}
}

// region startm
func TestStartAtM(t *testing.T) {
	e, fails := 0.99, 0
	for i := 1; i <= 1000; i++ {
		m := math.Pi * float64(i) / 1000
		f := func(x float64) float64 { return x - e*math.Sin(x) - m }
		df := func(x float64) float64 { return 1 - e*math.Cos(x) }
		if _, _, err := Newton(f, df, m, 1e-14, 50); err != nil {
			fails++
		}
	}
	if fails != 18 {
		t.Errorf("e = 0.99, start E = M: %d of 1000 fail, want 18", fails)
	}
}

// endregion

// region secantexample
func ExampleSecant() {
	f, df, _ := kepler2027()
	for _, tol := range []float64{1e-12} {
		xb, nb, _ := Bisect(f, -math.Pi, 0, tol)
		xn, nn, _ := Newton(f, df, -math.Pi, tol, 50)
		xs, ns, _ := Secant(f, -math.Pi, 0, tol, 50)
		xf, nf, _ := Safe(f, -math.Pi, 0, tol)
		fmt.Printf("bisection %.15f %2d\n", xb, nb)
		fmt.Printf("Newton    %.15f %2d\n", xn, nn)
		fmt.Printf("secant    %.15f %2d\n", xs, ns)
		fmt.Printf("safe      %.15f %2d\n", xf, nf)
	}
	// Output:
	// bisection -0.841141184491239 42
	// Newton    -0.841141184491346  7
	// secant    -0.841141184491346 10
	// safe      -0.841141184491842 10
}

// endregion

// region ninth
func ExampleSafe() {
	f := func(x float64) float64 { return math.Pow(x, 9) - 1e-9 }
	x, n, err := Secant(f, 0, 2, 1e-12, 200)
	fmt.Printf("secant:    %.15f after %2d steps, %v\n", x, n, err)
	x, n, err = Safe(f, 0, 2, 1e-12)
	fmt.Printf("safe:      %.15f after %2d steps, %v\n", x, n, err)
	x, n, err = Bisect(f, 0, 2, 1e-12)
	fmt.Printf("bisection: %.15f after %2d steps, %v\n", x, n, err)
	// Output:
	// secant:    0.000000000007812 after  2 steps, roots: zero slope
	// safe:      0.099999999999500 after 23 steps, <nil>
	// bisection: 0.099999999999909 after 41 steps, <nil>
}

// endregion

func TestSafe(t *testing.T) {
	cases := []struct {
		f    func(float64) float64
		a, b float64
		root float64
	}{
		{func(x float64) float64 { return x*x - 2 }, 0, 2, math.Sqrt2},
		{func(x float64) float64 { return math.Cos(x) - x }, 0, 1, 0.7390851332151607},
		{func(x float64) float64 { return math.Pow(x-1, 3) }, 0, 3, 1},
		{func(x float64) float64 { return math.Exp(x) - 1e6 }, 0, 50, math.Log(1e6)},
	}
	for i, c := range cases {
		x, n, err := Safe(c.f, c.a, c.b, 1e-10)
		if err != nil || math.Abs(x-c.root) > 1e-6 && math.Abs(c.f(x)) > 1e-12 {
			t.Errorf("case %d: %v after %d, %v", i, x, n, err)
		}
	}
}

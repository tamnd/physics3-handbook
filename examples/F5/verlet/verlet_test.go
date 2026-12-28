package verlet

import (
	"fmt"
	"math"

	"github.com/tamnd/physics3-handbook/examples/F5/rk4"
)

// region matrix

func ExampleMatrix() {
	for _, c := range []struct {
		name string
		m    Method
	}{{"Euler", Euler}, {"symplectic Euler", SymplecticEuler}, {"leapfrog", Leapfrog}} {
		m := Matrix(c.m, 0.5)
		fmt.Printf("%-16s  [%8.5f %8.5f]  det %.5f\n", c.name, m[0][0], m[0][1], Det(m))
		fmt.Printf("%-16s  [%8.5f %8.5f]\n", "", m[1][0], m[1][1])
	}
	// Output:
	// Euler             [ 1.00000  0.50000]  det 1.25000
	//                   [-0.50000  1.00000]
	// symplectic Euler  [ 0.75000  0.50000]  det 1.00000
	//                   [-0.50000  1.00000]
	// leapfrog          [ 0.87500  0.50000]  det 1.00000
	//                   [-0.46875  0.87500]
}

// endregion

// region period

func ExampleEuler() {
	h := 2 * math.Pi / 64
	fmt.Println("one period of the oscillator in 64 steps, from q = 1, p = 0")
	for _, c := range []struct {
		name string
		m    Method
	}{{"Euler", Euler}, {"symplectic Euler", SymplecticEuler}, {"leapfrog", Leapfrog}} {
		q, p := []float64{1}, []float64{0}
		for k := 0; k < 64; k++ {
			c.m(Oscillator, q, p, h)
		}
		fmt.Printf("%-16s  q %8.5f  p %8.5f  E/E0 %.5f\n", c.name, q[0], p[0], q[0]*q[0]+p[0]*p[0])
	}
	fmt.Printf("(1 + h²)^64 = %.5f\n", math.Pow(1+h*h, 64))
	// Output:
	// one period of the oscillator in 64 steps, from q = 1, p = 0
	// Euler             q  1.35900  p  0.02728  E/E0 1.84762
	// symplectic Euler  q  0.99987  p -0.00253  E/E0 0.99975
	// leapfrog          q  1.00000  p -0.00252  E/E0 1.00000
	// (1 + h²)^64 = 1.84762
}

// endregion

// region million

// rk4osc is one step of rk4.Step on the oscillator, written out for a state
// of two numbers so that a million periods run without new slices.
func rk4osc(q, p, h float64) (float64, float64) {
	k1q, k1p := p, -q
	k2q, k2p := p+h/2*k1p, -(q + h/2*k1q)
	k3q, k3p := p+h/2*k2p, -(q + h/2*k2q)
	k4q, k4p := p+h*k3p, -(q + h*k3q)
	return q + h*(k1q+2*k2q+2*k3q+k4q)/6, p + h*(k1p+2*k2p+2*k3p+k4p)/6
}

func ExampleRun_oscillator() {
	h := 2 * math.Pi / 64
	f := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -y[0] }
	y := rk4.Step(f, 0, []float64{1, 0}, h)
	a, b := rk4osc(1, 0, h)
	fmt.Printf("one step: rk4.Step %.15f %.15f, rk4osc %.15f %.15f\n", y[0], y[1], a, b)
	r2 := 1 - math.Pow(h, 6)/72 + math.Pow(h, 8)/576
	rq, rp := 1.0, 0.0
	q, p := []float64{1}, []float64{0}
	lo, hi := 1.0, 1.0
	fmt.Println("periods   RK4 E/E0   (|R|²)^n     leapfrog E/E0 so far    change of the shadow")
	for n, next := 0, 1; n < 1000000; {
		for k := 0; k < 64; k++ {
			rq, rp = rk4osc(rq, rp, h)
			Run(Oscillator, q, p, h, 1)
			e := q[0]*q[0] + p[0]*p[0]
			lo, hi = math.Min(lo, e), math.Max(hi, e)
		}
		n++
		if n == next {
			s := p[0]*p[0] + (1-h*h/4)*q[0]*q[0] - (1 - h*h/4)
			fmt.Printf("%7d   %.6f   %.6f   %.6f to %.6f   %9.1e\n", n, rq*rq+rp*rp,
				math.Pow(r2, float64(64*n)), lo, hi, s)
			next *= 10
		}
	}
	// Output:
	// one step: rk4.Step 0.995184727915543 -0.098017064346188, rk4osc 0.995184727915543 -0.098017064346188
	// periods   RK4 E/E0   (|R|²)^n     leapfrog E/E0 so far    change of the shadow
	//       1   0.999999   0.999999   0.997590 to 1.000000     3.3e-16
	//      10   0.999992   0.999992   0.997590 to 1.000000     5.4e-15
	//     100   0.999921   0.999921   0.997590 to 1.000000    -1.4e-15
	//    1000   0.999205   0.999205   0.997590 to 1.000000     7.8e-15
	//   10000   0.992082   0.992082   0.997590 to 1.000000    -1.0e-13
	//  100000   0.923585   0.923585   0.997590 to 1.000000    -1.8e-13
	// 1000000   0.451617   0.451617   0.997590 to 1.000000    -5.5e-13
}

// endregion

// region shadow

func ExampleLeapfrog_shadow() {
	fmt.Println("pendulum from 90 degrees at rest, to t = 1000")
	fmt.Println("h      max |H - H0|   ratio   max |H~ - H~0|   ratio   RK4 H(1000) - H0")
	var last [2]float64
	for _, h := range []float64{0.2, 0.1, 0.05} {
		q, p := []float64{math.Pi / 2}, []float64{0}
		e0, s0 := PendulumEnergy(q[0], p[0]), PendulumShadow(q[0], p[0], h)
		var de, ds float64
		n := int(math.Round(1000 / h))
		for k := 0; k < n; k++ {
			Run(Pendulum, q, p, h, 1)
			de = math.Max(de, math.Abs(PendulumEnergy(q[0], p[0])-e0))
			ds = math.Max(ds, math.Abs(PendulumShadow(q[0], p[0], h)-s0))
		}
		f := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -math.Sin(y[0]) }
		y := rk4.Fixed(rk4.Step, f, 0, []float64{math.Pi / 2, 0}, h, n)
		dr := PendulumEnergy(y[0], y[1]) - e0
		if h == 0.2 {
			fmt.Printf("%.2f   %.3e             %.3e            %10.3e\n", h, de, ds, dr)
		} else {
			fmt.Printf("%.2f   %.3e      %5.2f  %.3e       %5.2f  %10.3e\n", h, de, last[0]/de, ds, last[1]/ds, dr)
		}
		last = [2]float64{de, ds}
	}
	// Output:
	// pendulum from 90 degrees at rest, to t = 1000
	// h      max |H - H0|   ratio   max |H~ - H~0|   ratio   RK4 H(1000) - H0
	// 0.20   8.340e-03             6.249e-05            -2.510e-03
	// 0.10   2.084e-03       4.00  3.893e-06       16.05  -7.947e-05
	// 0.05   5.209e-04       4.00  2.431e-07       16.01  -2.500e-06
}

// endregion

// region earth

func ExampleRun_earth() {
	const e, n = 0.0167, 32
	h := 1.0 / n
	start := func() ([]float64, []float64) {
		r := 1 - e
		return []float64{r, 0}, []float64{0, math.Sqrt(GM * (1 + e) / r)}
	}
	q, p := start()
	e0 := Energy(q, p)
	f := func(t float64, y, dy []float64) {
		a := make([]float64, 2)
		Kepler(y[:2], a)
		dy[0], dy[1], dy[2], dy[3] = y[2], y[3], a[0], a[1]
	}
	y := []float64{q[0], q[1], p[0], p[1]}
	fmt.Println("the Earth from perihelion, 32 steps a year")
	fmt.Println("years    RK4 a (au)   leapfrog a (au)")
	gone, lo, hi := 0, 0.0, 0.0
	for yr := 1; yr <= 100000; yr++ {
		for k := 0; k < n; k++ {
			if gone == 0 {
				y = rk4.Step(f, 0, y, h)
			}
			Run(Kepler, q, p, h, 1)
			d := Energy(q, p)/e0 - 1
			lo, hi = math.Min(lo, d), math.Max(hi, d)
		}
		if gone == 0 && Energy(y[:2], y[2:]) >= 0 {
			gone = yr
		}
		switch yr {
		case 1, 10, 100, 1000, 2000:
			fmt.Printf("%6d   %9.6f   %9.6f\n", yr, Axis(Energy(y[:2], y[2:])), Axis(Energy(q, p)))
		case 10000, 100000:
			fmt.Printf("%6d   %9s   %9.6f\n", yr, "-", Axis(Energy(q, p)))
		}
	}
	fmt.Printf("RK4: the energy turns positive in year %d\n", gone)
	fmt.Printf("leapfrog: E/E0 - 1 from %.2e to %.2e\n", lo, hi)
	// Output:
	// the Earth from perihelion, 32 steps a year
	// years    RK4 a (au)   leapfrog a (au)
	//      1    0.999948    1.000000
	//     10    0.999481    1.000019
	//    100    0.994707    1.000892
	//   1000    0.932764    1.000140
	//   2000    0.743303    1.000459
	//  10000           -    1.000105
	// 100000           -    1.000045
	// RK4: the energy turns positive in year 2169
	// leapfrog: E/E0 - 1 from -9.81e-04 to 9.73e-14
}

// endregion

package verlet

import (
	"fmt"
	"math"
)

// start returns the state at perihelion of an orbit with a = 1 au and the
// eccentricity e, so that one orbit takes one year.
func start(e float64) ([]float64, []float64) {
	r := 1 - e
	return []float64{r, 0}, []float64{0, math.Sqrt(GM * (1 + e) / r)}
}

// turn runs the leapfrog with n steps an orbit for the given number of
// orbits, and returns the mean turn of the perihelion per orbit in radians.
// The angle is read after each orbit and unwrapped, so turns of more than
// pi in all are counted in full.
func turn(e float64, n, orbits int) float64 {
	q, p := start(e)
	h := 1.0 / float64(n)
	last, sum := Perihelion(q, p), 0.0
	for o := 0; o < orbits; o++ {
		Run(Kepler, q, p, h, n)
		w := Perihelion(q, p)
		d := w - last
		d -= 2 * math.Pi * math.Round(d/(2*math.Pi))
		sum += d
		last = w
	}
	return sum / float64(orbits)
}

// region precession

func ExamplePerihelion() {
	fmt.Println("the Earth, 1000 orbits")
	fmt.Println("steps/yr   turn/orbit (rad)   (degrees)   ratio")
	prev := 0.0
	for _, n := range []int{32, 64, 128} {
		w := turn(0.0167, n, 1000)
		fmt.Printf("%8d   %16.4e   %9.3f", n, w, w*180/math.Pi)
		if prev != 0 {
			fmt.Printf("   %.2f", prev/w)
		}
		fmt.Println()
		prev = w
	}
	// Output:
	// the Earth, 1000 orbits
	// steps/yr   turn/orbit (rad)   (degrees)   ratio
	//       32        -5.8398e-02      -3.346
	//       64        -1.5045e-02      -0.862   3.88
	//      128        -3.7432e-03      -0.214   4.02
}

// endregion

// region mercury

func ExamplePerihelion_mercury() {
	// the orbit of Mercury, with its period in years, and the 415 whole orbits of a century
	const e, period = 0.2056, 0.2408
	orbits := int(math.Floor(100 / period))
	arcsec := 180 / math.Pi * 3600
	fmt.Printf("Mercury, %d orbits\n", orbits)
	fmt.Println("steps/orbit   turn/orbit (rad)   C = turn n^2   per century (arcsec)")
	for _, n := range []int{256, 1024, 11900, 78200} {
		w := turn(e, n, orbits)
		fmt.Printf("%11d   %16.4e   %12.2f   %20.2f\n", n, w, -w*float64(n*n), w*100/period*arcsec)
	}
	// Output:
	// Mercury, 415 orbits
	// steps/orbit   turn/orbit (rad)   C = turn n^2   per century (arcsec)
	//         256        -1.0849e-03          71.10              -92934.38
	//        1024        -6.8014e-05          71.32               -5825.92
	//       11900        -5.0376e-07          71.34                 -43.15
	//       78200        -1.1666e-08          71.34                  -1.00
}

// endregion

// region adaptive

// adapt runs the leapfrog from perihelion with the step eta r^(3/2), r taken
// at the start of each step, until the time t. It returns the state and the
// number of steps.
func adapt(e, eta, t float64) ([]float64, []float64, int) {
	q, p := start(e)
	k := 0
	for s := 0.0; s < t; k++ {
		h := eta * math.Pow(math.Hypot(q[0], q[1]), 1.5)
		Leapfrog(Kepler, q, p, h)
		s += h
	}
	return q, p, k
}

func Example_adaptive() {
	const e = 0.9
	q0, p0 := start(e)
	e0 := Energy(q0, p0)
	for _, n := range []int{1000, 4000} {
		// fixed step: n steps an orbit
		q, p := start(e)
		fmt.Printf("%d steps an orbit, E/E0 - 1 after 1, 10, 100, 1000 orbits\n", n)
		fmt.Print("fixed :")
		done := 0
		for _, o := range []int{1, 10, 100, 1000} {
			Run(Kepler, q, p, 1/float64(n), n*(o-done))
			done = o
			fmt.Printf(" %10.2e", Energy(q, p)/e0-1)
		}
		fmt.Println()
		// step from r: eta found by bisection so that one orbit takes n steps
		lo, hi := 1e-6, 1.0
		for it := 0; it < 60; it++ {
			mid := math.Sqrt(lo * hi)
			if _, _, k := adapt(e, mid, 1); k > n {
				lo = mid
			} else {
				hi = mid
			}
		}
		fmt.Print("from r:")
		for _, o := range []int{1, 10, 100, 1000} {
			q, p, _ := adapt(e, hi, float64(o))
			fmt.Printf(" %10.2e", Energy(q, p)/e0-1)
		}
		fmt.Printf("   (eta %.4e)\n", hi)
	}
	// Output:
	// 1000 steps an orbit, E/E0 - 1 after 1, 10, 100, 1000 orbits
	// fixed :  -9.33e-02  -9.33e-02  -9.33e-02  -9.33e-02
	// from r:  -7.43e-06  -1.07e-04  -7.22e-04  -6.52e-03   (eta 1.3376e-03)
	// 4000 steps an orbit, E/E0 - 1 after 1, 10, 100, 1000 orbits
	// fixed :  -6.14e-03  -5.76e-03  -5.76e-03  -5.76e-03
	// from r:  -1.03e-07  -1.05e-06  -1.05e-05  -9.99e-05   (eta 3.3305e-04)
}

// endregion

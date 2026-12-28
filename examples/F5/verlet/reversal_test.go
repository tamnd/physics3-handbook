package verlet

import (
	"fmt"
	"math"

	"github.com/tamnd/physics3-handbook/examples/F5/rk4"
)

// region reversal

func Example_reversal() {
	pend := func(t float64, y, dy []float64) {
		dy[0], dy[1] = y[1], -math.Sin(y[0])
	}
	fmt.Println("the pendulum from 90 degrees at rest, run to T and back")
	fmt.Println("   h       T   leapfrog: q - pi/2        p     RK4: q - pi/2        p")
	for _, h := range []float64{0.2, 0.1} {
		for _, T := range []float64{10, 100, 1000} {
			n := int(math.Round(T / h))
			q, p := []float64{math.Pi / 2}, []float64{0}
			y := []float64{math.Pi / 2, 0}
			for k := 0; k < n; k++ {
				Leapfrog(Pendulum, q, p, h)
				y = rk4.Step(pend, 0, y, h)
			}
			for k := 0; k < n; k++ {
				Leapfrog(Pendulum, q, p, -h)
				y = rk4.Step(pend, 0, y, -h)
			}
			fmt.Printf("%4.1f  %6.0f   %15.1e  %9.1e   %15.3e  %9.3e\n",
				h, T, q[0]-math.Pi/2, p[0], y[0]-math.Pi/2, y[1])
		}
	}
	// Output:
	// the pendulum from 90 degrees at rest, run to T and back
	//    h       T   leapfrog: q - pi/2        p     RK4: q - pi/2        p
	//  0.2      10           1.1e-15   -8.7e-16        -5.422e-05  6.850e-05
	//  0.2     100           5.6e-15   -8.4e-14        -5.179e-04  5.734e-03
	//  0.2    1000           8.9e-16   -5.9e-13        -1.676e-01  5.689e-01
	//  0.1      10          -1.1e-15    1.1e-15        -1.712e-06  2.162e-06
	//  0.1     100          -7.3e-15    6.2e-14        -1.585e-05  1.811e-04
	//  0.1    1000           2.6e-14   -6.2e-12        -3.220e-04  1.810e-02
}

// endregion

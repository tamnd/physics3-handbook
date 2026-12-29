package eigen

import (
	"fmt"
	"math"
)

// region beam

// The modes of a beam clamped at one end and free at the other, by shooting
// with the determinant of BeamEnd, against the roots of the formula
// 1 + cos b cosh b = 0.
func Example_beam() {
	shoot := Levels(func(b float64) float64 { return BeamEnd(b, 200) }, 0.5, 12, 0.1, 1e-12)
	exact := Levels(func(b float64) float64 { return (1 + math.Cos(b)*math.Cosh(b)) / math.Cosh(b) }, 0.5, 12, 0.1, 1e-14)
	for k := range shoot {
		fmt.Printf("mode %d: shooting %.10f, formula %.10f, f/f1 = %.3f\n", k+1, shoot[k], exact[k],
			math.Pow(exact[k]/exact[0], 2))
	}
	coarse := Levels(func(b float64) float64 { return BeamEnd(b, 20) }, 0.5, 12, 0.1, 1e-12)
	fmt.Printf("20 steps: %.10f, %.10f\n", coarse[0], coarse[1])
	// Output:
	// mode 1: shooting 1.8751040688, formula 1.8751040687, f/f1 = 1.000
	// mode 2: shooting 4.6940911448, formula 4.6940911330, f/f1 = 6.267
	// mode 3: shooting 7.8547575939, formula 7.8547574382, f/f1 = 17.547
	// mode 4: shooting 10.9955415711, formula 10.9955407349, f/f1 = 34.386
	// 20 steps: 1.8751052740, 4.6942074349
}

// endregion

// region ruler

// The first tone of a steel ruler held flat on a table with L = 20 cm free:
// f = b1²/(2 pi) (t/L²) sqrt(E/(12 rho)) for a strip of thickness t.
func Example_ruler() {
	bs := Levels(func(b float64) float64 { return BeamEnd(b, 200) }, 0.5, 5, 0.1, 1e-12)
	b1, r := bs[0], math.Pow(bs[1]/bs[0], 2)
	const e, rho, t = 193e9, 7930.0, 1.0e-3 // Pa, kg/m³, m: stainless steel
	k := b1 * b1 / (2 * math.Pi) * t * math.Sqrt(e/(12*rho))
	fmt.Printf("K = %.4f Hz m²\n", k)
	for _, l := range []float64{0.20, 0.10, 0.05} {
		fmt.Printf("L = %2.0f cm: f1 = %5.1f Hz, f2 = %6.1f Hz\n", 100*l, k/(l*l), r*k/(l*l))
	}
	// Output:
	// K = 0.7969 Hz m²
	// L = 20 cm: f1 =  19.9 Hz, f2 =  124.9 Hz
	// L = 10 cm: f1 =  79.7 Hz, f2 =  499.4 Hz
	// L =  5 cm: f1 = 318.8 Hz, f2 = 1997.7 Hz
}

// endregion

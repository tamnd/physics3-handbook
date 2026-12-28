package diff

import (
	"fmt"
	"math"
)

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

// spring returns 401 simulated positions of a mass on a spring, 0.1 sin(2πt) m,
// read every 0.01 s with independent errors of standard deviation 1 mm.
func spring() []float64 {
	g := splitmix{2026}
	y := make([]float64, 401)
	for i := range y {
		y[i] = 0.1*math.Sin(2*math.Pi*float64(i)/100) + 0.001*g.gauss()
	}
	return y
}

// region noisyexample
func ExampleLineSlope() {
	y, dt := spring(), 0.01
	rms := func(d func(j int) float64) float64 {
		s := 0.0
		for j := 50; j < 350; j++ { // three periods
			e := d(j) - 0.2*math.Pi*math.Cos(2*math.Pi*float64(j)*dt)
			s += e * e
		}
		return math.Sqrt(s / 300)
	}
	for _, k := range []int{1, 2, 4, 8, 16} {
		e := rms(func(j int) float64 { return (y[j+k] - y[j-k]) / (2 * float64(k) * dt) })
		fmt.Printf("central, h = %.2f s: rms error %.4f m/s\n", float64(k)*dt, e)
	}
	for _, m := range []int{2, 4, 6, 8} {
		e := rms(func(j int) float64 { return LineSlope(y, j, m, dt) })
		fmt.Printf("line, %2d points: rms error %.4f m/s\n", 2*m+1, e)
	}
	// Output:
	// central, h = 0.01 s: rms error 0.0653 m/s
	// central, h = 0.02 s: rms error 0.0377 m/s
	// central, h = 0.04 s: rms error 0.0194 m/s
	// central, h = 0.08 s: rms error 0.0201 m/s
	// central, h = 0.16 s: rms error 0.0707 m/s
	// line,  5 points: rms error 0.0338 m/s
	// line,  9 points: rms error 0.0142 m/s
	// line, 13 points: rms error 0.0102 m/s
	// line, 17 points: rms error 0.0127 m/s
}

// endregion

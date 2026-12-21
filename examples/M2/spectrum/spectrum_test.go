package spectrum

import (
	"math"
	"testing"
)

// tone is a cosine of amplitude a at the frequency f, sampled n times at the interval dt.
func tone(a, f, dt float64, n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = a * math.Cos(2*math.Pi*f*float64(i)*dt)
	}
	return x
}

// A tone of amplitude 0.3 at 440 Hz, in a piece of 0.5 s sampled at 8000 Hz, gives 0.3 at 440 Hz. With the Hann
// window the line falls to zero at 2/t_w = 4 Hz on each side, the width of eq:fou-lab-width.
func TestTone(t *testing.T) {
	const dt, n = 1.0 / 8000, 4000
	x := tone(0.3, 440, dt, n)
	w := Hann(n)
	if a := At(x, w, dt, 440); math.Abs(a-0.3) > 1e-9 {
		t.Errorf("at 440 Hz: %g, want 0.3", a)
	}
	for _, f := range []float64{436, 444} {
		if a := At(x, w, dt, f); a > 1e-9 {
			t.Errorf("at %g Hz: %g, want 0", f, a)
		}
	}
	if a := At(x, w, dt, 442); math.Abs(a-0.15) > 1e-9 {
		t.Errorf("at 442 Hz: %g, want 0.15", a)
	}
}

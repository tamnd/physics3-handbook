// Package spectrum computes the amplitude of a windowed piece of a recording at any frequency, an example of
// M2 Chapter 9 (the lab lab:fou-voice-spectrum). The program sims/M2/fourier uses the same sum.
package spectrum

import (
	"math"
	"math/cmplx"
)

// Hann is the Hann window w_n = sin^2(pi n/N) of length N.
func Hann(n int) []float64 {
	w := make([]float64, n)
	for i := range w {
		s := math.Sin(math.Pi * float64(i) / float64(n))
		w[i] = s * s
	}
	return w
}

// At is the one-sided amplitude 2 abs(sum_n w_n x_n e^{-2 pi i f n dt})/sum(w) of the real signal x with the window
// w at any frequency f, for the sample interval dt.
func At(x, w []float64, dt, f float64) float64 {
	// region at
	var s complex128 // the sum of w_n x_n e^{-2 pi i f n dt}
	sw := 0.0
	for i := range x {
		s += complex(x[i]*w[i], 0) * cmplx.Rect(1, -2*math.Pi*f*float64(i)*dt)
		sw += w[i]
	}
	return 2 * cmplx.Abs(s) / sw // a tone of amplitude A at f gives A
	// endregion
}

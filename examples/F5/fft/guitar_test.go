package fft

import (
	"fmt"
	"math"
	"testing"
)

// region guitar

// Note models the open A string of a guitar, 110 Hz, plucked at a fifth of
// its length: the partial n has the amplitude sin(nπ/5)/n², relative to the
// first, and dies away in 1.2/n s.
func Note(t float64) float64 {
	s := 0.0
	for n := 1; n <= 20; n++ {
		fn := float64(n)
		s += math.Sin(fn*math.Pi/5) / (fn * fn) / math.Sin(math.Pi/5) *
			math.Exp(-fn*t/1.2) * math.Sin(2*math.Pi*110*fn*t)
	}
	return s
}

// The partials of the model note in 32768 samples at 48 kHz with the Hann
// window, in decibels below the first.
func Example_guitar() {
	n, fs := 32768, 48000.0
	w := Hann(n)
	x := make([]float64, n)
	for j := range x {
		x[j] = w[j] * Note(float64(j)/fs)
	}
	X, _ := FFT(x)
	a := Amplitudes(X)
	df := fs / float64(n)
	ref := 0.0
	for m := 1; m <= 10; m++ {
		k := peak(a, int(float64(m)*110/df)-4, int(float64(m)*110/df)+5)
		if m == 1 {
			ref = a[k]
		}
		db := 20 * math.Log10(a[k]/ref)
		if db < -100 {
			fmt.Printf("partial %2d: none above -100 dB\n", m)
			continue
		}
		fmt.Printf("partial %2d: %7.1f Hz, %6.1f dB\n", m, float64(k)*df, db)
	}
	// Output:
	// partial  1:   109.9 Hz,    0.0 dB
	// partial  2:   219.7 Hz,  -10.3 dB
	// partial  3:   329.6 Hz,  -19.9 dB
	// partial  4:   439.5 Hz,  -31.5 dB
	// partial  5: none above -100 dB
	// partial  6:   660.6 Hz,  -42.8 dB
	// partial  7:   770.5 Hz,  -42.8 dB
	// partial  8:   880.4 Hz,  -46.7 dB
	// partial  9:   990.2 Hz,  -54.5 dB
	// partial 10: none above -100 dB
}

// endregion

// region bench

// The direct sum and the in-place transform for 1024 and 4096 samples.
func BenchmarkDFT1024(b *testing.B) { benchDFT(b, 1024) }
func BenchmarkDFT4096(b *testing.B) { benchDFT(b, 4096) }
func BenchmarkFFT1024(b *testing.B) { benchFFT(b, 1024) }
func BenchmarkFFT4096(b *testing.B) { benchFFT(b, 4096) }

func benchDFT(b *testing.B, n int) {
	x := make([]complex128, n)
	for j := range x {
		x[j] = complex(math.Sin(float64(j)), 0)
	}
	for b.Loop() {
		DFT(x)
	}
}

func benchFFT(b *testing.B, n int) {
	x := make([]complex128, n)
	for j := range x {
		x[j] = complex(math.Sin(float64(j)), 0)
	}
	for b.Loop() {
		Transform(x, false)
	}
}

// endregion

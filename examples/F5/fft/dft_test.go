package fft

import (
	"fmt"
	"math"
	"math/cmplx"
	"math/rand/v2"
)

// region eight

// The transform of 8 samples of 1 + 2 cos(2πj/8) + sin(2π 2j/8): a constant,
// a cosine of one cycle and a sine of two cycles.
func Example_eight() {
	x := make([]complex128, 8)
	for j := range x {
		t := 2 * math.Pi * float64(j) / 8
		x[j] = complex(1+2*math.Cos(t)+math.Sin(2*t), 0)
	}
	X := DFT(x)
	for k, v := range X {
		fmt.Printf("X[%d] = %5.2f %+5.2fi\n", k, clean(real(v)), clean(imag(v)))
	}
	// Output:
	// X[0] =  8.00 +0.00i
	// X[1] =  8.00 +0.00i
	// X[2] =  0.00 -4.00i
	// X[3] =  0.00 +0.00i
	// X[4] =  0.00 +0.00i
	// X[5] =  0.00 +0.00i
	// X[6] =  0.00 +4.00i
	// X[7] =  8.00 +0.00i
}

// clean rounds a number below 1e-12 to zero, so that it prints as 0.00
// and not as -0.00.
func clean(v float64) float64 {
	if math.Abs(v) < 1e-12 {
		return 0
	}
	return v
}

// endregion

// region compare

// The two fast transforms against the direct sum for 1024 random samples,
// the inverse, and Parseval's identity.
func Example_compare() {
	r := rand.New(rand.NewPCG(1, 2))
	n := 1024
	x := make([]complex128, n)
	for j := range x {
		x[j] = complex(r.NormFloat64(), 0)
	}
	d := DFT(x)
	rec, _ := Recursive(x)
	in := append([]complex128(nil), x...)
	Transform(in, false)
	fmt.Printf("largest |X|:            %.1f\n", maxAbs(d, nil))
	fmt.Printf("recursive - direct:     %.1e\n", maxAbs(rec, d))
	fmt.Printf("in place - direct:      %.1e\n", maxAbs(in, d))
	Transform(in, true)
	fmt.Printf("inverse - samples:      %.1e\n", maxAbs(in, x))
	var sx, sX float64
	for j := range x {
		sx += real(x[j]) * real(x[j])
		sX += cmplx.Abs(d[j]) * cmplx.Abs(d[j])
	}
	fmt.Printf("sum |x|^2 = %.6f, sum |X|^2 / N = %.6f\n", sx, sX/float64(n))
	// Output:
	// largest |X|:            80.7
	// recursive - direct:     1.6e-13
	// in place - direct:      1.6e-13
	// inverse - samples:      1.1e-15
	// sum |x|^2 = 1006.130088, sum |X|^2 / N = 1006.130088
}

// maxAbs returns the largest |a[i] - b[i]|, or the largest |a[i]| if b is nil.
func maxAbs(a, b []complex128) float64 {
	m := 0.0
	for i := range a {
		v := a[i]
		if b != nil {
			v -= b[i]
		}
		m = max(m, cmplx.Abs(v))
	}
	return m
}

// endregion

// region resolution

// A recording of 1 s at 48 kHz: the spacing of the bins and the highest
// frequency, for the whole second and for the 32768 samples that the radix-2
// transform can take.
func Example_resolution() {
	fs := 48000.0
	for _, n := range []int{48000, 32768, 4096} {
		f := Freqs(n, fs)
		fmt.Printf("N = %5d: %.3f s, df = %6.3f Hz, top %.0f Hz\n",
			n, float64(n)/fs, f[1], f[n/2-1]+f[1])
	}
	// Output:
	// N = 48000: 1.000 s, df =  1.000 Hz, top 24000 Hz
	// N = 32768: 0.683 s, df =  1.465 Hz, top 24000 Hz
	// N =  4096: 0.085 s, df = 11.719 Hz, top 24000 Hz
}

// endregion

// region tone

// A tone of 375 Hz and amplitude 0.3, 4096 samples at 48 kHz: 375 Hz is
// bin 32, so one bin takes all of it.
func Example_tone() {
	n, fs := 4096, 48000.0
	x := make([]float64, n)
	for j := range x {
		x[j] = 0.3 * math.Sin(2*math.Pi*375*float64(j)/fs)
	}
	X, _ := FFT(x)
	a := Amplitudes(X)
	f := Freqs(n, fs)
	for k := 30; k <= 34; k++ {
		fmt.Printf("bin %d, %.3f Hz: %.6f\n", k, f[k], a[k])
	}
	rest := 0.0
	for k := range a {
		if k != 32 {
			rest = max(rest, a[k])
		}
	}
	fmt.Printf("largest of the other bins: %.0e\n", rest)
	// Output:
	// bin 30, 351.562 Hz: 0.000000
	// bin 31, 363.281 Hz: 0.000000
	// bin 32, 375.000 Hz: 0.300000
	// bin 33, 386.719 Hz: 0.000000
	// bin 34, 398.438 Hz: 0.000000
	// largest of the other bins: 5e-16
}

// endregion

package main

import (
	"math"
	"math/cmplx"
)

// DFT is the discrete Fourier transform X_k = sum_n x_n e^{-2 pi i k n/N}, by the direct sum.
func DFT(x []complex128) []complex128 {
	n := len(x)
	out := make([]complex128, n)
	for k := range out {
		var s complex128
		for j, v := range x {
			s += v * cmplx.Rect(1, -2*math.Pi*float64((k*j)%n)/float64(n))
		}
		out[k] = s
	}
	return out
}

// FFT is the same transform by the radix-2 algorithm; len(x) must be a power of 2.
func FFT(x []complex128) []complex128 {
	n := len(x)
	if n == 1 {
		return []complex128{x[0]}
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for i := 0; i < n/2; i++ {
		even[i], odd[i] = x[2*i], x[2*i+1]
	}
	e, o := FFT(even), FFT(odd)
	out := make([]complex128, n)
	for k := 0; k < n/2; k++ {
		t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * o[k]
		out[k], out[k+n/2] = e[k]+t, e[k]-t
	}
	return out
}

// Inverse is the inverse transform x_n = (1/N) sum_k X_k e^{2 pi i k n/N}.
func Inverse(X []complex128) []complex128 {
	n := len(X)
	c := make([]complex128, n)
	for i, v := range X {
		c[i] = cmplx.Conj(v)
	}
	y := DFT(c)
	for i, v := range y {
		y[i] = cmplx.Conj(v) / complex(float64(n), 0)
	}
	return y
}

// Hann is the Hann window w_n = sin^2(pi n/N) of length N.
func Hann(n int) []float64 {
	w := make([]float64, n)
	for i := range w {
		s := math.Sin(math.Pi * float64(i) / float64(n))
		w[i] = s * s
	}
	return w
}

// Rect is the window of ones.
func Rect(n int) []float64 {
	w := make([]float64, n)
	for i := range w {
		w[i] = 1
	}
	return w
}

// Amplitudes is the one-sided amplitude spectrum 2 abs(X_k)/sum(w) of the real signal x with the window w, for
// k = 0 to N/2. A cosine of amplitude A on a bin gives A at its bin (and 2A at k = 0 for a constant).
func Amplitudes(x, w []float64) []float64 {
	n := len(x)
	c := make([]complex128, n)
	sw := 0.0
	for i := range x {
		c[i] = complex(x[i]*w[i], 0)
		sw += w[i]
	}
	var X []complex128
	if n&(n-1) == 0 {
		X = FFT(c)
	} else {
		X = DFT(c)
	}
	a := make([]float64, n/2+1)
	for k := range a {
		a[k] = 2 * cmplx.Abs(X[k]) / sw
	}
	return a
}

// At is the one-sided amplitude 2 abs(sum_n w_n x_n e^{-2 pi i f n dt})/sum(w) of the real signal x with the window
// w at any frequency f, for the sample interval dt. On the bins it is the same as Amplitudes.
func At(x, w []float64, dt, f float64) float64 {
	var s complex128
	sw := 0.0
	for i := range x {
		s += complex(x[i]*w[i], 0) * cmplx.Rect(1, -2*math.Pi*f*float64(i)*dt)
		sw += w[i]
	}
	return 2 * cmplx.Abs(s) / sw
}

// Peak is a local maximum of a spectrum.
type Peak struct {
	F, A float64
}

// Peaks returns the local maxima of a on the grid f that are larger than min, with the frequency and the height
// refined by a parabola through the three points.
func Peaks(f, a []float64, min float64) []Peak {
	var out []Peak
	for i := 1; i+1 < len(a); i++ {
		if a[i] > a[i-1] && a[i] >= a[i+1] && a[i] > min {
			d := 0.5 * (a[i-1] - a[i+1]) / (a[i-1] - 2*a[i] + a[i+1])
			out = append(out, Peak{f[i] + d*(f[i+1]-f[i]), a[i] - 0.25*(a[i-1]-a[i+1])*d})
		}
	}
	return out
}

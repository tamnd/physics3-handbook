// Package fft computes the discrete Fourier transform of sampled data: the
// direct sum, the radix-2 fast transform of Cooley and Tukey, recursive and
// in place, the inverse, the frequencies of the bins and the Hann window. It
// is the code of F5 Chapter 10.
package fft

import (
	"errors"
	"math"
	"math/cmplx"
)

// region dft

// DFT returns the discrete Fourier transform of x by the direct sum,
//
//	X[k] = Σ_j x[j] exp(-2πi jk/N),
//
// in N² complex products. The N powers of exp(-2πi/N) are computed once;
// jk mod N picks the one each product needs.
func DFT(x []complex128) []complex128 {
	return direct(x, -1)
}

// IDFT returns the inverse of DFT, x[j] = (1/N) Σ_k X[k] exp(+2πi jk/N).
func IDFT(X []complex128) []complex128 {
	x := direct(X, 1)
	for j := range x {
		x[j] /= complex(float64(len(x)), 0)
	}
	return x
}

// direct is the sum of DFT with exp(sign 2πi jk/N).
func direct(x []complex128, sign float64) []complex128 {
	n := len(x)
	w := make([]complex128, n)
	for m := range w {
		w[m] = cmplx.Rect(1, sign*2*math.Pi*float64(m)/float64(n))
	}
	out := make([]complex128, n)
	for k := range out {
		var s complex128
		for j, v := range x {
			s += v * w[j*k%n]
		}
		out[k] = s
	}
	return out
}

// endregion

// region freqs

// Freqs returns the frequency of each bin of a transform of n samples taken
// at the rate fs: k fs/n for k below n/2, and (k - n) fs/n above, so that the
// upper half holds the negative frequencies.
func Freqs(n int, fs float64) []float64 {
	f := make([]float64, n)
	for k := range f {
		if 2*k < n {
			f[k] = float64(k) * fs / float64(n)
		} else {
			f[k] = float64(k-n) * fs / float64(n)
		}
	}
	return f
}

// endregion

// ErrLength reports a length that is not a power of 2.
var ErrLength = errors.New("fft: the length is not a power of 2")

// region recursive

// Recursive returns the transform of x, whose length must be a power of 2,
// by splitting it into its even and odd samples.
func Recursive(x []complex128) ([]complex128, error) {
	n := len(x)
	if n == 0 || n&(n-1) != 0 {
		return nil, ErrLength
	}
	if n == 1 {
		return []complex128{x[0]}, nil
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for j := 0; j < n/2; j++ {
		even[j], odd[j] = x[2*j], x[2*j+1]
	}
	e, _ := Recursive(even)
	o, _ := Recursive(odd)
	out := make([]complex128, n)
	for k := 0; k < n/2; k++ {
		t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * o[k]
		out[k], out[k+n/2] = e[k]+t, e[k]-t
	}
	return out, nil
}

// endregion

// region inplace

// Transform replaces x, whose length must be a power of 2, by its transform,
// or by its inverse transform if inverse is true. It puts the samples in the
// order of their reversed bits, then combines pairs, fours, eights and so on
// with butterflies.
func Transform(x []complex128, inverse bool) error {
	n := len(x)
	if n == 0 || n&(n-1) != 0 {
		return ErrLength
	}
	for i, j := 1, 0; i < n; i++ {
		// j is i with its bits reversed: add 1 to j from the top bit down
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			x[i], x[j] = x[j], x[i]
		}
	}
	sign := -1.0
	if inverse {
		sign = 1
	}
	for size := 2; size <= n; size *= 2 {
		half := size / 2
		for k := 0; k < half; k++ {
			w := cmplx.Rect(1, sign*2*math.Pi*float64(k)/float64(size))
			for s := 0; s < n; s += size {
				a, b := x[s+k], w*x[s+k+half]
				x[s+k], x[s+k+half] = a+b, a-b
			}
		}
	}
	if inverse {
		for i := range x {
			x[i] /= complex(float64(n), 0)
		}
	}
	return nil
}

// endregion

// region real

// FFT returns the transform of the real samples x, whose length must be a
// power of 2.
func FFT(x []float64) ([]complex128, error) {
	c := make([]complex128, len(x))
	for i, v := range x {
		c[i] = complex(v, 0)
	}
	err := Transform(c, false)
	return c, err
}

// Amplitudes returns the amplitude of each frequency from 0 to fs/2 in the
// transform X of n real samples: |X[0]|/n at 0, 2|X[k]|/n in between, and
// |X[n/2]|/n at the top. A sine of amplitude A on a bin gives A.
func Amplitudes(X []complex128) []float64 {
	n := len(X)
	a := make([]float64, n/2+1)
	for k := range a {
		a[k] = 2 * cmplx.Abs(X[k]) / float64(n)
	}
	a[0] /= 2
	a[n/2] /= 2
	return a
}

// endregion

// region hann

// Hann returns the n weights w[j] = sin²(πj/n) of the Hann window.
func Hann(n int) []float64 {
	w := make([]float64, n)
	for j := range w {
		s := math.Sin(math.Pi * float64(j) / float64(n))
		w[j] = s * s
	}
	return w
}

// endregion

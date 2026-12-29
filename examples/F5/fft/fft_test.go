package fft

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"testing"
)

// TestAgainstDFT checks both fast transforms against the direct sum, and the
// inverse against the samples, for every power of 2 from 1 to 2048.
func TestAgainstDFT(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for n := 1; n <= 2048; n *= 2 {
		x := make([]complex128, n)
		for j := range x {
			x[j] = complex(r.NormFloat64(), r.NormFloat64())
		}
		d := DFT(x)
		rec, err := Recursive(x)
		if err != nil {
			t.Fatal(err)
		}
		in := append([]complex128(nil), x...)
		if err := Transform(in, false); err != nil {
			t.Fatal(err)
		}
		scale := math.Max(1, maxAbs(d, nil))
		if e := maxAbs(rec, d) / scale; e > 1e-12 {
			t.Errorf("N = %d: recursive off by %.1e", n, e)
		}
		if e := maxAbs(in, d) / scale; e > 1e-12 {
			t.Errorf("N = %d: in place off by %.1e", n, e)
		}
		if e := maxAbs(IDFT(d), x); e > 1e-12 {
			t.Errorf("N = %d: IDFT off by %.1e", n, e)
		}
		Transform(in, true)
		if e := maxAbs(in, x); e > 1e-12 {
			t.Errorf("N = %d: inverse off by %.1e", n, e)
		}
		var sx, sX float64
		for j := range x {
			sx += cmplx.Abs(x[j]) * cmplx.Abs(x[j])
			sX += cmplx.Abs(d[j]) * cmplx.Abs(d[j])
		}
		if math.Abs(sX/float64(n)-sx) > 1e-12*sx {
			t.Errorf("N = %d: Parseval fails, %g against %g", n, sX/float64(n), sx)
		}
	}
}

// TestLength checks that a length that is not a power of 2 is refused.
func TestLength(t *testing.T) {
	for _, n := range []int{0, 3, 6, 1000} {
		if _, err := Recursive(make([]complex128, n)); err != ErrLength {
			t.Errorf("Recursive accepted %d samples", n)
		}
		if err := Transform(make([]complex128, n), false); err != ErrLength {
			t.Errorf("Transform accepted %d samples", n)
		}
	}
}

// region tworeal

// twoReal returns the transforms of two real lists of the same length, a
// power of 2, from one complex transform (exr:fft-two-real).
func twoReal(x, y []float64) (X, Y []complex128, err error) {
	n := len(x)
	z := make([]complex128, n)
	for j := range z {
		z[j] = complex(x[j], y[j])
	}
	if err := Transform(z, false); err != nil {
		return nil, nil, err
	}
	X, Y = make([]complex128, n), make([]complex128, n)
	for k := range z {
		zc := cmplx.Conj(z[(n-k)%n])
		X[k] = (z[k] + zc) / 2
		Y[k] = (z[k] - zc) / 2i
	}
	return X, Y, nil
}

// endregion

// TestTwoReal checks twoReal against two calls of FFT, for 1024 normal
// random numbers in each list.
func TestTwoReal(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	x, y := make([]float64, 1024), make([]float64, 1024)
	for j := range x {
		x[j], y[j] = r.NormFloat64(), r.NormFloat64()
	}
	X, Y, err := twoReal(x, y)
	if err != nil {
		t.Fatal(err)
	}
	FX, _ := FFT(x)
	FY, _ := FFT(y)
	ex, ey := maxAbs(X, FX), maxAbs(Y, FY)
	t.Logf("largest differences %.1e and %.1e", ex, ey)
	if ex > 1e-12 || ey > 1e-12 {
		t.Errorf("twoReal off by %.1e and %.1e", ex, ey)
	}
}

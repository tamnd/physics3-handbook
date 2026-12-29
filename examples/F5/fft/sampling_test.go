package fft

import (
	"fmt"
	"math"
)

// region alias

// Sines of 1 and 7 Hz sampled at 8 Hz, and a tone of 30 kHz sampled at
// 48 kHz.
func Example_alias() {
	fmt.Print("1 Hz:")
	for j := 0; j < 8; j++ {
		t := float64(j) / 8
		fmt.Printf("%6.2f", math.Sin(2*math.Pi*1*t))
	}
	fmt.Println()
	fmt.Print("7 Hz:")
	for j := 0; j < 8; j++ {
		t := float64(j) / 8
		fmt.Printf("%6.2f", clean(math.Sin(2*math.Pi*7*t)))
	}
	fmt.Println()
	n, fs := 4096, 48000.0
	x := make([]float64, n)
	for j := range x {
		x[j] = math.Sin(2 * math.Pi * 30000 * float64(j) / fs)
	}
	X, _ := FFT(x)
	a := Amplitudes(X)
	k := peak(a, 0, len(a))
	fmt.Printf("30000 Hz at 48 kHz: peak at %.0f Hz, amplitude %.3f\n", Freqs(n, fs)[k], a[k])
	// Output:
	// 1 Hz:  0.00  0.71  1.00  0.71  0.00 -0.71 -1.00 -0.71
	// 7 Hz:  0.00 -0.71 -1.00 -0.71  0.00  0.71  1.00  0.71
	// 30000 Hz at 48 kHz: peak at 18000 Hz, amplitude 1.000
}

// peak returns the index of the largest of a[lo:hi].
func peak(a []float64, lo, hi int) int {
	k := lo
	for i := lo; i < hi; i++ {
		if a[i] > a[k] {
			k = i
		}
	}
	return k
}

// endregion

// region leakage

// A tone of 440 Hz and amplitude 1, 4096 samples at 48 kHz, which puts it
// between the bins 37 and 38, with no window and with the Hann window. The
// window halves the mean of the samples, so its amplitudes are doubled.
func Example_leakage() {
	n, fs := 4096, 48000.0
	w := Hann(n)
	x, y := make([]float64, n), make([]float64, n)
	for j := range x {
		x[j] = math.Sin(2 * math.Pi * 440 * float64(j) / fs)
		y[j] = 2 * w[j] * x[j]
	}
	X, _ := FFT(x)
	Y, _ := FFT(y)
	a, b := Amplitudes(X), Amplitudes(Y)
	f := Freqs(n, fs)
	fmt.Printf("440 Hz is bin %.3f\n", 440/f[1])
	for _, k := range []int{37, 38, 40, 48, 85, 170} {
		fmt.Printf("bin %3d, %7.1f Hz: plain %.1e, Hann %.1e\n", k, f[k], a[k], b[k])
	}
	// Output:
	// 440 Hz is bin 37.547
	// bin  37,   433.6 Hz: plain 5.8e-01, Hann 8.2e-01
	// bin  38,   445.3 Hz: plain 6.9e-01, Hann 8.7e-01
	// bin  40,   468.8 Hz: plain 1.2e-01, Hann 2.6e-02
	// bin  48,   562.5 Hz: plain 2.7e-02, Hann 2.8e-04
	// bin  85,   996.1 Hz: plain 4.2e-03, Hann 2.8e-06
	// bin 170,  1992.2 Hz: plain 9.7e-04, Hann 1.0e-07
}

// endregion

// region padding

// Tones of 440 and 446 Hz, amplitude 1 each, at 48 kHz: 4096 samples, the
// same 4096 padded with zeros to 65536, and 32768 samples. Each spectrum has
// the Hann window; the peaks counted are the local maxima between 400 and
// 500 Hz above half the largest.
func Example_padding() {
	fs := 48000.0
	run := func(n, pad int) {
		w := Hann(n)
		x := make([]float64, pad)
		for j := 0; j < n; j++ {
			t := float64(j) / fs
			x[j] = w[j] * (math.Sin(2*math.Pi*440*t) + math.Sin(2*math.Pi*446*t))
		}
		X, _ := FFT(x)
		a := Amplitudes(X)
		df := fs / float64(pad)
		lo, hi := int(400/df), int(500/df)
		top := a[peak(a, lo, hi)]
		var at []string
		for k := lo + 1; k < hi; k++ {
			if a[k] > a[k-1] && a[k] >= a[k+1] && a[k] > top/2 {
				at = append(at, fmt.Sprintf("%.1f", float64(k)*df))
			}
		}
		fmt.Printf("%5d samples in %5d: bins %.2f Hz apart, peaks at %v Hz\n", n, pad, df, at)
	}
	run(4096, 4096)
	run(4096, 65536)
	run(32768, 32768)
	// Output:
	// 4096 samples in  4096: bins 11.72 Hz apart, peaks at [445.3] Hz
	//  4096 samples in 65536: bins 0.73 Hz apart, peaks at [443.1] Hz
	// 32768 samples in 32768: bins 1.46 Hz apart, peaks at [439.5 445.3] Hz
}

// endregion

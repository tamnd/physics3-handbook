---
title: The discrete Fourier transform
---

A microphone turns the pressure of the air into a voltage, and the phone reads the voltage at regular times. The readings are the *samples*. A phone takes $f_\mathrm{s} = 48000$ of them each second; $f_\mathrm{s}$ is the *rate of sampling*. Sample $j$ is taken at the time $t_j = j/f_\mathrm{s}$, and a recording of $N$ samples lasts $T = N/f_\mathrm{s}$. This section asks how to find the sines in such a list.

## From the series to the sum

F3 Chapter 14 wrote a function of period $T$ as a sum of sines and cosines. In complex form,
$$ x(t) = \sum_{k=-\infty}^{\infty} c_k\, e^{2\pi i k t/T} , \qquad c_k = \frac{1}{T}\int_0^T x(t)\, e^{-2\pi i k t/T}\,\mathrm{d}t . $$
The term $k$ has the frequency $k/T$. A real $x$ has $c_{-k} = c_k^*$, the star meaning the complex conjugate, and the pair of terms $k$ and $-k$ makes one real sine of frequency $k/T$.

A recording gives $x$ only at the samples. Treat the $N$ samples as one period of $x$, and replace the integral by the sum of its values at the samples, times the step $1/f_\mathrm{s}$. Since $t_j/T = j/N$, the integral becomes $c_k \approx X_k/N$, with
$$ X_k = \sum_{j=0}^{N-1} x_j\, e^{-2\pi i jk/N} , \qquad k = 0, 1, \dots, N - 1 . $$ {#eq:fft-dft}
This is the discrete Fourier transform. It takes $N$ numbers $x_j$ and gives $N$ numbers $X_k$, which are complex even when the $x_j$ are real. Nothing in the sum knows about time any more. Only the index $j$ and the length $N$ are left.

The sum can be undone exactly, without any loss. The tool is the sum of a geometric series. Let $\omega = e^{2\pi i/N}$, so that $\omega^N = 1$. For a whole number $m$,
$$ \sum_{j=0}^{N-1} \omega^{jm} = \begin{cases} N , & m = 0, \pm N, \pm 2N, \dots \\ 0 & \text{otherwise.} \end{cases} $$ {#eq:fft-orthogonal}
When $m$ is a multiple of $N$ each term is 1. Otherwise $\omega^m \ne 1$, and the series sums to $(1 - \omega^{mN})/(1 - \omega^m) = 0$. The $N$ powers of $\omega^m$ sit evenly around the unit circle in the complex plane, and they cancel. Now multiply @eq:fft-dft by $\omega^{lk}$ and sum over $k$. The sum over $k$ of $\omega^{k(l-j)}$ is $N$ for $j = l$ and 0 for every other $j$, so
$$ x_j = \frac{1}{N}\sum_{k=0}^{N-1} X_k\, e^{2\pi i jk/N} . $$ {#eq:fft-idft}
The inverse transform differs from the transform only in the sign of the exponent and the factor $1/N$. The same orthogonality gives *Parseval's identity*,
$$ \sum_{j=0}^{N-1} |x_j|^2 = \frac{1}{N}\sum_{k=0}^{N-1} |X_k|^2 , $$ {#eq:fft-parseval}
which says that the energy of the samples and that of the transform agree. @exr:fft-parseval-proof asks you to prove it.

In Go, the direct sum is two loops. The $N$ powers of $e^{-2\pi i/N}$ are computed once, and the product $jk$, reduced mod $N$, picks the power each term needs:

```go file=examples/F5/fft/fft.go region=dft
// DFT returns the discrete Fourier transform of x by the direct sum,
//
//  X[k] = Σ_j x[j] exp(-2πi jk/N),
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
```

The reduction mod $N$ is not only a saving. Without it the angle $2\pi jk/N$ would grow to almost $2\pi N$. A float of that size carries an absolute error about $N$ times larger than one below $2\pi$, as @sec:flt-floats showed, and the sine would inherit it.

## The frequencies

Which frequency does $X_k$ belong to? In the series, $c_k$ belonged to $k/T$. So $X_k$ belongs to
$$ f_k = \frac{k}{T} = \frac{k f_\mathrm{s}}{N} , \qquad \Delta f = \frac{f_\mathrm{s}}{N} = \frac{1}{T} . $$ {#eq:fft-freqs}
The frequencies of the transform are spaced $\Delta f$ apart, and each is called a *bin*. The spacing is fixed only by the length of the recording: one second of samples gives bins 1 Hz apart, whatever the rate.

But the list stops at $k = N - 1$, and $f_{N-1}$ is almost $f_\mathrm{s}$. Can a transform of 48000 samples a second see a sine of 47999 Hz? No. Put $k + N$ in @eq:fft-dft: since $e^{-2\pi i jN/N} = 1$ for every $j$, $X_{k+N} = X_k$. The transform repeats with the period $N$, so $X_{N-k}$ is the same as $X_{-k}$, and it belongs to the frequency $-k f_\mathrm{s}/N$. The upper half of the list holds the negative frequencies. For real samples,
$$ X_{N-k} = X_k^* , $$ {#eq:fft-real}
as you can see by taking the conjugate of @eq:fft-dft. The upper half then adds nothing new: it mirrors the lower half. The bins that count run from 0 to $N/2$, from 0 Hz to $f_\mathrm{s}/2$. `Freqs` gives each bin its frequency:

```go file=examples/F5/fft/fft.go region=freqs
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
```

A real cosine $a\cos(2\pi k_0 j/N)$, with $0 < k_0 < N/2$, is $\frac{a}{2}(\omega^{k_0 j} + \omega^{-k_0 j})$. By @eq:fft-orthogonal its transform is $aN/2$ at $k_0$ and at $N - k_0$, and zero elsewhere. So the amplitude of a sine on bin $k$ is $2|X_k|/N$. At $k = 0$ and $k = N/2$ the two halves of the pair fall on one bin, and the amplitude is $|X_k|/N$.

::: example ex:fft-eight (The transform of 8 samples by hand)
Sample $x(t) = 1 + 2\cos 2\pi t + \sin 4\pi t$ at $f_\mathrm{s} = 8$ Hz for 1 s, so that $N = 8$ and $\Delta f = 1$ Hz. Find $X_0$ to $X_7$.

The samples at $t_j = j/8$ are $x_j = 1 + 2\cos(\pi j/4) + \sin(\pi j/2)$:
$$ 3,\; 2 + \sqrt2,\; 1,\; -\sqrt2,\; -1,\; 2 - \sqrt2,\; 1,\; \sqrt2 . $$
Panel (a) of @fig:fft-sines shows them on the curve.

$X_0$ is the plain sum, 8. For $X_2$ the factors are $e^{-2\pi i\,2j/8} = (-i)^j$, which run through $1, -i, -1, i$ and repeat:
$$ X_2 = 3 - (2 + \sqrt2)\,i - 1 - \sqrt2\,i - 1 - (2 - \sqrt2)\,i - 1 + \sqrt2\,i = -4i . $$
The same work for the other bins is long, and the cosines of the parts do it faster. The constant 1 gives $N = 8$ at $k = 0$. The cosine of 1 Hz gives $2 \times 8/2 = 8$ at $k = 1$ and at $k = 7$. The sine of 2 Hz is $(\omega^{2j} - \omega^{-2j})/2i$, so it gives $8/2i = -4i$ at $k = 2$ and $+4i$ at $k = 6$. Every other bin is 0. `Example_eight` computes the sum:

```go file=examples/F5/fft/dft_test.go region=eight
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
```

The bins 1 and 7 hold the cosine, at $+1$ and $-1$ Hz, and the bins 2 and 6 hold the sine. The amplitudes $2|X_1|/8 = 2$ and $2|X_2|/8 = 1$ are those of the parts. A cosine gives a real $X_k$ and a sine an imaginary one: the phase of $X_k$ tells which. @eq:fft-real holds: $X_6 = X_2^*$.
:::

::: figure fig:fft-sines {fig=f5-10-sines width=1}
The transform of @ex:fft-eight. (a) The function $1 + 2\cos 2\pi t + \sin 4\pi t$ over 1 s and its 8 samples at 8 Hz. (b) The real part (accent) and the imaginary part (black) of $X_0$ to $X_7$. The cosine of 1 Hz sits in the bins 1 and 7, the sine of 2 Hz in the bins 2 and 6. The lower axis gives the frequency of each bin: the upper half of the list holds the negative frequencies.
:::

::: example ex:fft-resolution (The bins of a 1 s recording at 48 kHz)
A phone records 1 s of a guitar at 48 kHz. How far apart are the bins, and what is the highest frequency the transform shows? The fast algorithm of @sec:fft-fast wants a power of 2 for $N$. What changes if you keep only the first 32768 samples, or the first 4096?

By @eq:fft-freqs, $N = 48000$ gives $\Delta f = 48000/48000 = 1$ Hz. The bins that count run up to $N/2 = 24000$, which is $f_\mathrm{s}/2 = 24$ kHz. With 32768 samples the recording lasts 0.683 s and the bins lie $48000/32768 = 1.465$ Hz apart. With 4096 samples it lasts 0.085 s and the bins lie 11.72 Hz apart. The highest frequency stays at 24 kHz in all three, since it depends only on the rate. `Example_resolution` agrees:

```go file=examples/F5/fft/dft_test.go region=resolution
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
```

Notes a semitone apart differ in frequency by 6 percent: near 110 Hz that is 6.5 Hz. A transform of 4096 samples, with bins 11.7 Hz apart, cannot tell such notes apart bin by bin. @sec:fft-sampling comes back to this.
:::

A sine that falls exactly on a bin lands in that bin and in no other. `Example_tone` samples a tone of 375 Hz and amplitude 0.3 with 4096 samples at 48 kHz. Since $375 = 32 \times 11.71875$, the tone is bin 32:

```go file=examples/F5/fft/dft_test.go region=tone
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
```

Bin 32 holds 0.300000, and no other bin holds more than $5 \times 10^{-16}$, which is round-off. Most tones do not fall on a bin, and @sec:fft-sampling shows what happens to them.

::: check chk:fft-dft
1. Find the transform of the four samples $1, 0, 0, 0$, and of $1, 1, 1, 1$.
2. A recording of 2 s at 44.1 kHz has how many samples? What is the spacing of its bins, and the frequency of bin 1000?
3. For 8 real samples, $X_3 = 2 - 5i$. What is $X_5$?
:::

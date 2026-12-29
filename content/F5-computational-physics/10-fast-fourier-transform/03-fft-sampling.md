---
title: Sampling and windows
---

The transform of @sec:fft-dft is exact: it gives back the samples to round-off. But the samples are not the sound. Between two samples the phone knows nothing, and before the first and after the last it knows nothing either. This section asks what the samples can and cannot show. Two things go wrong, and both can be seen in a few lines of Go. A sine that is too fast shows up at the wrong frequency. A sine that does not fill a whole number of periods smears over many bins.

## Aliasing

Sample a sine of 7 Hz eight times a second. Since $7 = 8 - 1$,
$$ \sin\left(2\pi\cdot 7\cdot\frac{j}{8}\right) = \sin\left(2\pi j - 2\pi\frac{j}{8}\right) = -\sin\left(2\pi\cdot 1\cdot\frac{j}{8}\right) $$
for every whole $j$. The samples of 7 Hz are those of 1 Hz, with the sign changed. Nothing in the list can tell the two apart, and the transform puts the sine of 7 Hz in the bin of $-1$ Hz. The fast sine has taken the name of a slow one, and it is called an *alias*. `Example_alias` prints both lists, and then samples a tone of 30 kHz at 48 kHz:

```go file=examples/F5/fft/sampling_test.go region=alias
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
```

The tone of 30 kHz shows up at 18 kHz, with its full amplitude. In general a sine of frequency $f$ gives the same samples as one of $f - m f_\mathrm{s}$, for any whole $m$, since the difference adds a whole number of turns at each sample. Of all those frequencies, the transform shows the one between $-f_\mathrm{s}/2$ and $f_\mathrm{s}/2$. So a real sine shows up at
$$ f_\mathrm{alias} = |f - m f_\mathrm{s}| , \qquad m \text{ the whole number nearest to } f/f_\mathrm{s} . $$ {#eq:fft-alias}
For $f = 30$ kHz and $f_\mathrm{s} = 48$ kHz, $m = 1$ and $f_\mathrm{alias} = 18$ kHz. As $f$ rises from 0, the frequency shown rises with it up to $f_\mathrm{s}/2$, then falls back to 0 at $f_\mathrm{s}$, rises again, and so on. Panel (b) of @fig:fft-alias draws this zigzag.

So the samples can tell frequencies apart only below half the rate of sampling, $f_\mathrm{s}/2$, called the Nyquist frequency. A sound with no frequency above $f_\mathrm{max}$ needs more than $2f_\mathrm{max}$ samples a second; $2f_\mathrm{max}$ is the Nyquist rate. Claude Shannon proved in 1949 that such a sound is then fixed completely by its samples [@shannon1949]: the samples do not lose the sound between them, if nothing in it is faster than $f_\mathrm{s}/2$. The ear hears up to about 20 kHz, and this is why audio is sampled at 44.1 or 48 kHz. The rule has a second half. Any sound above $f_\mathrm{s}/2$ that reaches the converter folds down into the range of hearing, and no program can remove it afterwards. So a recorder puts a low-pass filter in front of the converter, which removes what lies above $f_\mathrm{s}/2$ before the sampling.

::: figure fig:fft-alias {fig=f5-10-alias width=1 interactive=fft-alias}
Aliasing. (a) A sine of 7 Hz (black) and its eight samples in one second (dots). The sine of $-1$ Hz (accent, dashed) passes through the same samples. (b) The frequency that a transform at $f_\mathrm{s} = 8$ Hz shows, against the frequency of the sine, from @eq:fft-alias. Up to the Nyquist frequency of 4 Hz the two agree; above it the frequency shown falls back. The moving figure has sliders for the frequency and the rate.
:::

## Leakage

A tone of 440 Hz, sampled 4096 times at 48 kHz, lies at bin $440/11.719 = 37.547$, between bins 37 and 38. Which bin gets it? `Example_leakage` transforms it, first as it is and then with a window that this section comes to below:

```go file=examples/F5/fft/sampling_test.go region=leakage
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
```

Look first at the column "plain". The tone has the amplitude 1, but the largest bin shows 0.69, and bin 37 shows 0.58. Worse, the tone has leaked into every bin. Bin 85, at 996 Hz, more than 500 Hz away, still holds $4 \times 10^{-3}$, which is $-48$ dB. Next to a loud note, a quiet one 500 Hz away could hide under this leakage.

The cause is the end of the recording. The transform treats the $N$ samples as one period of a sound that repeats, as @sec:fft-dft did. A tone of 37.547 periods does not repeat after $N$ samples: the last sample does not lead back to the first, and the repeated sound has a jump every 85 ms. A jump needs sines of every frequency. For a tone at bin $\kappa$, the amplitude that bin $k$ shows is close to
$$ a_k \approx \frac{|\sin \pi(k - \kappa)|}{\pi\,|k - \kappa|} , $$ {#eq:fft-leak}
as @exr:fft-leak-formula asks you to derive from the geometric series. When $\kappa$ is a whole number, the sine in the numerator is 0 at every bin except $k = \kappa$, and the tone falls on one bin, as in `Example_tone`. Otherwise the leakage falls only as $1/|k - \kappa|$. At $k = 38$, @eq:fft-leak gives 0.695, as printed.

## The Hann window

The cure is to remove the jump. Multiply the samples by a *window*, a weight that is 1 in the middle and falls smoothly to 0 at both ends of the period, at $j = 0$ and at $j = N$, the first sample of the next repeat. Then the repeated sound has no jump, and not even a kink. The Hann window, named after the Austrian meteorologist Julius von Hann, is
$$ w_j = \sin^2\frac{\pi j}{N} = \frac{1}{2}\left(1 - \cos\frac{2\pi j}{N}\right) . $$ {#eq:fft-hann}
In code it is one line:

```go file=examples/F5/fft/fft.go region=hann
// Hann returns the n weights w[j] = sin²(πj/n) of the Hann window.
func Hann(n int) []float64 {
    w := make([]float64, n)
    for j := range w {
        s := math.Sin(math.Pi * float64(j) / float64(n))
        w[j] = s * s
    }
    return w
}
```

The window has the mean $1/2$, so it halves every amplitude, and `Example_leakage` multiplies by 2 to undo that. Now look at the column "Hann". The leakage at bin 85 falls from $4.2 \times 10^{-3}$ to $2.8 \times 10^{-6}$, and at bin 170 to $10^{-7}$. With the window it falls as $1/|k - \kappa|^3$. The peak bin shows 0.87 instead of 0.69. In exchange, the peak is wider: with the window a tone fills four bins instead of two, so two tones need to be farther apart to be seen as two. @fig:fft-leakage shows both spectra. Fredric Harris compared dozens of windows in 1978 [@harris1978], and the Hann window is still the common choice for a first look at a spectrum. @fig:fft-opening used it.

::: figure fig:fft-leakage {fig=f5-10-leakage width=1}
Leakage. (a) The spectrum of a tone of 440 Hz and amplitude 1, 4096 samples at 48 kHz, in decibels, without a window (black) and with the Hann window (accent). The tone lies between bins 37 and 38. Without the window the leakage falls as $1/|k - \kappa|$; with it, as $1/|k - \kappa|^3$. (b) Two tones of 440 and 446 Hz with the Hann window: 4096 samples (black dots), the same samples padded with zeros to 65536 (black line), and 32768 samples (accent). The padded transform is multiplied by 65536/4096 so that it passes through the dots. Only the longer recording shows two peaks.
:::

## Padding with zeros

The fast algorithm wants $N$ to be a power of 2, and a recording of 48000 samples is not. One fix is to append zeros up to 65536. The transform then has bins $48000/65536 = 0.73$ Hz apart, closer than the 1 Hz of the recording. Do the closer bins show more?

`Example_padding` tries it on two tones, 440 and 446 Hz. It counts the peaks between 400 and 500 Hz, for 4096 samples, for the same 4096 samples padded with zeros to 65536, and for 32768 samples:

```go file=examples/F5/fft/sampling_test.go region=padding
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
```

With 4096 samples, 0.085 s, the bins lie 11.7 Hz apart and there is one peak. Padding to 65536 puts the bins 0.73 Hz apart, and still there is one peak, at 443.1 Hz, the middle of the two tones. Only the longer recording, 0.68 s, splits them, at 439.5 and 445.3 Hz, within a bin of the true frequencies.

Padding added no information: the zeros say nothing about the sound. The transform of the padded list is the same smooth curve as before, sampled at more points. It draws the shape of a peak more smoothly, and it can place a lone peak more precisely between the bins. But the width of each peak is still about $1/T$, with $T$ the length of the recording itself, and twice that with the Hann window. To tell two tones $\delta f$ apart, record for longer than about $2/\delta f$. For 6 Hz that is 0.33 s, more than the 0.085 s of 4096 samples. That is the answer to question (3) of the opening. A tuner that only read the bins would need a third of a second to tell the lowest notes of a guitar from their neighbours, though the transform itself takes a fraction of a millisecond.

::: check chk:fft-sampling
1. A wheel turns 23 times a second and is filmed at 24 frames a second. How fast does it seem to turn, and which way?
2. A tone of 1000 Hz is sampled at 1500 Hz. At what frequency does it show up?
3. With the Hann window, how long must you record to tell apart two notes 1 Hz apart?
:::

---
title: Solutions
---

## Check yourself

::: answer chk:fft-ready
1. $\cos\theta = (e^{i\theta} + e^{-i\theta})/2$ and $\sin\theta = (e^{i\theta} - e^{-i\theta})/2i$.
2. $1$, $-i$, $-1$ and $i$: four points a quarter turn apart on the unit circle, going clockwise.
3. $(1 - z^N)/(1 - z)$.
4. $\log_2 1024 = 10$, so it fits 102.4 times.
:::

::: answer chk:fft-dft
1. The samples $1, 0, 0, 0$ give $X_k = 1$ for every $k$: a single click holds every frequency equally. The samples $1, 1, 1, 1$ give $4, 0, 0, 0$: a constant holds only the frequency 0.
2. 88200 samples. The bins lie $1/T = 0.5$ Hz apart, and bin 1000 is 500 Hz.
3. By @eq:fft-real, $X_5 = X_{8-3} = X_3^* = 2 + 5i$.
:::

::: answer chk:fft-fast
1. $0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15$.
2. $2^{19} \times 20 = 1.05 \times 10^7$, against $2^{40} = 1.1 \times 10^{12}$ for the direct sum.
3. $W^0 = 1$, so $X_0 = a + b$ and $X_1 = a - b$.
:::

::: answer chk:fft-sampling
1. It turns at $23 - 24 = -1$ turn a second: it seems to turn slowly backwards, once a second.
2. $|1000 - 1500| = 500$ Hz.
3. About $2/(1\ \mathrm{Hz}) = 2$ s.
:::

## The discrete transform

::: answer exr:fft-predict-check
(a) 1 Hz. (b) At 18 kHz, with its full amplitude. (c) No: the padded transform shows one peak, at 443.1 Hz. Only the 32768 samples, 0.68 s, split the tones.
:::

::: solution exr:fft-predict-check
(a) By @eq:fft-freqs the spacing is $1/T$, so 1 s gives 1 Hz whatever the rate. The rate fixes only the highest frequency, 24 kHz. (b) By @eq:fft-alias with $m = 1$, $|30 - 48| = 18$ kHz. (c) Padding puts the bins 0.73 Hz apart, but the width of a peak is set by the 0.085 s of real sound, about 23 Hz with the Hann window. Two tones 6 Hz apart lie inside one peak.
:::

::: answer exr:fft-hand-four
(a) $X = (0, -2i, 0, 2i)$; the samples are $\sin(2\pi j/4)$, one period of a sine. (b) $X_3 = X_1^*$; both sides of Parseval's identity are 2. (c) `DFT` gives the same, with $2 \times 10^{-16}$ in the real parts.
:::

::: solution exr:fft-hand-four
(a) The factors $e^{-2\pi i jk/4}$ are $(-i)^{jk}$. $X_0 = 0 + 1 + 0 - 1 = 0$. $X_1 = 1 \cdot (-i) + (-1)(-i)^3 = -i - i = -2i$. $X_2 = 1 \cdot (-1) + (-1)(-1)^3 = 0$. $X_3 = 1 \cdot i + (-1)\,i^3 = 2i$. A sine of amplitude 1 on bin 1 gives $N/2i = -2i$ at $k = 1$, as found, and the amplitude is $2|X_1|/N = 1$. (b) $X_3 = 2i = (-2i)^*$. On the left of @eq:fft-parseval, $0 + 1 + 0 + 1 = 2$; on the right, $(0 + 4 + 0 + 4)/4 = 2$. (c) The real parts $\pm 2.4 \times 10^{-16}$ are round-off from the factors.
:::

::: answer exr:fft-parseval-proof
(a) The double sum over the samples collapses to $N\sum_j |x_j|^2$. (b) Each side is $Na^2/2$.
:::

::: solution exr:fft-parseval-proof
(a) $\sum_k X_kX_k^* = \sum_k \sum_j \sum_l x_j x_l^*\, e^{-2\pi i k(j - l)/N} = \sum_j\sum_l x_jx_l^* \sum_k \omega^{k(l - j)}$. By @eq:fft-orthogonal the last sum is $N$ for $l = j$ and 0 otherwise, which leaves $N\sum_j |x_j|^2$. Divide by $N$. (b) On the left, $\sum_j a^2\sin^2(2\pi k_0j/N) = Na^2/2$, since the mean of $\sin^2$ over whole periods is $1/2$. On the right, the two bins $k_0$ and $N - k_0$ each hold $|X| = aN/2$, so $(2 \cdot a^2N^2/4)/N = Na^2/2$.
:::

::: answer exr:fft-shift
(b) $Y_1 = 8e^{-i\pi/4} = 5.657 - 5.657i$ and $Y_2 = -i \cdot (-4i) = -4$. (c) `DFT` gives $5.6569 - 5.6569i$ and $-4.0000$.
:::

::: solution exr:fft-shift
(a) $Y_k = \sum_j x_{j-1}W^{jk}$ with $W = e^{-2\pi i/N}$. Put $m = j - 1$, counted mod $N$: $Y_k = \sum_m x_m W^{(m+1)k} = W^k X_k$, since $W^{Nk} = 1$ lets $m$ run over the same $N$ values. $|W^k| = 1$, so the sizes stay. (b) $W = e^{-i\pi/4}$. $Y_1 = W X_1 = 8(\cos\frac\pi4 - i\sin\frac\pi4) = 4\sqrt2(1 - i)$. $Y_2 = W^2X_2 = (-i)(-4i) = -4$: the sine of 2 Hz, delayed by $1/8$ s, a quarter of its period, has become a cosine with the sign changed.
:::

::: answer exr:fft-two-real
(b) Both results agree with `FFT` to $6 \times 10^{-14}$, against bins up to about 100. (c) One transform instead of two, about half the work.
:::

::: solution exr:fft-two-real
(a) $Z_k = X_k + iY_k$, since the transform is linear. Take the conjugate of $Z_{N-k}$ and use @eq:fft-real for $X$ and for $Y$: $Z_{N-k}^* = X_{N-k}^* - iY_{N-k}^* = X_k - iY_k$. Add and subtract the two equations. (b) In Go:

```go file=examples/F5/fft/fft_test.go region=tworeal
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
```

`TestTwoReal` in `fft_test.go` tries it on 1024 normal random numbers in each list; the largest differences from `FFT` were $5.4 \times 10^{-14}$ and $5.9 \times 10^{-14}$. (c) The unpacking costs about $N$ operations, much less than a transform.
:::

::: hint exr:fft-two-real
Apply @eq:fft-real to $X$ and to $Y$: $X_{N-k}^* = X_k$ and $Y_{N-k}^* = Y_k$. Then take the conjugate of $Z_{N-k} = X_{N-k} + iY_{N-k}$.
:::

## The fast algorithm

::: answer exr:fft-trace
(a) At place 5. (b) Three, one at each level. (c) $3 \times 4 = 12 = \frac82\log_2 8$.
:::

::: solution exr:fft-trace
(a) In binary 5 is 101, which reads the same backwards. (b) Each level combines it with one partner. First comes sample 1 (place 4), into a transform of 2; then the pair 3, 7, into a transform of 4; then the even samples, into the transform of 8. Every output, $X_3$ included, depends on every sample, and each path passes one butterfly per level. (c) Each level has $N/2 = 4$ butterflies with one product each. Some factors are 1 or $-i$, which a cleverer program could skip; @eq:fft-cost counts them all.
:::

::: answer exr:fft-inverse-conj
(b) The samples come back to $1.2 \times 10^{-15}$.
:::

::: solution exr:fft-inverse-conj
(a) The conjugate of @eq:fft-idft is $x_j^* = \frac1N\sum_k X_k^* e^{-2\pi i jk/N}$, which is $\frac1N$ times the forward transform of $X^*$. Take the conjugate again. (b) Transform, take the conjugate of every bin, transform again, take the conjugate, and divide by $N$.
:::

::: answer exr:fft-pad-cost
(a) $2.3 \times 10^9$. (b) $5.2 \times 10^5$. (c) Bins 1.465 Hz apart instead of 1 Hz, for $2.5 \times 10^5$ products. (d) On the writer's computer the FFT of 65536 took 6.4 ms; by @fig:fft-cost the direct sum of 48000 would take about half a minute.
:::

::: solution exr:fft-pad-cost
(a) $48000^2 = 2.30 \times 10^9$. (b) $\frac{65536}{2} \times 16 = 524288$, so the direct sum needs 4400 times as many. (c) $T = 0.683$ s, so $\Delta f = 1.465$ Hz, and the transform costs $16384 \times 15 = 245760$ products. (d) Scale the 0.26 s of 4096 samples by $(48000/4096)^2 = 137$: about 35 s, more if the arrays leave the faster memory.
:::

## Sampling and windows

::: answer exr:fft-leak-formula
(c) The tone at $-\kappa$ adds $2.57 \times 10^{-3}$ at a phase $16.8^\circ$ away from the opposite one, which leaves about $4.2 \times 10^{-3}$.
:::

::: solution exr:fft-leak-formula
(a) $X_k = \sum_j q^j$ with $q = e^{2\pi i(\kappa - k)/N}$, so $X_k = (1 - q^N)/(1 - q)$. Write $1 - e^{i\phi} = -2i\,e^{i\phi/2}\sin(\phi/2)$ for the top and the bottom: $|X_k| = |\sin\pi(\kappa - k)|/|\sin(\pi(\kappa - k)/N)|$. (b) For a small angle $\sin(\pi u/N) \approx \pi u/N$, which gives $|X_k|/N \approx |\sin\pi u|/(\pi|u|)$ with $u = k - \kappa$. A real sine of amplitude 1 is $(e^{i\theta} - e^{-i\theta})/2i$, so each tone carries half, and the amplitude $2|X_k|/N$ of @sec:fft-dft gives @eq:fft-leak. (c) The tone at $-\kappa$ is seen from bin $k$ at the distance $k + \kappa = 122.5$ bins, and gives $|\sin\pi u|/(\pi u) = 2.57 \times 10^{-3}$. The tone at $+\kappa$ gives $6.64 \times 10^{-3}$. To add them, keep the phases. The real sine gives $X_k = (S_+ - S_-)/(2i)$, with $S_\pm = (1 - e^{\pm 2\pi i\kappa})/(1 - q_\pm)$ and $q_\pm = e^{2\pi i(\pm\kappa - k)/N}$. Both bottoms are close to $2\pi i(k \mp \kappa)/N$, with the same sign. The top of $S_-$ is $-e^{-2\pi i\kappa}$ times the top of $S_+$, so the second part is the first turned by $e^{-2\pi i\kappa}$ and scaled down. Here $\kappa = 37.547$, and the turn is 0.547 of a circle, $196.8^\circ$, which is $16.8^\circ$ away from opposite. The two parts nearly cancel: $\sqrt{6.64^2 + 2.57^2 - 2 \times 6.64 \times 2.57\cos 16.8^\circ} = 4.24$, in units of $10^{-3}$. The bottoms carry small phases too, $-2.1^\circ$ and $-5.4^\circ$. They bring the two parts $3.3^\circ$ closer to opposite and give the exact $4.18 \times 10^{-3}$, the 4.2 printed.
:::

::: hint exr:fft-leak-formula
The sum $\sum_{j=0}^{N-1} q^j$ is $(1 - q^N)/(1 - q)$, and $q^N = e^{2\pi i(\kappa - k)}$. For (c), write the real sine as $(e^{i\theta} - e^{-i\theta})/(2i)$ and keep track of the phase factor that $q^N$ gives each part, not only its sign.
:::

::: answer exr:fft-alias-bat
(a) $|25 - 44.1| = 19.1$ kHz. (b) The peak is at 19100 Hz, amplitude 1.000. (c) At 23 kHz. No: the samples of 25 kHz and of its alias are the same.
:::

::: solution exr:fft-alias-bat
(a) $25/44.1 = 0.57$, so $m = 1$. (b) The bins lie $44100/4096 = 10.77$ Hz apart, and 19.1 kHz falls almost exactly on bin 1774. (c) $|25 - 48| = 23$ kHz, which lies between bins, so the peak bin shows only 0.83. The samples are identical, so no program can tell the call from a tone of 19.1 or 23 kHz. Only the filter in front of the converter, or a second recording at another rate, can. At the other rate a real tone stays put while an alias moves.
:::

::: answer exr:fft-close-tones
(a) About $2/(3\ \mathrm{Hz}) = 0.67$ s. (b) 32768 samples show one peak, at 442.4 Hz; 65536 samples show two, at 440.2 and 443.1 Hz. (c) Without the window, 32768 samples show two peaks, at 439.5 and 443.9 Hz.
:::

::: solution exr:fft-close-tones
(a) The Hann window makes a peak about $2/T$ wide. (b) 32768 samples last 0.683 s, right at the limit, and the two peaks merge; 65536 samples last 1.37 s. (c) Without the window a peak is only about $1/T$ wide, so the tones split, but each is surrounded by leakage that falls only as $1/|k - \kappa|$. The window trades sharpness for cleanness; the plain transform is the sharper of the two when nothing loud lies nearby.
:::

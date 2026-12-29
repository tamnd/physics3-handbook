---
title: Exercises
---

## The discrete transform

::: exercise exr:fft-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) How far apart are the bins of 1 s at 48 kHz? Read it from `Example_resolution`. (b) Where does a tone of 30 kHz show up at 48 kHz? Read it from `Example_alias`. (c) Does padding 4096 samples to 65536 split two tones 6 Hz apart? What does `Example_padding` find?
:::

::: exercise exr:fft-hand-four {level=1 kind=computation}
(a) Find by hand the transform of the four samples $0, 1, 0, -1$. Which sine are they? (b) Check @eq:fft-real and Parseval's identity @eq:fft-parseval for your answer. (c) Check it with `DFT`.
:::

::: exercise exr:fft-parseval-proof {level=2 kind=derivation}
(a) Write $\sum_k |X_k|^2$ as $\sum_k X_k X_k^*$, put in @eq:fft-dft for both factors, and use @eq:fft-orthogonal to prove Parseval's identity @eq:fft-parseval. (b) Show that for a sine of amplitude $a$ on bin $k_0$, with $0 < k_0 < N/2$, both sides equal $Na^2/2$.
:::

::: exercise exr:fft-shift {level=2 kind=derivation}
Shift the samples by one place in a circle: $y_j = x_{j-1}$, with $y_0 = x_{N-1}$. (a) Show from @eq:fft-dft that $Y_k = e^{-2\pi i k/N}X_k$. The shift changes the phases of the bins but not their sizes. (b) Shift the 8 samples of @ex:fft-eight by one place and find $Y_1$ and $Y_2$ from the rule. (c) Check them with `DFT`.
:::

::: exercise exr:fft-two-real {level=3 kind=computation}
Two lists of real samples $x$ and $y$ can share one complex transform. (a) Let $z_j = x_j + iy_j$. Use @eq:fft-real to show that $X_k = (Z_k + Z_{N-k}^*)/2$ and $Y_k = (Z_k - Z_{N-k}^*)/(2i)$, with $Z_N$ meaning $Z_0$. (b) Write a function that transforms two real lists of length 1024 with one call to `Transform`, and compare both results with `FFT`. (c) How much work does this save?
:::

## The fast algorithm

::: exercise exr:fft-trace {level=1 kind=computation}
Follow sample 5 through @fig:fft-butterfly. (a) At which place does it enter, and why? (b) Through how many butterflies does it pass before it reaches $X_3$? (c) Count all the complex products of the figure and compare them with @eq:fft-cost.
:::

::: exercise exr:fft-inverse-conj {level=2 kind=computation}
(a) Show from @eq:fft-dft and @eq:fft-idft that the inverse transform of $X$ is $\frac1N$ times the complex conjugate of the forward transform of $X^*$. So one forward FFT can do both jobs. (b) Use it with `Transform` to undo the transform of 1024 random samples, and find the largest error.
:::

::: exercise exr:fft-pad-cost {level=2 kind=computation}
A recording has 48000 samples. (a) How many complex products does the direct sum need? (b) How many does the radix-2 FFT need after padding to 65536? (c) Keeping only the first 32768 samples is cheaper still. What does it cost in the spacing of the bins? (d) Time `DFT` for 48000 samples and `Transform` for 65536 on your computer.
:::

## Sampling and windows

::: exercise exr:fft-leak-formula {level=3 kind=derivation}
Take the complex tone $x_j = e^{2\pi i\kappa j/N}$, with $\kappa$ not a whole number. (a) Sum @eq:fft-dft as a geometric series, and show that $|X_k| = |\sin\pi(k - \kappa)| / |\sin(\pi(k - \kappa)/N)|$. (b) For $|k - \kappa|$ much smaller than $N$, show that $|X_k|/N$ is close to @eq:fft-leak. (c) A real sine is two such tones, at $\kappa$ and $-\kappa$. Show that the second adds a smaller term, and use it to explain why bin 85 of `Example_leakage` shows $4.2 \times 10^{-3}$, not the $6.6 \times 10^{-3}$ that @eq:fft-leak gives by itself.
:::

::: exercise exr:fft-alias-bat {level=2 kind=computation}
A bat calls at 25 kHz, and a phone records the call at 44.1 kHz. (a) Where does the call show up, by @eq:fft-alias? (b) Check it with `FFT` on 4096 samples. (c) Where would it show up at 48 kHz? Could you tell from the transform, with nothing else to go on, that the call is not a sound of that frequency?
:::

::: exercise exr:fft-close-tones {level=2 kind=computation}
Change `Example_padding` to the tones 440 and 443 Hz. (a) How long a recording does the rule of @sec:fft-sampling ask for? (b) Try 32768 and 65536 samples at 48 kHz, with the Hann window. Which splits the tones? (c) Try 32768 samples without the window. What do you find, and why?
:::

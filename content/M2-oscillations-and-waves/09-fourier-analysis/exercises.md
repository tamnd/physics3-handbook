---
title: Problems
---

## The complex series and Parseval's identity

::: exercise exr:fou-pwm {level=1 kind=computation}
A dimmer drives a lamp with a train of rectangular pulses of voltage at $\qty{1.0}{kHz}$. Each pulse has the height $\qty{5.0}{V}$ and lasts a quarter of the period, and the voltage is zero in between. (a) Find the mean voltage. (b) Find the amplitudes of the harmonics at $\qty{1}{kHz}$ and $\qty{2}{kHz}$. (c) Which harmonics are missing?
:::

::: exercise exr:fou-rectifier {level=2 kind=derivation}
A rectifier turns the mains voltage into $x(t) = A\lvert\sin(\pi t/T)\rvert$, which repeats with the period $T$. (a) Show that $c_n = 2A/(\pi(1 - 4n^2))$. (b) Find the mean value and the amplitudes of the first two harmonics as multiples of $A$. (c) The mean square of $x$ is $A^2/2$. Which share of it is in the mean value, and which in the first harmonic? (d) The mains is at $\qty{50}{Hz}$. At which frequencies does the hum of a cheap charger lie?
:::

::: exercise exr:fou-triangle-wave {level=2 kind=derivation}
A triangle wave rises at a steady rate from $-A$ to $A$ in half a period and falls back in the other half. (a) Its slope is a square wave. Use the fact that the derivative of $c_ne^{in\omega_1 t}$ is $in\omega_1c_ne^{in\omega_1 t}$, and the coefficients of @ex:fou-square-wave, to show that the odd harmonics of the triangle wave have the amplitudes $8A/(\pi^2n^2)$ and the even ones are missing. (b) The mean square of the triangle wave is $A^2/3$. Find the share of the power in the fundamental, and compare it with $0.811$ for the square wave. (c) Why does the triangle wave sound softer than a square wave at the same pitch?
:::

## Transforms and widths

::: exercise exr:fou-triangle-pulse {level=2 kind=derivation}
A triangular pulse is $x(t) = 1 - \lvert t\rvert/t_w$ for $\lvert t\rvert < t_w$ and zero elsewhere. (a) Show that $X(f) = t_w\operatorname{sinc}^2(ft_w)$. (b) Where are the zeros of $X$? How fast does $\lvert X\rvert$ fall at high frequency, and how does this compare with the rectangle of @eq:fou-rect? (c) Is $\sigma_f$ of this pulse finite? Explain.
:::

::: exercise exr:fou-wine-glass {level=1 kind=computation}
A wine glass is tapped and rings. The spectrum of a recording shows a line at $\qty{880}{Hz}$, with a full width of $\qty{0.55}{Hz}$ at half the peak of the power spectrum. (a) Find the $Q$ of the glass. (b) In what time does the amplitude of the ring fall by the factor $e$? (c) How long must the recording be for the spectrum to show this width?
:::

::: exercise exr:fou-birdsong {level=1 kind=computation}
A note of a bird lasts $\qty{15}{ms}$ at about $\qty{4.00}{kHz}$. (a) About how wide is its peak in a spectrum? (b) Another bird sings a note of the same length at $\qty{4.05}{kHz}$. Can a spectrum of one note tell the two birds apart? (c) How long must the notes be for their peaks to stand apart?
:::

::: exercise exr:fou-laser-pulse {level=2 kind=context}
A laser makes pulses of red light at the wavelength $\qty{800}{nm}$ with the root mean square duration $\sigma_t = \qty{10}{fs}$. (a) Find the smallest root mean square width $\sigma_f$ of their spectrum. (b) Compare it with the frequency of the light, and find the spread in wavelength. (c) Why can such a pulse not be made with light of a single colour?
:::

::: exercise exr:fou-gabor-bound {level=3 kind=derivation}
Prove @eq:fou-uncertainty for a real pulse $x(t)$ with $\bar{t} = 0$ and $\bar{f} = 0$, and show when the equality holds. Use the inequality of Cauchy and Schwarz, $\left(\int uv\,\mathrm{d}t\right)^2 \le \int u^2\,\mathrm{d}t \int v^2\,\mathrm{d}t$, with $u = tx$ and $v = x'$.
:::

## The DFT

::: exercise exr:fou-heart-rate {level=1 kind=computation}
A phone reads the pulse from the colour of a fingertip on its camera, at 30 frames per second for $\qty{20}{s}$. (a) Find the number of samples, the bin width and the Nyquist frequency. (b) The tallest peak of the DFT is in the bin 24. Find the heart rate in beats per minute. (c) How precise is this reading, and how could you make it more precise?
:::

::: exercise exr:fou-lamp-flicker {level=2 kind=context}
The light of an LED lamp on the mains of $\qty{50}{Hz}$ flickers at $\qty{100}{Hz}$. A phone films the lamp. (a) At 30 frames per second, at which frequency does the film show the flicker? (b) At 25 frames per second, what does the film show? (c) Which frame rates between 20 and 60 per second show a steady lamp?
:::

::: exercise exr:fou-hann-bins {level=2 kind=derivation}
(a) Show that the Hann window @eq:fou-hann is $w_n = \tfrac12 - \tfrac14\left(e^{i2\pi n/N} + e^{-i2\pi n/N}\right)$, and that $\sum_n w_n = N/2$. (b) A tone $A\cos(2\pi j_0n/N)$ lies on the bin $j_0$. Show that with the window it gives $\lvert X_{j_0}\rvert = NA/4$ and $\lvert X_{j_0\pm1}\rvert = NA/8$, and zero in the other bins near $j_0$. (c) Check that the formula for the amplitude in @sec:fou-leakage gives $A$.
:::

::: exercise exr:fou-tide-length {level=2 kind=context}
The record of @ex:fou-tide-resolution is one month long. (a) How long a record separates N2 from M2 with the Hann window? Give the length in days and in hours. (b) At Boston N2 is about one sixth of M2. Should the record be longer than your answer to (a)? (c) The line K2 is at $\qty{2.0055}{d^{-1}}$, close to S2. How long a record does this pair need?
:::

::: exercise exr:fou-fft-time {level=1 kind=computation}
A computer does $10^9$ products a second. A record has $N = 2^{20}$ samples. (a) How long does the direct sum @eq:fou-dft take? (b) How long does an FFT take, with $N\log_2 N$ products? (c) By what factor is the FFT faster?
:::

## Reading spectra

::: exercise exr:fou-helium-voice {level=2 kind=context}
A diver breathes a mixture of helium and oxygen in which sound moves 1.8 times as fast as in air. (a) The vocal folds open and close at the same rate as in air. What happens to the pitch? (b) What happens to the formants of /a/, $\qty{730}{Hz}$, $\qty{1090}{Hz}$ and $\qty{2440}{Hz}$? (c) Why does the voice sound high and strange, though its pitch is the same?
:::

::: exercise exr:fou-chirp-window {level=2 kind=estimation}
A bat call sweeps down from $\qty{50}{kHz}$ to $\qty{30}{kHz}$ in $\qty{2}{ms}$. A spectrogram of it uses windows of the length $t_w$. (a) By how much does the frequency change during one window? (b) The spectrum of one window is about $1/t_w$ wide. Find the $t_w$ at which the two widths are equal, and the width of the trace then. (c) Why do both shorter and longer windows give a thicker trace?
:::

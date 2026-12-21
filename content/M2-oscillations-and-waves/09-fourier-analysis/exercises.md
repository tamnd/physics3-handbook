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

::: exercise exr:fou-read-lines {level=1 kind=computation}
@fig:fou-exr-lines shows the one-sided spectrum of a periodic voltage: the mean and the amplitudes of its harmonics. (a) Find the period of the voltage. (b) Use Parseval's identity @eq:fou-parseval to find the mean square and the rms value of the voltage. (c) Which share of the mean square is in the fundamental? (d) The voltage drives a resistor of $\qty{10}{\Omega}$. Find the mean power.
:::

::: figure fig:fou-exr-lines {fig=m2-09-exr-lines width=0.8}
The one-sided spectrum of the voltage of @exr:fou-read-lines: the mean at $f = 0$ and the amplitudes of the harmonics, in volts.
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

::: exercise exr:fou-decay-db {level=1 kind=computation}
A phone records a guitar note at $\qty{196}{Hz}$, and @fig:fou-exr-decay-db shows the level of its amplitude in decibels against time. (a) Use the two marked points to find the rate at which the level falls, in decibels per second. (b) The amplitude falls by the factor $e$, 8.69 dB, in the time $2\tau$. Find $2\tau$ and $\tau$. (c) Find the width of the line of the note by @eq:fou-note-width, and its $Q$. (d) A spectrum of the first $\qty{1}{s}$ of the note with the Hann window gives lines $2/t_w$ wide, as in @eq:fou-lab-width. Can it show the width of (c)?
:::

::: figure fig:fou-exr-decay-db {fig=m2-09-exr-decay-db width=0.9}
The level of the guitar note of @exr:fou-decay-db every $\qty{0.1}{s}$ (dots), and the straight line that fits them, with two marked points.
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

::: exercise exr:fou-samples {level=1 kind=computation}
A sensor samples a vibration 20 times a second for $\qty{1}{s}$, and gets the dots of @fig:fou-exr-samples. The slowest sine through the dots, dashed, makes three cycles in the second. (a) By @eq:fou-alias, list every frequency below $\qty{60}{Hz}$ that gives the same samples. (b) The vibration comes from a motor whose speed is between 20 and 30 turns a second. What is its frequency? (c) Which sample rate would have shown the frequency of the motor with no doubt?
:::

::: figure fig:fou-exr-samples {fig=m2-09-exr-samples width=0.9}
The 21 samples of @exr:fou-samples (dots) and the slowest sine through them (dashed).
:::

::: exercise exr:fou-two-bins {level=2 kind=derivation}
A tone $A\cos(2\pi(j_0 + d)n/N)$, with $0 < d < 1$, lies between the bins $j_0$ and $j_0 + 1$. The DFT is taken with no window. (a) Sum the geometric series in @eq:fou-dft, keep only the half of the cosine with the positive frequency, and take $N$ large. Show that the amplitudes $2\lvert X_j\rvert/N$ of the two bins are $A\operatorname{sinc}d$ and $A\operatorname{sinc}(1 - d)$, with the sinc of @eq:fou-rect. (b) Show that their ratio is $d/(1 - d)$. (c) @fig:fou-exr-two-bins shows the DFT of $\qty{0.5}{s}$ of a tone sampled at $\qty{8}{kHz}$. Use the two largest bins to find $d$, the frequency and the amplitude of the tone.
:::

::: figure fig:fou-exr-two-bins {fig=m2-09-exr-two-bins width=0.8}
The amplitudes $2\lvert X_j\rvert/N$ of the bins near the tone of @exr:fou-two-bins, with no window, and the values of the two largest, in volts.
:::

## Reading spectra

::: exercise exr:fou-helium-voice {level=2 kind=context}
A diver breathes a mixture of helium and oxygen in which sound moves 1.8 times as fast as in air. (a) The vocal folds open and close at the same rate as in air. What happens to the pitch? (b) What happens to the formants of /a/, $\qty{730}{Hz}$, $\qty{1090}{Hz}$ and $\qty{2440}{Hz}$? (c) Why does the voice sound high and strange, though its pitch is the same?
:::

::: exercise exr:fou-chirp-window {level=2 kind=estimation}
A bat call sweeps down from $\qty{50}{kHz}$ to $\qty{30}{kHz}$ in $\qty{2}{ms}$. A spectrogram of it uses windows of the length $t_w$. (a) By how much does the frequency change during one window? (b) The spectrum of one window is about $1/t_w$ wide. Find the $t_w$ at which the two widths are equal, and the width of the trace then. (c) Why do both shorter and longer windows give a thicker trace?
:::

::: exercise exr:fou-melody {level=1 kind=context}
@fig:fou-exr-melody is the spectrogram of three notes played on a recorder, with Hann windows of $\qty{50}{ms}$. (a) Read the time at which each note starts and how long it lasts. (b) Read the frequency of the third line of each note, and divide it by 3 to find the pitch. Name the notes from this list: C5 $\qty{523.25}{Hz}$, D5 $\qty{587.33}{Hz}$, E5 $\qty{659.26}{Hz}$, F5 $\qty{698.46}{Hz}$, G5 $\qty{783.99}{Hz}$. (c) The bins of each window are $1/t_w$ apart, and two lines need about two bins between them. Can this spectrogram show C5 and $\mathrm{C}\sharp5$, $\qty{554.37}{Hz}$, played together as two lines? (d) Which window length can, and what does it cost?
:::

::: figure fig:fou-exr-melody {fig=m2-09-exr-melody width=1}
The spectrogram of the three notes of @exr:fou-melody, with Hann windows of $\qty{50}{ms}$. Darker means stronger.
:::

::: exercise exr:fou-soprano {level=2 kind=context}
@fig:fou-exr-soprano shows the gain of the vocal tract for the vowel of heed (dashed), with the formants $F_1 = \qty{270}{Hz}$ and $F_2 = \qty{2290}{Hz}$, and the lines of the vowel at two pitches. (a) At the pitch $\qty{125}{Hz}$, which lines lie nearest $F_1$ and $F_2$, and how far from them? (b) A soprano sings the same vowel at $\qty{880}{Hz}$. List the lines below $\qty{3.6}{kHz}$. Can a listener find $F_1$ from them? (c) Why are the words of a soprano hard to follow on high notes? (d) Many sopranos open the jaw wide on high notes, which raises $F_1$. Why does this make the note louder?
:::

::: figure fig:fou-exr-soprano {fig=m2-09-exr-soprano width=1}
The gain of the vocal tract for the vowel of heed (dashed), and the lines of the vowel at the pitch (a) $\qty{125}{Hz}$ and (b) $\qty{880}{Hz}$, in decibels below the strongest line.
:::

## The lab and the data

::: exercise exr:fou-lab-record-length {level=1 kind=computation}
In part one of @lab:fou-voice-spectrum each piece lasts $\qty{0.25}{s}$. (a) Find the number of samples and the bin width at $\qty{48}{kHz}$ and at $\qty{44.1}{kHz}$. (b) With the Hann window two lines need about two bins between them. Find the shortest piece that still shows the lines of the vowel of heed, at the pitch $\qty{129.2}{Hz}$ of the simulated readings, as separate lines. (c) A student wants a smaller error than $f_1/2$ in the formants, and takes a piece of $\qty{1}{s}$. Does this help?
:::

::: exercise exr:fou-lab-pluck {level=2 kind=data}
A student plucks the A string of a guitar, $L = \qty{65}{cm}$ long, at a point marked by tape, and records it as in part three of @lab:fou-voice-spectrum. The levels of the lines 1 to 9, in decibels below the line 1, are $0$, $-5.4$, $-26.1$, $-12.8$, $-13.0$, $-26.2$, $-18.7$, $-16.8$ and $-26.3$. (a) Which lines are weak? Estimate $d/L$ from them with @eq:fou-lab-pluck. (b) Use $\sin 3x = 3\sin x - 4\sin^3 x$ to show that the ratio of the line 3 to the line 1 is $\lvert 1 - \tfrac43\sin^2(\pi d/L)\rvert$. Find the two values of $d/L$ near your estimate that give the level of the line 3, and the two distances $d$. (c) The tape is $\qty{21}{cm}$ from the bridge. Which value is right?
:::

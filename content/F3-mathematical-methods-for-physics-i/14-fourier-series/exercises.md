---
title: Exercises
---

## Signals and coefficients

::: exercise exr:fsr-harmonics {level=1 kind=computation}
A voltage is $s(t) = 2 + 3\cos(100\pi t) + 4\sin(300\pi t)$ in volts, with $t$ in seconds. (a) Find its period and its fundamental frequency. (b) Which harmonics does it have? Give the amplitude $A_n$ and the phase $\varphi_n$ of each. (c) Find the mean of $s^2$, and the mean power that the voltage gives to a resistor of \qty{10}{\ohm}.
:::

::: exercise exr:fsr-missing-fundamental {level=1 kind=context}
A speaker plays three sines of the same amplitude, at \qty{200}{Hz}, \qty{300}{Hz} and \qty{400}{Hz}. (a) Find the period of the sum. (b) Of which fundamental are the three sines harmonics, and which harmonics are they? (c) Listeners hear a pitch of \qty{100}{Hz}, although the sound has no component at \qty{100}{Hz}. What sets the pitch of a note: its lowest component, its highest component or its period?
:::

::: exercise exr:fsr-full-wave {level=2 kind=computation}
A full-wave rectifier turns the mains voltage $V_0\sin(2\pi \times \qty{50}{Hz} \times t)$ into $V_0\lvert\sin(2\pi \times \qty{50}{Hz} \times t)\rvert$, as in @fig:fsr-exr-full-wave. (a) Find the period and the fundamental frequency of the output. (b) Is the output even or odd about $t = 0$? Which coefficients are zero? (c) Show that its mean is $2V_0/\pi$, and that its harmonic $n$ has $a_n = -4V_0/\left(\pi(4n^2 - 1)\right)$. Use $2\sin x\cos y = \sin(x + y) + \sin(x - y)$. (d) What part of the mean of $s^2$ is in the constant term?
:::

::: figure fig:fsr-exr-full-wave {fig=f3-14-exr-full-wave width=0.7}
The mains sine (dashed) and the output of a full-wave rectifier (accent) of @exr:fsr-full-wave. The grey line is the mean of the output.
:::

::: exercise exr:fsr-pulse {level=2 kind=computation}
A train of pulses has the height $A$, the width $\tau$ and the period $T$, with a pulse centred on $t = 0$, as in @fig:fsr-exr-pulse. (a) Show that $a_0/2 = A\tau/T$, that $b_n = 0$, and that $a_n = \left(2A/(n\pi)\right)\sin(n\pi\tau/T)$. (b) Find $a_1$ to $a_4$ for $\tau = T/4$. Which harmonics are missing? (c) What happens to the coefficients of the first harmonics when the pulses get much narrower than the period?
:::

::: figure fig:fsr-exr-pulse {fig=f3-14-exr-pulse width=0.7}
The pulse train of @exr:fsr-pulse, with pulses a quarter of the period wide.
:::

::: exercise exr:fsr-shifted-square {level=1 kind=derivation}
The square wave $s(t)$ of @eq:fsr-square-series is moved a quarter period earlier: $u(t) = s(t + T/4)$, as in @fig:fsr-exr-shifted-square. (a) Show that $u$ is even. (b) Put $t + T/4$ in @eq:fsr-square-series and find the series of $u$. (c) Compare the amplitudes and the phases of the two series.
:::

::: figure fig:fsr-exr-shifted-square {fig=f3-14-exr-shifted-square width=0.7}
The square wave of @eq:fsr-square-series (dashed) and the same wave moved a quarter period earlier (accent), for @exr:fsr-shifted-square.
:::

::: exercise exr:fsr-triangle-direct {level=2 kind=derivation}
Find the coefficients of the triangle wave of @ex:fsr-triangle directly from @eq:fsr-coefficients. Use the symmetry to write $a_n$ as an integral over $0 < t < T/2$, and integrate by parts. Check your result against @eq:fsr-triangle-series.
:::

::: exercise exr:fsr-sawtooth {level=2 kind=derivation}
(a) Find $b_n$ of the sawtooth $s = 2At/T$ on $-T/2 < t < T/2$ by integration by parts, and check @eq:fsr-sawtooth-series. (b) Put $t = T/4$ in the series, and find the sum $1 - 1/3 + 1/5 - 1/7 + \dots$ (c) At $t = T/2$ the series gives 0. Explain why.
:::

## Convergence, overshoot and power

::: exercise exr:fsr-parabola {level=3 kind=derivation}
The signal $s(t) = t^2$ on $-\pi < t < \pi$ repeats with the period $2\pi$, so $\omega = 1$, as in @fig:fsr-exr-parabola. (a) Show that $a_0/2 = \pi^2/3$ and $a_n = 4(-1)^n/n^2$. (b) Put $t = \pi$ in the series, and find $1 + 1/4 + 1/9 + \dots$ (c) Use Parseval's identity @eq:fsr-parseval to find $1 + 1/2^4 + 1/3^4 + \dots$ (d) The coefficients fall as $1/n^2$. Which feature of the signal sets this rate?
:::

::: figure fig:fsr-exr-parabola {fig=f3-14-exr-parabola width=0.7}
The periodic parabola of @exr:fsr-parabola. The dots mark $t = 0$ and $t = \pi$.
:::

::: exercise exr:fsr-clipped {level=2 kind=context}
An amplifier can give out at most \qty{1}{V} of either sign. Its input is a sine of amplitude \qty{1.5}{V}, so the tops and the bottoms of the output are cut off, as in @fig:fsr-exr-clipped. (a) Which harmonics can the output have? Use its symmetry. (b) A computer gives $b_1 = \qty{1.171}{V}$ and $b_3 = \qty{0.176}{V}$. Find the level of the harmonic 3 in decibels. (c) A guitar player turns the input up until the output clips. Why does the sound get harsher?
:::

::: figure fig:fsr-exr-clipped {fig=f3-14-exr-clipped width=0.7}
A sine of amplitude \qty{1.5}{V} (dashed) and its clipped form (accent), for @exr:fsr-clipped.
:::

::: exercise exr:fsr-phase {level=2 kind=computation}
@fig:fsr-exr-phase shows $s_1 = \sin x + \tfrac{1}{3}\sin 3x$ and $s_2 = \sin x - \tfrac{1}{3}\sin 3x$. (a) Find the mean of $s^2$ of each. (b) Find the peak of each. For $s_1$, set the derivative to zero, and use $\cos x + \cos 3x = 2\cos 2x\cos x$. (c) Which signal needs a larger range of an amplifier, and by what factor? Which looks more like a square wave, and why?
:::

::: figure fig:fsr-exr-phase {fig=f3-14-exr-phase width=1}
The two signals of @exr:fsr-phase, each with its two harmonics (dashed). They have the same harmonic amplitudes.
:::

::: exercise exr:fsr-scope {level=1 kind=estimation}
An oscilloscope with a bandwidth of \qty{20}{MHz} shows a square wave from 0 to \qty{5}{V} at \qty{2}{MHz}. Take the oscilloscope as a sharp filter that passes all the harmonics below \qty{20}{MHz} and none above. (a) Which harmonics does it pass? (b) Estimate the highest voltage on the screen, and the time after the jump at which it occurs. (c) What changes with a bandwidth of \qty{200}{MHz}?
:::

::: exercise exr:fsr-rms-error {level=2 kind=computation}
(a) Use @eq:fsr-parseval to show that the rms error of $S_N$ of the square wave, as a fraction of $A$, is the square root of the sum of $8/(n\pi)^2$ over the odd $n > N$. (b) For large $N$ that sum is close to $4/(\pi^2 N)$. How many harmonics do you need for an rms error of 10 percent? (c) How many harmonics does the triangle need for the same error? Use @fig:fsr-decay b.
:::

::: exercise exr:fsr-decibel-spectrum {level=1 kind=computation}
A spectrum analyser shows a periodic signal at \qty{1}{kHz} with lines at \qty{1}{kHz}, \qty{3}{kHz}, \qty{5}{kHz} and \qty{7}{kHz}, at the levels 0, $-19.1$, $-28.0$ and $-33.8$ dB. (a) Find $A_3/A_1$, $A_5/A_1$ and $A_7/A_1$. Which wave of @sec:fsr-three-waves is it? (b) A second signal shows the same lines and also a line at \qty{2}{kHz} at $-40$ dB. What does this line tell you about the shape of the wave?
:::

## Sampled data

::: exercise exr:fsr-sampled-orthogonality {level=2 kind=derivation}
Take 12 samples a year at the middles of the months, $t_k = (k - 1/2)/12$ in years, $k = 1, \dots, 12$. (a) Show that $\sum_k e^{2\pi i m t_k} = 0$ for $m = 1, \dots, 11$. Use the sum of a geometric series. (b) Show that $\sum_k \cos(2\pi m t_k)\cos(2\pi n t_k) = 6\,\delta_{mn}$ for $1 \le m, n \le 5$, where $\delta_{mn}$ is 1 if $m = n$ and 0 if not. (c) Show that the samples of $\cos(2\pi \times 7t)$ are those of $-\cos(2\pi \times 5t)$. What does this mean for the harmonic 7 of a record with 12 samples a year?
:::

::: exercise exr:fsr-co2-quadratic {level=3 kind=data}
Use the 120 monthly means of `mauna-loa-co2` from 2015 to 2024. (a) Fit the parabola $a + bx + cx^2$, with $x = t - 2020$ in years, by least squares. (b) Remove the parabola, and find $A_1$ and $A_2$ with @eq:fsr-sampled-coefficients. Compare them with @ex:fsr-co2-cycle. (c) Find the rms of the residuals after the two harmonics, and the mean residual of each year. (d) Chapter 10 found a clear curve in the yearly means from 1990 to 2020. Is the curve clear over these ten years? What do the residuals show instead?
:::

## The lab

::: exercise exr:fsr-lab-predict {level=1 kind=computation}
Before you play the square wave of @lab:fsr-square-wave, the sines give the mean heights $H_1 = 9.16$, $H_3 = 89.7$, $H_5 = 106.0$ and $H_7 = 96.9$. (a) Predict the ratio $P_3/P_1$ of the lines of the square wave, and give it in decibels. (b) Which line of the spectrum is the highest? (c) Compare (a) with the measured $3.207(5)$.
:::

::: exercise exr:fsr-lab-sawtooth {level=2 kind=computation}
Phone A of @lab:fsr-square-wave plays a sawtooth of \qty{200}{Hz} with the same peak and at the same volume. Its coefficients are $\lvert b_n\rvert = 2A/(n\pi)$ for every $n$. (a) Which lines appear in the spectrum? (b) A sine of peak $A$ gives the height $H_n$, so the harmonic $n$ gives $P_n = (\lvert b_n\rvert/A)\,H_n$. Predict $P_1$ and $P_3$ with the heights of @exr:fsr-lab-predict, and compare them with those of the square wave. (c) Show that $P_3/P_1$ is the same for the two waves. What on the screen tells the two waves apart?
:::

::: exercise exr:fsr-lab-bins {level=2 kind=context}
Phone B of @lab:fsr-square-wave takes 4096 samples at 48000 samples per second, and its spectrum has points \qty{11.72}{Hz} apart. (a) How long is one record, and how many periods of \qty{200}{Hz} does it hold? (b) Where do 200, 600, 1000 and \qty{1400}{Hz} fall, counted in steps of \qty{11.72}{Hz}? (c) With a Hann window, as in @fig:fsr-lab-spectrum, a line that falls a part $\delta$ of a step from the nearest point reads too low by the factor $\operatorname{sinc}\delta/(1 - \delta^2)$, with $\operatorname{sinc}\delta = \sin(\pi\delta)/(\pi\delta)$. Find the factor at \qty{200}{Hz} and at \qty{1400}{Hz}, and its effect on $P_7/P_1$. (d) Why does @eq:fsr-lab-ratio take this error out? (e) Which tone near \qty{200}{Hz} puts every harmonic on a point?
:::

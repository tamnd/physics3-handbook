---
title: Signals and their sines
---

A *signal* is a voltage or a current that carries information by the way it changes in time. The reading of a thermometer chip, the output of a microphone, the bits on a USB wire and the hiss of an amplifier with nothing at its input are all signals. This section names the common shapes, describes a sine by three numbers, and then shows the idea that runs through the chapter: every signal of interest is a sum of sines.

## The common shapes

::: figure fig:sig-waveforms {fig=e2-02-waveforms width=1}
Five signals over the same stretch of time. (a) A steady voltage, DC. (b) A sine. (c) A square wave, which jumps between two levels. (d) A train of short pulses. (e) Noise, a voltage that changes at random about its mean; this trace is made by a program, as an illustration.
:::

@fig:sig-waveforms shows five shapes that come back in every chapter of this volume. A *steady* voltage, as from a battery, is called DC (for direct current, even when it is a voltage). A *sine*, as from the mains or from a tuning fork in front of a microphone, goes up and down smoothly and repeats. A *square wave* jumps between two levels, as the pin of a microcontroller does when it switches on and off; E1 sent one into an RC circuit in @der:cur-rc-square. A *pulse* is a short change from a steady level, as a bit on a data line or the click of a Geiger counter. *Noise* changes at random, and Chapter 7 is about it.

Most signals are a steady part plus a changing part. The steady part is the mean of the signal over a long time, and a meter on DC volts reads it, as @sec:ckt-multimeter showed for a square wave. The changing part is what is left: the signal less its mean. A circuit can treat the two parts in quite different ways, and much of this chapter is about circuits that keep one and remove the other.

## Three numbers for a sine

A sine wave is the voltage
$$ V(t) = V_0\cos(\omega t + \varphi) . $$ {#eq:sig-sine}
The *amplitude* $V_0$ is the largest value; the swing from the lowest to the highest point, the *peak-to-peak* value, is $2V_0$. The angular frequency $\omega$ is in radians per second, and the frequency $f = \omega/2\pi$ in hertz counts the cycles in each second; one cycle takes the period $T = 1/f$. The *phase* $\varphi$ says where in its cycle the sine is at $t = 0$. It is an angle: a phase of $90^\circ$ is a quarter of a cycle.

The rms value of a sine is $V_0/\sqrt{2}$ (@eq:lac-rms), and it sets the power in a resistor. The mains of Vietnam is $\qty{220}{V}$ rms, so its amplitude is $\qty{311}{V}$. Data sheets and meters give rms values unless they say otherwise; this chapter gives amplitudes unless it says rms.

::: figure fig:sig-sine-terms {fig=e2-02-sine-terms width=0.9}
Two sines of the same frequency, $\qty{1}{kHz}$. The solid one has the amplitude $V_0$ and the period $T = \qty{1}{ms}$. The dashed one has a smaller amplitude and is delayed by $\Delta t = \qty{0.1}{ms}$, a tenth of a period, so its phase is $-36^\circ$ relative to the first.
:::

A phase is often a delay. A sine delayed by the time $\Delta t$ is $V_0\cos(\omega(t - \Delta t)) = V_0\cos(\omega t - \omega\Delta t)$, so the delay gives the phase $\varphi = -\omega\Delta t$. In @fig:sig-sine-terms the dashed sine of $\qty{1}{kHz}$ is late by $\qty{0.1}{ms}$, a tenth of its period, and its phase is $-360^\circ/10 = -36^\circ$. The same delay is a different phase at another frequency: $-3.6^\circ$ at $\qty{100}{Hz}$, $-360^\circ$ at $\qty{10}{kHz}$, which looks like no shift at all. Phase and delay are the same thing only for one sine at a time, and @sec:sig-frequency-response will meet circuits whose phase is not a fixed delay.

## A square wave is a sum of sines

::: figure fig:sig-square-sum {fig=e2-02-square-sum width=1}
A square wave between $-A$ and $+A$ (thin grey line) and the sums of the first terms of @eq:sig-square-series. (a) One term, the sine of the same frequency: it has the amplitude $4A/\pi = 1.27A$. (b) Three terms, at $f$, $3f$ and $5f$. (c) Twenty terms, up to $39f$: the flat tops are nearly flat, and near each jump the sum overshoots by about 9 percent of the jump.
:::

Take a square wave of frequency $f$ that jumps between $-A$ and $+A$, with the jumps placed so that the wave is $+A$ in the first half of each period. It is a sum of sines:
$$ V(t) = \frac{4A}{\pi}\left[\sin(\omega t) + \frac{1}{3}\sin(3\omega t) + \frac{1}{5}\sin(5\omega t) + \frac{1}{7}\sin(7\omega t) + \cdots\right] , $$ {#eq:sig-square-series}
with $\omega = 2\pi f$. Only the odd multiples of $f$ come in, and the $n$th has the amplitude $4A/(\pi n)$. The sine of the same frequency as the wave is its *fundamental*; the sines at $3f$, $5f$ and the rest are its *harmonics*. The way to find the sizes, by an integral over one period, is the series of Fourier [@fourier1822], and math3:C6 proves that the sum gives back the wave. Here it is enough to watch the sum grow in @fig:sig-square-sum. One sine is a rough copy. Three sines already have flat tops with ripples. Twenty sines are close to the square wave everywhere except near the jumps.

Two features of the series tell a lot about signals. First, the harmonics fall slowly, as $1/n$. That slow fall belongs to the jumps: a wave with a sudden step needs sines of high frequency to build it, and the sharper the step, the higher they go. A smooth wave, as the triangle wave of @exr:sig-triangle, has harmonics that fall as $1/n^2$. Second, the sum with a finite number of terms overshoots near each jump by about 9 percent of the jump, and more terms only make the overshoot narrower, not lower. A circuit that passes sines up to some frequency and cuts all above it makes the same overshoot on a square wave, and @sec:sig-second-order meets a second-order circuit that rings after a step.

The power of a sum of sines of different frequencies is the sum of their powers. Over a long time the product of two sines of different frequencies averages to zero, so the mean square of the sum is the sum of the mean squares, each $V_n^2/2$. This gives a check on @eq:sig-square-series, and a useful number.

::: example ex:sig-square-power (Where the power of a square wave is)
*Problem.* A square wave between $-A$ and $+A$ is put across a resistor. What fraction of the power is in the fundamental? What fraction is in the first three terms, at $f$, $3f$ and $5f$?

*Solution.* The square wave is always $A$ or $-A$, so its mean square is $A^2$. The fundamental has the amplitude $4A/\pi$, so its mean square is $(4A/\pi)^2/2 = 8A^2/\pi^2$. The fraction is
$$ \frac{8}{\pi^2} = 0.811 . $$
The harmonics at $3f$ and $5f$ add $1/9$ and $1/25$ of the fundamental, so the first three terms hold $0.811 \times (1 + 1/9 + 1/25) = 0.933$ of the power.

*Check.* All the terms together must give the whole power, so $(8/\pi^2)(1 + 1/9 + 1/25 + \cdots) = 1$, and the sum of the inverse odd squares is $\pi^2/8 = 1.2337$. Add the first five terms: $1 + 0.1111 + 0.0400 + 0.0204 + 0.0123 = 1.1838$, and the rest of the series makes up the difference slowly, as the $1/n^2$ terms do. A square wave keeps four fifths of its power in the fundamental, and one fifteenth beyond the fifth harmonic.
:::

## The spectrum

::: figure fig:sig-spectra {fig=e2-02-spectra width=1}
Two spectra: the amplitude of each sine against its frequency, for signals that repeat at $\qty{1}{kHz}$. (a) A square wave between $\qty{-0.5}{V}$ and $\qty{0.5}{V}$: lines at the odd multiples of $\qty{1}{kHz}$, of heights $\qty{0.637}{V}$, $\qty{0.212}{V}$, $\qty{0.127}{V}$ and so on. (b) A train of pulses of $\qty{0}{V}$ to $\qty{1}{V}$ that are on for a tenth of each period: lines at every multiple of $\qty{1}{kHz}$, nearly equal at first, with a gap at $\qty{10}{kHz}$, so the narrow pulses spread their power over many harmonics.
:::

A plot of the amplitudes of the sines against their frequencies is the *spectrum* of the signal. A signal that repeats with the frequency $f$ has lines only at $f$ and its multiples, as in @fig:sig-spectra. The square wave of $\qty{1}{kHz}$ between $\qty{-0.5}{V}$ and $\qty{0.5}{V}$ has lines of $\qty{0.637}{V}$ at $\qty{1}{kHz}$, $\qty{0.212}{V}$ at $\qty{3}{kHz}$, $\qty{0.127}{V}$ at $\qty{5}{kHz}$, from @eq:sig-square-series with $A = \qty{0.5}{V}$. A train of short pulses has lines at every multiple of its frequency, of nearly equal size up to the inverse of the width of a pulse: the shorter the pulse, the wider its spectrum. A steady part, the mean, is a line at zero frequency. A signal that does not repeat, as speech, has a spectrum that is a smooth curve and not a set of lines, and noise has a spectrum that is spread over all frequencies.

A computer finds a spectrum from a recorded signal with the fast Fourier transform, an algorithm that math3:C6 explains. Free programs show the spectrum of the signal at the sound input of a computer while you watch, and the second half of this chapter turns that into an instrument. Whistle into a microphone, and the spectrum shows one line that moves as the pitch changes. Hum, and it shows a row of lines, a fundamental and its harmonics. The two pictures of a signal, its trace in time and its spectrum, hold the same information, and each answers some questions more easily.

## Why sines

Why take signals apart into sines and not into squares or pulses? Because of what a circuit of resistors, capacitors and coils does to a sine. E1 showed in @sec:lac-ac that, after the start has died away, such a circuit driven by a sine has sines of the same frequency everywhere in it: only their amplitudes and phases differ. No other shape keeps its shape. A square wave goes into an RC circuit and comes out rounded (@fig:cur-rc-square); a sine goes in and comes out a sine.

These circuits are also linear, as @sec:ckt-node-voltages showed for resistors: the response to a sum of inputs is the sum of the responses to each. So the plan is this. Take the input apart into sines. Find what the circuit does to a sine of each frequency, a change of amplitude and a shift of phase. Add the sines that come out. The second step is the business of the next section, and it needs only the phasors of E1.

::: check chk:sig-signals
1. The mains of $\qty{220}{V}$ rms has the frequency $\qty{50}{Hz}$. Give its amplitude, its peak-to-peak value, its period and its angular frequency.
2. A sine of $\qty{2}{kHz}$ arrives $\qty{50}{\mu s}$ late. What is its phase? What is the phase of a sine of $\qty{20}{kHz}$ with the same delay?
3. A square wave between $\qty{0}{V}$ and $\qty{2.0}{V}$ has the frequency $\qty{500}{Hz}$. What is its mean? Give the frequencies and the amplitudes of the first three sines of its changing part.
4. A signal is a steady $\qty{1.0}{V}$ plus a sine of amplitude $\qty{1.0}{V}$. What is its rms value?
:::

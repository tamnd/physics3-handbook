---
title: Periodic signals
---

Hold a steady note on a flute. The pressure of the air near it rises and falls in the same way, hundreds of times in each second. The voltage of a mains socket and the position of a pendulum also come back to the same values after a fixed time. Such a signal is called periodic, and one period of it tells you all the rest. In this section we build periodic signals from sines. Only some sines will do: those that fit a whole number of times into the period.

## Period and harmonics

A signal $s(t)$ is periodic with the period $T$ if
$$ s(t + T) = s(t) \quad \text{for each } t . $$ {#eq:fsr-periodic}
Then it also repeats after $2T$, $3T$ and so on; the period is the shortest of these times. The frequency $f = 1/T$ is the number of repeats in each second, in hertz. The angular frequency is $\omega = 2\pi/T = 2\pi f$, in radians per second. The signal $\sin\omega t$ has the period $T$. The signal $\sin 2\omega t$ repeats twice in the time $T$, so it has the period $T/2$, but it also repeats after $T$. In the same way, $\cos n\omega t$ and $\sin n\omega t$ repeat after $T$ for each whole number $n$. These are the harmonics of the frequency $f$. The first harmonic, $n = 1$, is the fundamental, and the harmonic $n$ has the frequency $nf$.

A sum of harmonics of $f$ repeats after $T$, because each term does. @fig:fsr-two-sines a adds a sine and its second harmonic. The sum has a new, lopsided shape, but it still repeats with the period $T$ of the fundamental. If two frequencies are not in the ratio of two whole numbers, their sum never repeats exactly. If the ratio is $2 : 3$, as in @fig:fsr-two-sines b, the sum repeats after $2T$. Then the two sines are the harmonics 2 and 3 of the frequency $f/2$.

::: figure fig:fsr-two-sines {fig=f3-14-two-sines width=1}
Sums of two sines (grey) in the accent colour. (a) $\sin\omega t + 0.5\cos 2\omega t$, a fundamental and its second harmonic: the sum repeats after each period $T$. (b) $\sin\omega t + \sin 1.5\,\omega t$: the frequencies are in the ratio $2 : 3$, and the sum repeats only after $2T$.
:::

## A sum of harmonics

Each harmonic has a size and a phase. We can write it as a cosine and a sine with two coefficients, or as one cosine with its own amplitude and phase:
$$ a_n\cos n\omega t + b_n\sin n\omega t = A_n\cos(n\omega t - \varphi_n) , \qquad A_n = \sqrt{a_n^2 + b_n^2} , \qquad \tan\varphi_n = \frac{b_n}{a_n} . $$ {#eq:fsr-amplitude-phase}
The formula for $\cos(a - b)$, @eq:vec-addition-formulas, turns one form into the other. The size $A_n$ is the **harmonic amplitude** of the harmonic $n$, and $\varphi_n$ is its phase. The phase only moves the harmonic in time. The amplitude says how much of that harmonic the signal has.

A sum of all the harmonics of $f$, with a constant, is a Fourier series:
$$ s(t) = \frac{a_0}{2} + \sum_{n=1}^{\infty} \left( a_n\cos n\omega t + b_n\sin n\omega t \right) . $$ {#eq:fsr-series}
The numbers $a_n$ and $b_n$ are the Fourier coefficients (math3:N8). We write the constant as $a_0/2$, so that one formula gives all the $a_n$ in @sec:fsr-coefficients. The sum of the terms up to the harmonic $N$ is the partial sum $S_N(t)$. Fourier claimed in 1807 that every periodic signal is such a sum [@fourier1822]. The claim needs care at jumps, as @sec:fsr-gibbs shows, but it holds for every periodic signal that you can measure.

A plot of $A_n$ against $n$, or against the frequency $nf$, is the line spectrum of the signal. It has one line at each harmonic, as in @fig:fsr-opening b. The spectrum keeps the amplitudes and drops the phases.

## The sound of a note

A note of a musical instrument is a periodic pressure wave in the air. Its fundamental sets the pitch that you hear. The other harmonics give the note its colour, the timbre (M2, Chapter 8). By the timbre you tell a guitar from a flute at the same pitch. @fig:fsr-timbre shows two models of the note A at \qty{220}{Hz}. In the model guitar the string is plucked at one fifth of its length. The harmonic 5 has a node there, so the pluck does not excite it, nor the harmonic 10 [@fletcher1998]. The sound still has many harmonics, and its waveform has sharp peaks. The model flute has almost only its fundamental, and its waveform is close to a sine. The two notes have the same period, but different spectra.

::: figure fig:fsr-timbre {fig=f3-14-timbre width=1}
Two notes with the same fundamental, \qty{220}{Hz}, in two simple models. (a) A model guitar: a string plucked at one fifth of its length, over two periods. (b) Its harmonics: the harmonic amplitudes $\lvert\sin(n\pi/5)\rvert/n$, divided by the first, with no line at 5 and 10 times \qty{220}{Hz}. (c) A model flute, with the harmonic amplitudes 1, 0.3 and 0.1. (d) Its harmonics.
:::

::: example ex:fsr-note (The harmonics of a note)
A guitar plays the note A at \qty{220}{Hz}. Find its period and its angular frequency. Your ear hears up to about \qty{16}{kHz}. How many harmonics of this note can you hear?

*Period.* $T = 1/f = 1/(\qty{220}{Hz}) = \qty{4.545}{ms}$, and $\omega = 2\pi f = \qty{1382}{rad/s}$.

*Harmonics.* The harmonic $n$ has the frequency $n \times \qty{220}{Hz}$. The highest one below \qty{16}{kHz} has $n = 72$, at \qty{15.84}{kHz}. So you can hear up to 72 harmonics, if the string makes them. A string plucked at one fifth of its length makes no harmonics $5, 10, 15, \dots$, so 58 of the 72 are present.

*Check.* The harmonic 72 has the period $T/72 = \qty{63}{µs}$. A recording at the sample rate \qty{48}{kHz} takes only 3 samples in that time. A recording needs more than two samples in each period, so one at half this rate cannot keep the harmonic.
:::

::: check chk:fsr-periodic
1. A signal has the period \qty{2.5}{ms}. Find its fundamental frequency and the frequency of its third harmonic.
2. Is $\sin\omega t + \sin 3\omega t$ periodic? Is $\sin\omega t + \sin\pi\omega t$?
3. Write $3\cos\omega t + 4\sin\omega t$ as $A_1\cos(\omega t - \varphi_1)$.
:::

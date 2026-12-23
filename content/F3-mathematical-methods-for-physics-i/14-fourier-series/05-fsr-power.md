---
title: Power in the harmonics
---

Put a square wave across a heater, and the wire gets warm. Each harmonic of the wave brings a part of the heat. The mean of $s^2$ over a period sets the power that a resistor takes from a voltage. In the same way, the mean of $p^2$ sets the intensity of a sound. In this section we find how such a mean is shared out between the harmonics. Then you can add up the power of a signal from its spectrum, and you can tell how much a partial sum leaves out.

## Parseval's identity

Square the series @eq:fsr-series and take the mean over a period. The square has a term for each pair of harmonics, and that looks like a lot of work. But by @eq:fsr-orthogonality the mean of each product of two different harmonics is zero. The mean of $\cos^2 n\omega t$ or $\sin^2 n\omega t$ is $1/2$, so only the squares of the terms stay:
$$ \overline{s^2} = \frac{1}{T}\int_0^T s(t)^2\,\mathrm{d}t = \left(\frac{a_0}{2}\right)^2 + \frac{1}{2}\sum_{n=1}^{\infty}\left(a_n^2 + b_n^2\right) = \left(\frac{a_0}{2}\right)^2 + \sum_{n=1}^{\infty}\frac{A_n^2}{2} . $$ {#eq:fsr-parseval}
This is Parseval's identity (math3:N8). Each harmonic adds its own share, the **harmonic power** $A_n^2/2$, whatever its phase is. You have seen such a sum before: the square of the length of a vector is the sum of the squares of its components. The harmonics are orthogonal, as the axes are. The same sum gives the error of a partial sum. The difference $s - S_N$ has the harmonics above $N$ only, so its mean square is the sum of $A_n^2/2$ for $n > N$. This is how we drew @fig:fsr-decay b.

::: example ex:fsr-square-power (The power in each harmonic of a square wave)
A square wave of amplitude $A$ is across a resistor. Find the part of the mean power that is in the fundamental, and how many harmonics give 95 percent of the power. Which sum does Parseval's identity give?

*Mean of the square.* The wave is $\pm A$, so $s^2 = A^2$ at each time and $\overline{s^2} = A^2$.

*Shares.* By @eq:fsr-square-series, $A_n = 4A/(n\pi)$ for odd $n$. The share of harmonic $n$ is $A_n^2/2 = 8A^2/(n^2\pi^2)$. For the fundamental this is $8/\pi^2 = 0.811$ of $A^2$, or 81.1 percent. The harmonic 3 has 9.0 percent and the harmonic 5 has 3.2 percent.

*Running total.* The total up to $n = 3$ is 90.1 percent, up to 5 is 93.3 percent, and up to 7 is 95.0 percent. So the harmonics 1, 3, 5 and 7 carry 95 percent of the power, as @fig:fsr-power shows.

*A sum.* All the shares add up to $A^2$:
$$ \frac{8A^2}{\pi^2}\left(1 + \frac{1}{9} + \frac{1}{25} + \dots\right) = A^2 , \qquad \text{so} \qquad 1 + \frac{1}{9} + \frac{1}{25} + \dots = \frac{\pi^2}{8} = 1.2337 . $$
This is the sum of @ex:fsr-triangle again, now from the power.

*Check.* The partial sum $S_7$ leaves out 5.0 percent of the power. Its rms error is $\sqrt{0.050} = 0.22$ of the rms value $A$, between the 0.32 of $S_3$ and the 0.20 of $S_9$ in @fig:fsr-decay b.
:::

::: figure fig:fsr-power {fig=f3-14-power width=0.8}
The power of a square wave in each harmonic, as a percent of the mean power $A^2$ (bars), and the running total (dots). The fundamental has 81.1 percent. The harmonics up to 7 have 95.0 percent, and the total comes near 100 percent slowly, because the shares fall only as $1/n^2$.
:::

The other two waves of @sec:fsr-three-waves share their power differently. The triangle has 98.6 percent of its power in the fundamental and 99.8 percent up to the harmonic 3. To the ear it is close to a sine. The sawtooth has $6/\pi^2 = 60.8$ percent in the fundamental, and its sound is bright and buzzing.

## Levels in decibels

On a plot of power, the ninth harmonic of a triangle wave is a bar too short to see. The harmonics of a signal often span a range as large as this. A spectrum analyser therefore shows the level of each harmonic in decibels, a logarithmic scale. The level of the harmonic $n$ against the fundamental is
$$ L_n = 10\log_{10}\frac{A_n^2/2}{A_1^2/2} = 20\log_{10}\frac{A_n}{A_1} \quad \text{in dB} . $$ {#eq:fsr-decibels}
A factor 10 in amplitude is 20 dB, and a factor 2 is about 6 dB. For the square wave $A_n/A_1 = 1/n$, so the harmonic 3 is at $-9.5$ dB, the harmonic 5 at $-14.0$ dB and the harmonic 9 at $-19.1$ dB. For the triangle $A_n/A_1 = 1/n^2$, so the levels fall twice as fast: $-19.1$ dB for the harmonic 3 and $-28.0$ dB for the harmonic 5. @fig:fsr-decibels shows the two spectra as you would see them on an analyser. A rate $1/n$ is a fall of 20 dB for each factor 10 in frequency, and a rate $1/n^2$ is a fall of 40 dB. So if the frequency axis is logarithmic too, the levels fall along a straight line. Its slope tells you whether the signal has jumps or only corners.

::: figure fig:fsr-decibels {fig=f3-14-decibels width=1 interactive=fsr-spectrum}
The levels of the odd harmonics in decibels below the fundamental, from the floor at $-50$ dB, as on a spectrum analyser. (a) The square wave: $-9.5$ dB at $n = 3$, and the levels fall slowly. (b) The triangle: $-19.1$ dB at $n = 3$, and the levels fall twice as fast in decibels.
:::

## The answers to the prediction

The two signals of @fig:fsr-predict have the harmonics of the square wave up to 15 with the same amplitudes. In (a) they are sines, in (b) they are cosines, with the phases moved. By @eq:fsr-parseval the phases do not change the power: both signals have $\overline{s^2} = 0.975\,A^2$. But the peaks are different. In (a) the peak is $1.18\,A$. In (b) all the harmonics have their maximum at $t = 0$, so they add to $2.57\,A$. An amplifier that must pass signal (b) without clipping needs more than twice the voltage range. The sound is another matter. For a steady tone the ear hears the amplitudes of the harmonics, and it is nearly deaf to their phases. Helmholtz tested this in the 1860s [@helmholtz1885], and it is often called Ohm's acoustic law. Through a speaker the two signals sound almost the same.

::: check chk:fsr-power
1. A signal is $s(t) = 3 + 4\cos\omega t$ in volts, across a \qty{2}{\ohm} resistor. Find $\overline{s^2}$ and the mean power.
2. The harmonic 7 of a signal is at $-26$ dB. What is $A_7/A_1$?
3. A partial sum has 99 percent of the power of a signal. What is its rms error as a fraction of the rms value of the signal?
:::

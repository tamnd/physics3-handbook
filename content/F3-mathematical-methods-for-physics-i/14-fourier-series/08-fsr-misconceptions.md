---
title: Misconceptions
---

The square wave and the two phones have shown you enough to answer all six ideas below. Try to answer each one yourself before you read on.

::: misconception mis:fsr-every-harmonic (A square wave has every harmonic)
A square wave that is $+A$ for half a period and $-A$ for the other half has only the odd harmonics. Its second half is its first half turned over, and by @sec:fsr-coefficients this half-wave symmetry makes every even coefficient zero. In @lab:fsr-square-wave the lines at 400, 800 and \qty{1200}{Hz} are 36 dB or more below the harmonic 3. They come from the speaker, not from the wave. A square wave that is high for a third of the period is different: it has the harmonics 2, 4 and 5 too (@exr:fsr-pulse).
:::

::: misconception mis:fsr-more-terms (More terms remove the overshoot)
Near a jump, every partial sum overshoots by about 0.09 of the jump, for 9, 49 or 199 harmonics, and the overshoot tends to 0.0895 (@fig:fsr-gibbs). More terms make the overshoot narrower and move it closer to the jump, but not lower. What more terms do remove is the rms error, which falls as $N^{-1/2}$ for the square wave (@sec:fsr-three-waves). A smooth filter of the coefficients removes most of the overshoot, at the cost of a slower edge (@sec:fsr-gibbs).
:::

::: misconception mis:fsr-smooth-only (A Fourier series works only for smooth signals)
The square wave and the sawtooth have jumps, and their series converge (@sec:fsr-three-waves). At a jump the series gives the mean of the two sides. A bounded signal with a finite number of jumps and corners in each period, and smooth between them, has a Fourier series that converges at every time. The jumps show only in how fast the coefficients fall: as $1/n$ with a jump, as $1/n^2$ with a corner, and faster for a smooth signal.
:::

::: misconception mis:fsr-pitch (The highest note in a sound is its pitch)
The pitch of a steady note is set by its period, the time after which the whole wave repeats. So the pitch is the frequency of the fundamental, even when the fundamental is weak or missing (@exr:fsr-missing-fundamental). In @lab:fsr-square-wave the line at \qty{200}{Hz} is the weakest of the four, and the wave that the microphone records does not look like a square wave (@fig:fsr-misc-pitch). It still repeats every \qty{5}{ms}, and you hear a tone of \qty{200}{Hz}.
:::

::: figure fig:fsr-misc-pitch {fig=f3-14-misc-pitch width=1}
The square wave of \qty{200}{Hz} of @lab:fsr-square-wave, simulated. (a) As phone A plays it. (b) As the microphone of phone B records it, through the speaker: a spike at each jump and a ringing after it. The two shapes differ, but both repeat every \qty{5}{ms} (dashed line), so both have the pitch of \qty{200}{Hz}.
:::

::: misconception mis:fsr-phase (The phases of the harmonics do not change the shape)
The two signals of @fig:fsr-predict have the same harmonics with the same amplitudes and differ only in their phases. One peaks at $1.18\,A$, the other at $2.57\,A$ (@sec:fsr-power). The phases change the shape a great deal. They do not change the power, by Parseval's identity, and the ear hears them only a little: through a speaker the two signals sound almost the same.
:::

::: misconception mis:fsr-true-spectrum (A measured spectrum shows the true amplitudes of the source)
A spectrum shows the source times the response of everything between the source and the screen. In @lab:fsr-square-wave the speaker of a phone passes \qty{200}{Hz} almost twelve times weaker than \qty{1000}{Hz}. So the line of the harmonic 3 stands 3.2 times higher than the fundamental, not 3 times lower. Only the readings with sines of known size at the same frequencies give the true ratios, 0.327(7), 0.202(3) and 0.141(3), in agreement with $1/n$.
:::

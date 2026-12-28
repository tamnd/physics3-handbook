---
title: Summary
---

- A signal is a voltage that carries information as it changes. A sine $A\cos(\omega t + \varphi)$ has an amplitude, a frequency $f = \omega/(2\pi)$ and a phase. A delay $t_\mathrm{d}$ gives a sine the phase $-\omega t_\mathrm{d}$, which grows with the frequency.
- A periodic signal is a sum of sines at its frequency and at whole multiples of it, the harmonics. A square wave has only the odd harmonics, with amplitudes falling as $1/n$; its jumps need the high ones. The spectrum of a signal is the list of the amplitudes against the frequency.
- The mean square of a sum of sines of different frequencies, and of a steady part, is the sum of the mean squares of the parts. The fundamental of a square wave carries $8/\pi^2 = 0.811$ of its mean square.
- A linear network turns a sine into a sine of the same frequency. Its frequency response $H(\omega) = \hat{V}_\mathrm{out}/\hat{V}_\mathrm{in}$ is a complex number at each frequency: its size is the gain and its angle is the phase. It is found from the impedances of E1 as for a divider of resistors.
- The RC low-pass has $H = 1/(1 + \mathrm{i}\omega/\omega_\mathrm{c})$, with the corner $f_\mathrm{c} = 1/(2\pi RC)$. At the corner the gain is $1/\sqrt{2}$ and the phase is $-45^\circ$; far above it the gain falls as $f_\mathrm{c}/f$ and the phase stops at $-90^\circ$. A slow sine comes out late by $RC$.
- The RC high-pass, with the output across the resistor, is the mirror image: it blocks a steady voltage, has $1/\sqrt{2}$ and $+45^\circ$ at the corner, and passes high frequencies. A coupling capacitor is a high-pass, and its corner must sit well below the lowest frequency to keep.
- All these results hold with nothing joined to the output. A load changes the gain and the corner, as a meter loads a divider.
- A gain in decibels is $20\log_{10}\lvert H\rvert$. A factor of 10 is $20$ dB, a factor of 2 is $6$ dB, and the corner is the $-3$ dB point. Decibels of stages in a chain, with no loading, add.
- A Bode plot shows the gain in decibels and the phase against the frequency on a log axis. The straight-line sketch of an RC low-pass is flat to the corner and falls at $20$ dB per decade above it, and it is never off by more than $3.01$ dB. Each factor of $\omega$ in the denominator gives $20$ dB per decade.
- A square wave at the corner of a low-pass keeps nearly its full swing; the sines and the time constant of E1 give the same wave, with rounded corners. A filter does not cut sharply at its corner.
- The series RLC circuit gives a band-pass, across $R$, with $H = 1/(1 + \mathrm{i}Q(x - 1/x))$: the peak is at $f_0$, the bandwidth is $f_0/Q$, and the slopes are $20$ dB per decade. Across $C$ it gives a low-pass of the second order, with the gain $Q$ at $f_0$ and a fall of $40$ dB per decade above it.
- The step response of the RLC low-pass overshoots and rings when $Q > 0.5$, with an overshoot $\mathrm{e}^{-\pi\gamma/\omega_\mathrm{d}}$, and creeps with no overshoot when $Q \le 0.5$. A tall peak in the frequency response goes with long ringing in time: the ringing lasts about $Q$ periods.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H(\omega)$ | the frequency response of a network | @sec:sig-frequency-response |
| $\omega_\mathrm{c}$ | the corner angular frequency of a first-order filter, $1/(RC)$ | @sec:sig-frequency-response |
| $f_\mathrm{c}$ | the corner frequency of a first-order filter, $1/(2\pi RC)$ | @sec:sig-frequency-response |
| $G_\mathrm{dB}$ | a gain in decibels, $20\log_{10}\lvert H\rvert$ | @sec:sig-bode |
| $x$ | the frequency over the resonance frequency, $\omega/\omega_0$ | @sec:sig-second-order |

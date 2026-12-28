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
- The step response and the frequency response describe one circuit. The rise time $t_\mathrm{r}$, from 10 to 90 percent of a step, and the corner of a low-pass with no peak obey $t_\mathrm{r}f_\mathrm{c} \approx 0.35$; for the RC low-pass $t_\mathrm{r} = RC\ln 9$. Rise times of stages in a chain add roughly in squares.
- A square wave through a low-pass keeps its levels and loses its edges; through a high-pass it keeps its edges and its tops sag, by $\pi f_\mathrm{L}/f$ of the amplitude when the corner $f_\mathrm{L}$ is far below the frequency $f$ of the wave.
- The lumped model, in which each wire is a node, holds while the circuit is short against the wavelength, $\ell < \lambda/10 = v/(10f)$, or, for edges, while the delay along it is less than about $t_\mathrm{r}/3.5$. A change moves along a cable at $v = 1/\sqrt{L'C'}$, about two thirds of $c$, and the cable has the characteristic impedance $Z_0 = \sqrt{L'/C'}$. Inside the lumped model a wire is still a small resistance and inductance.
- A sound card is a two-channel generator and recorder for about $\qty{20}{Hz}$ to $\qty{20}{kHz}$. Its input is a high-pass with $f_\mathrm{L}$ of a few hertz, an input resistance of $\qty{10}{kΩ}$ to $\qty{50}{kΩ}$ and a full scale near $\qty{1}{V}$, beyond which it clips; it samples at, say, $\qty{48}{kHz}$ and records only below half that. Its numbers become volts after a calibration against a multimeter, and its input must be kept away from the mains and from large voltages.
- A Bode plot is measured by reading the input and the output of a filter on two channels and taking the ratio of the amplitudes and the difference of the phases, found by fitting a sine. Before building, run the measurement in thought with real numbers: the load of the input, the resistance of the coil and the full scale change what is read, and the models must include them.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H(\omega)$ | the frequency response of a network | @sec:sig-frequency-response |
| $\omega_\mathrm{c}$ | the corner angular frequency of a first-order filter, $1/(RC)$ | @sec:sig-frequency-response |
| $f_\mathrm{c}$ | the corner frequency of a first-order filter, $1/(2\pi RC)$ | @sec:sig-frequency-response |
| $G_\mathrm{dB}$ | a gain in decibels, $20\log_{10}\lvert H\rvert$ | @sec:sig-bode |
| $x$ | the frequency over the resonance frequency, $\omega/\omega_0$ | @sec:sig-second-order |
| $t_\mathrm{r}$ | the rise time of a step response, from 10 to 90 percent | @sec:sig-time-and-frequency |
| $f_\mathrm{L}$ | the corner of a high-pass at the low end of a band | @sec:sig-time-and-frequency |
| $\ell$ | the length of a circuit or a cable | @sec:sig-lumped |
| $L'$ | the inductance of a cable for each metre | @sec:sig-lumped |
| $C'$ | the capacitance of a cable for each metre | @sec:sig-lumped |
| $Z_0$ | the characteristic impedance of a cable | @sec:sig-lumped |
| $C_\mathrm{in}$ | the coupling capacitor of an input | @sec:sig-sound-card |

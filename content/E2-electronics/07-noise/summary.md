---
title: Summary
---

- A noise has no fixed next value, but its averages stay the same. Its size is the rms value, which equals the standard deviation $\sigma$ when the mean is zero. The noise of a resistor follows the bell curve, and a trace looks about $6\sigma$ tall.
- Independent noises add in quadrature: their mean squares add. The largest source sets the sum, so work on it first. A noise and a copy of it, or two lines of hum from one source, add like ordinary voltages.
- The spectral density $S_V$ is the mean square in each hertz of the band, in $\mathrm{V^2/Hz}$. Its root, in $\mathrm{nV/\sqrt{Hz}}$, is the rms value in a band of $\qty{1}{Hz}$. A white noise has the same density at all frequencies, and its rms value grows as $\sqrt{\Delta f}$.
- The noise bandwidth $B_\mathrm{n}$ of a filter is the width of an ideal band that passes the same white noise. For an RC low-pass it is $(\pi/2)f_\mathrm{c} = 1/(4RC)$.
- The signal-to-noise ratio compares the mean squares of signal and noise in the same band. A narrower band about a sine lowers the noise and keeps the signal.
- Welch's method finds a spectrum from the mean of the spectra of $M$ segments. Each bin of one segment scatters by its own size, and the mean of $M$ by $1/\sqrt{M}$.
- Every resistor makes the Johnson noise $S_V = 4k_\mathrm{B}TR$, white and the same for every material: $\qty{12.7}{nV/\sqrt{Hz}}$ for $\qty{10}{kΩ}$ at $\qty{20}{°C}$. It can be drawn as a voltage source $4k_\mathrm{B}TR$ in series or a current source $4k_\mathrm{B}T/R$ in parallel. Johnson's data of 1928 gave $k_\mathrm{B}$ within 8 %.
- Nyquist derived it from the second law and equipartition: a resistor can give at most $k_\mathrm{B}T\,\Delta f$ to a load, $\qty{-174}{dBm}$ in each hertz. A resistor and a capacitor give $\overline{v^2} = k_\mathrm{B}T/C$ on the capacitor, whatever $R$ is.
- A current of independent charges carries the shot noise $S_I = 2eI$. Its share of the current falls as $1/\sqrt{I}$. It exceeds the Johnson noise of a resistor $R$ that carries it when $IR > 2k_\mathrm{B}T/e = \qty{50.5}{mV}$. Its size counts the charge of the carriers.
- Shot noise belongs to junctions, tubes and photodiodes. In a metal the electrons push on each other, and a resistor with a current shows almost none.
- Many devices add a $1/f$ noise, $S_V = S_\mathrm{w}(1 + f_\mathrm{c}/f)$, with a corner $f_\mathrm{c}$. Each decade holds the same mean square, so a longer average leaves the scatter of the mean as it was, and a longer record spreads more. The cure is to measure at a frequency above the corner.
- Hum is a signal from the mains at $\qty{50}{Hz}$ and its multiples. In a spectrum of the rms value in each bin, narrower bins leave its lines as they are and lower the floor. In a density the floor stays and the lines rise. It gets in by magnetic and electric pick-up and by ground loops, and a small loop, a shield and one path to ground keep it out.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_V$ | the one-sided spectral density of a noise voltage | @sec:nse-describing |
| $S_I$ | the one-sided spectral density of a noise current | @sec:nse-describing |
| $\Delta f$ | the bandwidth of a measurement of noise | @sec:nse-describing |
| $B_\mathrm{n}$ | the noise bandwidth of a filter | @sec:nse-describing |
| $k_\mathrm{B}$ | the Boltzmann constant | @sec:nse-johnson |
| $S_\mathrm{w}$ | the white part of a spectral density with $1/f$ noise | @sec:nse-flicker |
| $f_\mathrm{c}$ | the corner of an RC filter; for $1/f$ noise, the frequency where it equals the white noise | @sec:nse-flicker |

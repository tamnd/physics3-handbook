---
title: Summary
---

- A noise has no fixed next value, but its averages stay the same. Its size is the rms value, which equals the standard deviation $\sigma$ when the mean is zero. The noise of a resistor follows the bell curve, and a trace looks about $6\sigma$ tall.
- Independent noises add in quadrature: their mean squares add. The largest source sets the sum, so work on it first. A noise and a copy of it, or two lines of hum from one source, add like ordinary voltages.
- The spectral density $S_V$ is the mean square in each hertz of the band, in $\mathrm{V^2/Hz}$. Its root, in $\mathrm{nV/Hz^{1/2}}$, is the rms value in a band of $\qty{1}{Hz}$. A white noise has the same density at all frequencies, and its rms value grows as $\sqrt{\Delta f}$.
- The noise bandwidth $B_\mathrm{n}$ of a filter is the width of an ideal band that passes the same white noise. For an RC low-pass it is $(\pi/2)f_\mathrm{c} = 1/(4RC)$.
- The signal-to-noise ratio compares the mean squares of signal and noise in the same band. A narrower band about a sine lowers the noise and keeps the signal.
- Welch's method finds a spectrum from the mean of the spectra of $M$ segments. Each bin of one segment scatters by its own size, and the mean of $M$ by $1/\sqrt{M}$.
- Every resistor makes the Johnson noise $S_V = 4k_\mathrm{B}TR$, white and the same for every material: $\qty{12.7}{nV/Hz^{1/2}}$ for $\qty{10}{kΩ}$ at $\qty{20}{°C}$. It can be drawn as a voltage source $4k_\mathrm{B}TR$ in series or a current source $4k_\mathrm{B}T/R$ in parallel. Johnson's data of 1928 gave $k_\mathrm{B}$ 8 % too low.
- Nyquist derived it from the second law and equipartition: a resistor can give at most $k_\mathrm{B}T\,\Delta f$ to a load, $-174$ dBm in each hertz. A resistor and a capacitor give $\overline{v^2} = k_\mathrm{B}T/C$ on the capacitor, whatever $R$ is.
- A current of independent charges carries the shot noise $S_I = 2eI$. Its share of the current falls as $1/\sqrt{I}$. It exceeds the Johnson noise of a resistor $R$ that carries it when $IR > 2k_\mathrm{B}T/e = \qty{50.5}{mV}$. Its size counts the charge of the carriers.
- Shot noise belongs to junctions, tubes and photodiodes. In a metal the electrons push on each other, and a resistor with a current shows almost none.
- Many devices add a $1/f$ noise, $S_V = S_\mathrm{w}(1 + f_\mathrm{c}/f)$, with a corner $f_\mathrm{c}$. Each decade holds the same mean square, so a longer average leaves the scatter of the mean as it was, and a longer record spreads more. The cure is to measure at a frequency above the corner.
- Hum is a signal from the mains at $\qty{50}{Hz}$ and its multiples. In a spectrum of the rms value in each bin, narrower bins leave its lines as they are and lower the floor. In a density the floor stays and the lines rise. It gets in by magnetic and electric pick-up and by ground loops, and a small loop, a shield and one path to ground keep it out.
- An amplifier is drawn as an ideal one with a noise voltage $e_\mathrm{n}$ in series with its input and a noise current $i_\mathrm{n}$ to ground. With a source $R_\mathrm{s}$, the density at the input is $e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2 + 4k_\mathrm{B}TR_\mathrm{s}$. Bipolar inputs have the lower $e_\mathrm{n}$, and field-effect inputs the far lower $i_\mathrm{n}$.
- The noise factor $F$ is the total noise at the input over the Johnson noise of the source at $T_0 = \qty{290}{K}$; the noise figure is $10\log_{10}F$. It is least at $R_\mathrm{opt} = e_\mathrm{n}/i_\mathrm{n}$, where $F_\mathrm{min} = 1 + e_\mathrm{n}i_\mathrm{n}/(2k_\mathrm{B}T_0)$.
- The resistors of a non-inverting stage add the Johnson noise of $R_\mathrm{f}$ and $R_\mathrm{g}$ in parallel. In a chain, the first stage sets the noise if its gain is large: $F = F_1 + (F_2 - 1)/G_1$.
- The noise of resistors from $\qty{10}{kΩ}$ to $\qty{1}{MΩ}$, measured with a sound card and a gain of 1111, gives $k_\mathrm{B}$ within a few per cent. The calibration of the card sets the error, and ice water checks the temperature.
- The shot noise of a photocurrent on a load $R_\mathrm{L}$ gives $e$ from the slope $2eR_\mathrm{L}^2$. Against the Johnson noise of the same resistor it gives $e/k_\mathrm{B}$ with no calibration at all.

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
| $e_\mathrm{n}$ | the noise voltage of an amplifier, referred to its input | @sec:nse-amplifiers |
| $i_\mathrm{n}$ | the noise current of an amplifier, at its input | @sec:nse-amplifiers |
| $R_\mathrm{s}$ | the resistance of the source at the input | @sec:nse-amplifiers |
| $R_\mathrm{opt}$ | the source resistance of the least noise figure, $e_\mathrm{n}/i_\mathrm{n}$ | @sec:nse-amplifiers |
| $F$ | the noise factor; $10\log_{10}F$ is the noise figure | @sec:nse-amplifiers |
| $T_0$ | the standard temperature of the noise figure, $\qty{290}{K}$ | @sec:nse-amplifiers |
| $R_\mathrm{L}$ | the load resistor of the photodiode in the shot noise lab | @sec:nse-shot-lab |

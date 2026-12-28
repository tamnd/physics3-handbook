---
title: Misconceptions
---

Six wrong ideas about filters, decibels, phases and wires are common. Each one below comes with the evidence against it.

::: misconception mis:sig-sharp-cut (A filter passes everything below its corner and nothing above it)
The corner of a filter is not a wall. At the corner of an RC low-pass the gain is $0.707$, so a sine there keeps seven tenths of its amplitude and half of its power. At twice the corner the gain is $1/\sqrt{5} = 0.447$, or $-7.0$ dB, and only at ten times the corner has it fallen to a tenth, $-20$ dB (@sec:sig-bode). A square wave at the corner of a low-pass keeps nearly its full swing and loses only its sharp edges (@ex:sig-predict-square). A second-order filter falls twice as fast, at $40$ dB per decade, and a filter of higher order faster still, but a sharp cut has a price: by @sec:sig-time-and-frequency, a steep, peaked edge in the frequency response goes with a long ringing in the step response.
:::

::: misconception mis:sig-db-loudness (Decibels measure how loud a sound is)
A decibel is a ratio, not a loudness. $20\log_{10}$ of a ratio of voltages and $10\log_{10}$ of a ratio of powers give the same number when the two voltages act on the same resistance, and that number says by what factor a signal grew or shrank (@def:sig-decibel in @sec:sig-bode). A gain of $-3$ dB halves the power and a gain of $-6$ dB halves the voltage, whatever the signal is: a sound, the reading of a sensor or the output of a radio receiver. The level of a sound in decibels is a ratio too, relative to a fixed small pressure near the faintest sound that we hear, and how loud the sound seems is a further question about the ear, not about the signal.
:::

::: misconception mis:sig-phase-delay (A phase shift is a time delay)
A phase is a delay only for one sine at a time, and different sines get different delays (@sec:sig-frequency-response). The RC low-pass of @fig:sig-two-pictures, with $RC = \qty{100}{\mu s}$, delays a slow sine by $RC = \qty{100}{\mu s}$; at its corner of $\qty{1.59}{kHz}$ the phase is $-45^\circ$, an eighth of a period, which is $\qty{79}{\mu s}$; at ten times the corner the phase is $-84^\circ$, a delay of only $\qty{15}{\mu s}$. So a signal made of many sines does not come out as a late copy of itself; its shape changes, as the square waves of @fig:sig-square-filters show. The high-pass shows the other side: its output is ahead of its input by up to $90^\circ$, yet nothing comes out before the input starts. A phase describes a sine that has been on for a long time, not the first moment of a signal.
:::

::: misconception mis:sig-gain-above-one (Resistors, capacitors and coils cannot give out a larger voltage than they take in)
They cannot give out more power than they take in, but the voltage can be larger. The low-pass of @fig:sig-rlc-circuits(b), with $Q = 3.16$, has a gain of $3.16$ at $f_0$: $\qty{1}{V}$ in gives $\qty{3.16}{V}$ across the capacitor (@sec:sig-second-order). After a step of $\qty{1}{V}$ the same voltage overshoots to $\qty{1.60}{V}$ (@fig:sig-rlc-step). The energy swings between the coil and the capacitor and the source tops it up in each cycle, while the resistor turns it into heat. This is no curiosity: the lab of this chapter takes its output from the resistor of the band-pass, because across the capacitor the voltage would be $Q$ times the input and could clip the sound card (@lab:sig-bode).
:::

::: misconception mis:sig-wire-is-wire (A wire is a wire at any frequency)
A wire is a node, one voltage along its whole length, only while it is short against the wavelength of its signal, $\ell < \lambda/10$ (@def:sig-lumped). A cable of $\qty{5}{m}$ is a node for sound, where it is $5 \times 10^{-4}$ of a wavelength, and is not one at $\qty{100}{MHz}$, where it holds $2.5$ wavelengths (@ex:sig-two-cables). For fast edges the test is on the delay: a track of $\qty{10}{cm}$ carrying edges of $\qty{1}{ns}$ is too long (@fig:sig-lumped-map). Even where the lumped model holds, a wire is a part with a resistance and an inductance of its own: the speaker cable of @sec:sig-lumped takes $0.24$ dB from an $\qty{8}{Ω}$ speaker, and a long thin bell wire takes $3.0$ dB.
:::

::: misconception mis:sig-card-voltmeter (A sound card records the voltage at its jack)
A sound card records the voltage at its jack after its own circuits have changed it (@fig:sig-card-input). Its coupling capacitor and input resistance make a high-pass with a corner near $\qty{8}{Hz}$, so a steady voltage records as zero and a square wave of low frequency sags. Its full scale is near $\qty{1}{V}$, and a larger signal records with flat tops, not as a larger number. It takes 48 thousand samples a second and cuts everything above about $\qty{20}{kHz}$, and its numbers are fractions of its full scale, not volts, until it is calibrated against a meter (@sec:sig-sound-card). The lab gets round most of this by reading the input and the output of the filter on two channels and taking their ratio, so that the response of the card drops out (@lab:sig-bode).
:::

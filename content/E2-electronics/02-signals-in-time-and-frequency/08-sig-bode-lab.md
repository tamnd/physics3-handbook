---
title: "Lab: the Bode plot of two filters"
---

The filters of this chapter have been drawn from their equations. In this lab you build two of them on a breadboard and measure their gain and phase at each frequency, with the sound card of @sec:sig-sound-card as both the source and the instrument. One channel of the card reads the input of the filter and the other reads its output, so the card's own response, the same on both channels, drops out of their ratio. Before you build anything, you run the lab once in your head with real numbers, because the card is not the ideal source and the ideal voltmeter that the equations assume.

::: lab lab:sig-bode (The Bode plot of an RC low-pass and an RLC band-pass) {kind=home kit=maker}
*Goal.* Measure the gain and the phase of an RC low-pass and of an RLC band-pass from $\qty{100}{Hz}$ to $\qty{20}{kHz}$, plot them as Bode plots, and compare them with the models of @sec:sig-frequency-response and @sec:sig-second-order, with the loading of the card and the resistance of the coil included.

*Kit.* A computer with a sound card that has a line input with two channels, or a USB sound card that has one. A cable with a 3.5 mm stereo plug for the output and one for the input, each joined to a breakout board or cut and soldered to pins, so that the tip (left), the ring (right) and the sleeve (ground) reach the breadboard. A breadboard and jumper wires. Resistors of $\qty{1.0}{kΩ}$, $\qty{100}{Ω}$ and $\qty{10}{kΩ}$; a film capacitor of $\qty{100}{nF}$; a coil of $\qty{10}{mH}$ for audio or power use, not a tiny one for radio. The multimeter of the maker kit. A program that plays a sine of a set frequency and records two channels, as a free sound editor does, and a way to find the amplitude and the phase of a sine in a record: a spreadsheet or a short program.

*Before you build: the lab in thought.* Take each step with the numbers of your card. The numbers here are those of @ex:sig-calibration: a full scale of $\qty{1.05}{V}$, an input resistance of $\qty{20}{kΩ}$, a high-pass at $\qty{8}{Hz}$ on each channel, $48000$ samples each second, and an output with a Thévenin resistance of up to $\qty{100}{Ω}$.

1. *The load of the input.* The right channel sits across the output of the filter, so its $\qty{20}{kΩ}$ is in parallel with the capacitor. The low-pass of @ex:sig-corner, $\qty{10}{kΩ}$ and $\qty{10}{nF}$, then has $H = 1/(1 + R/R_\mathrm{in} + \mathrm{i}\omega RC)$: its gain at low frequency is $2/3$, or $-3.5$ dB, and its corner moves up by half, to $\qty{2.39}{kHz}$. That is a different filter. With $\qty{1.0}{kΩ}$ and $\qty{100}{nF}$ the corner is the same $\qty{1.59}{kHz}$, but the load costs only $R/R_\mathrm{in} = 5$ percent: the low-frequency gain is $-0.42$ dB and the corner is $\qty{1.67}{kHz}$. Build this one, and keep the load in the model. Across the $\qty{100}{Ω}$ of the band-pass the same input changes the resistance by $0.5$ percent, which is negligible.
2. *The source.* The left channel reads the voltage at the input of the filter, not the voltage that the card meant to give. So the Thévenin resistance of the output, which adds to the resistances of the filter, drops out of the ratio. It matters only for the current: the band-pass at its centre is about $\qty{130}{Ω}$, and with $\qty{0.5}{V}$ across it the card gives $\qty{4}{mA}$, which a headphone output gives with ease.
3. *Clipping.* Set the level so that the input of the filter has the amplitude $\qty{0.5}{V}$, half the full scale. Both filters are passive and give a gain below 1, so the right channel stays below $\qty{0.5}{V}$ as well. Do not take the output of the RLC circuit across its capacitor without thinking again: at the centre that voltage is $Q$ times the input, about $\qty{1.6}{V}$ for $Q = 3.16$ and still $\qty{1.2}{V}$ when the resistance of the coil lowers $Q$ to about $2.4$, so it would clip.
4. *The band.* With $48000$ samples each second and a low-pass near $\qty{20}{kHz}$ in front of the converter, keep the frequencies at or below $\qty{20}{kHz}$. The high-pass of each channel takes $0.6$ dB at $\qty{20}{Hz}$ and less than $0.03$ dB at $\qty{100}{Hz}$, the lowest frequency of the plans below, and it does so on both channels, and the ratio removes it to the extent that the two channels match. Step 5 of the calibration measures how well they do.
5. *The smallest signal.* At $\qty{20}{kHz}$ the low-pass gives about $-22$ dB, $\qty{40}{mV}$ for an input of $\qty{0.5}{V}$, still a thousand times above the noise of a card. The band-pass gives about $-24$ dB at $\qty{1}{kHz}$, also fine.
6. *The ground.* Both filters have their output across a part whose lower end is at the ground of the card: the capacitor of the low-pass, and the resistor of the band-pass, which therefore comes last in the chain, after the coil and the capacitor (@fig:sig-lab-setup).

*Set-up.*

1. Calibrate the card as in @sec:sig-sound-card: its full scale, its input resistance, and the match of the two channels. Write the numbers down.
2. Measure the resistance of the coil with the ohms range of the multimeter. A coil of $\qty{10}{mH}$ of this size has some tens of ohms. Measure the two resistors too.
3. Build the low-pass as in @fig:sig-lab-setup(a): the left output of the card to the left input and to the resistor, the resistor to the capacitor, the capacitor to ground, and the right input to the joint of the resistor and the capacitor. Join the grounds of the two plugs.

::: figure fig:sig-lab-setup {fig=e2-02-lab-setup width=1}
The set-up of @lab:sig-bode. (a) The low-pass: the output of the card drives $\qty{1.0}{kΩ}$ and $\qty{100}{nF}$; the left input reads the input of the filter and the right input reads the voltage of the capacitor. (b) The band-pass: the output drives the coil of $\qty{10}{mH}$, with its own resistance $R_\mathrm{coil}$, the capacitor of $\qty{100}{nF}$ and the resistor of $\qty{100}{Ω}$ to ground; the right input reads the voltage of the resistor. All the grounds are the one ground of the card.
:::

*Method.*

1. For each frequency of the plan, play a sine for one second and record both channels. A plan for the low-pass: $100$, $200$, $500$ Hz, $1$, $1.59$, $2$, $5$, $10$ and $20$ kHz, and more points near the corner if you like. For the band-pass: $1$, $2$, $3$, $4$, $4.5$, $5$, $5.5$, $6$, $7$, $10$ and $20$ kHz.
2. Look at each record before you use it. If either channel has flat tops or numbers at $\pm1$, lower the level and take it again.
3. From the middle half second of each channel find the amplitude and the phase of the sine at the frequency that was played. Fit $a\cos\omega t + b\sin\omega t$ to the samples by least squares: the amplitude is $\sqrt{a^2 + b^2}$, and the phase is the angle of the complex number $a - \mathrm{i}b$. The fit uses all the samples, not only the peaks, so it is far less upset by noise than reading the peaks by eye.
4. The gain is the ratio of the amplitudes, right over left, and the phase is the phase of the right channel less that of the left. Correct both by the match of the two channels from the calibration.
5. Build the band-pass, @fig:sig-lab-setup(b), and repeat.

*Analysis.*

1. Plot the gain in decibels and the phase in degrees against the frequency on a log axis, for each filter.
2. Draw on each plot the ideal model, with no load and no resistance in the coil, and the model with both: $H = 1/(1 + R/R_\mathrm{in} + \mathrm{i}\omega RC)$ for the low-pass, and for the band-pass $H = R'/(R' + R_\mathrm{coil} + \mathrm{i}\omega L + 1/(\mathrm{i}\omega C))$, where $R'$ is $R$ in parallel with $R_\mathrm{in}$.
3. From the low-pass, read the corner where the phase is $-45^\circ$, and the gain at low frequency. From the band-pass, read the centre where the phase is $0^\circ$, the gain there, and the two frequencies where the gain is $3$ dB below it.
4. From the gain of the band-pass at its centre, find $R' + R_\mathrm{coil}$, and compare $R_\mathrm{coil}$ with the reading of the multimeter.

*A sample record.* The table is simulated from the models with the load, for the parts at their marked values, $R_\mathrm{in} = \qty{20}{kΩ}$ and a coil with $R_\mathrm{coil} = \qty{30}{Ω}$, with small deviations added to stand for the scatter of a real record. Your record will differ, and finding why is part of the lab.

| $f$ (kHz) | 0.1 | 0.2 | 0.5 | 1 | 1.59 | 2 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| low-pass, gain (dB) | $-0.4$ | $-0.5$ | $-0.8$ | $-1.7$ | $-3.2$ | $-4.3$ | $-10.4$ | $-16.1$ | $-22.0$ |
| low-pass, phase ($^\circ$) | $-3$ | $-7$ | $-16$ | $-31$ | $-43$ | $-50$ | $-72$ | $-80$ | $-86$ |

| $f$ (kHz) | 1 | 2 | 3 | 4 | 4.5 | 5 | 5.5 | 6 | 7 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| band-pass, gain (dB) | $-23.7$ | $-16.8$ | $-11.3$ | $-5.8$ | $-3.5$ | $-2.3$ | $-3.0$ | $-4.7$ | $-8.0$ | $-13.8$ | $-21.5$ |
| band-pass, phase ($^\circ$) | $86$ | $79$ | $70$ | $48$ | $29$ | $2$ | $-24$ | $-41$ | $-59$ | $-74$ | $-84$ |

@fig:sig-lab-bode plots the record. The low-pass lies $0.4$ dB below the ideal model at low frequency and passes $-45^\circ$ near $\qty{1.67}{kHz}$, not $\qty{1.59}{kHz}$: the load of the right channel, just as step 1 predicted. With the load in the model the points lie on the curve. Above about $\qty{5}{kHz}$ the two models agree, because there the capacitor carries most of the current and the load hardly matters.

The band-pass has its centre at $\qty{5.0}{kHz}$, where the phase goes through zero, as the ideal model says. But its top is $-2.3$ dB, not $0$ dB, and its peak is wider. From $10^{-2.3/20} = 0.767 = R'/(R' + R_\mathrm{coil})$ with $R' = \qty{99.5}{Ω}$, $R' + R_\mathrm{coil} = \qty{130}{Ω}$ and $R_\mathrm{coil} = \qty{30}{Ω}$, the value the multimeter gave. The resistance of the coil is in series with the resistor, so it lowers the top and lowers $Q$, from $3.16$ to $316/130 = 2.4$, and the bandwidth grows from $\qty{1.6}{kHz}$ to $\qty{2.1}{kHz}$. A real coil may lose more at $\qty{5}{kHz}$ than its reading on the ohms range says, because its core and its wire have losses that grow with the frequency; if your top is lower than $R_\mathrm{coil}$ predicts, that is the likely cause.

::: figure fig:sig-lab-bode {fig=e2-02-lab-bode width=1}
The simulated record of @lab:sig-bode. (a) The gain of the low-pass (dots) and of the band-pass (open dots), with the models that include the load of the card and the resistance of the coil (solid) and the ideal models (dashed). (b) The phases, with the same models. The low-pass sits $0.4$ dB below its ideal model at low frequency; the band-pass peaks at $-2.3$ dB, not $0$ dB, because of the $\qty{30}{Ω}$ of its coil.
:::

*Your record.* Make the two tables and the two Bode plots of your filters, with both models on each. Give the corner of the low-pass and the centre, the top and the width of the band-pass, each with the model's value beside it. Say which of the differences the load, the coil and the tolerances of the parts explain, and how large what is left over is. Last, play a square wave of $\qty{1}{kHz}$ into each filter and record both channels. Compare the output of the low-pass with @fig:sig-square-filters(a), and say what the band-pass makes of a square wave whose third harmonic sits below its band and whose fifth sits at its centre.

::: safety
Use only batteries of $\qty{9}{V}$ or less, never the mains or a supply that plugs into the mains: this is the rule for every lab of this volume. In this lab the only source is the output of the sound card, about $\qty{1}{V}$, which is far below that limit. The danger here is to the card, not to you. Never join the input of the card to any other source, to a circuit of another lab, or to anything joined to the mains. If the computer is a laptop on its charger, its ground may be joined to the ground of the mains through the charger; this does no harm in this lab, but it is one more reason never to join the card to anything else.
:::
:::

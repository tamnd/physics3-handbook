---
title: Exercises
---

The exercises follow the sections of the chapter, from signals and their sines to the lab with the sound card.

## Signals and their sines

::: exercise exr:sig-rms-sum {level=1 kind=computation}
(a) A voltage is a steady $\qty{2.0}{V}$ plus a sine of amplitude $\qty{3.0}{V}$. Find its rms value. (b) A voltage is the sum of a sine of amplitude $\qty{1.0}{V}$ at $\qty{1}{kHz}$ and a sine of amplitude $\qty{0.50}{V}$ at $\qty{3}{kHz}$. Find its rms value. (c) Why may the squares of the rms values be added in (b), when the two sines are not in step? Would the same rule hold for two sines of the same frequency?
:::

::: exercise exr:sig-delay {level=2 kind=context}
A change moves along a coaxial cable at $0.66$ times the speed of light. (a) How long does it take to cross a cable of $\qty{5.0}{m}$? (b) What phase, in degrees, does that delay give a sine of $\qty{100}{MHz}$, and a sine of $\qty{20}{kHz}$? (c) Use the answers to say which of the two cables of the opening is "just a pair of wires".
:::

::: exercise exr:sig-triangle {level=2 kind=computation}
A triangle wave of amplitude $A$ and angular frequency $\omega$ is the sum
$$ v(t) = \frac{8A}{\pi^2}\left(\sin\omega t - \frac{1}{9}\sin3\omega t + \frac{1}{25}\sin5\omega t - \dots\right) . $$
(a) The triangle wave goes in straight lines between $-A$ and $A$. Show that its mean square is $A^2/3$. (b) What fraction of that mean square does the fundamental carry? Compare with the $0.811$ of the square wave in @ex:sig-square-power, and say why the triangle wave is closer to a sine. (Use $\sum 1/n^4 = \pi^4/96$ over the odd $n$, if you want to check that all the terms add to $A^2/3$.)
:::

## The response at each frequency

::: exercise exr:sig-corner-design {level=1 kind=computation}
A telephone line carries speech up to about $\qty{3.4}{kHz}$. You want an RC low-pass with this corner, with a capacitor of $\qty{10}{nF}$. (a) Find the resistance. (b) Resistors come in the steps $\qty{3.3}{kΩ}$, $\qty{3.9}{kΩ}$, $\qty{4.7}{kΩ}$ and $\qty{5.6}{kΩ}$. Take the nearest, and find the corner that it gives. (c) Find the gain at $\qty{10}{kHz}$, as a ratio and in decibels.
:::

::: exercise exr:sig-coupling {level=2 kind=computation}
The coupling capacitor of @ex:sig-coupling feeds an input of $\qty{10}{kΩ}$. You want the gain at $\qty{20}{Hz}$ to be at least $-0.5$ dB. (a) What is the smallest gain as a ratio, and the largest corner? (b) Find the smallest capacitance. (c) Electrolytic capacitors are sold in the steps $\qty{1.0}{\mu F}$, $\qty{2.2}{\mu F}$, $\qty{4.7}{\mu F}$ and $\qty{10}{\mu F}$. Which do you take, and what gain does $\qty{2.2}{\mu F}$ give at $\qty{20}{Hz}$?
:::

::: exercise exr:sig-loaded-filter {level=2 kind=computation}
The RC low-pass of @ex:sig-corner, with $R = \qty{10}{kΩ}$ and $C = \qty{10}{nF}$, has a load of $\qty{10}{kΩ}$ across its output. (a) Show that its frequency response is $H = 1/(2 + \mathrm{i}\omega RC)$. (b) Find the gain at low frequency, as a ratio and in decibels. (c) Find the corner, where the gain is $1/\sqrt{2}$ of its value at low frequency. (d) Find the Thévenin equivalent of the filter at low frequency, and use it to explain the answers.
:::

## Bode plots

::: exercise exr:sig-db-chain {level=1 kind=computation}
An antenna gives $\qty{10}{\mu V}$ rms to a receiver. The signal goes through an amplifier of $+20$ dB, a cable that loses $6$ dB, and an amplifier of $+26$ dB. (a) Find the gain of the chain in decibels and as a ratio of voltages, and the output. (b) What further gain, in decibels, brings the signal to $\qty{1.0}{V}$ rms? (c) By what factor has the power of the signal grown in (a), into the same resistance?
:::

## Second-order circuits

::: exercise exr:sig-rlc-design {level=2 kind=computation}
You want a series band-pass with its centre at $\qty{1.0}{kHz}$ and $Q = 5$, with a coil of $\qty{10}{mH}$. (a) Find the capacitance. (b) Find the total resistance of the loop, and the bandwidth. (c) The coil has a resistance of $\qty{4.0}{Ω}$ in its wire. What resistor do you put in series, and what does the coil do to the output, which is taken across that resistor only?
:::

::: exercise exr:sig-ringing {level=2 kind=computation}
A coil of $\qty{10}{mH}$ with $\qty{20}{Ω}$ in its wire and a capacitor of $\qty{100}{nF}$ form a low-pass, with the output across the capacitor and no other resistor. (a) Find $f_0$ and $Q$. (b) Find the peak of the gain, as a ratio and in decibels. (c) The input steps from $\qty{0}{V}$ to $\qty{1.0}{V}$. Find the first top of the output, and the number of periods before the ringing has fallen to about 4 percent.
:::

## One circuit, two pictures

::: exercise exr:sig-scope-rise {level=1 kind=computation}
An oscilloscope is sold as "$\qty{20}{MHz}$", and its response has no peak. (a) Find its own rise time. (b) An edge that truly rises in $\qty{10}{ns}$ goes into it. Use the rule of @ex:sig-rise-time to find the rise time on the screen. (c) What bandwidth must the oscilloscope have for the edge to show with a rise time at most 5 percent too long?
:::

::: exercise exr:sig-square-design {level=2 kind=computation}
A square wave of $\qty{1.0}{kHz}$ from $\qty{0}{V}$ to $\qty{1.0}{V}$ goes into an RC low-pass. You want the output to reach within 1 percent of $\qty{1.0}{V}$ and of $\qty{0}{V}$ in each half period. (a) Use @eq:sig-square-levels to find the largest $RC$ and the smallest corner. (b) Find the rise time of the output. (c) How many times the frequency of the wave is the corner? Compare with the idea that a filter must pass many harmonics to keep a square wave square.
:::

::: exercise exr:sig-card-square {level=2 kind=context}
A sound card has the input high-pass of @fig:sig-card-input, with $f_\mathrm{L} = \qty{8.0}{Hz}$, and the full scale $\qty{1.0}{V}$. It records a square wave of $\qty{20}{Hz}$ between $\qty{-0.70}{V}$ and $\qty{+0.70}{V}$. (a) What does @eq:sig-tilt give for the sag, and why can it not be right? (b) Find the voltage at the start and at the end of each flat top of the record in the steady state. (Each edge jumps by $\qty{1.40}{V}$, and by symmetry each top starts where the last bottom started, with the opposite sign.) (c) Does the record clip, though the wave at the jack stays within the full scale? (d) Down to what frequency does a square wave sag by at most 10 percent?
:::

## When wires are not just wires

::: exercise exr:sig-guitar-cable {level=2 kind=context}
An electric guitar is joined to its amplifier by $\qty{6.0}{m}$ of cable with $\qty{100}{pF}$ between its wires for each metre. Near the top of its band the pickup of the guitar can be modelled, roughly, by a source with a Thévenin resistance of $\qty{50}{kΩ}$. (a) Is the cable lumped at $\qty{20}{kHz}$, with $v = \qty{2.0e8}{m/s}$? (b) Treat the cable as one capacitor, and find the corner of the low-pass that it makes with the pickup. What does a guitarist hear? (c) A microphone with a Thévenin resistance of $\qty{200}{Ω}$ is joined by $\qty{50}{m}$ of the same cable. Find the corner, and say why long cables are a problem for one source and not for the other.
:::

::: exercise exr:sig-twin-lead {level=1 kind=computation}
The flat twin lead once used for the antennas of radios and televisions has $L' = \qty{1.22}{\mu H/m}$ and $C' = \qty{13.5}{pF/m}$. (a) Find $Z_0$ and the speed $v$, as a fraction of $c$. (b) Up to what length is a piece of it lumped at $\qty{100}{MHz}$? (c) By what phase does the far end of a lead of $\qty{3.0}{m}$ lag the near end at that frequency?
:::

## The sound card and the lab

::: exercise exr:sig-lab-loading {level=2 kind=computation}
In @lab:sig-bode the right channel, with $R_\mathrm{in} = \qty{20}{kΩ}$, reads the output of the low-pass of $R = \qty{1.0}{kΩ}$ and $C = \qty{100}{nF}$. (a) From $H = 1/(1 + R/R_\mathrm{in} + \mathrm{i}\omega RC)$ find the gain at low frequency, in decibels, and the corner, where the gain is $1/\sqrt{2}$ of that. (b) What input resistance would keep the loss at low frequency below $0.1$ dB? (c) A student builds the same corner, $\qty{1.59}{kHz}$, from $\qty{100}{kΩ}$ and $\qty{1.0}{nF}$. What gain at low frequency and what corner does the card record?
:::

::: exercise exr:sig-lab-q {level=3 kind=data}
Use the simulated record of the band-pass in @lab:sig-bode. (a) Find the centre, where the phase goes through zero, by interpolating between two points of the table. (b) The top is $-2.3$ dB. Find the two frequencies where the gain is $3$ dB below the top, by interpolating the gain in decibels linearly between neighbouring points. Find the bandwidth and $Q$. (c) Compare with $Q = \omega_0L/(R' + R_\mathrm{coil})$ for $L = \qty{10}{mH}$, $f_0 = \qty{5.03}{kHz}$ and $R' + R_\mathrm{coil} = \qty{130}{Ω}$. (d) Read the phase at your two frequencies from the table. What does @sec:sig-second-order say it should be there?
:::

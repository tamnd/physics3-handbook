---
title: Exercises
---

The exercises follow the sections of the chapter, from signals and their sines to circuits of the second order.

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

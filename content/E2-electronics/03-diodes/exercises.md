---
title: Exercises
---

The exercises follow the sections of the chapter, from the curve of one diode to the inside of a charger. Where a problem needs the 1N4148, use the readings of @fig:dio-curve or the fitted law of @fig:dio-log-curve.

## A valve for current

::: exercise exr:dio-two-in-series {level=1 kind=computation}
Two 1N4148 diodes in series, both forward, and a resistor of $\qty{1.0}{kΩ}$ are joined across a source of $\qty{5.0}{V}$. (a) Find the current with the fixed drop of $\qty{0.7}{V}$ for each diode. (b) Read the voltage of one diode at that current from @fig:dio-curve, and find the current again. (c) Two equal diodes in series carry the same current. Show that together they obey @eq:dio-shockley, and find their ideality factor and saturation current.
:::

::: exercise exr:dio-backup {level=2 kind=context}
A clock draws $\qty{1.0}{mA}$. It runs from a USB supply of $\qty{5.0}{V}$, with a coin cell of $\qty{3.0}{V}$ as a back-up, each through its own 1N4148 (@fig:dio-exr-backup). Take $\qty{0.62}{V}$ for a diode at $\qty{1}{mA}$. (a) With the USB supply joined, which diode conducts, and what voltage does the clock get? (b) What voltage lies across the diode of the cell, and in which direction? About how much current flows through it? (c) The USB supply is unplugged. What voltage does the clock get now? (d) Why is the cell not simply joined straight to the clock, beside the supply?
:::

::: figure fig:dio-exr-backup {fig=e2-03-exr-backup width=0.6}
A clock fed from two sources. A USB supply of $\qty{5.0}{V}$ and a coin cell of $\qty{3.0}{V}$ each feed the clock through a diode. The clock takes $\qty{1.0}{mA}$.
:::

::: exercise exr:dio-model-error {level=2 kind=computation}
A diode with a true drop of about $\qty{0.7}{V}$ is fed from a source $V_\mathrm{s}$ through a resistor $R$. (a) The ideal model gives the current $V_\mathrm{s}/R$. By what fraction is it too high, in terms of $V_\mathrm{s}$? (b) Find the smallest source for which the ideal model is within 10 percent. (c) The true drop is anywhere between $\qty{0.6}{V}$ and $\qty{0.8}{V}$, and you use the fixed drop of $\qty{0.7}{V}$. Above what source is the current then sure to within 1 percent?
:::

## The exponential law

::: exercise exr:dio-fit-sheet {level=2 kind=data}
The typical curve of the 1N4148 gives $\qty{0.49}{V}$ at $\qty{0.1}{mA}$ and $\qty{0.87}{V}$ at $\qty{100}{mA}$, at $\qty{25}{°C}$ [@vishay2024diode]. (a) Assume @eq:dio-shockley with no other resistance, and find $n$ from the two readings. (b) Find $I_\mathrm{S}$ from the reading at $\qty{0.1}{mA}$. (c) The leads and the silicon add a resistance of about $\qty{0.2}{Ω}$ in series. Correct the reading at $\qty{100}{mA}$ for it, and find $n$ again. Which value is closer to the fit of @fig:dio-log-curve, and why?
:::

::: exercise exr:dio-thermometer {level=2 kind=context}
A 1N4148 fed with a steady $\qty{1.0}{mA}$ reads $\qty{0.615}{V}$ at $\qty{25}{°C}$, and its voltage falls by $\qty{1.84}{mV}$ for each kelvin. You seal it in a thin tube and dip it in a cup of tea, where it reads $\qty{0.520}{V}$. (a) Find the temperature of the tea. (b) The thermal resistance of the diode to its surroundings is at most $\qty{350}{K/W}$. How much does the diode warm itself at $\qty{1.0}{mA}$? Does it matter? (c) What would it be at $\qty{10}{mA}$, where the diode reads about $\qty{0.73}{V}$ at room temperature?
:::

::: exercise exr:dio-ptat {level=3 kind=derivation}
A chip measures its temperature with two equal diodes, one at the current $I$ and one at $8I$. (a) Use @eq:dio-voltage to show that the difference of their voltages is $nV_\mathrm{T}\ln 8$, whatever $I_\mathrm{S}$ is, as long as the two diodes share it. (b) Find the difference at $\qty{25}{°C}$ for $n = 1.00$, and how much it changes for each kelvin. (c) The value of $n$ is known only to 1 percent. What error does that give in the temperature, near $\qty{300}{K}$? Why must the two diodes be made side by side on the same chip?
:::

## Rectifiers

::: exercise exr:dio-half-wave {level=1 kind=computation}
A half-wave rectifier is fed with $\qty{6.0}{V}$ rms at $\qty{50}{Hz}$. Its diode has a fixed drop of $\qty{0.7}{V}$, its capacitor is $\qty{2200}{\mu F}$, and the load takes a steady $\qty{50}{mA}$. (a) Find the peak of the output. (b) Find the ripple and the lowest voltage. (c) Find the largest reverse voltage on the diode, when the capacitor holds the peak and the source is at its negative peak.
:::

::: exercise exr:dio-supply {level=3 kind=context}
A regulator gives a steady $\qty{5.0}{V}$ at $\qty{200}{mA}$, but only while its input stays above $\qty{7.0}{V}$. Its input comes from a bridge rectifier and a capacitor on a transformer of $\qty{9.0}{V}$ rms at $\qty{50}{Hz}$ (@fig:dio-exr-supply). Each diode drops $\qty{1.0}{V}$, and the mains may be 10 percent low. (a) Find the smallest capacitance. (b) Capacitors come in the steps $\qty{470}{\mu F}$, $\qty{680}{\mu F}$, $\qty{1000}{\mu F}$ and $\qty{2200}{\mu F}$. Which do you take? (c) At the normal mains, the regulator turns its input power above $\qty{5.0}{V}$ into heat. About how many watts is that?
:::

::: figure fig:dio-exr-supply {fig=e2-03-exr-supply width=1}
A small mains supply has a transformer of $\qty{9.0}{V}$ rms, a bridge rectifier, a capacitor $C$ and a regulator. The regulator gives $\qty{5.0}{V}$ at $\qty{200}{mA}$ as long as its input stays above $\qty{7.0}{V}$.
:::

::: exercise exr:dio-pulse-rms {level=2 kind=estimation}
In @fig:dio-ripple the diodes put back $\qty{1.0}{mC}$ in a pulse of about $\qty{1.2}{ms}$ every $\qty{10}{ms}$. (a) Take each pulse as a steady current over $\qty{1.2}{ms}$. Find that current, and the rms value of the current through the transformer. (b) How many times as much heat does that give in the winding as a steady $\qty{0.10}{A}$? (c) The capacitor is made ten times larger, so the ripple falls to $\qty{0.10}{V}$. Near its peak the source falls short of its peak by about $V_\mathrm{p}(\omega t)^2/2$ at the time $t$ from the peak, with $V_\mathrm{p} = \qty{12.7}{V}$, the amplitude of the source. Estimate the new length of a pulse, its current, and the heat in the winding.
:::

## Inside a phone charger

::: exercise exr:dio-holdup {level=2 kind=context}
The bulk capacitor of the charger of @sec:dio-charger, $\qty{10}{\mu F}$, also carries the charger through a short gap in the mains. The charger draws $\qty{12}{W}$, and its switching stage keeps working while the capacitor stays above $\qty{100}{V}$. (a) The gap starts at the lowest point of the ripple, $\qty{285}{V}$. How long can the output stay at $\qty{5.0}{V}$? (b) Compare with the period of the mains. (c) Why does the time not depend on the voltage at the output?
:::

::: exercise exr:dio-charger-losses {level=1 kind=computation}
A charger gives $\qty{10}{W}$ and turns 88 percent of its input into output. (a) Find its input and the power it loses. (b) Its output diode is a Schottky diode that takes $\qty{0.80}{W}$. A transistor that takes $\qty{0.04}{W}$ replaces it. Find the new efficiency, if nothing else changes. (c) Where does the lost power go, and why does it matter for a charger in a closed box of plastic?
:::

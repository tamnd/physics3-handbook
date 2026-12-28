---
title: Exercises
---

The exercises follow the sections of the chapter, from the curve of one diode to the inside of a charger, the LED and the lab. Where a problem needs the 1N4148, use the readings of @fig:dio-curve or the fitted law of @fig:dio-log-curve.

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

## Zeners, LEDs and photodiodes

::: exercise exr:dio-led-battery {level=1 kind=computation}
A red TLDR5800 is to glow at $\qty{10}{mA}$ on two AA cells in series, $\qty{3.0}{V}$. (a) Find the series resistor, taking $\qty{1.8}{V}$ for the LED. (b) The cells run down to $\qty{2.4}{V}$. Find the current then. (c) Find the current on $\qty{3.0}{V}$ for an LED at the top of its spread, $\qty{2.2}{V}$. Compare with @ex:dio-led-resistor on $\qty{5.0}{V}$, and say why a larger supply keeps the current steadier.
:::

::: exercise exr:dio-zener-design {level=2 kind=context}
A sensor needs $\qty{5.1}{V}$ at up to $\qty{2.0}{mA}$. A BZX55C5V1 gives it from a $\qty{9}{V}$ battery, which falls from $\qty{9.6}{V}$ when fresh to $\qty{7.0}{V}$ when nearly flat. The diode should keep at least $\qty{3.0}{mA}$, well past its bend. (a) Find the largest series resistor that does so at $\qty{7.0}{V}$ and full load, and choose a common value. (b) With that resistor, find the largest power in the diode, and the current that the battery gives. (c) By how much does the output change between no load and full load, with $r_\mathrm{z} = \qty{35}{Ω}$? (d) The battery gives about $\qty{600}{mA h}$ at such currents (@fig:ckt-capacity). How long does it last? Why is a Zener reference a poor choice for a sensor that sleeps most of the time?
:::

::: exercise exr:dio-led-colour {level=2 kind=data}
Three LEDs from the data sheets of this chapter [@vishay2015redled; @vishay2023greenled]: the red TLDR5800 at $\qty{648}{nm}$ with $\qty{1.8}{V}$, the red TLHR4400 near $\qty{620}{nm}$ with $\qty{2.0}{V}$, and the green TLHG4400 at $\qty{565}{nm}$ with $\qty{2.4}{V}$, each at $\qty{20}{mA}$. (a) For each, find $hc/(e\lambda)$ and the difference $V_\mathrm{F} - hc/(e\lambda)$. (b) Within how much does @eq:dio-colour hold for these three? (c) A yellow LED gives light near $\qty{590}{nm}$. Estimate its forward voltage.
:::

::: exercise exr:dio-photodiode-voc {level=3 kind=derivation}
(a) A photodiode in light that frees the current $I_\mathrm{ph}$ has nothing joined to it. Use @eq:dio-shockley with $n = 1$ to show that its voltage is $V_\mathrm{oc} = V_\mathrm{T}\ln(I_\mathrm{ph}/I_\mathrm{S} + 1)$. Show that each factor of ten in the light adds $\qty{59}{mV}$ once $I_\mathrm{ph} \gg I_\mathrm{S}$. (b) The BPW34 gives $\qty{350}{mV}$ at $\qty{47}{\mu A}$ [@vishay2011bpw34]. Find $I_\mathrm{S}$, and $V_\mathrm{oc}$ at $\qty{10}{lx}$ and at $\qty{10}{klx}$ of lamp light, with $\qty{75}{\mu A}$ for each klx. (c) The same $\qty{47}{\mu A}$ is given for $\qty{1}{mW}$ on each square centimetre at $\qty{950}{nm}$, on the window of $\qty{7.5}{mm^2}$. Find the current for each watt of light, and the fraction of the photons that give an electron.
:::

## Lab: the curve of a diode

::: exercise exr:dio-lab-resolution {level=2 kind=estimation}
In @lab:dio-iv one step of an input is $\qty{4.83}{mV}$. (a) A single pair of readings gives $V_\mathrm{A} - V_\mathrm{D} = \qty{33}{mV}$ with $R = \qty{10}{kΩ}$. Find the current, and its relative error if each reading may be off by half a step. (b) What error in voltage along the curve does that error of the current stand for, with $n = 2.0$? (c) The mean of 100 readings is good to about $\qty{1.5}{mV}$. Do (a) and (b) again. (d) Why does the lab drop the lines with $V_\mathrm{A} - V_\mathrm{D}$ below $\qty{20}{mV}$?
:::

::: exercise exr:dio-lab-fit {level=2 kind=data}
Four lines of the sample record of the 1N4148 in @lab:dio-iv give $(V_\mathrm{D}, I)$ = $(\qty{0.311}{V}, \qty{3.3}{\mu A})$, $(\qty{0.429}{V}, \qty{30.2}{\mu A})$, $(\qty{0.548}{V}, \qty{300}{\mu A})$ and $(\qty{0.650}{V}, \qty{1999}{\mu A})$. (a) Find $n$ from the first and the third line, and from the second and the fourth, at $\qty{25}{°C}$. (b) Find $I_\mathrm{S}$ from the third line. (c) The room was at $\qty{30}{°C}$, not $\qty{25}{°C}$. Find $n$ again. (d) The supply was $\qty{5.00}{V}$, not the $\qty{4.95}{V}$ used to turn the readings into volts. What does that do to $n$, and to the currents?
:::


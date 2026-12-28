---
title: Parts as models
---

A circuit diagram is a drawing of rules. Each symbol in it stands for a rule between the current through a part and the voltage across it. The real part obeys the rule only in part: a resistor warms up and changes, a wire has a little resistance, a battery runs down. This section sets out the simple rules that electronics starts from, and says where each one stops being true. It then models a battery by two of them, reads what a real data sheet says about a real battery, and finds the current of a load that obeys no simple rule at all.

## A model is a rule and a range

Choose a part with two terminals. Call $I$ the current into one terminal and out of the other, and $V$ the voltage across the part, measured with the passive sign convention of E1: the current enters at the end of higher potential when $V$ and $I$ are both positive. A *model* of the part, in this volume, is a rule between $I$ and $V$, together with the range of currents, voltages, frequencies and temperatures over which the rule holds well enough for the question.

The most used model is the one of E1, @sec:cur-ohm. A [[resistance|resistor]] obeys [[ohms-law|Ohm's law]], $V = IR$ (@eq:cur-ohm), with $R$ fixed. A resistor of $\qty{1}{kΩ}$ sold with a tolerance of 1 % and a rating of $\qty{0.25}{W}$ obeys it to 1 % while it stays below a quarter of a watt and near room temperature. Above that it warms, its resistance drifts, and in the end it burns. So the range is part of the model. A model with no range is not yet a model, only a hope.

The plot of $V$ against $I$ is the clearest picture of a model, and this chapter draws every part in the same way, with $I$ across and $V$ up, as E1 drew the terminal voltage in @fig:cur-terminal-voltage. A resistor is a straight line through the origin, with the slope $R$ (@fig:ckt-ideal-parts a).

::: figure fig:ckt-ideal-parts {fig=e2-01-ideal-parts width=1}
The five simplest models, each as a plot of the voltage $V$ against the current $I$. (a) A resistor: a line through the origin with the slope $R$. (b) A wire: $V = 0$ for every current. (c) An open circuit: $I = 0$ for every voltage. (d) An ideal voltage source: $V = V_\mathrm{s}$ for every current. (e) An ideal current source: $I = I_\mathrm{s}$ for every voltage.
:::

## Wires and open circuits

Two models are so simple that a diagram does not draw them as parts at all. A *wire* in a diagram is a part with $V = 0$ for every current: a horizontal line on the plot (@fig:ckt-ideal-parts b). It is a resistor with $R = 0$. A real wire of copper, $\qty{0.5}{mm^2}$ in cross-section and $\qty{20}{cm}$ long, has about $\qty{7}{mΩ}$. It is a good wire next to a resistor of $\qty{1}{kΩ}$, and a poor one next to the $\qty{0.1}{Ω}$ of a car battery that starts an engine. An *open circuit*, a gap with no part in it, has $I = 0$ for every voltage: a vertical line (@fig:ckt-ideal-parts c). It is a resistor with $R \to \infty$. Air between two terminals is an open circuit for a few volts; at a few thousand volts per millimetre it breaks down and carries a spark.

## Ideal sources

A resistor takes energy from a circuit. A source gives energy to it. Two models of a source are the building blocks of every model in this volume.

An **ideal voltage source** keeps the voltage $V_\mathrm{s}$ between its terminals, whatever current flows through it. Its plot is a horizontal line at $V = V_\mathrm{s}$ (@fig:ckt-ideal-parts d). The current is set by what you join to it: a resistor $R$ across it takes $I = V_\mathrm{s}/R$. The model has a limit that no real source can meet. A wire across an ideal voltage source would carry an infinite current. A good bench power supply comes close to the model over its range, and then stops: it holds $\qty{5.00}{V}$ to a few millivolts for any current up to its limit, say $\qty{3}{A}$, and then lowers its voltage to keep the current there.

An **ideal current source** keeps the current $I_\mathrm{s}$ through itself, whatever voltage it needs to do so. Its plot is a vertical line at $I = I_\mathrm{s}$ (@fig:ckt-ideal-parts e). Its symbol is a circle with an arrow in the direction of the current. A source of $\qty{20}{mA}$ gives $\qty{2.0}{V}$ across a resistor of $\qty{100}{Ω}$ and $\qty{20}{V}$ across $\qty{1}{kΩ}$. An open circuit across it would need an infinite voltage, which no real source can give. Nothing in a kitchen drawer looks like a current source. But the light current of a photodiode and the collector current of a transistor stay nearly fixed while the voltage across them changes, and Chapters 3 and 4 model them in this way. A charger for a phone battery holds a fixed current for most of the charge.

## A battery as a model

A battery is not an ideal voltage source. Its voltage falls under load, as in @fig:ckt-opening. E1 modelled it as an ideal source of [[electromotive-force|emf]] $\mathcal{E}$ in series with a resistor $r$, its [[internal-resistance|internal resistance]]. The [[terminal-voltage|terminal voltage]] is then $V = \mathcal{E} - Ir$ (@eq:cur-terminal). In the language of this section, the model is two ideal parts in series, and its plot is a straight line that starts at $\mathcal{E}$ for $I = 0$ and falls with the slope $-r$ (@fig:ckt-real-source).

::: figure fig:ckt-real-source {fig=e2-01-real-source width=1}
(a) The model of a battery: an ideal voltage source $\mathcal{E}$ in series with a resistor $r$, inside the dashed box, with the terminals outside. (b) Its terminal voltage against its current, for the battery of @fig:ckt-opening, $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{4.0}{Ω}$ (solid), next to an ideal voltage source of $\qty{9.40}{V}$ (dashed). The line of the model would reach zero at $\mathcal{E}/r = \qty{2.35}{A}$; a real battery is far from the model there.
:::

A straight line has two numbers, and two readings fix them. Read the voltage with two loads, and you have $\mathcal{E}$ and $r$.

::: example ex:ckt-two-readings (The emf and the internal resistance from two readings)
*Problem.* The battery of @fig:ckt-opening reads $V_1 = \qty{9.36}{V}$ with the load $R_1 = \qty{1000}{Ω}$, and $V_2 = \qty{8.66}{V}$ with the load $R_2 = \qty{47}{Ω}$. These are simulated readings from a model. Find $\mathcal{E}$ and $r$.

*Solution.* The currents are $I_1 = V_1/R_1 = \qty{9.36}{mA}$ and $I_2 = V_2/R_2 = \qty{184.3}{mA}$. Both points lie on the line $V = \mathcal{E} - Ir$. Subtract the two equations: $V_1 - V_2 = (I_2 - I_1)\,r$, so
$$ r = \frac{V_1 - V_2}{I_2 - I_1} = \qty{4.00}{Ω} . $$
Then $\mathcal{E} = V_1 + I_1 r = \qty{9.40}{V}$.

*Check.* The model must give the other readings of @fig:ckt-opening. With $\qty{100}{Ω}$ it gives the current $\qty{9.40}{V}/\qty{104}{Ω} = \qty{90.4}{mA}$ and the voltage $\qty{9.40}{V} \times 100/104 = \qty{9.04}{V}$, which is the reading. The emf is a little above the "9 V" on the label, as it is for a new alkaline battery.
:::

The model holds for seconds. Over minutes and hours a battery is not a fixed $\mathcal{E}$ and $r$ at all, and its data sheet shows it.

## What a data sheet says

The maker of a part says what it does in a data sheet. The data sheet of the Energizer 522, a common 9 V alkaline battery, gives its chemistry (zinc and manganese dioxide), its nominal voltage of $\qty{9.0}{V}$, its mass of $\qty{45}{g}$ and its range of temperature, $\qty{-18}{°C}$ to $\qty{55}{°C}$ [@energizer2019]. Its main content is a set of curves: how long the battery runs at a steady current until its voltage falls to $\qty{4.8}{V}$. Read from these curves, the charge that the battery gives is about $\qty{600}{mA h}$ at $\qty{10}{mA}$, $\qty{560}{mA h}$ at $\qty{25}{mA}$ and $\qty{440}{mA h}$ at $\qty{50}{mA}$ (@fig:ckt-capacity).

::: figure fig:ckt-capacity {fig=e2-01-capacity width=0.8}
The charge that an Energizer 522 gives at a steady current until its voltage falls to $\qty{4.8}{V}$, at $\qty{21}{°C}$, read from the curves of its data sheet [@energizer2019]. At five times the current the battery gives about three quarters of the charge, and runs for $\qty{8.8}{h}$, not $\qty{12}{h}$.
:::

Two things in it matter for the model. First, the charge depends on the current. If the battery were a fixed store of charge, $\qty{50}{mA}$ would run for $600/50 = 12$ hours; it runs for $440/50 = 8.8$ hours. The chemistry near the electrodes cannot keep up with a large current, and the voltage falls to the limit before the zinc is used up. Second, the data sheet gives no internal resistance at all. The resistance changes with the age of the battery, its temperature and the current, and the maker does not promise a number. That is why the readings of @fig:ckt-opening are simulated from a model, and why the lab of this chapter measures $r$ on your own battery. A number in this volume that comes from a data sheet names the part and the sheet; a number that is simulated says so.

## The load line

Join a load to a source. The current and the voltage of the load are the same as those of the source: the same current flows through both, and the same voltage is across both. On the plot of $V$ against $I$, the point of the circuit lies on the line of the source and on the curve of the load at once. It is where they cross.

For a source modelled as $\mathcal{E}$ and $r$, or as any ideal voltage source $V_\mathrm{s}$ in series with a resistor $R$, the line of the source is
$$ V = V_\mathrm{s} - IR . $$ {#eq:ckt-load-line}
It is called the **load line**: it holds whatever load you join, and it meets the voltage axis at $V_\mathrm{s}$ and the current axis at $V_\mathrm{s}/R$. The point where the curve of the load crosses it is the **operating point** of the circuit. For a resistor as the load, the crossing comes from two straight lines, and it is the answer of E1, $I = \mathcal{E}/(R + r)$. The load line earns its name when the load is not a resistor: a lamp, a diode, a transistor. Then the curve of the load has no simple formula, but the crossing can still be read off the plot, as in @fig:ckt-load-line.

::: figure fig:ckt-load-line {fig=e2-01-load-line width=1 interactive=ckt-load-line}
A lamp rated $\qty{6.0}{V}$ and $\qty{0.30}{A}$ on a source of $\qty{9.0}{V}$ through $\qty{10}{Ω}$. The solid curve is a model of the lamp; the straight lines are the load lines for a source of $\qty{9.0}{V}$ and of $\qty{7.5}{V}$. The operating points are where they cross. The dashed line through the origin is a fixed resistor of $\qty{20}{Ω}$, the resistance of the lamp at its rated point. On the site you can set the source and the series resistor and watch the operating point move along the curve of the lamp.
:::

::: example ex:ckt-lamp (A lamp by its load line)
*Problem.* A small lamp is rated $\qty{6.0}{V}$ and $\qty{0.30}{A}$. Its resistance grows as its filament heats. Model its current as $I = \qty{0.30}{A} \times (V/\qty{6.0}{V})^{0.6}$, a fit of the kind that suits a small lamp. It is joined to a source of $V_\mathrm{s} = \qty{9.0}{V}$ through $R = \qty{10}{Ω}$. (a) Find the operating point. (b) Find the power in the lamp and in the resistor. (c) The source falls to $\qty{7.5}{V}$. Find the new operating point, and compare it with a model of the lamp as a fixed resistor of $\qty{20}{Ω}$.

*Solution.* (a) The load line @eq:ckt-load-line starts at $\qty{9.0}{V}$ and meets the current axis at $V_\mathrm{s}/R = \qty{0.90}{A}$ (@fig:ckt-load-line). Try the rated point of the lamp: at $\qty{0.30}{A}$ the load line gives $V_\mathrm{s} - (\qty{0.30}{A})R = \qty{6.0}{V}$, which is the rated voltage. So the curve of the lamp crosses the load line there, and the operating point is $\qty{6.0}{V}$ and $\qty{0.30}{A}$.

(b) The lamp takes $\qty{6.0}{V} \times \qty{0.30}{A} = \qty{1.8}{W}$, and the resistor takes $(\qty{0.30}{A})^2 R = \qty{0.90}{W}$. The source gives $\qty{2.7}{W}$.

(c) The new load line is parallel to the old one and starts at $\qty{7.5}{V}$. It crosses the curve of the lamp at about $\qty{4.86}{V}$ and $\qty{0.264}{A}$, where the lamp has $\qty{18.4}{Ω}$. A fixed resistor of $\qty{20}{Ω}$ would give the current $\qty{7.5}{V}/\qty{30}{Ω} = \qty{0.25}{A}$ and the voltage $\qty{5.0}{V}$.

*Check.* The cooler filament has less resistance, so it takes more current than the fixed resistor would, but less than in (a). The answer of (c) lies between the two, as it should.
:::

The fixed resistor of $\qty{20}{Ω}$ is the right model of the lamp at one operating point only. That is a pattern that comes back in every chapter of this volume: a part that does not obey Ohm's law can still be treated as a resistor for small changes about its operating point, with a resistance that depends on the point. Chapter 3 does this for a diode and Chapter 4 for a transistor.

::: check chk:ckt-parts
1. A part has $V = \qty{3.0}{V}$ for every current from $\qty{0}{A}$ to $\qty{1}{A}$. Which model is it over that range? What happens if you join a wire across it?
2. A source of $\qty{1.0}{mA}$, modelled as an ideal current source, feeds a resistor of $\qty{4.7}{kΩ}$. What is the voltage across the resistor? Which is the larger risk with a real current source: a short circuit or an open circuit?
3. A battery reads $\qty{1.58}{V}$ open and $\qty{1.40}{V}$ with a load of $\qty{2.0}{Ω}$. Find its internal resistance.
4. A source of $\qty{5.0}{V}$ in series with $\qty{50}{Ω}$ feeds a load. Where does its load line meet the two axes? A load takes $\qty{40}{mA}$ at the operating point. What is the voltage across the load?
:::

---
title: The bipolar transistor
---

The transistor of @fig:trn-opening is a 2N3904, a small part in a black plastic case with three legs. It is one of the most common transistors in the world, and it costs a few cents. This section describes it from its data sheet [@onsemi2021bjt]. It gives the law that sets its current, the ratio of its two currents, its curves and its limits. The same description holds for every bipolar transistor, each with its own numbers.

## Two junctions in one crystal

::: figure fig:trn-structure {fig=e2-04-structure width=1}
(a) The three layers of an npn transistor, much enlarged. The emitter (n) is doped heavily, the base (p) is thin, and the collector (n) is wide. The junction of the emitter is forward biased, and the junction of the collector reverse biased. Most electrons that leave the emitter cross the thin base and are swept into the collector; a few end in the base lead. (b) The symbol, with the three currents counted in their usual directions. Beside it, the case of the 2N3904 seen from the flat face, with the legs E, B and C from left to right [@onsemi2021bjt].
:::

Take a crystal of silicon and dope it in three layers: n, then p, then n, as in @fig:trn-structure (a). There are two pn junctions, back to back. Far apart, they would be two diodes, and no current could pass end to end, because one of them would block it. What makes a transistor is the middle layer: it is so thin, about a micrometre, that the two junctions work together.

::: definition def:trn-bjt (Bipolar transistor)
A **bipolar transistor** is a crystal with three layers, the emitter, the base and the collector, in the order npn or pnp. In an npn transistor, the base current $I_\mathrm{B}$ and the collector current $I_\mathrm{C}$ flow into the part, and the emitter current $I_\mathrm{E}$ flows out. The voltages are taken from the emitter. $V_\mathrm{BE}$ is the potential of the base less that of the emitter, and $V_\mathrm{CE}$ that of the collector less that of the emitter.
:::

In normal use the junction of the emitter is forward biased, with $V_\mathrm{BE}$ about $\qty{0.65}{V}$. The junction of the collector is reverse biased, with the collector more positive than the base. How, then, can a current pass through a junction that is reverse biased? The forward junction sends electrons from the emitter into the base, as in any diode. In a diode they would meet holes in the p layer and vanish. Here the base is so thin that almost all of them reach the second junction first. Its field, which blocks the holes of the base, pulls the electrons across into the collector. So the current of the emitter goes on into the collector, through a junction that is reverse biased.

A few electrons do vanish in the base, and a few holes go from the base into the emitter. Both need a small current into the base, the base current. Charge is conserved, so the three currents obey Kirchhoff's law:
$$ I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B} . $$ {#eq:trn-currents}
The doping and the width of the base are chosen to make the base current about a hundredth of the collector current. The emitter is doped much more heavily than the base, so that few holes go the wrong way. The pnp transistor is the same with the layers, the currents and the voltages reversed; this chapter uses the npn kind.

## The law of the collector current

The electrons that cross the junction of the emitter obey the diode law of @sec:dio-shockley. Their number grows as an exponential of the forward voltage, and almost all of them reach the collector. So the collector current is an exponential of $V_\mathrm{BE}$. The voltage of the collector hardly matters, as long as it is above the base.

::: law law:trn-ebers-moll (The law of the transistor) {lean="none: an empirical law of a device; the evidence is the measured curve of each transistor, as in the data sheet of the 2N3904"}
Let the collector be more than a few tenths of a volt above the emitter. Then the collector current of a bipolar transistor is
$$ I_\mathrm{C} = I_\mathrm{S}\,\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}} , $$ {#eq:trn-ic}
where $V_\mathrm{T} = k_\mathrm{B}T/e$ is the thermal voltage and $I_\mathrm{S}$ is the saturation current of the transistor.
:::

The law looks like @eq:dio-shockley with $n = 1$, and that is no accident. The current that reaches the collector is the ideal part of the current of the junction. The carriers that vanish in the junction, which made $n = 2$ for the 1N4148, end in the base current. So the collector current follows the ideal exponential over many factors of ten. It rises by $V_\mathrm{T}\ln 10 = \qty{59}{mV}$ for each factor of ten in the current, at $\qty{25}{°C}$.

::: figure fig:trn-vbe {fig=e2-04-vbe width=0.9}
The collector current (upper line) and the base current (lower line) of the 2N3904 on a log scale, against $V_\mathrm{BE}$, at $\qty{25}{°C}$. The upper line is @eq:trn-ic with $I_\mathrm{S} = \qty{10}{fA}$ and a resistance of $\qty{1}{Ω}$ in the emitter, which bends it above $\qty{10}{mA}$. The dots are read from the typical curve of the data sheet [@onsemi2021bjt]. The lower line is the upper one divided by 150. A step of $\qty{59}{mV}$ multiplies both currents by ten.
:::

@fig:trn-vbe shows the law for the 2N3904, whose data sheet gives $V_\mathrm{BE} = \qty{0.65}{V}$ at $I_\mathrm{C} = \qty{1}{mA}$ on its typical curve. Then $I_\mathrm{S} = \qty{1}{mA} \times \mathrm{e}^{-\qty{0.65}{V}/\qty{25.69}{mV}} = \qty{10}{fA}$, ten femtoamperes. Like the $I_\mathrm{S}$ of a diode, it is a number that makes the law fit, not a current you can measure. At $\qty{10}{mA}$ the law gives $\qty{0.709}{V}$, and the data sheet $\qty{0.725}{V}$. At $\qty{100}{mA}$ the law gives $\qty{0.768}{V}$, and the data sheet $\qty{0.87}{V}$. The extra voltage is the drop of the current in the resistance of the silicon and the leads, about $\qty{1}{Ω}$.

::: example ex:trn-ten-percent (Ten percent more voltage)
*Problem.* A 2N3904 carries $I_\mathrm{C} = \qty{0.14}{mA}$ at $V_\mathrm{BE} = \qty{0.60}{V}$, as in @fig:trn-predict. Find the collector current at $V_\mathrm{BE} = \qty{0.66}{V}$.

*Solution.* By @eq:trn-ic the ratio of the two currents depends only on the change $\Delta V = \qty{0.06}{V}$:
$$ I_\mathrm{C,2} = I_\mathrm{C,1}\,\mathrm{e}^{\Delta V/V_\mathrm{T}} = \qty{0.14}{mA} \times \mathrm{e}^{\qty{0.06}{V}/\qty{25.69}{mV}} = \qty{1.4}{mA} . $$

*Check.* The exponential is $\mathrm{e}^{2.34} = 10.3$, so $\qty{60}{mV}$ is a little more than one step of $\qty{59}{mV}$ in @fig:trn-vbe, and the current grows ten times. The law with $I_\mathrm{S} = \qty{10}{fA}$ gives $\qty{1.4}{mA}$ at $\qty{0.66}{V}$ too. A rise of 10 % in the voltage gives ten times the current, and that is the answer to @fig:trn-predict.
:::

The example has a lesson for design: a transistor cannot be driven by a fixed voltage at its base. A change of $\qty{18}{mV}$ in $V_\mathrm{BE}$ doubles the current. The temperature shifts $V_\mathrm{BE}$ by about $\qty{-2}{mV}$ for each kelvin, as for a diode, so a warm day changes the current by a large factor. Every working circuit sets the current in some other way and lets $V_\mathrm{BE}$ find its own value.

## The current gain

The base current is also an exponential of $V_\mathrm{BE}$, as the lower line of @fig:trn-vbe shows. The two lines are parallel, so the ratio of the two currents hardly changes along them. That ratio has a name.

::: definition def:trn-gain (Current gain)
The **current gain** $\beta$ of a bipolar transistor in the active region is the ratio of its collector current to its base current, $\beta = I_\mathrm{C}/I_\mathrm{B}$. Data sheets call it $h_\mathrm{FE}$.
:::

With $\beta$, the base current sets the collector current: $I_\mathrm{C} = \beta I_\mathrm{B}$. This is the usual first model of a transistor, and it is good enough for a switch. Physically, $V_\mathrm{BE}$ sets both currents, and $I_\mathrm{B}$ is the smaller one. But a resistor in series with the base fixes $I_\mathrm{B}$ much better than it fixes $V_\mathrm{BE}$, so designers think in base currents.

The weak point of the model is $\beta$ itself. The data sheet of the 2N3904 gives $\beta$ between 100 and 300 at $I_\mathrm{C} = \qty{10}{mA}$ [@onsemi2021bjt]. Two parts from the same bag can differ by a factor of three. The gain is also smaller at the ends of the range: at least 70 at $\qty{1}{mA}$, 60 at $\qty{50}{mA}$, and only 30 at $\qty{100}{mA}$. It grows with the temperature too, so a circuit whose working depends on the exact $\beta$ works for one part only, at one temperature. The figures of this chapter use $\beta = 150$ for a typical part.

::: example ex:trn-base-current (The base current at 10 mA)
*Problem.* A 2N3904 must carry $I_\mathrm{C} = \qty{10}{mA}$ in its active region. What base current does it take, for the smallest and the largest $\beta$ of the data sheet? What is $V_\mathrm{BE}$?

*Solution.* For $\beta = 300$, $I_\mathrm{B} = \qty{10}{mA}/300 = \qty{33}{\mu A}$. For $\beta = 100$, $I_\mathrm{B} = \qty{10}{mA}/100 = \qty{100}{\mu A}$. The typical curve of the data sheet gives $V_\mathrm{BE} = \qty{0.725}{V}$, whatever the gain.

*Check.* The emitter current is $I_\mathrm{C} + I_\mathrm{B}$, between $\qty{10.03}{mA}$ and $\qty{10.1}{mA}$, so for most purposes $I_\mathrm{E} = I_\mathrm{C}$. The base current is uncertain by a factor of three, $V_\mathrm{BE}$ only by a few tens of millivolts.
:::

## The output curves

::: figure fig:trn-output {fig=e2-04-output width=1}
The output curves of a 2N3904 with $\beta = 150$ and $V_\mathrm{A} = \qty{120}{V}$, from the model of @eq:trn-ic. They give the collector current against $V_\mathrm{CE}$ for base currents of $\qty{10}{\mu A}$ to $\qty{50}{\mu A}$. (a) Up to $\qty{10}{V}$. In the active region each curve is nearly flat at $\beta I_\mathrm{B}$; it rises by about 4 % from $\qty{5}{V}$ to $\qty{10}{V}$. With no base current the transistor is cut off. (b) The first volt. Below about $\qty{0.2}{V}$ the transistor is saturated, and its current is less than $\beta I_\mathrm{B}$.
:::

A transistor has two currents and two voltages, so one curve cannot show it. The usual plot fixes the base current and draws the collector current against $V_\mathrm{CE}$, one curve for each base current, as in @fig:trn-output. The plot has three regions.

- In the *active region*, $V_\mathrm{CE}$ is above a few tenths of a volt. The collector current is close to $\beta I_\mathrm{B}$, whatever the voltage. The transistor acts as a current source controlled by the base. This is the region of amplifiers, @sec:trn-bias.
- In *saturation*, $V_\mathrm{CE}$ is below about $\qty{0.2}{V}$. Both junctions are forward biased, and the collector current is less than $\beta I_\mathrm{B}$. The outside circuit sets it. The transistor acts as a closed switch with a small drop.
- In *cut-off*, no base current flows, and the collector current is tiny, at most $\qty{50}{nA}$ for the 2N3904 at $\qty{30}{V}$ [@onsemi2021bjt]. The transistor acts as an open switch.

Why are the curves of the active region not flat? A larger $V_\mathrm{CE}$ widens the depletion region of the collector into the base. The base gets thinner, and the electrons cross it more easily. The current then grows slowly with the voltage:
$$ I_\mathrm{C} = \beta I_\mathrm{B}\left(1 + \frac{V_\mathrm{CE}}{V_\mathrm{A}}\right) , $$ {#eq:trn-early}
where $V_\mathrm{A}$ is the *Early voltage*, named after James Early, who explained it in 1952 [@early1952]. The typical curves of the 2N3904 give about $\qty{120}{V}$. With $I_\mathrm{B} = \qty{20}{\mu A}$ and $\beta = 150$, the current is $\qty{3.13}{mA}$ at $\qty{5}{V}$ and $\qty{3.25}{mA}$ at $\qty{10}{V}$. A source that is perfect would give a flat line; this one is good to 4 % over $\qty{5}{V}$.

## The limits on the data sheet

A transistor may fail if any of its limits is passed, some of them even for a moment. The data sheet of the 2N3904 gives these maximum ratings [@onsemi2021bjt]:

- $V_\mathrm{CE}$ at most $\qty{40}{V}$, with the base open; the junction of the collector breaks down above it;
- $I_\mathrm{C}$ at most $\qty{200}{mA}$, a steady current;
- a power of at most $\qty{625}{mW}$ in air at $\qty{25}{°C}$, and $\qty{5}{mW}$ less for each degree above;
- a junction temperature of at most $\qty{150}{°C}$.

The power, the product $V_\mathrm{CE}I_\mathrm{C}$ plus the small $V_\mathrm{BE}I_\mathrm{B}$, heats the junction. The data sheet gives the *thermal resistance* from the junction to the air, $\qty{200}{°C/W}$: each watt raises the junction $\qty{200}{K}$ above the air. Why is the limit $\qty{625}{mW}$? Because $\qty{0.625}{W} \times \qty{200}{°C/W} = \qty{125}{K}$ takes the junction from $\qty{25}{°C}$ up to $\qty{150}{°C}$.

::: example ex:trn-heat (Too hot in a box)
*Problem.* A 2N3904 carries $\qty{100}{mA}$ with $V_\mathrm{CE} = \qty{6.0}{V}$. Find the temperature of its junction in air at $\qty{25}{°C}$, and in a closed box in the sun at $\qty{40}{°C}$.

*Solution.* The power is $P = \qty{6.0}{V} \times \qty{0.100}{A} = \qty{0.60}{W}$. The junction is warmer than the air by $\qty{0.60}{W} \times \qty{200}{K/W} = \qty{120}{K}$. The junction reaches $\qty{145}{°C}$ in air at $\qty{25}{°C}$, and $\qty{160}{°C}$ in the box, above the limit of $\qty{150}{°C}$.

*Check.* By the rule of $\qty{5}{mW}$ for each degree, the limit at $\qty{40}{°C}$ is $\qty{625}{mW} - 15 \times \qty{5}{mW} = \qty{550}{mW}$, less than $\qty{0.60}{W}$. Both ways the part is too hot in the box. A part that runs at $\qty{145}{°C}$ in a cool room is also too close to its limit; designers keep well below it.
:::

The example shows why a transistor that carries a large current should not also have a large voltage. A switch avoids that, as @sec:trn-switch shows: when it is off the current is zero, and when it is on the voltage is small.

::: check chk:trn-bjt
1. A 2N3904 carries $\qty{1.0}{mA}$ at $V_\mathrm{BE} = \qty{0.65}{V}$. What $V_\mathrm{BE}$ gives $\qty{0.1}{mA}$, by @eq:trn-ic?
2. A transistor with $\beta = 200$ has $I_\mathrm{B} = \qty{25}{\mu A}$ in its active region. Find $I_\mathrm{C}$ and $I_\mathrm{E}$.
3. In which region of @fig:trn-output is a transistor with $I_\mathrm{B} = \qty{30}{\mu A}$ and $V_\mathrm{CE} = \qty{0.05}{V}$? With $I_\mathrm{B} = 0$ and $V_\mathrm{CE} = \qty{9}{V}$?
4. A 2N3904 has $V_\mathrm{CE} = \qty{12}{V}$. What is the largest collector current it can carry in air at $\qty{25}{°C}$?
:::

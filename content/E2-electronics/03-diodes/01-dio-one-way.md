---
title: A valve for current
---

A bicycle tyre has a valve that lets air in and keeps it from coming out. Pump, and the air goes in; stop, and the valve closes. A diode does the same for charge. It lets a current through in one direction and stops almost all of it in the other. This section describes the diode as a device, the way an engineer meets it: as a part with two leads, a curve on a data sheet and a few numbers. It then gives three models of it, from rough to close, and says which model answers which question.

## Two leads and one direction

::: figure fig:dio-valve {fig=e2-03-valve width=0.9}
(a) A 1N4148, a small glass diode about $\qty{3.4}{mm}$ long, with a black band at one end, and its symbol: a triangle that points from the anode to the cathode, and a bar at the cathode, on the side of the band. (b) A diode in series with a lamp and a battery of $\qty{4.5}{V}$. Turned one way, with the triangle along the current, the lamp lights. Turned the other way, no current flows and the lamp stays dark.
:::

A diode has two leads. One is the **anode** and the other the **cathode**, and a band printed on the body marks the cathode (@fig:dio-valve (a)). The symbol is a triangle that points along the direction in which current may flow, with a bar across its tip. Put a diode in series with a lamp and a battery of $\qty{4.5}{V}$ (@fig:dio-valve (b)). With the anode towards the positive terminal the lamp lights, and with the diode turned round it stays dark. We say that the diode is **forward biased** in the first case and **reverse biased** in the second.

::: definition def:dio-diode (Diode)
A **diode** is a part with two terminals, the anode and the cathode, that passes a large current when the anode is a few tenths of a volt positive with respect to the cathode, and a very small current when the voltage has the other sign. Its current $I_\mathrm{D}$ is counted from the anode to the cathode through the diode, and its voltage $V_\mathrm{D}$ is the potential of the anode less that of the cathode.
:::

The signs in the definition matter. A forward current and a forward voltage are both positive, so the curve of the diode lies in the first quadrant when it conducts, and in the third, close to the axis, when it blocks.

## The curve on the data sheet

::: figure fig:dio-curve {fig=e2-03-curve width=1}
The forward current of the 1N4148 against its voltage at $\qty{25}{°C}$, on two scales. The points are read from the typical curves of the data sheet [@vishay2024diode], and the line is the exponential law of @sec:dio-shockley fitted to them. (a) Up to $\qty{100}{mA}$, the current seems to start near $\qty{0.65}{V}$ and then to rise almost straight up. (b) The same curve up to $\qty{1}{mA}$: now the current seems to start near $\qty{0.45}{V}$. The knee moves when the scale changes.
:::

The maker of a diode gives its behaviour in a data sheet. For the 1N4148 the data sheet of Vishay gives the limits and the typical curves at $\qty{25}{°C}$ [@vishay2024diode]. In the forward direction the voltage is at most $\qty{1}{V}$ at $\qty{10}{mA}$. The typical curves give about $\qty{0.49}{V}$ at $\qty{0.1}{mA}$, $\qty{0.62}{V}$ at $\qty{1}{mA}$, $\qty{0.73}{V}$ at $\qty{10}{mA}$ and $\qty{0.87}{V}$ at $\qty{100}{mA}$. In the reverse direction the current is at most $\qty{25}{nA}$ at $\qty{20}{V}$. The reverse voltage may reach $\qty{75}{V}$; at $\qty{100}{V}$ or more the diode breaks down and conducts backwards. The continuous forward current must stay below $\qty{300}{mA}$, and the power in the diode below $\qty{500}{mW}$.

Look at these numbers for a moment. Each step of the current by a factor of ten adds only about $\qty{0.12}{V}$ to the voltage. Between $\qty{0.1}{mA}$ and $\qty{100}{mA}$ the current grows a thousand times, and the voltage grows from $\qty{0.49}{V}$ to $\qty{0.87}{V}$. In the reverse direction a voltage of $\qty{20}{V}$ drives a current a million times smaller than the forward current at less than one volt. So the ratio of current to voltage, which for a resistor is fixed, here changes by many factors of ten. A diode does not obey Ohm's law, and it has no resistance in the sense of a resistor.

@fig:dio-curve draws the forward curve. On a scale up to $\qty{100}{mA}$ (a), the current seems to be zero up to about $\qty{0.65}{V}$ and then to shoot up. On a scale up to $\qty{1}{mA}$ (b), the same curve seems to start near $\qty{0.45}{V}$. Neither knee is a property of the diode. Where the curve seems to turn up depends on the scale you draw it on, because the curve is close to an exponential, and an exponential has no corner. This is why the next section draws it on a log scale.

## Three models

A circuit with a diode cannot be solved with Ohm's law. But most questions do not need the whole curve, and a simple model of the diode often gives the answer to a few percent. Chapter 1 did the same with the lamp: a part that does not obey Ohm's law can be replaced by a simpler rule over the range that matters. @fig:dio-models draws three rules for the diode, each over the true curve.

::: figure fig:dio-models {fig=e2-03-models width=1}
Three models of the 1N4148, each drawn over its curve from @fig:dio-curve, light. (a) The ideal diode: a closed switch for a forward current, an open switch for a reverse voltage. (b) The fixed drop: no current below $V_\mathrm{F} = \qty{0.7}{V}$, and any forward current at $V_\mathrm{F}$. (c) The drop with a resistance: a line through the points at $\qty{1}{mA}$ and $\qty{10}{mA}$, with the slope $1/r$ and $r = \qty{12}{Ω}$, that meets the axis at $V_0 = \qty{0.61}{V}$.
:::

The **ideal diode** is a switch (@fig:dio-models (a)). With a forward current it is a wire, $V_\mathrm{D} = 0$. With a reverse voltage it is an open circuit, $I_\mathrm{D} = 0$. This model is good when the other voltages in the circuit are tens of volts, so that a few tenths of a volt across the diode do not matter.

The **fixed drop** keeps the switch and adds a voltage (@fig:dio-models (b)). When the diode conducts its voltage is $V_\mathrm{F}$, the forward voltage, about $\qty{0.6}{V}$ to $\qty{0.7}{V}$ for a small silicon diode. When the voltage would be less than $V_\mathrm{F}$, the current is zero. This is the model that most engineers use first, and it is good to about $\qty{0.1}{V}$ over a wide range of currents.

The **drop with a resistance** replaces the curve by a straight line through two points of it (@fig:dio-models (c)): $V_\mathrm{D} = V_0 + I_\mathrm{D}r$ for $I_\mathrm{D} > 0$. Through the points at $\qty{1}{mA}$ and $\qty{10}{mA}$ it has $r = (\qty{0.73}{V} - \qty{0.62}{V})/\qty{9}{mA} = \qty{12}{Ω}$ and $V_0 = \qty{0.61}{V}$. Between the two points it is good to a few millivolts, and outside them it soon fails: at $\qty{100}{mA}$ it gives $\qty{1.8}{V}$ in place of $\qty{0.87}{V}$. So each model belongs to a range of currents, and the slope $r$ is not a resistance of the diode. It belongs to the two points that you chose.

::: example ex:dio-load-line (A diode on 5 V through 1 kΩ)
*Problem.* A 1N4148 is in series with a resistor of $\qty{1.0}{kΩ}$ across a source of $\qty{5.0}{V}$, forward biased. Find the current with each of the three models, and from the curve of the diode. Then do the same with a source of $\qty{1.5}{V}$ and a resistor of $\qty{100}{Ω}$.

*Solution.* The source and the resistor give the load line of @sec:ckt-parts-as-models, $V_\mathrm{D} = \qty{5.0}{V} - I_\mathrm{D} \times \qty{1.0}{kΩ}$. The ideal diode has $V_\mathrm{D} = 0$, so $I_\mathrm{D} = \qty{5.0}{V}/\qty{1.0}{kΩ} = \qty{5.0}{mA}$. The fixed drop of $\qty{0.7}{V}$ gives $I_\mathrm{D} = \qty{4.3}{V}/\qty{1.0}{kΩ} = \qty{4.30}{mA}$. The drop with a resistance gives $I_\mathrm{D} = (\qty{5.0}{V} - \qty{0.61}{V})/(\qty{1000}{Ω} + \qty{12}{Ω}) = \qty{4.34}{mA}$. The curve meets the load line at $\qty{0.69}{V}$ and $\qty{4.31}{mA}$ (@fig:dio-load-line). With $\qty{1.5}{V}$ and $\qty{100}{Ω}$ the same steps give $\qty{15}{mA}$, $\qty{8.0}{mA}$, $\qty{7.9}{mA}$ and, from the curve, $\qty{7.8}{mA}$ at $\qty{0.72}{V}$.

*Check.* With $\qty{5.0}{V}$ the ideal diode is 16 percent high, and the other two models are within 1 percent of the curve. With $\qty{1.5}{V}$ the drop is half of the source, and the ideal diode is nearly twice too high. The fixed drop is still within 3 percent, because the curve passes close to $\qty{0.7}{V}$ at these currents. The smaller the source, the more the drop matters.
:::

::: figure fig:dio-load-line {fig=e2-03-load-line width=0.8}
The load line of a source of $\qty{5.0}{V}$ with a resistor of $\qty{1.0}{kΩ}$, and the curve of the 1N4148. They cross at the operating point, $\qty{0.69}{V}$ and $\qty{4.31}{mA}$. The vertical line at $V_\mathrm{D} = 0$ is the ideal diode, which meets the load line at $\qty{5.0}{mA}$; the one at $\qty{0.7}{V}$ is the fixed drop.
:::

The example gives the rule for choosing a model. Compare the drop of the diode with the other voltages of its loop. When they are ten times larger or more, the ideal diode is often enough, and the fixed drop is good to about 1 percent. When they are only a few times larger, use the fixed drop with care, or the load line with the true curve.

## Inside the diode

Why does a piece of silicon pass current one way only? A full answer needs the energy bands of a solid, and C5 gives it. Here is the picture in words, enough to read the rest of this chapter (@fig:dio-junction).

::: figure fig:dio-junction {fig=e2-03-junction width=1}
A pn junction, not to scale. (a) With no voltage: on the p side, holes, drawn as open circles; on the n side, free electrons, drawn as dots. Between them lies a thin depletion region with no free carriers, where the fixed charges of the dopant atoms, negative on the p side and positive on the n side, make an electric field. (b) Forward bias: the depletion region is thinner, the barrier is lower, and carriers cross. (c) Reverse bias: the region is wider, the barrier is higher, and almost no carriers cross.
:::

Pure silicon has very few free charge carriers. Add a trace of phosphorus, often less than one atom in a million, and each phosphorus atom gives a free electron: the silicon becomes **n-type**. Add boron instead, and each boron atom takes an electron from its neighbours and leaves a missing electron, a hole, that moves like a positive charge, as in E1: the silicon becomes **p-type**. A diode is one crystal of silicon, p-type at one end and n-type at the other. The meeting place is the **pn junction**.

At the junction, electrons from the n side spread into the p side and fill holes there, and holes spread the other way. This leaves a thin layer, less than a micrometre thick, with no free carriers, called the **depletion region**. The fixed charges of the dopant atoms stay behind in it: negative on the p side, positive on the n side. Their field pushes electrons back to the n side and holes back to the p side. In equilibrium the field stops the spreading, and a carrier needs an energy of about $\qty{0.7}{eV}$ to climb the barrier of potential across the junction.

A forward voltage lowers the barrier. The carriers have a spread of energies, set by the temperature, and only the few at the top of the spread can climb. Each small drop of the barrier lets many more of them over. That is why the current grows so fast with the voltage, and the next section makes it exact. A reverse voltage raises the barrier, and the depletion region grows wider. Almost no carrier can climb it now, and only the few carriers that the heat makes inside the junction cross. They give the small reverse current, a few nanoamperes in a 1N4148. At a large enough reverse voltage the field in the junction speeds the carriers up so much that each one knocks out more, and the current grows at once. This is the breakdown of the data sheet, and the second half of the chapter uses it on purpose.

::: check chk:dio-one-way
1. In @fig:dio-valve (b), the lamp is rated $\qty{3.8}{V}$. With the fixed drop of $\qty{0.7}{V}$, what voltage does the lamp get from the battery of $\qty{4.5}{V}$?
2. A 1N4148 carries $\qty{10}{mA}$. Use the data sheet values to find the ratio $V_\mathrm{D}/I_\mathrm{D}$. Does the same ratio hold at $\qty{1}{mA}$?
3. A diode in series with a resistor of $\qty{470}{Ω}$ is put across a source of $\qty{9.0}{V}$, reverse biased. What voltage does the diode have, and what current flows, if the reverse current is $\qty{25}{nA}$?
4. Which model would you use for a diode on a source of $\qty{24}{V}$ through $\qty{2.2}{kΩ}$? Which for a diode on a cell of $\qty{1.5}{V}$?
:::

---
title: Misconceptions
---

Six wrong ideas about sources, meters and equivalents are common. Each one below comes with the evidence against it.

::: misconception mis:ckt-fixed-current (A battery gives a fixed current)
A battery gives a nearly fixed voltage, and the load sets the current. The battery of the opening gives $\qty{9.4}{mA}$ to a load of $\qty{1.0}{kΩ}$ and $\qty{184}{mA}$ to a load of $\qty{47}{Ω}$, twenty times more, while its voltage falls by less than 8 % (@lab:ckt-battery-thevenin). The source that gives a fixed current is the ideal current source of @sec:ckt-parts-as-models. The real sources close to it, as a photodiode, have a large resistance in parallel, not a small one in series (@sec:ckt-norton).
:::

::: misconception mis:ckt-fixed-voltage (A battery gives a fixed voltage)
The voltage of a battery falls as its current grows, on the line $V = \mathcal{E} - Ir$. A new 9 V battery reads $\qty{9.40}{V}$ open and $\qty{8.66}{V}$ with $\qty{47}{Ω}$ (@fig:ckt-opening), and an old one falls further, because its $r$ is larger. Even $\mathcal{E}$ and $r$ are not fixed: in the lab they changed after ten minutes on a load of $\qty{220}{Ω}$ (@lab:ckt-battery-thevenin). "A 9 V battery" names a type, not a voltage.
:::

::: misconception mis:ckt-meter-no-current (A voltmeter takes no current)
A digital voltmeter is a resistor of about $\qty{10}{MΩ}$, so it takes $\qty{1}{\mu A}$ for each $\qty{10}{V}$ that it reads. On a battery this current is far too small to matter. On a divider of two resistors of $\qty{1.0}{MΩ}$ it lowers the voltage that it reads by 5 % (@ex:ckt-meter-divider). On a divider of two resistors of $\qty{100}{MΩ}$ it reads a sixth of the true voltage (@fig:ckt-meter-loading). Whether a meter takes "no current" depends on what it reads, through the ratio $R_\mathrm{Th}/R_\mathrm{in}$ (@sec:ckt-multimeter).
:::

::: misconception mis:ckt-rth-wires (The Thévenin resistance is the resistance of the wires)
The Thévenin resistance is the slope of the line of a source, and it comes from every resistor inside, not from the leads. The divider of E1 has $R_\mathrm{Th} = \qty{5.0}{kΩ}$, set by its two resistors of $\qty{10}{kΩ}$ in parallel; its wires add a few hundredths of an ohm (@ex:ckt-divider-thevenin). The $r$ of a battery comes from its chemistry and the paths of the ions in it, and it grows as the battery is used (@lab:ckt-battery-thevenin). Wires matter only when the rest of the resistance is a fraction of an ohm, as in the four-wire reading of @sec:ckt-multimeter.
:::

::: misconception mis:ckt-thevenin-nonlinear (A box with a lamp or a diode inside also has a Thévenin equivalent)
The proof of @der:ckt-thevenin needs a linear inside: each source adds its part to the voltage, and the part that the current of the load adds is proportional to that current. A lamp or a diode inside the box breaks this, and the reading of the box against its current is a curve, not a line. Two loads then fix a line through two points of the curve, and a third load does not lie on it. What is allowed is a lamp or a diode outside the box, as the load: the box is still linear, and its load line finds the operating point (@sec:ckt-parts-as-models). Near one operating point a curve can be replaced by its tangent, and Chapter 3 does this for the diode, but that equivalent holds only for small changes.
:::

::: misconception mis:ckt-max-power-efficiency (The load that takes the most power is the most efficient)
A load equal to $R_\mathrm{Th}$ takes the most power, and at that load the equivalent loses as much in $R_\mathrm{Th}$ as it gives to the load (@sec:ckt-thevenin). The model of the battery of the opening gives $\qty{5.5}{W}$ to a load of $\qty{4.0}{Ω}$, and turns $\qty{5.5}{W}$ more into heat inside. With $\qty{100}{Ω}$ it gives only $\qty{0.82}{W}$, but 96 % of the energy reaches the load and the battery lasts many times longer. Sources of energy are built for a load much larger than their resistance; the match is for weak signals, where the power is so small that losing half of it inside does not matter (@fig:ckt-power).
:::

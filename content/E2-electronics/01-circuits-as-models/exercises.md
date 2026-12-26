---
title: Exercises
---

The exercises follow the sections of the chapter, from parts as models to the lab.

## Parts as models

::: exercise exr:ckt-wire-model {level=1 kind=computation}
A copper wire is $\qty{1.0}{m}$ long with a cross-section of $\qty{0.25}{mm^2}$. Copper has the resistivity $\qty{1.68e-8}{Ω m}$. (a) Find the resistance of the wire. (b) The wire joins a source to a load of $\qty{10}{Ω}$, and then to a load of $\qty{0.50}{Ω}$. By what fraction does the wire lower the current in each case, compared with a perfect wire? When is the model "a wire has no resistance" good enough?
:::

::: exercise exr:ckt-lamp-six-volts {level=2 kind=computation}
Use the model of the lamp of @ex:ckt-lamp, $I = \qty{0.30}{A} \times (V/\qty{6.0}{V})^{0.6}$. (a) The lamp is joined to a source of $\qty{6.0}{V}$ through $\qty{10}{Ω}$. Find the operating point to two digits, by trying points on the load line or by a plot. (b) What is the resistance of the lamp there? (c) What source, in series with $\qty{20}{Ω}$, lights the lamp at its rated point?
:::

::: exercise exr:ckt-battery-hours {level=1 kind=context}
A small device takes a steady current from an Energizer 522. Use the charges read from its data sheet in @fig:ckt-capacity. (a) How long does the battery run at $\qty{25}{mA}$, and at $\qty{10}{mA}$? (b) A friend takes the time at $\qty{50}{mA}$ and scales it by five to get the time at $\qty{10}{mA}$. What does she get, and why is it wrong?
:::

## Node voltages

::: exercise exr:ckt-two-node {level=2 kind=computation}
In @fig:ckt-exr-network a source of $\qty{9.0}{V}$ feeds node 1 through $\qty{1.0}{kΩ}$. Node 1 has $\qty{2.0}{kΩ}$ to the reference node and $\qty{1.0}{kΩ}$ to node 2. Node 2 has $\qty{1.0}{kΩ}$ to the reference node, and an ideal current source pushes $\qty{1.0}{mA}$ into it. (a) Write the conductance matrix and the list of source currents, in millisiemens and milliamperes. (b) Find the two node voltages. (c) Check the answer by superposition: find the node voltages with each source acting by itself, and add.
:::

::: figure fig:ckt-exr-network {fig=e2-01-exr-network width=0.9}
The network of @exr:ckt-two-node: a source of $\qty{9.0}{V}$ and a current source of $\qty{1.0}{mA}$, with two unknown nodes, 1 and 2, above the reference node.
:::

::: exercise exr:ckt-bridge-balance {level=1 kind=computation}
A bridge has $R_1 = \qty{1.0}{kΩ}$, $R_2 = \qty{2.2}{kΩ}$ and $R_3 = \qty{470}{Ω}$, labelled as in @fig:ckt-bridge. (a) What value of $R_4$ balances it? (b) With $R_4 = \qty{1.00}{kΩ}$ instead, and a source of $\qty{5.0}{V}$, what does a meter that takes no current read, and which output is the higher?
:::

## Thévenin's equivalent

::: exercise exr:ckt-thevenin-network {level=2 kind=computation}
Find the Thévenin equivalent of the network of @fig:ckt-exr-network between node 2 and the reference node. Find $R_\mathrm{Th}$ in two ways: with the sources set to zero, and from $V_\mathrm{oc}$ and $I_\mathrm{sc}$. What voltage does node 2 have when a load of $\qty{1.0}{kΩ}$ is joined from it to the reference node?
:::

::: exercise exr:ckt-charger {level=2 kind=context}
A phone charger reads $\qty{5.15}{V}$ with no load and $\qty{4.95}{V}$ while it gives $\qty{1.0}{A}$. (a) Model it by a Thévenin equivalent. (b) What current does the model give for a short circuit? (c) A real charger of this kind limits its current to about $\qty{2}{A}$. What does that say about the range of the model?
:::

::: exercise exr:ckt-box-loads {level=1 kind=computation}
Use the box of @ex:ckt-box. (a) What load gives $\qty{3.0}{V}$? (b) What does the box read with a load of $\qty{470}{Ω}$? (c) What current flows in a wire across the box?
:::

## Norton and source transformations

::: exercise exr:ckt-norton-source {level=1 kind=computation}
A source has the Norton equivalent $I_\mathrm{N} = \qty{5.0}{mA}$ and $R_\mathrm{N} = \qty{2.0}{kΩ}$. (a) Find its Thévenin equivalent. (b) Find its voltage on a load of $\qty{3.0}{kΩ}$. (c) Find the current in a load of $\qty{500}{Ω}$, from the Norton form directly.
:::

::: exercise exr:ckt-transform-ladder {level=2 kind=computation}
In @fig:ckt-exr-transform a source of $\qty{10}{V}$ behind $\qty{2.0}{kΩ}$ feeds node $a$, which has $\qty{2.0}{kΩ}$ to the reference node. A resistor of $\qty{1.0}{kΩ}$ joins node $a$ to node $b$. At node $b$ an ideal current source pushes $\qty{1.0}{mA}$ in, and $\qty{2.0}{kΩ}$ goes to the reference node. (a) Find the Thévenin equivalent between node $b$ and the reference node by source transformations only. (b) Check $V_b$ with no load by the node method. (c) What is $V_b$ with a load of $\qty{1.0}{kΩ}$?
:::

::: figure fig:ckt-exr-transform {fig=e2-01-exr-transform width=0.9}
The ladder of @exr:ckt-transform-ladder: a source of $\qty{10}{V}$ behind $\qty{2.0}{kΩ}$, and two nodes $a$ and $b$ joined by $\qty{1.0}{kΩ}$. Each node has a resistor of $\qty{2.0}{kΩ}$ to the reference node. A current source of $\qty{1.0}{mA}$ feeds node $b$.
:::

::: exercise exr:ckt-photodiode {level=2 kind=context}
A photodiode in the light, with a voltage across it in the reverse direction, is modelled as a current source of $\qty{50}{\mu A}$ beside $\qty{100}{MΩ}$. In @fig:ckt-exr-sensor it is in series with a source of $\qty{5.0}{V}$ and a resistor $R$, and the voltage across $R$ is the signal. (a) Find the signal for $R = \qty{10}{kΩ}$. By how much does the resistance of $\qty{100}{MΩ}$ change it? (b) What does the model give for $R = \qty{1.0}{MΩ}$? Why can that not be right, and up to what $R$ does the model hold? (c) A multimeter of $\qty{10}{MΩ}$ reads the signal across $R = \qty{47}{kΩ}$. What does it read, and by what percent is the reading low?
:::

::: figure fig:ckt-exr-sensor {fig=e2-01-exr-sensor width=0.9}
The light sensor of @exr:ckt-photodiode. (a) A photodiode in series with a source of $\qty{5.0}{V}$ and a resistor $R$, with the cathode of the diode towards the positive terminal. (b) The model while the diode has a reverse voltage: the diode becomes a current source of $\qty{50}{\mu A}$ beside $\qty{100}{MΩ}$, still in series with the source and $R$. The signal is the voltage across $R$.
:::

## The multimeter

::: exercise exr:ckt-meter-series {level=2 kind=computation}
A meter with $R_\mathrm{in} = \qty{10.0}{MΩ}$ reads $\qty{4.762}{V}$ across two points of a circuit. With a resistor of $\qty{10.0}{MΩ}$ in series with the meter, it reads $\qty{2.439}{V}$. Find the Thévenin equivalent of the circuit between the two points, and the voltage there with no meter.
:::

::: exercise exr:ckt-meter-choice {level=1 kind=computation}
A sensor has $V_\mathrm{Th} = \qty{2.00}{V}$ and $R_\mathrm{Th} = \qty{2.0}{MΩ}$. (a) What does a multimeter of $\qty{10}{MΩ}$ read across it? (b) What does an oscilloscope with an input of $\qty{1.0}{MΩ}$ show? (c) What input resistance reads it to within 1 %?
:::

::: exercise exr:ckt-ammeter {level=2 kind=computation}
In @fig:ckt-exr-ammeter three cells in series, with $\mathcal{E} = \qty{4.5}{V}$ and $r = \qty{0.60}{Ω}$ in all, drive a resistor of $\qty{22}{Ω}$. An ammeter with $R_\mathrm{in} = \qty{1.0}{Ω}$ is put in series. (a) Find the current without the meter. (b) Find the reading and the burden voltage. (c) Correct the reading for the meter. (d) A voltmeter of $\qty{10}{MΩ}$ across the resistor, with no ammeter, reads $\qty{4.38}{V}$. What current does it give, and why is this the better way here?
:::

::: figure fig:ckt-exr-ammeter {fig=e2-01-exr-ammeter width=0.9}
The circuit of @exr:ckt-ammeter. (a) Three cells, $\mathcal{E} = \qty{4.5}{V}$ and $r = \qty{0.60}{Ω}$, drive $\qty{22}{Ω}$ through an ammeter with $R_\mathrm{in} = \qty{1.0}{Ω}$. (b) The same circuit with no ammeter, and a voltmeter across the resistor.
:::

::: exercise exr:ckt-accuracy {level=1 kind=computation}
A meter has the accuracy $\pm(0.5\,\% + 2 \text{ counts})$ on DC volts, with the ranges $\qty{600.0}{mV}$, $\qty{6.000}{V}$ and $\qty{60.00}{V}$. (a) Give the uncertainty of a reading of $\qty{9.36}{V}$ on the range of $\qty{60.00}{V}$. (b) A voltage of about $\qty{0.152}{V}$ can be read on the range of $\qty{6.000}{V}$ or of $\qty{600.0}{mV}$. Give the uncertainty on each, in volts and in percent. Which range do you use?
:::

::: exercise exr:ckt-four-wire-leads {level=2 kind=context}
(a) The ohms range of a meter reads $\qty{0.3}{Ω}$ for the wire of @ex:ckt-four-wire, and $\qty{0.2}{Ω}$ with its probes touched together. On the range of $\qty{600.0}{Ω}$ it has the accuracy $\pm(0.9\,\% + 2)$. What can you say about the resistance of the wire? (b) In the four-wire set-up of @fig:ckt-four-wire, the clips of the two current wires have $\qty{0.5}{Ω}$ each. What changes, and does the result for $R_x$ change?
:::

::: exercise exr:ckt-square-wave {level=2 kind=context}
A pin of a microcontroller gives a square wave at $\qty{100}{Hz}$ that is $\qty{5.0}{V}$ for a quarter of each period and $\qty{0}{V}$ for the rest (@fig:ckt-exr-rms). (a) What does a meter read on DC volts? (b) What does a true-rms meter read on AC volts, which blocks the mean? (c) Find the rms of the whole wave, and the mean power in a resistor of $\qty{100}{Ω}$ joined to the pin. (d) What does a meter read on AC volts that measures the mean size of the changing part and multiplies it by $1.11$?
:::

::: figure fig:ckt-exr-rms {fig=e2-01-exr-rms width=0.9}
The wave of @exr:ckt-square-wave: $\qty{5.0}{V}$ for a quarter of each period of $\qty{10}{ms}$, and $\qty{0}{V}$ for the rest. The dashed line is its mean.
:::

## The lab

::: exercise exr:ckt-lab-two-points {level=1 kind=computation}
Use the sample record of @lab:ckt-battery-thevenin for the new battery. (a) Find $\mathcal{E}$ and $r$ from only the open reading and the reading with $\qty{47}{Ω}$. (b) Find $r$ from only the open reading and the reading with $\qty{1.0}{kΩ}$. A reading can be off by one step, $\qty{0.01}{V}$. How far off can each value of $r$ be? (c) What short-circuit current does the model give, and why must you not test it?
:::

::: exercise exr:ckt-lab-box-inside {level=2 kind=computation}
The box of the sample record of @lab:ckt-battery-thevenin holds a battery with $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{4.0}{Ω}$. A resistor of $\qty{1.0}{kΩ}$ joins its positive terminal to terminal $a$, and a resistor of $\qty{2.2}{kΩ}$ joins $a$ to terminal $b$, which is the negative terminal. (a) Find the Thévenin equivalent of the box on paper, and compare it with the one found from the two loads. (b) What does the box read with $\qty{47}{Ω}$? (c) The friend puts in an old battery with $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{20}{Ω}$. How much does the equivalent change?
:::

::: exercise exr:ckt-efficiency {level=1 kind=context}
Use the model of the battery of the opening, $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{4.0}{Ω}$. (a) Find the power in a load of $\qty{4.0}{Ω}$, and the fraction of the power of the battery that reaches it. (b) Do the same for a load of $\qty{100}{Ω}$. (c) For the same energy delivered to the load, which load uses up the battery faster, and by what factor?
:::

---
title: Exercises
---

These exercises are on the first three sections. The second part of the chapter adds the exercises on the Norton equivalent, the multimeter and the lab.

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
In @fig:ckt-exr-network a source of $\qty{9.0}{V}$ feeds node 1 through $\qty{1.0}{kΩ}$. Node 1 has $\qty{2.0}{kΩ}$ to the reference node and $\qty{1.0}{kΩ}$ to node 2. Node 2 has $\qty{1.0}{kΩ}$ to the reference node, and an ideal current source pushes $\qty{1.0}{mA}$ into it. (a) Write the conductance matrix and the list of source currents, in millisiemens and milliamperes. (b) Find the two node voltages. (c) Check the answer by superposition: find the node voltages with each source alone, and add.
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

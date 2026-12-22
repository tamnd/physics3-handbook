---
title: Circuits of resistors
---

Switch on a second lamp at home, and the first stays as bright as it was. But put two lamps one after the other across one cell, and both are dim. The same parts, joined in another way, carry other currents. A torch has one cell and one lamp. A car, a phone and a house have many sources and many loads, joined by wires into a network. In this section the wires have no resistance, each source is an emf with an internal resistance, and each load is a resistor. Two rules then give every current in the network. Gustav Kirchhoff stated them in 1845, when he was a student in Königsberg [@kirchhoff1845].

## The two rules of Kirchhoff

A *junction* is a point where three or more wires meet. A *branch* is a path between two junctions, and in a steady current the same current flows along all of a branch. A **loop** is any closed path in the network.

::: derivation der:cur-kirchhoff (The junction rule and the loop rule) {lean="none: physics3-lean does not state a network of resistors yet; it is asked for"}
*The junction rule.* Put a small closed surface round a junction. In a steady current no charge collects in it, so by @eq:cur-continuity the net current out of the surface is zero. The sum of the currents that enter a junction equals the sum of the currents that leave it:
$$ \sum_\text{in} I = \sum_\text{out} I . $$ {#eq:cur-junction}

*The loop rule.* Walk once round a loop and add the changes of the potential. The potential is a function of the point (Chapter 4), so the changes add to zero when you come back to the start. This holds while the magnetic field does not change; Chapter 10 shows what changes when it does. Across a source that you cross from its negative terminal to its positive terminal, the potential rises by $\mathcal{E}$, as in @sec:cur-emf. Across a resistor $R$ that you cross in the direction of its current $I$, it falls by $IR$, by @eq:cur-ohm. So round any loop
$$ \sum \mathcal{E} = \sum IR , $$ {#eq:cur-loop-rule}
where an emf counts as positive if the walk crosses it from $-$ to $+$, and a term $IR$ counts as positive if the walk goes in the direction of the current $I$.
:::

The **junction rule** is the conservation of charge. The **loop rule** is the conservation of energy: a unit of charge that goes round the loop gets the energy $\sum \mathcal{E}$ from the sources and gives the energy $\sum IR$ to the resistors. The loop rule of @der:cur-loop for one battery and one load is the simplest case. @fig:cur-kirchhoff shows the signs.

::: figure fig:cur-kirchhoff {fig=e1-06-kirchhoff width=1}
(a) The junction rule: the currents $I_1$ and $I_2$ enter the junction and $I_3$ leaves it, so $I_1 + I_2 = I_3$. (b) The signs of the loop rule. When the walk crosses a source from $-$ to $+$, the potential rises by $\mathcal{E}$; from $+$ to $-$ it falls by $\mathcal{E}$. When the walk crosses a resistor in the direction of the current, the potential falls by $IR$; against the current it rises by $IR$.
:::

You need not know the directions of the currents before you start. Give each branch a current with a direction of your choice. If the answer for a current is negative, the current flows the other way. The method is:

1. Draw the circuit, and give each branch a current with an arrow.
2. Write the junction rule for each junction except one. The last junction gives no new equation.
3. Write the loop rule for enough loops to have as many equations as currents. Each new loop must go through at least one branch that the other loops do not use.
4. Solve the linear equations.

## Resistors in series and in parallel

Two simple cases come up in almost every circuit (@fig:cur-series-parallel).

::: derivation der:cur-series-parallel (Resistors in series and in parallel) {lean="none: physics3-lean does not state the equivalent resistance yet; it is asked for"}
*In series.* The resistors $R_1$ and $R_2$ are joined end to end, with no junction between them. In a steady current the same current $I$ goes through both. The voltages add: $V = IR_1 + IR_2$. One resistor that takes the same current at the same voltage has the **equivalent resistance** $R_\text{eq} = V/I$:
$$ R_\text{eq} = R_1 + R_2 . $$ {#eq:cur-series}

*In parallel.* The resistors $R_1$ and $R_2$ are joined across the same two junctions. Each has the same voltage $V$, and the currents add, by the junction rule: $I = V/R_1 + V/R_2$. So
$$ \frac{1}{R_\text{eq}} = \frac{1}{R_1} + \frac{1}{R_2} , \qquad R_\text{eq} = \frac{R_1R_2}{R_1 + R_2} . $$ {#eq:cur-parallel}

For more resistors, the same steps give $R_\text{eq} = R_1 + R_2 + R_3 + \cdots$ in series and $1/R_\text{eq} = 1/R_1 + 1/R_2 + 1/R_3 + \cdots$ in parallel.
:::

::: figure fig:cur-series-parallel {fig=e1-06-series-parallel width=1}
(a) Two resistors in series carry the same current, and their voltages add: $R_\text{eq} = R_1 + R_2$. (b) Two resistors in parallel have the same voltage, and their currents add: $1/R_\text{eq} = 1/R_1 + 1/R_2$. Each pair takes the same current from the battery as the one resistor $R_\text{eq}$.
:::

These rules are the opposite of the rules for capacitors in @sec:cap-combinations. In series, $R_\text{eq}$ is larger than the largest resistor: a longer path is harder to go through, as in @eq:cur-wire-resistance. In parallel, $R_\text{eq}$ is smaller than the smallest resistor: each new path lets more current through. The lamps and the sockets in a house are in parallel. Each one has the full voltage of the mains, and you can switch off one without the others. Each new load takes more current from the supply, and a fuse or a circuit breaker opens the circuit when the total current is too large.

## The voltage divider

Two resistors in series across a source share its voltage in the ratio of their resistances. With the input voltage $V_\text{in}$ across both, the current is $V_\text{in}/(R_1 + R_2)$, and the voltage across $R_2$ is
$$ V_\text{out} = \frac{R_2}{R_1 + R_2}\,V_\text{in} . $$ {#eq:cur-divider}
This circuit is a **voltage divider**. A potentiometer, the knob of a volume control, is a divider whose contact slides along one resistor, so that $V_\text{out}$ goes from zero to $V_\text{in}$. But @eq:cur-divider holds only when no current leaves the divider at the output. A load $R_\text{L}$ across $R_2$ is in parallel with it, and it lowers the output (@fig:cur-divider).

::: figure fig:cur-divider {fig=e1-06-divider width=1}
(a) A voltage divider. The resistors $R_1$ and $R_2$ are in series across $V_\text{in}$, and the output $V_\text{out}$ is the voltage across $R_2$. A load $R_\text{L}$ can be joined to the output. (b) The output of the divider of @ex:cur-divider, with $V_\text{in} = \qty{9.0}{V}$ and $R_1 = R_2 = \qty{10}{kΩ}$, against the load. With no load it is $\qty{4.5}{V}$. It falls to $\qty{3.0}{V}$ with a load of $\qty{10}{kΩ}$, and it is within 1 % of $\qty{4.5}{V}$ only for a load above about $\qty{500}{kΩ}$.
:::

::: example ex:cur-divider (A divider for a microcontroller)
The analog input of a microcontroller board reads voltages from $\qty{0}{V}$ to $\qty{5}{V}$. To read the voltage of a $\qty{9}{V}$ battery, a divider of $R_1 = R_2 = \qty{10}{kΩ}$ is put across the battery, and the input is joined to the output. Take $V_\text{in} = \qty{9.0}{V}$. (a) Find the output with no load. (b) The input of the board takes almost no current; its resistance is about $\qty{100}{MΩ}$. What does it read? (c) A student joins a small motor of $\qty{10}{kΩ}$ to the output in place of the board. What is the voltage now?

(a) By @eq:cur-divider, $V_\text{out} = \qty{9.0}{V} \times \qty{10}{kΩ}/\qty{20}{kΩ} = \qty{4.5}{V}$.

(b) The input is in parallel with $R_2$. By @eq:cur-parallel, $\qty{10}{kΩ}$ and $\qty{100}{MΩ}$ give $\qty{9.999}{kΩ}$, so the output falls by less than $\qty{1}{mV}$. The board reads $\qty{4.5}{V}$, and the program multiplies it by 2 to get the battery voltage.

(c) Now $R_2$ and the motor in parallel give $\qty{5.0}{kΩ}$, and $V_\text{out} = \qty{9.0}{V} \times \qty{5.0}{kΩ}/\qty{15}{kΩ} = \qty{3.0}{V}$. A divider is a good source of a voltage for a load of large resistance, and a bad one for a load that takes a current. The current in the divider also runs the battery down all the time: here $\qty{9.0}{V}/\qty{20}{kΩ} = \qty{0.45}{mA}$.
:::

## Meters

A multimeter measures a current, a voltage and a resistance. Each measurement adds the meter to the circuit, and so it changes the circuit a little (@fig:cur-meters).

- An **ammeter** measures the current in a branch. You open the branch and put the meter in series, so that the current goes through it. A good ammeter has a small resistance, so that it changes the current little. A multimeter on its range of $\qty{10}{A}$ has about $\qty{0.01}{Ω}$ to $\qty{0.1}{Ω}$.
- A **voltmeter** measures the potential difference between two points. You touch the probes to the two points, so that the meter is in parallel with the part between them. A good voltmeter has a large resistance, so that it takes little current. A digital multimeter on its volt ranges has about $\qty{10}{MΩ}$.
- On its Ω range a multimeter drives a small known current through a part and measures the voltage. The part must not be in a circuit with a source.

::: figure fig:cur-meters {fig=e1-06-meters width=1}
How to join the meters. The ammeter $\mathrm{A}$ goes in series with the resistor $R_1$, so that the current of $R_1$ goes through it. The voltmeter $\mathrm{V}$ goes in parallel with $R_2$, across its two ends. An ammeter joined in parallel would be a short circuit across the part, and a large current would flow through it.
:::

::: example ex:cur-voltmeter-load (A voltmeter that loads the circuit)
Two resistors of $\qty{1.0}{MΩ}$ are in series across a source of $\qty{10.0}{V}$. A voltmeter of $\qty{10}{MΩ}$ is joined across one of them. What does it read?

Without the meter, each resistor has $\qty{5.0}{V}$. The meter is in parallel with one resistor, and the pair has $R_\text{eq} = (\qty{1.0}{MΩ} \times \qty{10}{MΩ})/\qty{11}{MΩ} = \qty{0.91}{MΩ}$. By @eq:cur-divider the meter reads $\qty{10.0}{V} \times 0.91/1.91 = \qty{4.76}{V}$, about 5 % low. With resistors of $\qty{1}{kΩ}$ the error would be only $0.005\,\%$. A voltmeter gives a good reading when its resistance is much larger than the resistances of the circuit.
:::

## A network with two sources

Many networks cannot be cut into parts in series and in parallel. Two sources in different branches are the simplest example, and Kirchhoff's rules solve them.

::: figure fig:cur-two-loop {fig=e1-06-two-loop width=1}
The network of @ex:cur-two-loop. A source $\mathcal{E}_1 = \qty{12}{V}$ with $R_1 = \qty{2.0}{Ω}$, a source $\mathcal{E}_2 = \qty{6.0}{V}$ with $R_2 = \qty{3.0}{Ω}$, and a load $R_3 = \qty{6.0}{Ω}$ are joined between the junctions $a$ and $b$. The arrows give the directions chosen for the currents. The answer for $I_2$ is negative: the current in the right branch goes down, and the source $\mathcal{E}_2$ is charged.
:::

::: example ex:cur-two-loop (Two sources and a load)
In @fig:cur-two-loop, find the three currents, and the power of each part.

Take $I_1$ up through the left branch, $I_2$ up through the right branch and $I_3$ down through $R_3$. The junction $a$ gives $I_1 + I_2 = I_3$. The left loop, walked from $b$ up through $\mathcal{E}_1$ and down through $R_3$, gives $\qty{12}{V} = I_1 \times \qty{2.0}{Ω} + I_3 \times \qty{6.0}{Ω}$. The right loop, walked from $b$ up through $\mathcal{E}_2$ and down through $R_3$, gives $\qty{6.0}{V} = I_2 \times \qty{3.0}{Ω} + I_3 \times \qty{6.0}{Ω}$.

A short way to solve: call $V$ the potential of $a$ above $b$, so $V = I_3R_3$. Then $I_1 = (\mathcal{E}_1 - V)/R_1$ and $I_2 = (\mathcal{E}_2 - V)/R_2$, and the junction rule gives
$$ \frac{\mathcal{E}_1 - V}{R_1} + \frac{\mathcal{E}_2 - V}{R_2} = \frac{V}{R_3} . $$
With the numbers, $(\qty{12}{V} - V)/\qty{2.0}{Ω} + (\qty{6.0}{V} - V)/\qty{3.0}{Ω} = V/\qty{6.0}{Ω}$. Multiply by $\qty{6.0}{Ω}$: $\qty{36}{V} - 3V + \qty{12}{V} - 2V = V$, so $V = \qty{8.0}{V}$. Then $I_1 = \qty{4.0}{V}/\qty{2.0}{Ω} = \qty{2.0}{A}$, $I_2 = \qty{-2.0}{V}/\qty{3.0}{Ω} = \qty{-0.67}{A}$, and $I_3 = \qty{8.0}{V}/\qty{6.0}{Ω} = \qty{1.33}{A}$. The junction rule checks: $2.0 - 0.67 = 1.33$.

The current $I_2$ is negative, so $\qty{0.67}{A}$ goes down through the right branch, into the positive terminal of $\mathcal{E}_2$. The source $\mathcal{E}_1$ gives the power $\mathcal{E}_1I_1 = \qty{24}{W}$. The source $\mathcal{E}_2$ takes $\qty{6.0}{V} \times \qty{0.67}{A} = \qty{4.0}{W}$: if it is a battery that can be charged, this power goes into its chemical energy. The resistors take $I_1^2R_1 = \qty{8.0}{W}$, $I_2^2R_2 = \qty{1.3}{W}$ and $I_3^2R_3 = \qty{10.7}{W}$. The total, $\qty{4.0}{W} + \qty{8.0}{W} + \qty{1.3}{W} + \qty{10.7}{W} = \qty{24}{W}$, is the power of $\mathcal{E}_1$, as the conservation of energy needs. A car works in this way: when the engine runs, its generator charges the battery and feeds the lamps at the same time.
:::

::: remark rem:cur-unique (One answer only)
Do the rules always give one answer? For any network of sources and resistors in which each branch has a resistance $R > 0$, they do. The equations are linear, and they have exactly one solution. Suppose that two sets of currents both obey the rules. Their difference obeys the junction rule and the loop rule with all emfs set to zero. The total power $\sum I^2R$ in the resistors is then the power of the sources, which is zero, so every difference current is zero. Kirchhoff proved this in 1847, with a count of the independent loops that is now a start of graph theory [@kirchhoff1847].
:::

::: check chk:cur-circuits
1. Resistors of $\qty{3.0}{Ω}$ and $\qty{6.0}{Ω}$ are in parallel. This pair is in series with a resistor of $\qty{4.0}{Ω}$. Find the equivalent resistance.
2. A divider has $R_1 = \qty{4.7}{kΩ}$ and $R_2 = \qty{2.2}{kΩ}$ across $\qty{12}{V}$. Find the output with no load.
3. You join an ammeter of $\qty{0.05}{Ω}$ across a $\qty{12}{V}$ car battery by mistake, in parallel and not in series. Use the internal resistance of $\qty{0.02}{Ω}$ for the battery. What current flows, and what happens to the meter?
:::

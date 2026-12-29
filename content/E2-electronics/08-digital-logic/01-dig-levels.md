---
title: Ones and zeros
---

A microphone gives a voltage that can take any value in a range, and every small change in it carries meaning. A digital circuit throws that freedom away. It reads each voltage as one of two values, 1 or 0, and nothing in between. This section asks why that helps, and how a chip decides which value a voltage has.

## Why two levels

Copy a tape of music onto a second tape, and that copy onto a third. Each copy adds a little noise and a little distortion, and after ten copies the music is hard to hear. An analog signal has no way to tell the noise from the signal, so each stage keeps both.

Now let each stage decide. If the voltage is above some value, the stage sends out a full high level; below it, a full low level. A small noise on the input then leaves the output as it was. The stage has restored the signal, and the noise is gone. A chain of a thousand such stages passes the message unharmed, as long as the noise at each stage stays below the margin.

The price is the loss of all values between. A digital signal carries one bit, a choice between two values, on each wire at each moment. To carry a number from 0 to 255 it needs eight bits, on eight wires or one after another on one wire. That is the trade of digital electronics: more wires or more time, in return for signals that noise does not harm.

Most circuits use positive logic: a high voltage stands for 1, and a low voltage for 0. The chapter uses it throughout.

## The levels of a logic family

The chips of this chapter belong to the 74HC family. The 74HC04 holds six inverters in one case of 14 pins: each output is high when its input is low, and low when its input is high. The other chips of the family share its levels, and they work from a supply $V_\mathrm{CC}$ between $\qty{2}{V}$ and $\qty{6}{V}$. This volume runs them from the $\qty{5}{V}$ of a USB port.

A chip cannot promise to read every voltage as a 1 or a 0. Its inputs vary from one chip to the next and with temperature. So the data sheet gives four limits instead of one threshold [@ti2021sn74hc04].

::: definition def:dig-logic-level (Logic levels)
The **logic levels** of a family are the ranges of voltage that it treats as 1 and as 0. An input reads any voltage above $V_\mathrm{IH}$ as 1, and any voltage below $V_\mathrm{IL}$ as 0. An output that gives a 1 stays above $V_\mathrm{OH}$, and an output that gives a 0 stays below $V_\mathrm{OL}$, for loads up to a stated current.
:::

Between $V_\mathrm{IL}$ and $V_\mathrm{IH}$ lies a band where the data sheet promises nothing. A given chip switches somewhere in that band, but the next chip may switch elsewhere. A good design keeps every input out of it, except for the short moment of a change.

For the 74HC04 at $V_\mathrm{CC} = \qty{4.5}{V}$ and $\qty{25}{°C}$, the data sheet gives $V_\mathrm{IH} = \qty{3.15}{V}$ and $V_\mathrm{IL} = \qty{1.35}{V}$. With a load of $\qty{20}{\mu A}$, an output gives at least $\qty{4.4}{V}$ for a 1 and at most $\qty{0.1}{V}$ for a 0. With a load of $\qty{4}{mA}$, the limits are $\qty{3.98}{V}$ and $\qty{0.26}{V}$. An input of the family takes less than $\qty{1}{\mu A}$, so an output that drives only other inputs works at the first pair of limits.

::: figure fig:dig-levels {fig=e2-08-levels width=1}
The logic levels of the 74HC family at $V_\mathrm{CC} = \qty{4.5}{V}$, from the data sheet [@ti2021sn74hc04]. Left: the output of one gate stays in the dark bands, above $V_\mathrm{OH} = \qty{4.4}{V}$ for a 1 and below $V_\mathrm{OL} = \qty{0.1}{V}$ for a 0, with a load of $\qty{20}{\mu A}$. Right: the input of the next gate reads anything above $V_\mathrm{IH} = \qty{3.15}{V}$ as 1 and anything below $V_\mathrm{IL} = \qty{1.35}{V}$ as 0. The arrows are the margins of noise, $\qty{1.25}{V}$ each. In the grey band between $V_\mathrm{IL}$ and $V_\mathrm{IH}$ the data sheet promises nothing.
:::

@fig:dig-levels puts the two sets of limits side by side. The output of a gate lands well inside the bands that the next input needs. The gap between them is room for noise.

::: definition def:dig-noise-margin (Noise margin)
The **noise margin** of a logic family is the largest noise that can add to a signal between an output and the next input without a wrong reading. For a high level it is $\mathit{NM}_\mathrm{H} = V_\mathrm{OH} - V_\mathrm{IH}$, and for a low level $\mathit{NM}_\mathrm{L} = V_\mathrm{IL} - V_\mathrm{OL}$.
:::

::: example ex:dig-margin (The noise margin of 74HC at 5 V)
*Problem.* A 74HC04 on $\qty{5.0}{V}$ drives the inputs of other 74HC gates. Find the two noise margins. Find them again for a supply of $\qty{4.5}{V}$ and an output that also drives an LED with $\qty{4}{mA}$.

*Solution.* The data sheet gives its limits at $\qty{2}{V}$, $\qty{4.5}{V}$ and $\qty{6}{V}$. At $\qty{4.5}{V}$ and at $\qty{6}{V}$ the input limits are $0.7\,V_\mathrm{CC}$ and $0.3\,V_\mathrm{CC}$, and a lightly loaded output stays within $\qty{0.1}{V}$ of either supply. At $\qty{5.0}{V}$ that gives $V_\mathrm{IH} = \qty{3.5}{V}$, $V_\mathrm{IL} = \qty{1.5}{V}$, $V_\mathrm{OH} = \qty{4.9}{V}$ and $V_\mathrm{OL} = \qty{0.1}{V}$. So
$$ \mathit{NM}_\mathrm{H} = \qty{4.9}{V} - \qty{3.5}{V} = \qty{1.4}{V}, \qquad \mathit{NM}_\mathrm{L} = \qty{1.5}{V} - \qty{0.1}{V} = \qty{1.4}{V} . $$
At $\qty{4.5}{V}$ with $\qty{4}{mA}$, the table gives $V_\mathrm{OH} = \qty{3.98}{V}$ and $V_\mathrm{OL} = \qty{0.26}{V}$. Then $\mathit{NM}_\mathrm{H} = \qty{3.98}{V} - \qty{3.15}{V} = \qty{0.83}{V}$ and $\mathit{NM}_\mathrm{L} = \qty{1.35}{V} - \qty{0.26}{V} = \qty{1.09}{V}$.

*Check.* Without a load each margin is 28 % of the supply. The current of the LED pulls the output away from the supply through the resistance of the output transistors, so the margins shrink, the high one most. A noise of a few hundred millivolts still leaves a 0 a 0.
:::

How large is the noise that the margins must face? The Johnson noise of Chapter 7 is microvolts, far too small to matter. The danger comes from the circuit itself. When many outputs switch at once, their currents through the ground wire lift the ground of the chip by a few hundred millivolts for a few nanoseconds. A long wire picks up the edges of its neighbour. Margins of $\qty{1}{V}$ cover these, with room to spare.

## A transistor as a gate

How does a chip make the levels? The switch of @sec:trn-mosfet is already an inverter. @fig:dig-inverters (a) joins a 2N7000 to the supply through a resistor of $\qty{10}{kΩ}$. A high gate turns the MOSFET on, and the output falls near zero. A low gate turns it off, and the resistor pulls the output up to $\qty{5}{V}$.

::: figure fig:dig-inverters {fig=e2-08-inverters width=1}
Two inverters. (a) An n-channel MOSFET with a resistor of $\qty{10}{kΩ}$ from the supply of $\qty{5}{V}$. A high input turns it on and pulls the output low, and then $\qty{0.5}{mA}$ flows for as long as the output stays low. (b) A CMOS inverter: a p-channel MOSFET from the supply and an n-channel MOSFET to the ground, with their gates joined. A high input turns the lower one on and the upper one off; a low input does the reverse. One of the two is always off, so no current flows from the supply to the ground while the input rests.
:::

This simple gate has two faults. When its output is low, $\qty{5}{V}/\qty{10}{kΩ} = \qty{0.5}{mA}$ flows through the resistor, $\qty{2.5}{mW}$ for each gate. A chip of a million gates would burn $\qty{2.5}{kW}$. The rise is slow, too. The resistor must charge the capacitance of the wire and the inputs it drives, say $\qty{15}{pF}$. The time constant is $\qty{10}{kΩ} \times \qty{15}{pF} = \qty{150}{ns}$, and the output needs $\qty{180}{ns}$ to pass $V_\mathrm{IH}$. The MOSFET pulls the output down in a few nanoseconds, so the edges are lopsided. A smaller resistor speeds the rise, but it wastes more power.

The cure is to replace the resistor by a second switch that works the other way round. A p-channel MOSFET turns on when its gate is low with respect to its source, which sits at the supply. @fig:dig-inverters (b) stacks one above an n-channel MOSFET, with the two gates joined. A high input turns the lower one on and the upper one off, and the output is low. A low input does the reverse. In either state one transistor is off, so no current flows from the supply to the ground. This pair is the CMOS inverter, for complementary metal-oxide-semiconductor. The HC in 74HC stands for high-speed CMOS.

The data sheet shows the gain. All six inverters of a resting 74HC04 together take at most $\qty{2}{\mu A}$ from a supply of $\qty{6}{V}$, about $\qty{12}{\mu W}$. A CMOS gate takes current only while it switches: it charges the capacitance of its load, and for a moment both transistors conduct.

## The transfer curve

::: figure fig:dig-transfer {fig=e2-08-transfer width=1}
A model of the CMOS inverter on $\qty{5}{V}$, two MOSFETs with thresholds of $\qty{0.7}{V}$ and equal strengths. (a) The output against the input. The output stays near $\qty{5}{V}$ for inputs up to about $\qty{1.5}{V}$, falls steeply near $\qty{2.5}{V}$, and stays near 0 above $\qty{3.5}{V}$. The shaded bands are the input limits of 74HC at $\qty{5}{V}$, $V_\mathrm{IL} = \qty{1.5}{V}$ and $V_\mathrm{IH} = \qty{3.5}{V}$. (b) An input that switches between $\qty{0.4}{V}$ and $\qty{4.6}{V}$ with a noise of $\qty{0.3}{V}$ rms, and the output of the model inverter. The noise stays out of the output.
:::

How does the output depend on the input? @fig:dig-transfer (a) shows the transfer curve of a model of the CMOS inverter. At low inputs the upper transistor is fully on and the output sits at the supply. Near half the supply both transistors conduct, and a small change of input swings the output across its whole range. At high inputs the lower transistor wins. The steep middle is a large gain, many times one. That gain restores the signal of @fig:dig-transfer (b): the flat ends throw away the noise, and the steep middle snaps each change to full size.

Why does the data sheet put its limits so far from the middle? The point where a real chip switches moves with the process and the temperature. The limits $V_\mathrm{IL}$ and $V_\mathrm{IH}$ hold for every chip the maker ships, so they sit well out on the flat ends.

A slow input spends a long time in the steep middle. There a small noise flips the output back and forth, as the comparator of @sec:fbk-schmitt chattered. The data sheet of the 74HC04 asks for inputs that rise and fall within $\qty{500}{ns}$ at $\qty{4.5}{V}$. For slower signals, such as the light of the door counter, the 74HC14 with its two thresholds is the right chip.

::: check chk:dig-levels
1. A gate of a family gives $V_\mathrm{OH} = \qty{2.4}{V}$ and $V_\mathrm{OL} = \qty{0.4}{V}$. The next gate needs $V_\mathrm{IH} = \qty{2.0}{V}$ and $V_\mathrm{IL} = \qty{0.8}{V}$. Find the two noise margins.
2. A 74HC gate on $\qty{5.0}{V}$ has an input of $\qty{2.5}{V}$. What does the data sheet say about its output?
3. The resistor of @fig:dig-inverters (a) is raised to $\qty{100}{kΩ}$. By what factors do the power at a low output and the time of the rise change?
:::

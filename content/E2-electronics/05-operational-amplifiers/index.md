---
title: Operational amplifiers
---

::: figure fig:opa-opening {fig=e2-05-opening width=1}
One chip, two amplifiers. (a) The MCP6002 in its case of eight pins, seen from above, with the notch at the top. It holds two operational amplifiers, A and B, which share the supply pins 8 and 4 [@microchip2020mcp6002]. (b) Half of it as a light meter. A BPW34 photodiode in dim light gives $\qty{1.5}{\mu A}$, which flows on through a resistor of $\qty{1}{MΩ}$. The output of the amplifier rises to $\qty{1.5}{V}$, and the board reads it at its input A0.
:::

An Arduino board can log the light in a room through the night. Chapter 3 made a light sensor from a BPW34 photodiode and a resistor of $\qty{4.7}{kΩ}$. It gives $\qty{75}{\mu A}$ in $\qty{1}{klx}$ of lamplight [@vishay2011bpw34]. A room lit by one small lamp may have $\qty{20}{lx}$, and then the diode gives $\qty{1.5}{\mu A}$. Across $\qty{4.7}{kΩ}$ that is $\qty{7}{mV}$. One step of the converter of the board is $\qty{4.9}{mV}$, so the whole signal is a step and a half. A larger resistor would give a larger signal, but its voltage pushes back on the diode, as Chapter 3 found.

@fig:opa-opening shows the usual way out. A chip with eight legs, the MCP6002, holds two operational amplifiers. One of them, with one resistor of $\qty{1}{MΩ}$, turns each microampere of the diode into one volt. It also holds the diode at zero volts, so that the diode sends all its current to the resistor. The same chip can amplify a microphone by a gain set by two resistors. It can add signals, subtract them, follow a voltage without loading it, and integrate or filter a signal. So the question of this chapter is: how can one chip do almost any analog task?

Inside, an operational amplifier is a few dozen transistors of Chapter 4. Seen from outside, it does one simple thing: it multiplies the difference of the voltages of its two inputs by a huge number. By itself, that makes it almost useless, because the output runs to one of its supplies at the slightest difference. Feed part of the output back to one of the inputs, though, and the output settles where the two inputs are equal. Then the gain no longer depends on the chip at all. It depends on the resistors around it.

The chapter first finds the open-loop gain and the narrow range where the output is not stuck at a supply. Then it closes the loop and finds the two golden rules that make design easy. With the rules it builds the inverting and the non-inverting amplifier, the follower, the summing amplifier and the difference amplifier. All of them run on one supply of $\qty{5}{V}$ from USB. Then it turns the current of a photodiode into a voltage. The second half of the chapter puts a capacitor in the loop, for integrators and active filters. It then meets the limits of a real op-amp from its data sheet: its gain falls with frequency, its output has a top speed, and its inputs are not exactly equal. It ends with a lab that builds an integrator on the USB supply and measures its slope.

The chapter uses the divider, the Thévenin resistance of a source and the loading by a meter, from Chapter 1. From Chapter 3 it takes the photodiode as a current source. From Chapter 4 it takes the idea of a gain set by two resistors. It also uses the corner frequency of an RC filter from Chapter 2.

## Goals

After this chapter you can:

- state the two golden rules of an op-amp with negative feedback, and say when they hold and when they fail;
- find the closed-loop gain of an amplifier with a finite open-loop gain, and say how little it depends on that gain;
- design inverting and non-inverting amplifiers, a follower, a summing amplifier and a difference amplifier, and check their output against the supply;
- run an op-amp circuit on one supply of $\qty{5}{V}$ with a reference at half the supply;
- turn the current of a photodiode into a voltage, and choose the resistor for the light;
- build an integrator and a differentiator, and active filters of the first and second order;
- use the numbers of the data sheet of the MCP6002 to find where a design stops working, and test an integrator on the bench.

## Are you ready?

This chapter uses the divider, the Thévenin model of a source, the photodiode and the RC filter. Try the questions. If an answer is wrong, read again @sec:ckt-node-voltages, @sec:ckt-thevenin, @sec:dio-zener-led and @eq:sig-corner.

::: check chk:opa-ready
1. A divider of $\qty{100}{kΩ}$ on top and $\qty{10}{kΩ}$ below has $\qty{2.2}{V}$ across it. What is the voltage across the $\qty{10}{kΩ}$?
2. Two resistors of $\qty{100}{kΩ}$ in series divide $\qty{5.0}{V}$. Find the Thévenin voltage and resistance of their middle point. What voltage does the middle point keep with a load of $\qty{10}{kΩ}$ to the ground?
3. A BPW34 gives $\qty{75}{\mu A}$ in $\qty{1}{klx}$, in proportion to the light. What current does it give in $\qty{20}{lx}$, and in $\qty{500}{lx}$?
4. Find the corner frequency of a low-pass filter of $\qty{1.0}{MΩ}$ and $\qty{10}{pF}$.
:::

## Predict

::: figure fig:opa-predict {fig=e2-05-predict width=0.8}
An MCP6002 on a supply of $\qty{5.0}{V}$, wired as a non-inverting amplifier. The input is held at $\qty{0.20}{V}$. A divider of $\qty{100}{kΩ}$ and $\qty{10}{kΩ}$ feeds a part of the output back to the inverting input, and the output reads $\qty{2.20}{V}$. A second chip from the same reel may have a gain that is 16 times smaller. What does its output read?
:::

Before you read on, look at @fig:opa-predict. The data sheet gives the open-loop gain of the MCP6002 as 112 dB typical, about $400\,000$, and promises at least 88 dB, about $25\,000$ [@microchip2020mcp6002]. The two chips can therefore differ by a factor of 16. With the typical chip the output reads $\qty{2.20}{V}$. Put in the chip with the least gain. Does the output fall by a factor of 16, to $\qty{0.14}{V}$? Does it fall by a few per cent, or by less? Write down a number and a reason. @ex:opa-sixteen gives the answer.

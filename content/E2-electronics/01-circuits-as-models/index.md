---
title: Circuits as models
---

::: figure fig:ckt-opening {fig=e2-01-opening width=1}
A new 9 V battery with a voltmeter across it and a load resistor $R$ that a switch joins for a few seconds. The plot gives the reading against the current for no load and for the loads $\qty{1000}{Ω}$, $\qty{470}{Ω}$, $\qty{220}{Ω}$, $\qty{100}{Ω}$ and $\qty{47}{Ω}$. The readings are simulated from a model of the battery with $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{4.0}{Ω}$; they fall on a straight line.
:::

Take a new 9 V battery and a multimeter. Set the meter to DC volts and touch its probes to the terminals. It reads a little more than nine volts, about $\qty{9.4}{V}$ for a new alkaline battery. Now join a resistor of $\qty{100}{Ω}$ across the terminals and read again. The reading falls to about $\qty{9.0}{V}$. With $\qty{47}{Ω}$ it falls further, to about $\qty{8.7}{V}$. Take the resistor away, and the reading comes back. The battery has not run down in those few seconds. It gives a lower voltage while it gives a current, and the more current it gives, the lower its voltage (@fig:ckt-opening).

E1 met this in @sec:cur-emf, with a cell of emf $\mathcal{E}$ and internal resistance $r$. This chapter turns that idea into the first tool of electronics. A battery, a resistor, a wire, a meter: none of them is the simple thing that a circuit diagram draws. Each diagram is a model, a set of rules between currents and voltages that holds over some range. A good model is simple enough to solve and close enough to the real part for the question you ask.

The chapter builds the models that the rest of the volume uses. It starts with the parts: the wire, the resistor, the ideal sources and the battery, and a way to find the current of a load that does not obey Ohm's law. It then finds every voltage in a network with one equation for each node. Then it shows that any network of sources and resistors, seen from two of its terminals, acts like one source with one resistor, and that two measurements find both. That answers the question of the opening for every circuit with two terminals, not only for a battery. The same network can also be drawn as a current source beside a resistor, and moving between the two forms cuts networks down quickly. Last, the chapter turns the models on the multimeter itself, to say how far a reading can be trusted, and a home lab finds the equivalent of a battery and of a closed box.

The chapter uses Ohm's law, the emf and the internal resistance, the rules of Kirchhoff, the divider and the meters of E1, Chapter 6, and the superposition of fields of E1, Chapter 1. It uses a system of two or three linear equations, as in M1.

## Goals

After this chapter you can:

- model a part by a rule between its current and its voltage, and say over what range the rule holds;
- use ideal voltage and current sources, wires and open circuits as models, and model a battery as an ideal source with a resistor;
- find the operating point of a source and a load, also for a load that does not obey Ohm's law, by a load line;
- write the node equations of a network of resistors and sources, with a reference node and conductances, and solve them by hand and as a matrix;
- balance a Wheatstone bridge, and say why it measures a small change better than a voltmeter by itself;
- replace a linear network seen from two terminals by its Thévenin equivalent, and find its two numbers from two measurements;
- find the power that a network gives to any load, and the load that takes the most;
- replace a network by its Norton equivalent, and cut a ladder of sources and resistors down by source transformations;
- model a multimeter by its input resistance, find the loading error and the burden voltage of a reading and correct for them, and give the uncertainty of a reading from a data sheet;
- measure the Thévenin equivalent of a battery and of a closed box, and test the model with a further load.

## Are you ready?

This chapter uses Ohm's law, the terminal voltage of a source, resistors in series and in parallel, the divider and the junction rule. Try the questions. If an answer is wrong, read E1, Chapter 6 again: @eq:cur-ohm, @eq:cur-terminal, @eq:cur-series, @eq:cur-parallel, @eq:cur-divider and @eq:cur-junction.

::: check chk:ckt-ready
1. A resistor of $\qty{470}{Ω}$ carries $\qty{12}{mA}$. Find the voltage across it and the power it takes.
2. A battery has $\mathcal{E} = \qty{9.0}{V}$ and $r = \qty{2.0}{Ω}$. Find its current and its terminal voltage with a load of $\qty{100}{Ω}$.
3. Find the resistance of two resistors of $\qty{10}{kΩ}$ in parallel, and of that pair in series with a third resistor of $\qty{10}{kΩ}$.
4. A divider has $R_1 = \qty{2.0}{kΩ}$ on top and $R_2 = \qty{1.0}{kΩ}$ below, across $\qty{9.0}{V}$. Find its output with no load, and with a load of $\qty{1.0}{kΩ}$ across $R_2$.
5. Four wires meet at a junction. Currents of $\qty{2.0}{A}$ and $\qty{0.5}{A}$ flow in through two of them, and $\qty{1.2}{A}$ flows out through the third. What flows in the fourth, and which way?
:::

## Predict

::: figure fig:ckt-predict {fig=e2-01-predict width=0.8}
A closed box with two terminals. Inside are batteries and resistors that you cannot see. A voltmeter across the terminals reads $\qty{6.0}{V}$ with nothing else joined, and $\qty{4.0}{V}$ with a resistor of $\qty{1.0}{kΩ}$ across them.
:::

Before you read on, look at @fig:ckt-predict. A friend has closed some batteries and resistors in a box, with two terminals outside. The box reads $\qty{6.0}{V}$ on a good voltmeter, and $\qty{4.0}{V}$ with a resistor of $\qty{1.0}{kΩ}$ across its terminals. What will it read with a resistor of $\qty{2.0}{kΩ}$? Write down a number and a reason. Is there a largest power that the box can give to a resistor, whatever its value? @sec:ckt-thevenin answers both questions, without opening the box.

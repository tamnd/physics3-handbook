---
title: Current and resistance
---

::: figure fig:cur-opening {fig=e1-06-opening width=1}
A battery drives a current $I$ round a loop through a lamp. The box shows a short piece of the copper wire, magnified. The copper ions sit in a regular grid. The free electrons move fast in random directions (grey arrows), and all together they drift slowly against the current. For $\qty{1}{A}$ in a wire of $\qty{1}{mm^2}$ the drift speed is less than a tenth of a millimetre per second.
:::

Press the switch, and the lamp lights at once. Something moves in the wire, but what moves, and how fast? You may think that the electrons race from the battery to the lamp. They do not. In a copper wire that carries $\qty{1}{A}$, the electrons drift at less than $\qty{0.1}{mm/s}$, slower than a snail. An electron that leaves the battery needs hours to reach a lamp one metre away. Yet the lamp lights in less than a microsecond.

The question of this chapter is: what moves in a wire, and how fast?

In @sec:cur-current we define the current and the current density, and we count the moving charges. The count gives the slow drift speed, and the charge that moves in a closed loop gives the law of continuity. In @sec:cur-ohm we find that the current in a metal is proportional to the voltage across it. This is Ohm's law. A simple model of electrons that collide with the ions explains it, and the data of copper, tungsten and mercury show where it holds and where it fails. In @sec:cur-emf we look inside a real battery: an ideal source of energy and a small resistance. This explains why the voltage of a battery falls when it drives a large current. There we also find the power that a current carries, and the heat that it makes in a resistor. In @sec:cur-circuits we join sources and resistors into networks and solve them with the two rules of Kirchhoff. In @sec:cur-rc a capacitor charges and discharges through a resistor, and we find where the energy goes; a simulation follows the charge step by step. In @sec:cur-rc-lab you record the discharge of a capacitor with a microcontroller board and measure its time constant. @sec:cur-misconceptions lists six common wrong ideas about circuits.

## Goals

- Define the current and the current density, and find the drift speed of the electrons in a wire from the current.
- Use the continuity equation to say what happens to charge at a junction and in a closed surface.
- State Ohm's law, and compute the resistance of a wire from its resistivity and its shape.
- Explain Ohm's law with the Drude model, and say where the model fails.
- Read the resistivity of a metal from a table of data, and find its change with the temperature.
- Model a battery as an emf in series with an internal resistance, and measure the internal resistance of an AA cell with a multimeter.
- Compute the power of a current and the heat in a resistor, and find the load that takes the most power from a source.
- Solve a network of sources and resistors with the junction rule and the loop rule, and use the rules for resistors in series and in parallel.
- Join an ammeter and a voltmeter correctly, and estimate the error that each one makes.
- Find the charge, the voltage and the current of a capacitor that charges or discharges through a resistor, and the energy that the resistor takes.
- Measure the time constant of an RC circuit with a microcontroller board.

## Prerequisites

You need the free charges of a conductor (Chapter 1), the field and the force on a charge (Chapter 2), the flux through a surface (Chapter 3), and the potential and the potential difference (Chapter 4). From M1 Mechanics you need Newton's second law (Chapter 3) and the work and power of Chapter 6. The mathematics is the surface integral of math3:N2, Chapter 14, which Chapter 3 used for the flux, and the partial derivative.

## Are you ready?

::: check chk:cur-ready
1. A charge of $\qty{3.0}{\mu C}$ moves from a point at $\qty{12}{V}$ to a point at $\qty{0}{V}$. How much work does the electric field do on it (Chapter 4)?
2. Two flat plates $\qty{2.0}{mm}$ apart have a potential difference of $\qty{6.0}{V}$. Find the size of the uniform field between them.
3. A body of mass $m$ has the force $F$ on it and starts from rest. Find its speed after a time $t$ (M1, Chapter 3).
4. A motor does $\qty{600}{J}$ of work in $\qty{4.0}{s}$. What is its mean power (M1, Chapter 6)?
:::

The answers are in the solutions at the end of the chapter.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A lamp is one metre of wire away from the battery. When you close the switch, do the electrons from the battery reach the lamp in a microsecond, in a second or in an hour?
2. A copper wire is twice as long as another of the same thickness. Is its resistance two times larger, four times larger or the same?
3. You join a thick wire straight across the two ends of an AA cell for a moment. Does the voltage between the two ends stay at $\qty{1.5}{V}$?
4. A battery charges a capacitor through a resistor. Does a larger resistor waste more energy as heat, less energy, or the same?

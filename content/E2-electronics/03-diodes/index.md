---
title: Diodes
---

::: figure fig:dio-opening {fig=e2-03-opening width=1}
What goes into a phone charger and what comes out, drawn over the same $\qty{40}{ms}$. (a) The voltage of the wall socket, $\qty{230}{V}$ rms at $\qty{50}{Hz}$: a sine with the amplitude $\qty{325}{V}$ that changes sign a hundred times a second. (b) The voltage at the USB plug of the charger, $\qty{5.0}{V}$, as a meter on DC volts reads it: steady, and always of one sign. The two plots have different vertical scales.
:::

Plug a phone charger into the wall and put a multimeter on DC volts across the pins of its USB plug. The meter reads $\qty{5.0}{V}$, and the reading does not move. Now look at what goes into the charger (@fig:dio-opening). The socket gives $\qty{230}{V}$ rms at $\qty{50}{Hz}$, $\qty{220}{V}$ in Vietnam, a sine that swings to $\qty{325}{V}$ and back through zero to $\qty{-325}{V}$ fifty times a second. The phone wants a small voltage that never changes sign. A box the size of a thumb turns the one into the other.

Chapter 2 showed what a network of resistors, capacitors and coils can do to a sine. It makes the sine larger or smaller and shifts it, and that is all. A sine of $\qty{50}{Hz}$ goes in, and a sine of $\qty{50}{Hz}$ comes out. A transformer can make it smaller, but it is still a sine with a mean of zero. No such network can make a steady voltage out of a sine, because every part of it is linear. To get one sign out of two, the charger needs a part that treats the two signs differently. That part is the diode.

A diode lets current through in one direction and almost none in the other. It is the first part of this volume that does not obey Ohm's law, and also the simplest. Its curve of current against voltage is not a line but an exponential, and the exponential comes from the physics of the junction inside it. So this chapter asks a question that sounds practical and turns out to be a question of physics too: how does a phone charger turn AC into DC?

The chapter first describes the diode as a device, from the data sheet of a common small diode, the 1N4148, and gives three models of it, each good for some questions. Then it gives the exponential law of the diode, which says how its voltage changes with the current and with the temperature. With the diode in hand, it builds rectifiers, smooths their output with a capacitor and finds the ripple that is left. Then it opens a phone charger on paper, to see why it is so small. The second half of the chapter meets the diodes that do other jobs: the Zener diode, which holds a voltage, the LED, which gives light, and the photodiode, which measures it. It ends with a lab that measures the curve of a diode with an Arduino board.

The chapter uses the load line and the Norton equivalent of Chapter 1, and the frequency response of Chapter 2. From E1 it takes the discharge of a capacitor through a resistor, the rms value and the transformer. It uses the exponential function and the logarithm.

## Goals

After this chapter you can:

- read the curve of a diode from its data sheet, and choose the model of the diode, as a switch, as a fixed drop or as a drop with a resistance, that is good enough for a question;
- find the current of a circuit with a diode from its load line, and say how far each model is off;
- use the exponential law of the diode, find the change of its voltage for a factor of ten in its current, and find its ideality factor from two readings;
- design a rectifier with a smoothing capacitor, find its ripple, and say why its diodes carry short pulses of large current;
- describe the stages of a phone charger, and say why it can be small and why it must not be opened;
- choose the resistor of an LED, use a Zener diode as a reference, and use a photodiode as a source of current;
- measure the curve of a small diode and of a red LED, and find their ideality factors with an uncertainty.

## Are you ready?

This chapter uses the load line, the discharge of a capacitor, the rms value and the logarithm. Try the questions. If an answer is wrong, read again @sec:ckt-parts-as-models, @eq:cur-rc-discharge, @eq:lac-rms and @eq:far-transformer.

::: check chk:dio-ready
1. A source of $\qty{5.0}{V}$ feeds a resistor of $\qty{1.0}{kΩ}$ in series with a load. Write the load line, and find where it meets the two axes.
2. A capacitor of $\qty{1000}{\mu F}$ charged to $\qty{12}{V}$ discharges through $\qty{120}{Ω}$. Find the time constant, and the voltage after $\qty{10}{ms}$. Compare the drop with the drop of a steady current of $\qty{100}{mA}$ out of the same capacitor over the same time.
3. A sine has the rms value $\qty{9.0}{V}$. What is its amplitude?
4. A transformer has 2000 turns on its primary and 80 on its secondary. What rms voltage does it give from $\qty{230}{V}$ rms?
5. Find $\ln 10$, $\mathrm{e}^{4.6}$, and the $x$ for which $\mathrm{e}^{x} = 1000$.
:::

## Predict

::: figure fig:dio-predict {fig=e2-03-predict width=0.8}
A small diode, the 1N4148, in series with a resistor and an adjustable source. With the source set so that the current is $\qty{1.0}{mA}$, a voltmeter reads about $\qty{0.6}{V}$ across the diode. The source is turned up until the current is $\qty{10}{mA}$. What does the voltmeter read now?
:::

Before you read on, look at @fig:dio-predict. A small silicon diode passes $\qty{1.0}{mA}$ with about $\qty{0.6}{V}$ across it. You turn up the source until the current is ten times larger, $\qty{10}{mA}$. What voltage does the diode have now? A resistor would need ten times the voltage. Is it $\qty{6}{V}$, or $\qty{1.2}{V}$, or something else? Write down a number and a reason. @ex:dio-decade gives the answer from the data sheet.

---
title: Transistors
---

::: figure fig:trn-opening {fig=e2-04-opening width=1}
A board switches a pump in three steps of current. The pin D7 of an Arduino Uno drives about $\qty{7}{mA}$ through $\qty{470}{Ω}$ into the base of a 2N3904 transistor. The transistor lets $\qty{69}{mA}$ through the coil of a $\qty{5}{V}$ relay of $\qty{70}{Ω}$. The contact of the relay closes a second circuit, where a $\qty{12}{V}$ battery drives $\qty{2}{A}$ through a small pump. The diode across the coil protects the transistor when it turns off.
:::

A plant on a balcony needs water every morning, and an Arduino board can tell the time. A small pump from a fish tank does the work: it takes $\qty{2}{A}$ from a $\qty{12}{V}$ battery. The pin of the board gives $\qty{5}{V}$, and its data sheet allows at most $\qty{40}{mA}$ from it, and $\qty{20}{mA}$ for normal use [@atmel2015atmega328p]. Joined straight to the pump, the pin would be destroyed at once, and the pump would not even start. Something must let the small current of the pin control a current a hundred times larger.

@fig:trn-opening shows the usual answer. The pin drives a few milliamperes into a transistor. The transistor passes ten times as much through the coil of a relay. The relay closes a contact that carries the current of the pump. The two steps from $\qty{7}{mA}$ to $\qty{2}{A}$ are steps of control, not of energy. The energy of the pump comes from its battery, and the energy of the coil from the $\qty{5}{V}$ supply. The pin only decides when they flow. A microphone gives a few millivolts, and a speaker needs volts. The same idea, used more gently, makes the large signal from the small one. So the question of this chapter is: how does a small current control a large one?

Chapter 3 met a part with a curve: the diode, whose current grows as an exponential of its voltage. A transistor is two such junctions back to back in one crystal, so close together that one controls the other. It has three terminals. The small current or voltage at one terminal sets the large current between the other two. The large current comes from a supply, not from the small signal. That is why a transistor can switch and amplify.

The chapter first describes the bipolar transistor, from the data sheet of the 2N3904. It gives its exponential law and its current gain, then its curves and its limits. Next it uses the transistor as a switch, for a lamp and for the coil of the relay. It finds what the diode across the coil is for. Then it meets the other kind of transistor, the MOSFET, which a voltage controls with almost no current. It switches one from the $\qty{3.3}{V}$ pin of an ESP32 board. The second half of the chapter turns the transistor into an amplifier. It chooses an operating point that the spread of $\beta$ hardly moves. It finds the gain for small signals from the slope of the exponential law. Then it meets the limits of one transistor: distortion, a swing cut off at both ends, and the Miller effect. It ends with a lab that builds an amplifier on a $\qty{9}{V}$ battery and measures its gain and distortion with the sound card.

The chapter uses the load line and the operating point of Chapter 1, and the diode law and the thermal voltage of Chapter 3. From E1 it takes the coil, whose current cannot stop at once. It uses the exponential function and the logarithm.

## Goals

After this chapter you can:

- model a bipolar transistor by the exponential law of its base and emitter and by its current gain, with the numbers of the data sheet of the 2N3904;
- read the output curves of a transistor, name its three regions, and check a design against its limits of voltage, current and power;
- choose the base resistor of a transistor switch from the data sheet of a microcontroller, and check that the transistor saturates for the worst part;
- protect a transistor that switches a coil with a diode, and find how long the current of the coil takes to die away;
- model a MOSFET by its threshold and its curves, with the numbers of the data sheet of the 2N7000, and say whether a pin of $\qty{3.3}{V}$ turns it on;
- bias a transistor as an amplifier so that its operating point hardly depends on $\beta$, and find its gain for small signals;
- say how a resistor in the emitter trades gain for a steady gain and less distortion, and measure both on a stage of your own.

## Are you ready?

This chapter uses the load line, the diode law, the current of a coil and the heat of a resistor. Try the questions. If an answer is wrong, read again @sec:ckt-parts-as-models, @eq:dio-voltage, @eq:lac-lr-fall and @sec:dio-shockley.

::: check chk:trn-ready
1. A source of $\qty{5.0}{V}$ feeds a load through $\qty{70}{Ω}$. Where does the load line meet the two axes? What power does the load take at the middle of the line?
2. A silicon junction with $n = 1$ carries $\qty{1.0}{mA}$ at $\qty{0.65}{V}$. What voltage does it need for $\qty{10}{mA}$, and for $\qty{0.1}{mA}$?
3. A coil of $\qty{0.10}{H}$ and $\qty{70}{Ω}$ carries $\qty{69}{mA}$, and then its current flows round a loop with no source. Find the time constant, and the current after $\qty{3}{ms}$.
4. How much energy does the coil of question 3 store at $\qty{69}{mA}$?
5. A part turns $\qty{0.50}{W}$ into heat, and its temperature rises by $\qty{200}{K}$ for each watt. How hot does it get in a room at $\qty{25}{°C}$?
:::

## Predict

::: figure fig:trn-predict {fig=e2-04-predict width=0.8}
A 2N3904 with an adjustable source between its base and its emitter, and a supply of $\qty{5.0}{V}$ through an ammeter to its collector. With $\qty{0.60}{V}$ between base and emitter, the ammeter reads $\qty{0.14}{mA}$. The source is turned up to $\qty{0.66}{V}$, 10 % more. What does the ammeter read now?
:::

Before you read on, look at @fig:trn-predict. The voltage between the base and the emitter of a transistor sets the current of its collector. At $\qty{0.60}{V}$ the collector takes $\qty{0.14}{mA}$. You turn the source up by 10 %, to $\qty{0.66}{V}$. Does the current grow by 10 %, to $\qty{0.15}{mA}$? Does it double, or does it do something else? Write down a number and a reason. @ex:trn-ten-percent gives the answer.

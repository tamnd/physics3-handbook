---
title: Temperature
---

::: figure fig:tem-opening {fig=t1-01-opening width=1}
One cup of warm water and three thermometers in it, drawn not to scale. Each thermometer was set to read 0 in melting ice and 100 in boiling water. A gas thermometer reads \qty{50.00}{°C}, a platinum sensor on a straight-line scale of its resistance reads \qty{50.37}{°C}, and a type K thermocouple on a straight-line scale of its voltage reads \qty{49.39}{°C}. The readings are those of the standard curves of the platinum sensor and the thermocouple at a temperature of \qty{50.00}{°C} on the scale of the gas.
:::

Put three good thermometers in one cup of warm water and wait until their readings stop changing. The first is a gas thermometer: a bulb of nitrogen at fixed volume, with the pressure read on a gauge. The second is a platinum wire, whose resistance grows as it warms. The third is a thermocouple, two wires of different metals whose joint makes a small voltage. Before the test, each one was set the same way. In melting ice its reading was marked 0, in boiling water 100, and the range between was split into 100 equal steps of its own pressure, resistance or voltage.

In the cup the gas reads \qty{50.00}{°C}, the platinum \qty{50.37}{°C} and the thermocouple \qty{49.39}{°C} (@fig:tem-opening). The three disagree by almost a whole degree, and each one is right at 0 and at 100. None of them is broken. So what is the temperature of the water? And what does a thermometer measure in the first place?

This chapter answers these questions in the order in which physics found the answers. A hand can tell warm from cold, but it is a poor judge. Two bodies in contact come to a common state, called thermal equilibrium, and the zeroth law of thermodynamics says that this state can be labelled by one number: the temperature. A thermometer is a body with a property that changes with that label, and a scale is a rule that turns the property into a number. Different properties give different scales, as the cup shows. One kind of thermometer gives a scale that does not depend on the gas in it: a gas at low pressure. Its scale points to a lowest temperature, absolute zero, and it is the basis of the kelvin.

The chapter uses the energy and the work of M1 and the straight line through two points. It needs no other physics.

## Goals

After this chapter you can:

- say when two bodies are in thermal equilibrium, and estimate how long a probe needs to come to the temperature of a bath;
- state the zeroth law, and say why it makes temperature a quantity that a thermometer can measure;
- build a two-point scale from a thermometric property, and compute the reading of a platinum sensor, a thermocouple and a thermistor on its own scale;
- say why a gas thermometer at low pressure gives a scale that does not depend on the gas, and use the ideal-gas temperature scale;
- find absolute zero from the pressure of a gas at fixed volume, with an uncertainty, and convert between the Celsius, the kelvin and the Fahrenheit scales;
- say how the kelvin has been defined since 2019, and what the International Temperature Scale of 1990 does.

## Are you ready?

This chapter uses the straight line through two points, the exponential function and the pressure of a gas as a force on each square metre. Try the questions. If an answer is wrong, read the part of M1 on work and energy again, or the part of math3:N1 on the exponential and the logarithm.

::: check chk:tem-ready
1. A line passes through the points $(0, 100)$ and $(100, 136.6)$. Find its slope and the value of $x$ where it meets $y = 0$.
2. A force of \qty{50}{N} presses on an area of \qty{5}{cm^2}. Find the pressure in kilopascals.
3. Find $\mathrm{e}^{-3}$ to two digits, and solve $\mathrm{e}^{-x} = 0.01$ for $x$.
4. A metal block and a wooden block lie in one room overnight. Which one is warmer in the morning?
5. Convert \qty{1.0}{bar} to kilopascals.
:::

## Predict

::: figure fig:tem-predict {fig=t1-01-predict width=0.8}
The pressure of the air in a sealed glass jar against the Celsius temperature of the water around it. Two readings: \qty{100.0}{kPa} in melting ice at \qty{0.0}{°C} and \qty{136.6}{kPa} in boiling water at \qty{100.0}{°C}. The axes go down to zero pressure and far below zero degrees.
:::

Before you read on, look at @fig:tem-predict. A glass jar of air is sealed, so its volume does not change. In melting ice the air inside has a pressure of \qty{100.0}{kPa}, and in boiling water \qty{136.6}{kPa}. Draw the straight line through the two points, and go on drawing it to the left. At what temperature would the pressure of the air reach zero? Is there anything special about that temperature, or could you go on cooling the jar past it? Write down your answers. @sec:tem-absolute-zero draws the line, and @lab:tem-jar-zero does the test with a real jar.

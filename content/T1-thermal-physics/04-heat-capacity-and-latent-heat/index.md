---
title: Heat capacity and latent heat
---

::: figure fig:cal-opening {fig=t1-04-opening width=1}
A lake on a still winter night, in cross-section and not to scale. (a) The air above is at \qty{-15}{°C}. Under a layer of ice \qty{10}{cm} thick the water stays liquid, at \qty{0}{°C} right under the ice and near \qty{4}{°C} at the bottom. (b) The temperature against the depth.
:::

On a still night the air over a lake falls to \qty{-15}{°C}, and yet by morning the ice on it is only a few centimetres thicker. Under the ice the water stays liquid all winter, at \qty{0}{°C} near the top and near \qty{4}{°C} at the bottom (@fig:cal-opening). Each centimetre of new ice over a square metre must give up about \qty{3}{MJ} to the cold air above. That is the energy that a kettle uses in half an hour. The ice above lets the heat out only slowly, so the lake freezes by a centimetre or so in a few hours.

A kitchen shows the same thing. On a stove of \qty{2}{kW}, an empty steel pan of \qty{1}{kg} gets hot in about \qty{20}{s}. Put a litre of water in it, and the water needs nearly three minutes to reach the boil, and almost twenty minutes more to boil away. Why does water take so much heat to warm, and so much more to turn to ice or to steam?

This chapter measures the heat that a body takes for each kelvin, its heat capacity. It starts with the heat capacity of solids and liquids, and why water has a large one. Then it mixes hot and cold bodies in a flask to measure heat capacities, as chemists still do. A gas has two heat capacities, one at a fixed volume and one at a fixed pressure. Their ratio is the $\gamma$ of Chapter 3, and from it we derive the adiabat. Next come the heat of melting and of boiling, which change the state of a body and not its temperature. The heat capacity of many solids turns out to be the same for each atom, as Petit and Dulong found in 1819. A lab with a kettle, an energy meter and a few coins ends the chapter.

The chapter uses the first law and the work $W = -\int p\,\mathrm{d}V$ of Chapter 3, and the ideal-gas law of Chapter 2.

## Goals

After this chapter you can:

- use the heat capacity, the specific heat capacity and the molar heat capacity of a body, and tell $C_p$ from $C_V$;
- find the final temperature of a mixture, with the heat capacity of the vessel and a correction for the heat lost;
- use the latent heat of fusion and of vaporisation, and read a heating curve;
- use the enthalpy as the heat at a fixed pressure, show that $C_p - C_V = nR$ for an ideal gas, and derive the adiabat $pV^\gamma$ fixed;
- test the law of Dulong and Petit on their data of 1819, and say where it fails;
- measure the specific heat capacity of water with a kettle and an energy meter, and of coins by the method of mixtures.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:hwk-first-law and @sec:hwk-pv-work again, or @sec:gas-ideal-law.

::: check chk:cal-ready
1. A gas takes in \qty{500}{J} of heat, and \qty{200}{J} of work is done on it. Find the change of its internal energy.
2. A gas expands at a fixed pressure of \qty{100}{kPa} from \qty{2.0}{L} to \qty{3.0}{L}. Find the work done on it.
3. Find the internal energy of \qty{2.0}{mol} of helium at \qty{300}{K}.
4. An electric heater of \qty{1.5}{kW} runs for \qty{4.0}{min}. How much energy does it give out?
5. Find the amount of substance in \qty{54}{g} of aluminium, with a molar mass of \qty{27.0}{g/mol}.
:::

## Predict

Before you read on, look at @fig:cal-predict. A block of copper and a block of aluminium have the same mass and the same temperature. Each goes into the same amount of cold water. Which warms its water more, or do the two warm it alike? Guess the final temperature of each flask, and write down your guesses. @sec:cal-calorimetry gives the answer.

::: figure fig:cal-predict {fig=t1-04-predict width=0.8}
Two blocks of \qty{1}{kg} at \qty{100}{°C}, one of copper and one of aluminium, are each put into \qty{1}{kg} of water at \qty{20}{°C} in a closed flask.
:::

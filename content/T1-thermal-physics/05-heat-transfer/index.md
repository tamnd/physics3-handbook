---
title: Heat transfer
---

::: figure fig:htr-opening {fig=t1-05-opening width=1}
A row of two houses on a winter night, as a thermal camera sees them. The air is at \qty{0}{°C} outside and \qty{20}{°C} inside, and a stronger red is a warmer surface. The old house has bare brick walls and single panes. The new house has walls with \qty{10}{cm} of glass wool and double panes. The temperatures are computed with the method of @sec:htr-conduction.
:::

Stand in the street on a cold night with a thermal camera, and each house shows where it loses its heat. In @fig:htr-opening the windows of the old house stand out in red, and its walls have a red tint. The walls of the new house are almost white, so they are hardly warmer than the night, although both houses are at \qty{20}{°C} inside. The heat of a warm room finds its way out through brick, through glass and through the air on both sides. How much gets out, and which part of the house should we repair first?

A kitchen drawer holds the same puzzle in a smaller form. A metal spoon and a wooden spoon have lain in it side by side since yesterday. A thermometer gives them the same temperature, but pick them up and the metal one feels cold. Your hand is not a thermometer, it seems. What does it measure instead?

Chapter 3 defined heat as the energy that crosses a boundary because of a difference of temperature. It did not ask how fast the heat goes, and that is the question of this chapter. Heat has three ways to travel. In conduction it passes from molecule to molecule through a body at rest. In convection a moving fluid carries it. In radiation it crosses even empty space, as light and infrared do. We take the three in turn, and stop after the first to explain the two spoons. Then one equation follows the temperature inside a body as time goes on (@sec:htr-heat-equation). It tells how long the warmth of summer takes to reach a cellar. At the end two mugs of hot water cool on a table, one of them under a lid (@sec:htr-cup-lab). Their readings let us tell the ways of losing heat apart.

The chapter uses the temperature of Chapter 1 and the heat of Chapter 3. B1 follows heat into food with the same laws (@sec:cok-heat-flow). Here the examples are walls, windows, clothes and the ground.

## Goals

After this chapter you can:

- use Fourier's law of conduction with the thermal conductivity, and add the thermal resistances of layers in series;
- explain why metal feels colder than wood, with the contact temperature of two bodies;
- use the heat transfer coefficient for convection, and derive Newton's law of cooling from it;
- use the Stefan-Boltzmann law with the emissivity for the radiation of a body, and its linear form near room temperature;
- state the heat equation in one dimension, and estimate the time that heat needs to cross a layer;
- fit a logged cooling curve, and separate the share of evaporation.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:tem-equilibrium or @sec:hwk-heat-and-work again.

::: check chk:htr-ready
1. A thermos flask of hot tea stands in a cold room. In which direction does heat flow, and what would have to be true for no heat to flow?
2. A heater gives a room \qty{3.6}{MJ} of heat in one hour. Find its power in watts.
3. It takes \qty{4186}{J} to warm \qty{1}{kg} of water by \qty{1}{K}. How much heat leaves \qty{0.25}{kg} of water that cools by \qty{30}{K}?
4. Two resistors, of \qty{2}{Ω} and \qty{6}{Ω}, are joined in series. Find the resistance of the pair. Find it also for the two in parallel.
5. A quantity falls by half in every \qty{10}{min}. What fraction of it is left after half an hour?
:::

## Predict

::: figure fig:htr-predict {fig=t1-05-predict width=0.85}
Two equal ice cubes from the same freezer are put down at the same moment, (a) on a thick aluminium pan and (b) on a wooden board. The pan and the board have been in the kitchen all day.
:::

Before you read on, look at @fig:htr-predict. Lay your palm on the pan and then on the board, and the pan feels much the colder of the two. An ice cube goes on each. Which cube melts first, or do they melt together? Write down your answer with a reason, and if you have an ice tray, try it. @sec:htr-contact explains the result.

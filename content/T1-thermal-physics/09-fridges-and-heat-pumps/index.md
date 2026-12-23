---
title: Fridges and heat pumps
---

::: figure fig:frg-opening {fig=t1-09-opening width=1}
A heat pump at a house in Northumberland, England, over the year from December 2025 to November 2026. It used \qty{4968}{kW.h} of electrical energy, took \qty{14513}{kW.h} of heat from the outside air and gave \qty{19481}{kW.h} of heat to the house. Metered data of system 372 at heatpumpmonitor.org [@heatpumpmonitor2026].
:::

A house in the north of England was heated for a whole year by a box in its garden. The box drew \qty{4968}{kW.h} of electrical energy from the mains. The house received \qty{19481}{kW.h} of heat, close to four times as much (@fig:frg-opening). An electric heater gives one joule of heat for each joule of electrical energy, and a gas boiler gives a little less than one joule for each joule of gas. Where did the other three joules come from, on days when the air outside was below freezing?

They came from the cold air. The box is a heat pump, an engine run backward, like the fridge of Chapter 7. It takes heat from a cold body and gives it to a warmer one, and the work that it needs is less than the heat that it moves. Chapter 7 found the limit of that ratio for a fridge. This chapter names the ratio and turns the limit round for a heat pump. Then it takes a real fridge apart: a fluid that boils in the cold box and condenses at the back, with real data for its states. Last come measured heat pumps in hundreds of homes, the air conditioner and a lab with the fridge of your kitchen.

The chapter uses the energy diagram of Chapter 6, with $Q_\mathrm{h}$, $Q_\mathrm{c}$ and the work as positive numbers. It also uses the limit @eq:sdl-fridge-limit, the latent heat of Chapter 4 and the entropy and the $T$-$S$ diagram of Chapter 8.

## Goals

After this chapter you can:

- describe a fridge and a heat pump as engines run backward, and find their coefficients of performance;
- compute the Carnot limits of a fridge and of a heat pump, and say why a small lift of temperature helps;
- follow the vapour-compression cycle of a real fridge on a $T$-$s$ and a $p$-$h$ diagram, with the data of isobutane;
- read the measured performance of real heat pumps and air conditioners, and say what limits it;
- measure the coefficient of performance of a home fridge with an energy meter.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:eng-cycles, @sec:sdl-carnot-theorem, @sec:cal-latent-heat or @sec:ent-changes again.

::: check chk:frg-ready
1. A fridge takes in \qty{50}{J} of work in each cycle and gives \qty{120}{J} of heat to the kitchen. How much heat does it take from its inside?
2. Find the most heat that a fridge can move from \qty{255}{K} to \qty{295}{K} for each joule of work.
3. How much heat does \qty{0.20}{kg} of water need to boil at \qty{100}{°C}? Take $L_\mathrm{v} = \qty{2.26}{MJ/kg}$.
4. A kettle uses \qty{0.10}{kW.h} of electrical energy. Write it in joules.
5. In a reversible process at a fixed \qty{300}{K}, a gas takes in \qty{600}{J} of heat. Find the change of its entropy.
:::

## Predict

Before you read on, look at @fig:frg-predict. A kitchen is shut, with its door and its window closed. On a hot day you leave the door of the fridge open for an hour, hoping to cool the room. Will the air of the kitchen grow cooler, stay the same or grow warmer? Write down your guess and a reason. @sec:frg-backward gives the answer.

::: figure fig:frg-predict {fig=t1-09-predict width=0.7}
A closed kitchen at \qty{28}{°C} on a hot day, with the door of the fridge left open. The fridge stays plugged in and runs.
:::

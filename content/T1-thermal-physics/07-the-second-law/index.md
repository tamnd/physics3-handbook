---
title: The second law
---

::: figure fig:sdl-opening {fig=t1-07-opening width=1}
A cup of tea in a room at \qty{20}{°C}, filmed for half an hour. (a) The film run forward: the tea cools from \qty{80}{°C} to \qty{38}{°C}, and its steam rises. (b) The same film run backward: the tea warms from \qty{38}{°C} to \qty{80}{°C} in the cool room, and the steam sinks into the cup. Energy is conserved in both films.
:::

Film a cup of tea as it cools on a table, and then show the film backward. Nobody is fooled. In the true film the tea cools from \qty{80}{°C} towards the \qty{20}{°C} of the room, and its steam rises (@fig:sdl-opening). In the film run backward, the tea takes heat from the cooler air and grows hot, while the steam drifts down into the cup.

The first law has no objection to the second film. The energy that the tea gains is energy that the air loses, to the last joule. A ball that bounces to rest on the floor is the same (@sec:hwk-first-law). Its energy ends as internal energy of the ball, the floor and the air. Run backward, the floor would cool and throw the ball up, and again no energy would be lost. Which law forbids the backward films, and how can we state it so that it limits every machine?

That law is the second law of thermodynamics. Chapter 6 used one form of it, Kelvin's, as a fact of experience: no engine turns all of its heat into work. This chapter states the law with care and shows that it has two forms that say the same thing. From it we derive Carnot's theorem, which Chapter 6 took on trust. Then the reversible engine gives a scale of temperature that needs no gas, and that scale turns out to be the one of Chapter 1. Along the way we meet Carnot, Kelvin and Clausius, and the caloric that they had to give up.

The chapter uses the first law and the energy diagram of Chapter 6, with $Q_\mathrm{h}$, $Q_\mathrm{c}$ and $W_\mathrm{out}$ as positive numbers. It also uses the Carnot cycle of an ideal gas and its ratio $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$.

## Goals

After this chapter you can:

- tell a reversible process from an irreversible one, and name the sources of irreversibility;
- state the second law in the forms of Kelvin and of Clausius, and prove that each follows from the other;
- prove Carnot's theorem: no engine between two reservoirs beats a reversible one, and all reversible ones have the same efficiency;
- define the thermodynamic temperature from a reversible engine, and show that it is the temperature of the ideal gas;
- measure a Peltier module as an engine and as a heat pump, and compare it with the reversible limits.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:eng-cycles and @sec:eng-carnot again, or @sec:hwk-first-law.

::: check chk:sdl-ready
1. An engine takes \qty{500}{J} from its hot reservoir in each cycle and gives out \qty{150}{J} of work. Find the heat that it gives to its cold reservoir, and its efficiency.
2. Find the Carnot efficiency between \qty{450}{K} and \qty{300}{K}.
3. A Carnot engine takes \qty{900}{J} at \qty{450}{K} and gives out heat at \qty{300}{K}. Find $Q_\mathrm{c}$.
4. \qty{0.10}{mol} of an ideal gas is squeezed at a fixed \qty{300}{K} from \qty{2.0}{L} to \qty{1.0}{L}. Find the work done on it, and the heat that it gives out.
5. A block of \qty{2.0}{kg} slides at \qty{3.0}{m/s} on a floor and stops. Where does its kinetic energy go, and how much is there?
:::

## Predict

Before you read on, look at @fig:sdl-predict. A thin square module stands between a cup of water and a bowl of water, both at the \qty{21}{°C} of the room. A supply of \qty{5}{V} drives a current through the module for ten minutes. Will the two stay at the same temperature, or will one grow warmer than the other? Write down your guess, and decide whether your answer breaks a law. @lab:sdl-peltier gives the answer.

::: figure fig:sdl-predict {fig=t1-07-predict width=0.7}
A Peltier module between a cup of water above and a bowl of water below, both at the \qty{21}{°C} of the room at the start. A supply of \qty{5}{V} drives a current through the module.
:::

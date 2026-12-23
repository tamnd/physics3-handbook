---
title: Entropy
---

::: figure fig:ent-opening {fig=t1-08-opening width=1}
A \qty{25}{g} cube of ice at \qty{0}{°C} melts in \qty{200}{g} of water at \qty{20}{°C}, and the glass ends at \qty{8.9}{°C}. The same \qty{9.28}{kJ} of heat leaves the water and enters the ice. Divide each small part of it by the temperature of the body that takes it or gives it. The ice then gains more than the water loses.
:::

Drop an ice cube into a glass of water and watch. The cube shrinks, the water cools, and after ten minutes the glass holds nothing but cold water. You have seen this hundreds of times. You have never seen the film run backward: a glass of cold water in which a cube grows, while the water around it warms up.

The first law has nothing against the backward film. As the cube froze, it would give out exactly the heat that the water took in, and no joule would be missing. @sec:sdl-statements says what forbids it. Heat never passes from a colder body to a warmer one with no other change. That is a ban in words. It does not say how far a process is from one that can be undone, or what an engine may do with five sources of heat. For that we need a number.

The number comes from a division. Take the heat that a body receives, and divide it by the temperature at which it receives it. In @fig:ent-opening the ice takes in \qty{9.28}{kJ}, and the water gives out the same \qty{9.28}{kJ}. But the ice takes it in while it is cold, near \qty{273}{K}, and the water gives it out while it is warmer. So the ice gains \qty{33.9}{J/K}, and the water loses only \qty{32.3}{J/K}. The energy of the glass is the same as before. Of the new quantity it has \qty{1.6}{J/K} more. The backward film would need \qty{1.6}{J/K} less.

This quantity is the entropy. No process has ever been seen that lowers its total, once every body that takes part is counted. The chapter first finds the rule for a cycle with any number of sources of heat, the inequality of Clausius. The rule shows that a body in a given state has a definite entropy, just as it has a definite energy. Then we learn to compute it, for water that warms, ice that melts and a gas that expands. The law that the total never falls comes next, with what it says about lost work and about the direction of time. Carathéodory's form states the same law with no engine at all. At the end you measure the entropy of melting ice at home, with a vacuum flask and a kitchen scale.

The chapter uses the first law and the work of a gas from Chapter 3, and the heat capacities and the latent heat of Chapter 4. From Chapter 6 it takes the Carnot cycle, and from Chapter 7 the second law in the form of Kelvin.

## Goals

After this chapter you can:

- derive Clausius's inequality, and test with it whether a machine with several sources of heat is possible;
- say why entropy is a function of state, and compute its change along a reversible path;
- find the change of the entropy of a body that warms, of a substance that melts or boils, and of an ideal gas;
- draw a cycle on a $T$-$S$ diagram and read its heats and its work as areas;
- count the entropy made in mixing, in a flow of heat and in a free expansion, and the work that is lost with it;
- state Carathéodory's form of the second law;
- measure the latent heat and the entropy of fusion of ice at home.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:hwk-first-law and @sec:hwk-pv-work again, or @sec:cal-latent-heat, or @sec:eng-carnot.

::: check chk:ent-ready
1. How much heat melts \qty{25}{g} of ice at \qty{0}{°C}?
2. \qty{0.10}{mol} of an ideal gas doubles its volume at a fixed \qty{300}{K}. Find the heat that it takes in.
3. A Carnot engine takes \qty{500}{J} at \qty{500}{K} and gives out heat at \qty{300}{K}. Find the heat that it gives out. Divide each heat by its temperature.
4. A gas expands in two ways: slowly, against a piston with no friction, or into an empty box through an open valve. Which of the two can be run backward?
5. Find $\displaystyle\int_{T_1}^{T_2} \frac{\mathrm{d}T}{T}$.
:::

## Predict

A gas can double its volume in two ways (@fig:ent-predict). In (a) it pushes a piston slowly, while a water bath keeps it at \qty{300}{K} and feeds it heat. In (b) a valve opens and the gas rushes into an empty vessel. It takes in no heat and does no work, and it ends at \qty{300}{K} too. In which case does the entropy of the gas grow more: in (a), in (b), or in both alike? Write down your guess and your reason. @sec:ent-changes gives the answer.

::: figure fig:ent-predict {fig=t1-08-predict width=1}
Two ways to double the volume of a gas at \qty{300}{K}. (a) The gas pushes a piston slowly and takes in heat from a bath. (b) The gas rushes through a valve into an empty vessel, with insulation all round.
:::

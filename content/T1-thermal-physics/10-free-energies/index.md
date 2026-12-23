---
title: Free energies
---

::: figure fig:fre-opening {fig=t1-10-opening width=1}
An alkaline AA cell cut open, and the energy of its reaction. By the time the cell is flat, about \qty{3}{g} of its zinc has turned into oxide. The reaction had \qty{13}{kJ} to give. The lamp got \qty{11}{kJ} of it as electrical work, and \qty{2}{kJ} warmed the cell.
:::

On a camping trip the torch gets dimmer every evening, and on the last night it goes out. You take out the cell and weigh it in your hand. It is as heavy as on the day you bought it. Nothing has leaked, and every electron that left at one end has come back in at the other. Still, something has been used up, since a new cell of the same weight lights the lamp at once.

What has changed is the stuff inside (@fig:fre-opening). In the middle of a new cell sits a gel of zinc powder, and around it lies a black ring of manganese dioxide. While the lamp is lit, the zinc takes oxygen from the black ring and turns into zinc oxide. A chemist can let the same two powders react in a closed steel pot, with no wire and no lamp. The pot gets hot and takes in all of the \qty{13}{kJ} as heat, and no work is done. In the torch, \qty{11}{kJ} of the same \qty{13}{kJ} reach the lamp as work.

The substances are the same at the start, and they are the same at the end. The energy is the same too. One road leads only to warmth, and the other lights your tent. How much of the energy of a reaction can we get as work? The first law cannot tell, because it counts heat and work alike and asks only that the sum is right.

The missing half came in Chapter 8. Every bit of entropy that is made costs work, so the best road is the one that makes none. Around us there is nearly always a room with a fixed temperature, and air with a fixed pressure. In such a world the whole rule fits into one number for each state. The work you can get is the fall of that number. It is called a free energy. The Helmholtz energy $F$ belongs to a fixed temperature. The Gibbs energy $G$ belongs to a fixed temperature and a fixed pressure.

The same numbers answer a second question. A free energy falls when something happens by itself, and at its lowest value nothing more happens. That is why chemists look at $G$ to see whether a reaction can run, and geologists to see which mineral lasts at which depth.

The chapter starts with three boxes in a room and asks what work each one can give. Out of the answer grow $F$, then $G$, and then a family of four energies that belong together. The last sections come back to the cell. You find its voltage from a table of energies and compare a fuel cell with an engine. Then you count the joules of an AA cell at home. The chapter uses the work of a gas from Chapter 3, the enthalpy of Chapter 4 and the lost work of Chapter 8.

## Goals

After this chapter you can:

- find the most work that a system can give in a room of fixed temperature, and the share that the air outside takes;
- define the Helmholtz energy and the Gibbs energy, and say which variables each one goes with;
- use $F$ for the work at a fixed temperature, and $G$ for the work at a fixed temperature and pressure;
- find a state of equilibrium as the lowest point of a free energy;
- swap a variable for a slope with the Legendre transform;
- find the voltage of a cell from the Gibbs energy of its reaction, and measure the energy of an AA cell.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:hwk-pv-work again, or @sec:cal-cp-cv, or @sec:ent-changes and @sec:ent-increase.

::: check chk:fre-ready
1. One mole of an ideal gas doubles its volume slowly at a fixed \qty{298}{K}. Find the heat that it takes in, the change of its internal energy and the change of its entropy.
2. A process in a room at \qty{300}{K} makes \qty{2.0}{J/K} of entropy. How much work is lost?
3. A piston moves out and pushes away \qty{0.50}{L} of air at \qty{100}{kPa}. How much work does the air take?
4. Write down $\mathrm{d}U$ for a gas with $T$, $S$, $p$ and $V$. How is the enthalpy $H$ defined?
5. Let $f(x, y) = x^2y$. Find $\partial f/\partial x$ at a fixed $y$ and $\partial f/\partial y$ at a fixed $x$.
:::

## Predict

Three boxes stand in a room at \qty{20}{°C} (@fig:fre-predict). Box (a) holds \qty{1}{kg} of water at \qty{40}{°C}. Box (b) is a steel bottle with \qty{10}{L} of air at 200 times the pressure of the room, and at the temperature of the room. Box (c) is the same bottle, but a pump has emptied it completely. You may use any machine you like, with nothing else than the room around it. Put the boxes in order of the work that you can get from each. Can you get any from the empty one? Write down your order and your reason. @sec:fre-available-work gives the answer.

::: figure fig:fre-predict {fig=t1-10-predict width=1}
Three boxes in a room at \qty{20}{°C}. (a) A kilogram of water at \qty{40}{°C}. (b) A bottle of \qty{10}{L} full of air at \qty{20}{°C} and \qty{200}{bar}. (c) The same bottle with nothing in it.
:::

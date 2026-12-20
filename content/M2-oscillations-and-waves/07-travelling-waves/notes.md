---
title: Notes
---

## History

::: note {for=history}
The word impedance comes from electric circuits. Oliver Heaviside gave it in 1886 to the ratio of the voltage to the current in a circuit with an alternating current. In 1919 Arthur Gordon Webster carried the idea over to sound. He defined an acoustical impedance as the ratio of the pressure to the flow of air, and used it to find how a horn passes sound from a small source into a room [@webster1919]. The mechanical impedance of this chapter is the same idea for a string, the ratio of the force to the velocity. With one word for the three cases, engineers could take the methods of one field into the others. The matching layer of an ultrasound probe and the matching resistor at the end of a cable solve the same problem.
:::

## Where it goes

This chapter sent waves along a string with one end or one join. Chapter 8 puts a fixed end at each side of the string. A wave then reflects to and fro, and only the waves that fit the length survive, as standing waves. Their energy does not flow along the string, but moves to and fro inside each loop, with the energies per length $u_K$ and $u_U$ of this chapter. Chapter 10 treats media in which the speed depends on the wavelength, and there the energy no longer moves at the speed of the crests. Chapter 11 takes the intensity into two and three dimensions, where a wave spreads from a source and its intensity falls with the distance. E1 Chapter 13 finds the flow of energy of an electromagnetic wave, and the impedance of a cable is a part of the theory of circuits in later volumes.

## The energy at a join on a computer

The program `sims/M2/join` of @sim:trw-join checks the energy as well as the heights. The energy on the two strings, plus the heat in the dashpot at the far end, stays constant to $7 \times 10^{-15}$ of its value while the tone of @ex:trw-layer passes the layer. This is a strong test of the grid at the knot: an error in the force on the knot would make or destroy energy at each step. For $b = Z/4$ and $b = 4Z$ the dashpot at the end of the first string takes 0.64 of the energy, as $1 - \mathcal{R}^2$ predicts.

## Other books

French [@french1971waves] treats the energy of a wave on a string, the impedance, and the reflection at a join, at the level of this volume. Georgi [@georgi1993] treats the impedance and the reflection at a boundary in the language of modes. Pierce [@pierce2019] is a text of acoustics at a higher level, with the impedance of sound in tubes, the reflection at a boundary, and the horn.

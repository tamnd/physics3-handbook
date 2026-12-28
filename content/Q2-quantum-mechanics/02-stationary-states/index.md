---
title: The time-independent Schrödinger equation
---

::: figure fig:sst-opening {fig=q2-02-opening width=1}
The light that layers of gallium arsenide absorb at $\qty{2}{K}$, for three thicknesses. Each line is a peak in the absorption, at the energy of one photon. In the thick layer the absorption stays high above the line (grey). Between its lines a thin layer absorbs less, and the picture leaves this out. The energies are read from a redrawn copy of the curves of Dingle and others [@dingle1974], to about $\qty{2}{meV}$.
:::

In 1974 Raymond Dingle, William Wiegmann and Charles Henry at Bell Laboratories sent light through crystals of gallium arsenide [@dingle1974]. In a thick layer, $\qty{400}{nm}$, they saw what everybody expected. The crystal lets light of low energy pass. Above one sharp energy it absorbs everything.

Then they made the layers thin. A layer of $\qty{14}{nm}$ has only about a hundred sheets of atoms from face to face. On both sides it touches another crystal that an electron can hardly enter. Now the layer absorbed most strongly at separate energies, @fig:sst-opening. In a layer of $\qty{21}{nm}$ the lines lay closer together. The atoms were the same, and so was the light. Only the thickness had changed.

An electron in such a layer is a particle in a box. It can go along the layer, but across the layer it is caught between two walls. Q1 found in Chapter 13 that a particle in a box has separate energies, and that a narrow box has higher ones. The lines in the picture come from these energies.

Each of these energies belongs to a state that stands still. The chance to find the electron at a given place stays the same for ever. But electrons in crystals do move, and so do electrons in atoms. That is the question of this chapter. How do states that stand still make motion?

Section 1 shows why a state with one energy cannot move (@sec:sst-one-energy). Section 2 writes any starting state as a sum of the states of a box (@sec:sst-many-states). Section 3 lets the sum run in time, and the electron swings from wall to wall (@sec:sst-motion). Section 4 lowers the walls to a finite height and finds the energies with a circle and a pocket calculator (@sec:sst-finite-well). Section 5 teaches you to sketch a wave function from the shape of the potential, before any calculation (@sec:sst-shape).

Most real wells have no formula, and Section 6 finds their levels with a matrix and a short program (@sec:sst-matrix). Section 7 puts two wells side by side, and an electron goes from one to the other through the wall between them (@sec:sst-double-well). With these tools Section 8 comes back to the layers of gallium arsenide and computes their lines (@sec:sst-quantum-wells). In the lab you build a double well for sound from two pipes (@lab:sst-double-pipe).

## Goals

After this chapter you can:

- say what is constant in a state with one energy, and what turns;
- write a starting state as a sum of the states of a box, with an amplitude for each energy;
- compute the motion of the sum, its period and its mean energy;
- predict what a measurement of the energy gives, and how often;
- count the bound states of a finite well before you solve it, and then find their energies by hand;
- sketch a wave function from the shape of $U(x)$: its waves, its tails and its nodes;
- find the levels of any well with a grid, and say how many digits you can trust;
- compute the splitting of a double well, and the time that a particle needs to go over;
- compute the light that a thin layer of a crystal absorbs, and name what the model leaves out.

## Prerequisites

From Q1 you need the Schrödinger equation and the particle in a box of Chapter 13, and the energy levels of an atom (@sec:bhr-bohr-model). From M2 you need the modes of a string (@sec:stw-string-modes), their sums (@sec:stw-fourier-series), beats (@sec:cpl-beats), and the chain of blocks (@sec:chn-matrix). The mathematics is the integral of a product of two sines and the equation $f'' = \pm k^2 f$. Of the chapter before, you need the probability density, the current and the mean value of the energy (@sec:wfn-momentum).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A box is made twice as wide. Which of its old energy levels are still levels of the new box?
2. An electron is in the lowest state of a box. Suddenly one wall jumps back, and the box is twice as wide. Does the mean energy of the electron go down, go up, or stay the same?
3. An electron is in a sum of the two lowest states of a box, with equal parts. You measure its energy. Can you get a value halfway between the two levels?
4. A well has walls of finite height. You make it less and less deep. At which depth does it lose its last bound state?
5. Where is a particle more probable: where it moves fast, or where it moves slowly?
6. An electron starts in the left one of two equal wells, with a thin wall between them. Its energy is below the top of the wall. Where is it after a long time?

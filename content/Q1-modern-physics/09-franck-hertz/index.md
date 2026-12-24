---
title: Levels seen in collisions
---

::: figure fig:frh-opening {fig=q1-09-opening width=1 alt="A graph of a current in scale divisions from 0 to 350 against the accelerating voltage from 0 to 16 V. Dots joined by straight lines rise from 0 to a peak of about 168 at 4.76 V, fall to about 40 near 5.8 V, rise to a higher peak of about 270 at 9.55 V, fall to about 76 near 11.2 V and rise to a third peak of about 335 at 14.59 V before they fall again. Dashed vertical lines mark the three peaks. Double arrows between them are labelled 4.79 V and 5.04 V."}
Kurve 3 of Franck and Hertz, read from their paper of 1914 [@franck1914]. The current is the deflection of their galvanometer in scale divisions. The peaks are the highest readings, and the arrows give the spacing of neighbouring peaks.
:::

Electrons fly from a hot wire through mercury vapour to a collector. As the voltage that drives them grows, the current grows too, until near $\qty{4.8}{V}$ it suddenly falls. It rises again and falls again near $\qty{9.6}{V}$, and again near $\qty{14.6}{V}$, @fig:frh-opening. James Franck and Gustav Hertz drew this curve in Berlin in 1914 [@franck1914].

The question of this chapter: why does the current drop every $\qty{4.9}{V}$, and what are the electrons doing to the atoms?

The answer is a second test of Bohr's levels, after the lines of Chapter 8, and it needs no light at all. An electron that bounces off a mercury atom keeps nearly all its energy. An electron with $\qty{4.9}{eV}$ or more can give that much to the atom, and nothing less. So a mercury atom takes energy from a collision only in fixed portions, just as it gives out light only in fixed portions. Franck and Hertz first read their $\qty{4.9}{V}$ as the energy that ionizes mercury. Later in 1914 they saw the vapour give out ultraviolet light of $\qty{253.6}{nm}$ above that voltage [@franck1914b]. Its photons carry the same $\qty{4.9}{eV}$.

Section 1 compares elastic and inelastic collisions of an electron with a heavy atom and defines the mean free path (@sec:frh-collisions). Section 2 builds the tube of Franck and Hertz and reads its current curve, from 1914 and from a modern tube (@sec:frh-experiment). Section 3 finds the level of mercury behind the peaks and explains why their spacing grows slowly with the order (@sec:frh-meaning). Section 4 turns to neon, whose glowing layers show where the collisions happen (@sec:frh-neon). Section 5 sets out the ionization energies of the elements and compares excitation by light and by electrons (@sec:frh-ionization). In Section 6 you find with LEDs which colours make a glow-in-the-dark sticker shine (@sec:frh-sticker-lab).

## Goals

- Compute the share of its kinetic energy that an electron gives an atom in an elastic collision, and the threshold of an inelastic one.
- Compute the mean free path of an electron in a gas from the pressure, the temperature and a cross-section.
- Describe the Franck-Hertz tube, and explain from the kinetic energy of the electrons why the current falls at regular voltages.
- Find the spacing of the peaks from the 1914 curve and from a modern curve, with its uncertainty.
- Link the spacing to the levels of mercury and to the line at $\qty{253.7}{nm}$.
- Explain why the spacing grows with the order of the peak, and find the mean free path from that growth.
- Find the energy of the levels that collisions reach in neon from its current maxima and its glowing layers.
- Explain the pattern of the first ionization energies with shells, and find the effective charge of an outer electron.
- Contrast excitation by light and by electrons, and find the threshold photon energy of a glow sticker with LEDs.

## Prerequisites

You need from M1 the elastic collision in one dimension (@sec:collisions-in-1d) and the centre-of-mass frame (@sec:centre-of-mass-frame). From Chapter 2 you need the electronvolt (@sec:fst-units), and from Chapter 4 the energy of a photon (@eq:pho-photon-energy) and the contact potential (@eq:pho-contact). From Chapter 6 you need the cross-section (@sec:rth-cross-section), and from Chapter 8 the energy levels of an atom (@sec:bhr-bohr-model). The mathematics is the exponential function and the straight-line fit (math3:P1, Chapter 6; math3:P2, Chapter 10).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A ball bounces off a wall that does not move and keeps its speed. Does an electron that bounces off a mercury atom keep its speed too?
2. An electron with $\qty{4.0}{eV}$ hits mercury atoms, whose lowest excitation needs $\qty{4.67}{eV}$. Can it leave $\qty{2}{eV}$ inside an atom?
3. Does the current fall at $\qty{4.9}{V}$, $\qty{9.8}{V}$ and $\qty{14.7}{V}$ exactly, or can the whole curve be shifted?
4. If you heat the tube so that the vapour gets denser, do the peaks move closer together or further apart?
5. A glow-in-the-dark sticker shines green. Can red light charge it if it is bright enough?

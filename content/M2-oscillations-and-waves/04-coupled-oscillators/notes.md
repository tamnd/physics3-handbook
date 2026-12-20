---
title: Notes
---

## History

In February 1665 Christiaan Huygens was ill in bed, with two of his new pendulum clocks hanging side by side from one beam of his room. He saw that after some time the two pendulums always swung in opposite directions, and that they came back to this motion when he disturbed one of them. He called it an odd sympathy, and found that the clocks lost it when he hung them far apart. The beam moved a little with each swing, and so it coupled the two clocks. The motion in opposite directions is the mode 2 of @sec:cpl-normal-modes. The clocks also have damping and a drive, which pick out this one mode, and Oliveira and Melo repeated the experiment with two clocks on a wall and gave a model of it [@oliveira2015].

In 1877 Lord Rayleigh, in his book The Theory of Sound, gave the method of @sec:cpl-eigenvalues for any system near equilibrium. The method writes the kinetic and the potential energy, finds the normal coordinates, and treats each one as an oscillator. In 1894 Lionel Wilberforce in Cambridge described the spring pendulum of @sec:cpl-examples, with the small nuts that tune it [@wilberforce1894].

## Uses today

A sensor of carbon dioxide in a classroom sends infrared light through a tube of air and measures how much of it the gas absorbs at \qty{4.26}{\mu m}. This is the antisymmetric stretch of @ex:cpl-co2. The tables of molecular frequencies [@shimanouchi1972] let a chemist name a gas from the lines of its spectrum.

A radio receiver selects one station with filters made of tuned circuits. Two equal circuits with a weak coupling have two normal frequencies close together, and so they pass a band of frequencies of width set by the coupling, with steep sides. A tall building or a bridge can carry a large mass on springs, tuned to a mode of the structure, which Chapter 3 treats as a tuned mass damper. It is a coupled oscillator: the mode of the building splits into two modes, and the energy of the sway passes to the mass, where a damper takes it out.

## Other books

French gives a full chapter to coupled oscillators, from two pendulums to chains, with photographs of real systems [@french1971waves, Chapter 5]. Georgi builds the whole of waves on normal modes and symmetry, with matrices from the start [@georgi1993]. Fitzpatrick treats coupled oscillators and the limit to the wave equation in full at the same level as this chapter [@fitzpatrick2018].

## Talk about it

- In beats, energy passes from one pendulum to the other, and the energy of each mode stays constant. Is there a transfer of energy, or not? Does the answer depend on the coordinates that you use?
- Two pendulums with a coupling of one part in a million would exchange their motion in about a million swings. Can such a weak coupling ever be measured in practice? What would stop it?
- The $\mathrm{CO_2}$ model gives a ratio of frequencies within \qty{9}{\%} with no fitted number except one spring constant. Is that a good model or a poor one? What would you need to know to decide?
- Huygens's clocks swing in opposite directions, and not together. Mode 1 is also a normal mode. Why might the damping and the drive of the clocks prefer mode 2?

## Where it goes

Chapter 5 joins $N$ equal masses into a chain. The method of @sec:cpl-eigenvalues gives $N$ modes, whose shapes are sines and whose frequencies follow a curve with a highest frequency. Chapter 6 lets $N$ grow without end and finds the wave equation, whose modes are the standing waves of a string. Chapter 8 uses the orthogonality of the modes to find the Fourier coefficients. M3 Analytical Mechanics writes the matrices $\mathsf{K}$ and $\mathsf{M}$ from the energies of any system near a stable equilibrium. Two LC circuits (@sec:lac-lc) that share a capacitor, or whose coils have a mutual inductance (@def:lac-mutual), are coupled with the same mathematics. Q1 Modern Physics meets the avoided crossing again in the energy levels of two coupled quantum states.

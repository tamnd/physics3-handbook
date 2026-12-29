---
title: The variational method and the WKB approximation
---

::: figure fig:vwk-opening {fig=q2-12-opening width=1}
The energy of helium from six guesses for its wave function. Each guess has more free numbers than the one before. The red line is the measured value. The energies come down to it, and none of them crosses it.
:::

A helium atom has a nucleus and two electrons. That is one particle more than hydrogen has, and it is already too much. Nobody has written down the exact wave function of helium, and there is good reason to think that no neat formula for it exists.

So guess. Take a simple wave function that looks about right, and leave one number in it free. Calculate the mean energy, and choose the number that makes it lowest. This takes a page of algebra. The result is $-\qty{77.5}{eV}$, and the measured value is $-\qty{79.0}{eV}$ [@kramida2026]. A guess with one free number is wrong by only 2 percent. Better guesses come closer and closer, @fig:vwk-opening.

Two things in the figure are strange. The wave function was only a guess, and a poor one. Why is its energy so good? And all the points lie above the red line. A guess can be wrong in a thousand ways. Why is its energy never too low? The answer to both questions is one short argument, and it turns guessing into a method. You may take any wave function you like, and the lowest energy wins.

This is the first half of the chapter. Section 1 gives the argument (@sec:vwk-bound), and Section 2 tries it out on a box and on hydrogen, where you know the truth (@sec:vwk-first-guesses). Then comes helium (@sec:vwk-helium). Section 4 asks why one electron can hold two protons together. This is the simplest chemical bond (@sec:vwk-bond).

The second half goes another way. Many problems have a potential that changes slowly compared with the wavelength. There the wave function can be written down at once, with a wavelength that changes from place to place (@sec:vwk-wkb). You find the levels by counting waves between two walls (@sec:vwk-levels). It works for neutrons that bounce on a mirror, a few hundredths of a millimetre high (@sec:vwk-neutrons). It also finishes a job from Chapter 3, the factor in front of a tunnelling rate (@sec:vwk-tunnel). In the lab you look for the lowest bounce in real data (@lab:vwk-neutrons).

## Goals

After this chapter you can:

- show that the mean energy of any guess is never below the ground state;
- choose a guess with a free number, and find its best value;
- calculate the energy of helium, and say what the best number means;
- explain why one electron can bind two protons;
- write down the WKB wave function, and say where it holds and where it fails;
- find energy levels and tunnelling rates from one integral;
- predict the heights to which slow neutrons bounce on a mirror.

## Prerequisites

You need the sum over states and the mean energy (@eq:sst-overlap, @eq:sst-energy-mean), and the wavelength that changes with the place (@eq:sst-local-wavelength). From Chapter 3 you need the estimate for tunnelling (@eq:tnl-gamow), and from Chapter 4 the levels of the oscillator (@eq:qho-levels). Chapter 8 gave you the ground state of hydrogen (@eq:hyd-ground) and the balance of its energies (@eq:hyd-balance). Chapter 10 told you which spins go with a symmetric space part (@eq:idp-full). From Chapter 11 you need the mean repulsion of two electrons (@eq:ptb-helium) and the table for two states with one energy (@eq:ptb-table). The minimum of a function is treated in math3:N1.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. You guess the wave function of a ground state and calculate its mean energy. Is the result too high, too low, or can it be both?
2. Your guess has an error of about 10 percent. Is the error of its energy larger than 10 percent, about the same, or smaller?
3. Two electrons share a helium atom. Each one covers the nucleus a little from the other. Which charge does an electron feel, about: 1, 1.3, 1.7 or 2?
4. One electron flies around two protons. Where must it be to hold them together?
5. A particle moves in a valley. Where is its wavelength short, at the bottom or near the turning points? Where is the wave high?
6. You drop a neutron on a perfect mirror from smaller and smaller heights. Is there a lowest bounce? If so, is it as large as an atom, a cell or a grain of sand?
7. Two barriers have the same width and height for tunnelling. One has sharp edges, and the other one has soft slopes. Through which one do more particles come?

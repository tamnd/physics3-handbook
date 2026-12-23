---
title: Radioactivity and the decay law
---

::: figure fig:dcy-opening {fig=q1-07-opening width=1 alt="A dark rectangle with many thin white straight tracks that start at a small dot on the left and spread out to the right in a fan. The tracks come in three lengths, marked 4.3 cm, 4.8 cm and 7.0 cm by arcs centred on the dot. A scale bar at the bottom is labelled 1 cm."}
Tracks of alpha particles from a small source of radon and its products, as a cloud chamber shows them, a sketch to scale. The tracks end at three distances. These are the ranges in air that Rutherford and Royds gave in 1909 for radon and two of its products [@rutherford1909]. Each nucleus sends out its alpha particle at a moment that no one can predict.
:::

A pinch of radium salt sends out alpha particles without a pause, year after year. In a cloud chamber each particle leaves a straight track of droplets, and the tracks have only a few fixed lengths, @fig:dcy-opening. Each track marks the end of one nucleus as it was. Nothing in the nucleus seems to choose the moment: the tracks come at random, like raindrops on a roof.

The question of this chapter: no one can say when one nucleus of radon will decay. How, then, can we say that half of a sample of radon is gone after 3.8 days?

The answer is that each nucleus has the same chance to decay in each second, whatever its age. From that one assumption follow the exponential law of decay, the half-life and the scatter of the counts in a detector. The rule for one nucleus is a chance. The law for many nuclei is exact enough to date a rock that is billions of years old.

Section 1 sorts the rays into alpha, beta and gamma by their charge and their range, and writes a decay as an equation (@sec:dcy-three-rays). Section 2 derives the decay law from a constant chance per second and fits it to Rutherford's data of 1900 (@sec:dcy-decay-law). Section 3 counts the decays in short intervals and tests the Poisson law on the counts of 1910 (@sec:dcy-poisson). Section 4 follows chains of decays (@sec:dcy-chains), and Section 5 finds the energy of a decay from the masses (@sec:dcy-energy). Section 6 dates rocks and bones (@sec:dcy-dating). In the lab of Section 7 you count the background radiation of your room and of a salt substitute (@sec:dcy-geiger-lab), and Section 8 collects six misconceptions (@sec:dcy-misconceptions).

## Goals

- Tell alpha, beta and gamma rays apart by their charge, their range and their bending in a magnetic field. Write decays that keep $Z$ and $A$.
- Derive the decay law from a constant probability of decay per unit time, and use the decay constant, the mean life and the half-life.
- Fit Rutherford's thoron data of 1900 to an exponential, with the uncertainty of the half-life.
- Derive the Poisson law for the counts in equal intervals. Test it with a $\chi^2$ test on the counts of Rutherford, Geiger and Bateman.
- Solve a chain of a parent and a daughter, and explain secular equilibrium.
- Compute the energy of a decay from the masses, and date a sample with carbon-14 and with potassium-argon.

## Prerequisites

You need from Chapter 1 the rays of uranium (@sec:cri-new-rays). From Chapter 2 you need the momentum of a fast particle (@eq:fst-pc-from-k) and the electronvolt (@sec:fst-units). From Chapter 6 you need the nucleus with its protons and neutrons (@sec:rth-protons-neutrons). From E1 you need the circular motion of a charge in a magnetic field (@sec:mag-motion). From F2 you need the Poisson law (@sec:dis-poisson) and the Gaussian (@sec:dis-gaussian). The mathematics is the exponential and the logarithm (math3:N1, Chapter 16) and the first-order linear differential equation (math3:N1, Chapter 17). The Poisson distribution is in math3:P1, Chapter 5.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A sample of radon has a half-life of 3.8 days. What share of it is left after 7.6 days, and after 38 days?
2. A nucleus of radon has not decayed for ten days. Is it now more likely, less likely or as likely as a fresh one to decay in the next second?
3. A counter gives 100 counts in a minute from a steady source. Between about which values do you expect the count of the next minute?
4. An alpha particle and an electron, both of a few MeV, cross the same magnetic field. Which one bends more, and by roughly how much?

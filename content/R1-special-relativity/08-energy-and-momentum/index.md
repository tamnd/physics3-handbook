---
title: Energy and momentum
---

::: figure fig:emc-opening {fig=r1-08-opening width=1}
The Sun loses mass as it shines. (a) The Earth, 1 au from the Sun, receives \qty{1361}{W/m^2}. A sphere of radius 1 au around the Sun catches all of its light, $\qty{3.83e26}{W}$. (b) The mass that the Sun has given off as light since it formed, in masses of the Earth, at the luminosity of today. After 4.57 billion years it is 103 masses of the Earth, three parts in ten thousand of the mass of the Sun.
:::

Above the air, every square metre that faces the Sun receives \qty{1361}{W} of sunlight [@kopp2011]. The Earth is 1 au from the Sun, so the same flux crosses every square metre of a sphere of radius 1 au around it (@fig:emc-opening). The area of that sphere is $4\pi \times (\qty{1.496e11}{m})^2 = \qty{2.81e23}{m^2}$. The Sun therefore sends out $\qty{3.83e26}{W}$, which is close to the nominal luminosity of the Sun, $\qty{3.828e26}{W}$ [@prsa2016].

This energy comes from the core, where hydrogen burns into helium. Four protons go in and one nucleus of helium comes out, and the helium has less mass than the four protons. The difference leaves the Sun as light and neutrinos. Einstein's rule $E = mc^2$ gives the rate. Each second the Sun loses the mass $\qty{3.828e26}{J}/c^2 = \qty{4.26e9}{kg}$, more than four million tonnes. Over 4.57 billion years at this rate it comes to about 100 masses of the Earth. That is a small part of the Sun, which has $\qty{1.99e30}{kg}$.

A nuclear power plant on the Earth does the same on a smaller scale. A plant that gives \qty{1}{GW} of electric power turns about \qty{3}{GW} of heat into it, and in a year that is $\qty{9.47e16}{J}$. Divided by $c^2$, this is \qty{1.05}{kg}: the uranium and its products lose about a kilogram of mass in a year. Where does $E = mc^2$ come from? What does it say about mass?

This chapter answers both questions with the tools of the earlier chapters. It finds the momentum of a fast body from a collision seen in two frames, and the energy of the body from the work done to speed it up. The energy of a body at rest is $mc^2$, and a body that gains or loses energy gains or loses mass. The energy and the momentum of a particle are tied by $E^2 = (pc)^2 + (mc^2)^2$, which also holds for particles of zero mass. The chapter then tests the energy on electrons that Bertozzi raced over a track of \qty{8.4}{m}. It closes with the masses of nuclei, which give the energy of fission and of fusion.

The chapter uses the transformation of velocities across the motion (@eq:lrt-add-across), the four-momentum (@eq:fvc-four-momentum) and the product of Lorentz factors (@eq:fvc-gamma-product).

## Goals

After this chapter you can:

- derive the momentum $\gamma_u m\mathbf{u}$ of a fast body from a collision that two frames watch, and show that Newton's momentum is not conserved in both;
- derive the kinetic energy $(\gamma_u - 1)\,mc^2$ from the work done on a body, and expand it at low speed;
- explain why a body that takes in energy at rest gains mass, and compute the change;
- use $E^2 = (pc)^2 + (mc^2)^2$ and $\mathbf{u} = \mathbf{p}c^2/E$ for particles with mass and without;
- compare the speeds of fast electrons with the predictions of Newton and of relativity;
- compute the energy of a nuclear reaction from the masses of the nuclei;
- read the curve of the binding energy per nucleon from a table of atomic masses.

## Are you ready?

This chapter uses the addition of velocities from Chapter 4 and the four-momentum from Chapter 7. Try the questions. If an answer is wrong, read @sec:lrt-velocities, @sec:fvc-four-velocity and @sec:fvc-four-momentum again.

::: check chk:emc-ready
1. Find the Lorentz factor $\gamma$ at $0.6c$ and at $0.8c$.
2. A frame $S'$ moves at $0.6c$ along the $x$ axis of $S$. A ball moves along $y'$ at $0.5c$ in $S'$. Find its velocity in $S$.
3. A proton has the rest energy \qty{938.272}{MeV}. Find its energy and its momentum at $0.6c$.
4. Expand $(1 - x)^{-1/2}$ in powers of $x$ up to $x^2$, and compare the result at $x = 0.01$ with the exact value.
:::

## Predict

An accelerator gives an electron a kinetic energy of \qty{10}{MeV}, about 20 times its rest energy of \qty{0.511}{MeV}. Newton's $\tfrac{1}{2}mu^2$ then gives $u = \sqrt{2 \times 10/0.511}\,c = 6.26c$. Before you read on, guess how fast the electron moves, and how far below $c$ it stays. Write down a guess and a reason. @sec:emc-energy answers the question.

---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## Elastic and inelastic collisions of electrons

::: exercise exr:frh-neon-share (An electron in neon) {level=1 kind=computation}
An electron of $\qty{4.0}{eV}$ hits a neon atom, of mass $\qty{20.180}{u}$, head-on, and the collision is elastic. (a) What share of its kinetic energy does it give the atom, and how much energy is that? (b) How many such collisions bring it from $\qty{4.0}{eV}$ down to $\qty{3.0}{eV}$? Take every collision as head-on.
:::

::: exercise exr:frh-proton-threshold (A heavy projectile) {level=2 kind=derivation}
The first excited level of the hydrogen atom lies $\qty{10.199}{eV}$ above the ground state. (a) By @eq:frh-threshold, how much more than $\qty{10.199}{eV}$ must an electron have to excite a hydrogen atom at rest? (b) Repeat the argument for a proton, of mass $\qty{1.00728}{u}$, that hits a hydrogen atom of $\qty{1.00783}{u}$. (c) Why does the threshold matter for the proton and not for the electron?
:::

::: exercise exr:frh-free-path-1914 (The vapour of 1914) {level=2 kind=computation}
Franck and Hertz kept their tube at about $\qty{115}{°C}$. Use the vapour pressure of @ex:frh-free-path and $\sigma = \qty{2.1e-19}{m^2}$. (a) Find the mean free path for exciting collisions. (b) How many mean free paths fit into their gap of $\qty{4}{cm}$? (c) What share of the electrons above the threshold go $\qty{1}{mm}$ without exciting an atom?
:::

## The Franck-Hertz experiment

::: exercise exr:frh-two-hits (Two hits in the tube) {level=1 kind=computation}
Use the simplest model of @fig:frh-potential, with $E_\mathrm{x} = \qty{4.9}{eV}$ and $V_\mathrm{r} = \qty{1.5}{V}$. For $V_\mathrm{a} = \qty{10.5}{V}$ and for $V_\mathrm{a} = \qty{12.0}{V}$, find where the electron excites atoms and whether it reaches the collector.
:::

::: exercise exr:frh-kurve3-fit (How well three peaks fix a slope) {level=2 kind=data}
Kurve 3 of 1914 has its peaks at 4.76, 9.55 and $\qty{14.59}{V}$ (@xp:frh-1914). (a) Fit a straight line $V_k = A + Sk$ to the three peaks by least squares. (b) Find the residuals, their standard deviation and the standard error of $S$. (c) Compare this error with the one that a reading error of $\qty{0.03}{V}$ on each peak would give by itself.
:::

## What the peaks mean

::: exercise exr:frh-which-levels (Which levels can an electron reach?) {level=1 kind=computation}
Use the levels of @fig:frh-hg-levels. (a) Find the wavelength in vacuum of the line from $6^1P_1$, at $\qty{6.7037}{eV}$, to the ground state. (b) Which of the four lowest excited levels can an electron of $\qty{5.0}{eV}$ excite, and which can one of $\qty{6.0}{eV}$ excite?
:::

::: exercise exr:frh-spacing-growth (How fast the spacing grows) {level=2 kind=computation}
Take $E_\mathrm{x} = \qty{4.67}{eV}$ in @eq:frh-spacing. (a) A modern tube has $L = \qty{7}{mm}$ and $\ell = \qty{0.025}{mm}$. Find the spacings $\Delta V_2$ and $\Delta V_{12}$. (b) The tube of 1914 had $L = \qty{40}{mm}$ and, by @exr:frh-free-path-1914, $\ell = \qty{0.30}{mm}$. Find $\Delta V_2$ and $\Delta V_3$ and their mean. (c) Franck and Hertz found $\qty{4.90(5)}{V}$. Does the model let their spacing come from the level at $\qty{4.67}{eV}$?
:::

::: exercise exr:frh-sigma-175 (The cross-section at 175 °C) {level=2 kind=data}
At $\qty{175}{°C}$ the lab gives the slope $S = \qty{0.0380}{V}$ (@lab:frh-spacing). (a) Find $\ell$ for $L = \qty{7}{mm}$ and $E_\mathrm{x} = \qty{4.67}{eV}$. (b) Find the vapour pressure, the density of the atoms and $\sigma$. (c) Repeat (a) and (b) with $L = \qty{10}{mm}$.
:::

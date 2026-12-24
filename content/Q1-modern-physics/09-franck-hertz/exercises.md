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

## Neon and its glow bands

::: exercise exr:frh-neon-uv (The ultraviolet lines of neon) {level=1 kind=computation}
The two 3s levels of neon with $J = 1$ lie at $\qty{134459.2871}{cm^{-1}}$ and $\qty{135888.7173}{cm^{-1}}$ above the ground state [@kramida2026]. (a) Find their energies in electronvolts. (b) Find the wavelengths in vacuum of the lines from these levels to the ground state. (c) Why does a detector outside the tube record none of this light?
:::

::: exercise exr:frh-layer-places (Where the layers glow) {level=2 kind=computation}
In the model of @fig:frh-neon-bands (a) the field between the grids is uniform. After each collision an electron starts again from rest, and over the whole gap it gains the energy $e(V_\mathrm{a} - V_0)$. Take $\Delta V = \qty{19.00}{V}$ and $V_0 = \qty{10.67}{V}$ from @ex:frh-neon-layers. (a) Show that the layer $k$ lies at the fraction $k\,\Delta V/(V_\mathrm{a} - V_0)$ of the gap. (b) Where do the layers lie at 40, 60 and $\qty{80}{V}$? (c) At which voltage does the first layer sit in the middle of the gap? At which do two layers sit at one third and two thirds of it?
:::

::: exercise exr:frh-neon-mix (Which levels do the collisions reach?) {level=3 kind=estimation}
The two spacings of the neon tube, $\qty{18.5}{V}$ and $\qty{18.2}{V}$ (@xp:frh-neon), lie between the two groups of levels. The four 3s levels have the mean energy $\qty{16.713}{eV}$, and the ten 3p levels have $\qty{18.656}{eV}$ [@kramida2026]. (a) Take each spacing as the mean energy loss per collision, and give every collision the mean energy of its group. Estimate the share of collisions that end in a 3s level. (b) Name an effect from the mercury tube that makes the spacing larger than the mean loss, and say how it changes your estimate. (c) Which other assumption of (a) is weakest?
:::

## Ionization energies and absorption

::: exercise exr:frh-photo-ionize (Light that ionizes sodium) {level=1 kind=computation}
Sodium has $E_\mathrm{i} = \qty{5.13908}{eV}$ [@kramida2026]. (a) What is the longest wavelength in vacuum that can ionize a sodium atom in its ground state? (b) A photon of $\qty{200}{nm}$ ionizes a sodium atom. What kinetic energy does the electron carry off? Neglect the recoil of the ion. (c) Can the yellow light of sodium, near $\qty{589}{nm}$, ionize the atom? What does it do instead?
:::

::: exercise exr:frh-zeff-alkali (The effective charge down the alkali metals) {level=2 kind=data}
The alkali metals have these values of $E_\mathrm{i}$, in electronvolts: lithium 5.39172, sodium 5.13908, potassium 4.34066, rubidium 4.17713 and cesium 3.89391 [@kramida2026]. Their outer electrons are in the shells $n = 2$ to 6. (a) Find $Z_\mathrm{eff}$ for each atom as in @ex:frh-sodium-ie, with $\qty{13.6057}{eV}$ for every atom. (b) Find $n^*$ and the quantum defect $n - n^*$ for each atom. (c) Describe the trend, and explain it with the core below the outer electron.
:::

## Lab: which colour makes a sticker glow?

::: exercise exr:frh-sticker-leds (The other LEDs of the kit) {level=1 kind=computation}
The kit of @lab:pho-led-planck also has an orange LED with its peak at $\qty{605}{nm}$ and a yellow one at $\qty{590}{nm}$. (a) Find their photon energies. (b) Should either of them charge the sticker of @lab:frh-sticker-threshold? (c) The blue LED of that kit peaks at $\qty{470}{nm}$. Find its photon energy, and say why the sample record cannot tell whether it charges the sticker.
:::

::: exercise exr:frh-sticker-freezer (A sticker in the freezer) {level=3 kind=estimation}
Suppose the electrons leave the traps of a sticker at a rate proportional to $e^{-E_\mathrm{t}/(k_\mathrm{B}T)}$. Take one trap depth, $E_\mathrm{t} = \qty{0.65}{eV}$, and the same factor in front at every temperature. (a) By what factor is the rate smaller in a freezer at $\qty{-18}{°C}$ than at $\qty{20}{°C}$? (b) At $\qty{20}{°C}$ the glow falls to half in 2 hours. Assume that it decays exponentially. How long does it take to fall to half in the freezer? (c) You charge the sticker, put it in the freezer at once and take it out after 24 hours. What share of the trapped electrons is still there, and how does the sticker look when you take it out? (d) A real sticker fades fast at first and then slowly. What does that tell you about its traps?
:::

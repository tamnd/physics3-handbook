---
title: Misconceptions
---

The Franck-Hertz curve is easy to describe and easy to misread. Franck and Hertz misread it themselves at first. Here are six wrong ideas about it and about the glow sticker, each with the evidence against it.

::: misconception mis:frh-ionization (The current falls because the electrons ionize mercury)
This was the reading of 1914 [@franck1914], and the level table rules it out. The ionization energy of mercury is $\qty{10.44}{eV}$, more than twice the spacing of $\qty{4.9}{V}$ (@sec:frh-meaning). At $\qty{6}{V}$ the vapour gave out the line at $\qty{253.6}{nm}$ and no other mercury line [@franck1914b]. So the atoms are excited, not ionized. A photon of that line carries $\qty{4.887}{eV}$, the energy of the level $6^3P_1$ (@ex:frh-photon). Ions do form in the tube at higher voltages, but they are not the cause of the regular falls.
:::

::: misconception mis:frh-every-collision (An electron loses energy at every collision)
Below the threshold of the lowest level an electron can only bounce (@sec:frh-collisions). In each bounce off a mercury atom it gives away $1.0939 \times 10^{-5}$ of its kinetic energy, so a $\qty{4}{eV}$ electron loses $\qty{4.4e-5}{eV}$ (@ex:frh-four-ev). Even thousands of bounces leave it most of its energy. That is why the current rises smoothly between the falls. Only an inelastic collision, above $K_\mathrm{th}$ (@eq:frh-threshold), takes a large portion, and then exactly $E_\mathrm{x}$.
:::

::: misconception mis:frh-first-peak (The first peak lies at 4.9 V)
Every peak carries the offset $V_\mathrm{c}$ of the contact potential, $V_k = kE_\mathrm{x}/e + V_\mathrm{c}$ (@eq:frh-peaks). For Kurve 3 of 1914 the first peak lies at $\qty{4.76}{V}$, below the spacing. With $V_\mathrm{c} = \qty{2}{V}$ it would lie at $\qty{6.9}{V}$ (@sec:frh-meaning). Only the differences of peaks remove $V_\mathrm{c}$, so the spacing, not the first peak, measures the level (@sec:frh-experiment).
:::

::: misconception mis:frh-same-spacing (The spacing is the same for every pair of peaks)
In the modern curve the spacings grow from $\qty{4.71}{V}$ to $\qty{5.16}{V}$ between the dips 4 and 12 (@xp:frh-2006). An electron goes on for about one mean free path after it passes $E_\mathrm{x}$, and in a stronger field it gains more on that path. So the spacing grows with the order as in @eq:frh-spacing. The growth is small when $\ell \ll L$, as in the three peaks of 1914, but it is there, and it measures $\ell$ (@lab:frh-spacing).
:::

::: misconception mis:frh-any-energy (An atom takes any energy above its level from an electron)
An atom takes exactly the excitation energy of a level, and the electron keeps the rest. An electron of $\qty{6.0}{eV}$ that excites the level $6^3P_1$ goes on with $\qty{1.11}{eV}$; it does not leave $\qty{6.0}{eV}$ inside the atom. The atom stores no energy above its level. That is why the current falls in steps of one level and why each excited atom gives out a photon of one wavelength. Light is stricter still: a free atom absorbs a photon only if its energy matches a step (@sec:frh-ionization).
:::

::: misconception mis:frh-bright-red (A sticker glows longer under brighter red light)
Brighter light brings more photons, but each red photon still carries only $\qty{1.97}{eV}$ at $\qty{630}{nm}$. That is less than the $\qty{2.38}{eV}$ of the green photon that would come out, and below the threshold between 2.36 and $\qty{2.76}{eV}$ (@lab:frh-sticker-threshold). In the record, twice the current through the red LED gives no glow at all. As in the photoelectric effect of Chapter 4, the colour sets what one photon can do, and the brightness only sets how many photons come.
:::

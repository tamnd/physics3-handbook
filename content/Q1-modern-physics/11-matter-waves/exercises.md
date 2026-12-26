---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## De Broglie's idea

::: exercise exr:dbw-dust (A grain of dust) {level=1 kind=computation}
A grain of dust of mass $\qty{1.0}{\micro g}$ drifts at $\qty{1.0}{mm/s}$. (a) Find its de Broglie wavelength. (b) Compare it with the size of a proton, about $\qty{1.7e-15}{m}$.
:::

::: exercise exr:dbw-fast-limit (Fast electrons) {level=2 kind=derivation}
(a) A particle of mass $m$ has the kinetic energy $K$. Use $E = K + mc^2$ and $E^2 = p^2c^2 + m^2c^4$ to show that $\lambda = hc/\sqrt{K(K + 2mc^2)}$. (b) Show that this gives @eq:dbw-electron-wavelength when $K \ll mc^2$, and $\lambda = hc/K$, the wavelength of a photon of energy $K$, when $K \gg mc^2$. (c) Find $\lambda$ for electrons of $\qty{1.0}{GeV}$. How far off is the formula without relativity?
:::

::: exercise exr:dbw-c60-grating (A molecule through a grating) {level=2 kind=estimation}
Molecules of C60 fly at $\qty{220}{m/s}$ towards a grating with slits $\qty{100}{nm}$ apart. (a) Find the angle of the first-order beam. (b) How far from the middle beam does it land on a detector $\qty{1.25}{m}$ behind the grating? (c) The beam is slowed to $\qty{110}{m/s}$. What changes?
:::

## Davisson and Germer

::: exercise exr:dbw-grazing (A beam along the surface) {level=1 kind=computation}
For rows $d$ apart, the first-order grating beam of @eq:dbw-sqrtv-sin lies along the surface, $\theta = \ang{90}$, at one voltage. (a) Find this voltage for $d = \qty{0.215}{nm}$ and for $d = \qty{0.124}{nm}$. (b) Compare with the voltages at $\theta = \ang{85}$ in @tbl:dbw-grating-beams. (c) What happens to the beam below this voltage?
:::

::: exercise exr:dbw-65v (The 65 V beam) {level=2 kind=computation}
In the {100} azimuth Davisson and Germer found a strong beam at $\qty{65}{V}$ and $\theta = \ang{44}$. The rows in this azimuth are also $\qty{0.215}{nm}$ apart. (a) Find the wavelength from @eq:dbw-electron-wavelength and the path difference $d\sin\theta$. (b) By how many percent does $d\sin\theta$ fall short of $\lambda$? Compare with the $\qty{54}{V}$ beam. (c) What in @sec:dbw-davisson-germer explains the shortfall?
:::

::: exercise exr:dbw-outlier (A point that does not fit) {level=3 kind=data}
Use the {111} row of @tbl:dbw-grating-beams. (a) Compute $\sqrt{V}\sin\theta$ for the five points. (b) Find the mean and its spacing $d$ from @eq:dbw-sqrtv-sin, first with all five points and then without the point at $\ang{65}$. (c) By how many standard deviations of the other four does the $\ang{65}$ point lie off? (d) Would you leave it out? Give a reason that does not use the expected answer.
:::

## Electrons through foils

::: exercise exr:dbw-graphite-tube (The tube of a student lab) {level=1 kind=computation}
In a student tube the electrons are accelerated through $\qty{4.0}{kV}$ and pass a film of graphite. The screen is $L = \qty{0.135}{m}$ from the film; treat it as flat. (a) Find the wavelength with the correction of relativity. (b) Find the diameters of the two rings, from the spacings $\qty{0.213}{nm}$ and $\qty{0.123}{nm}$. (c) The voltage is raised to $\qty{8.0}{kV}$. By about what factor do the rings shrink?
:::

::: exercise exr:dbw-thomson-relativity (How much relativity matters) {level=2 kind=computation}
In @eq:dbw-thomson-k the voltage carries the factor $\sqrt{1 + eP/(2m_\mathrm{e}c^2)}$. (a) Find this factor at the lowest and the highest voltage of @tbl:dbw-thomson. (b) Without the factor, the mean $k$ of aluminium is 425.6 instead of 434.2. Find the change in percent. (c) Compare the change with the scatter of a single plate and with the uncertainty of the mean. Was Thomson right to keep the factor?
:::

::: exercise exr:dbw-aluminium-50kv (Aluminium at 50 kV) {level=2 kind=computation}
Electrons of $\qty{50}{kV}$ pass an aluminium film, $a = \qty{0.4046}{nm}$, and the plate is $\qty{32.5}{cm}$ behind it. (a) Find the wavelength with the correction of relativity. (b) Find the diameters of the (111) and (200) rings. (c) Thomson's mean $k = 434.2$ gives the inner ring through @eq:dbw-thomson-k. Which ring is closer, and by how many percent does it differ? (d) By what factor would his voltages have to be too high to explain the difference?
:::

## One electron at a time

::: exercise exr:dbw-biprism-fringes (Fringes from a biprism) {level=1 kind=computation}
Electrons of $\qty{50}{kV}$ pass a biprism whose two virtual sources are $\qty{1.0}{\micro m}$ apart. The fringes form $\qty{0.20}{m}$ behind the sources. (a) Find the wavelength with the correction of relativity. (b) Find the distance between bright fringes. (c) What magnification makes the fringes $\qty{1}{mm}$ apart?
:::

::: exercise exr:dbw-gaussian (A normalized wave) {level=2 kind=derivation}
On a line the probability is $dP = |\psi|^2\,dx$. Take $\psi(x) = A\,e^{-x^2/(4\sigma^2)}$ with $\sigma > 0$. (a) Use $\int_{-\infty}^{\infty} e^{-x^2/(2\sigma^2)}\,dx = \sigma\sqrt{2\pi}$ to find the $A > 0$ that normalizes $\psi$. (b) What is the probability of finding the particle with $|x| < \sigma$? (c) The wave is multiplied by $e^{i\phi}$ with a constant $\phi$. What changes in (a) and (b)?
:::

::: exercise exr:dbw-which-path (Watching the slits) {level=3 kind=estimation}
Take the electrons of @ex:dbw-bach, $\qty{600}{eV}$ through slits $\qty{272}{nm}$ apart. Light scattered off each electron near the slits is to show which slit it passed. (a) What is the longest wavelength of light that can tell the slits apart? (b) Find the momentum of one photon of that light and the momentum of the electron. (c) Estimate the angle through which one scattered photon can turn the electron. Compare it with the angle between fringes, and say what happens to the pattern.
:::

---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## The lines of hydrogen

::: exercise exr:bhr-hgamma (H-gamma in vacuum) {level=1 kind=computation}
The line H-gamma has the wavelength $\qty{434.0472}{nm}$ in air, where $n_\mathrm{air} = 1.000281$. Find its wavelength in vacuum, its wave number in $\mathrm{cm^{-1}}$, its frequency and the energy of its photons in electronvolts.
:::

::: exercise exr:bhr-balmer-constant (Balmer's constant) {level=1 kind=computation}
(a) Show that Balmer's formula @eq:cri-balmer is @eq:bhr-rydberg with $m = 2$ and $R_\mathrm{H} = 4/B$, if $\lambda$ is the wavelength in vacuum. (b) Balmer took $B = \qty{364.56}{nm}$ in air. Convert it to vacuum with $n_\mathrm{air} = 1.000285$ and find $R_\mathrm{H}$. (c) Compare your value with $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$ from H-alpha. Where can the difference come from?
:::

::: exercise exr:bhr-lyman-beta (Lyman-beta) {level=1 kind=computation}
Use $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$ from H-alpha to predict the wavelength of Lyman-beta, the jump from $n = 3$ to $m = 1$. Compare it with the measured $\qty{102.5728(3)}{nm}$ in vacuum [@kramida2026]. How many standard uncertainties apart are the two?
:::

::: exercise exr:bhr-ritz-halpha (H-alpha from two Lyman lines) {level=1 kind=data}
Lyman-alpha is at $\qty{121.56701(21)}{nm}$ and Lyman-beta at $\qty{102.5728(3)}{nm}$, both in vacuum [@kramida2026]. (a) Which line has the difference of their wave numbers? (b) Find its wave number with its standard uncertainty, and its wavelength in vacuum. (c) Compare it with H-alpha, $\qty{656.460}{nm}$ in vacuum.
:::

::: exercise exr:bhr-overlap (When do two series overlap?) {level=2 kind=derivation}
The series $m$ of @eq:bhr-rydberg reaches from its first line, with $n = m + 1$, to its limit. (a) Show that the series $m$ and $m + 1$ overlap if the first line of the series $m$ lies beyond the limit of the series $m + 1$. (b) Show that this happens when $m > 1 + \sqrt{2}$. (c) Which of the five series of the table overlap?
:::

## Bohr's model

::: exercise exr:bhr-n3-orbit (The orbit n = 3) {level=1 kind=computation}
Find the radius, the speed, the energy and the period of the electron on the orbit $n = 3$ of the Bohr model. Check that its angular momentum is $3\hbar$.
:::

::: exercise exr:bhr-ionize-from-2 (Ionization from n = 2) {level=1 kind=computation}
(a) How much energy does it take to ionize a hydrogen atom in the state $n = 2$? (b) What is the longest wavelength of light that can do it? (c) Compare your answer with the limit of the Balmer series in vacuum, $\qty{364.700}{nm}$. Which part of the model can explain the difference?
:::

::: exercise exr:bhr-virial (Kinetic and potential energy) {level=2 kind=derivation}
(a) Show that on every orbit of the Bohr model the kinetic energy is $K_n = -E_n$ and the potential energy is $U_n = 2E_n$. (b) An atom falls from $n = 2$ to $n = 1$. Does the electron become faster or slower? By how much does its kinetic energy change, and where does the energy of the photon come from? (c) Show that the same ratio $U = -2K$ holds for every circular orbit in a force that falls as $1/r^2$.
:::

::: exercise exr:bhr-big-atom (An atom a micrometre across) {level=2 kind=computation}
(a) Find the smallest $n$ for which the radius of a Bohr orbit is larger than $\qty{1}{\micro m}$. (b) For this $n$, find the frequency and the wavelength of the light of the jump from $n$ to $n - 1$, with the nucleus at rest. (c) Find the orbit frequency $f_n$, and compare it with the frequency of the light.
:::

## The Rydberg constant

::: exercise exr:bhr-circular (A circle in the constants) {level=2 kind=derivation}
CODATA finds the mass of the electron from $m_\mathrm{e} = 2hR_\infty/(\alpha^2c)$, and $\varepsilon_0$ is $e^2/(2\alpha hc)$. (a) Put both into @eq:bhr-rinf and show that you get $R_\infty$ back for every value of $\alpha$. (b) What does this tell you about a computation of $R_\infty$ from the CODATA values of $m_\mathrm{e}$ and $\varepsilon_0$?
:::

::: exercise exr:bhr-bohr-1913 (Bohr's numbers of 1913) {level=2 kind=computation}
In the Gaussian units of 1913, @eq:bhr-rinf reads $R_\infty c = 2\pi^2me^4/h^3$, with $e$ in esu and $m$ in grams. Bohr took $e = 4.7 \times 10^{-10}$ esu, $e/m = 5.31 \times 10^{17}$ esu per gram and $h = 6.5 \times 10^{-27}$ erg seconds [@bohr1913]. (a) Find $R_\infty c$ from his numbers. (b) The modern values are $e = 4.8032 \times 10^{-10}$ esu, $e/m = 5.2728 \times 10^{17}$ esu per gram and $h = 6.6261 \times 10^{-27}$ erg seconds. Find how much each of Bohr's three numbers changes the logarithm of $R_\infty c$. Which one made most of his error?
:::

::: exercise exr:bhr-1s2s (The 1S-2S line) {level=1 kind=computation}
Use the frequency of @eq:bhr-1s2s. (a) What wavelength would one photon of this frequency have? What is the wavelength of each of the two photons that the measurement uses? (b) Find the value of $R_\mathrm{H}$ that makes $\frac{3}{4}R_\mathrm{H}c$ equal to the measured frequency. Compare it with $R_\mathrm{H} = R_\infty/(1 + m_\mathrm{e}/m_\mathrm{p}) = \qty{1.0967758e7}{m^{-1}}$.
:::

::: exercise exr:bhr-proton-shift (How much does the size of the proton matter?) {level=3 kind=estimation}
Treat the proton as a uniform ball of charge with the radius $R$, so that its root mean square radius is $r_\mathrm{p} = \sqrt{3/5}\,R$. In the ground state, the probability density of the electron near the nucleus is $1/(\pi a_0^3)$. (a) Estimate how much the size of the proton raises the energy of the ground state, in electronvolts and as a frequency, for $r_\mathrm{p} = \qty{0.8414}{fm}$. (b) The radius fell from $\qty{0.8768}{fm}$ to $\qty{0.8414}{fm}$ in 2018. The 2S level shifts by one eighth as much as the 1S level. Estimate the relative change of $R_\infty$ that keeps the 1S-2S frequency at its measured value, and compare it with the shift of @ex:bhr-rinf-shift.
:::

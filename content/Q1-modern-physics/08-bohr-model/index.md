---
title: The hydrogen spectrum and the Bohr model
---

::: figure fig:bhr-opening {fig=q1-08-opening width=1 alt="A dark horizontal strip with a wavelength axis below it from 360 nm to 680 nm. Four bright lines stand in the strip: a red line at 656.3 nm labelled H alpha, a blue-green line at 486.1 nm labelled H beta, a blue line at 434.0 nm labelled H gamma and a violet line at 410.2 nm labelled H delta. To the left of H delta more and more lines crowd together, fainter and closer, up to a dashed line at 364.6 nm labelled series limit."}
The visible lines of hydrogen, with their wavelengths in air from the NIST Atomic Spectra Database [@kramida2026], drawn in their colours. The lines below $\qty{400}{nm}$ are in the near ultraviolet, where the eye sees little. They crowd towards the limit of the series at $\qty{364.6}{nm}$.
:::

A glass tube of hydrogen glows pink when a current passes through it. Through a grating the pink light splits into four sharp lines: red, blue-green, blue and violet, @fig:bhr-opening. Beyond the violet more lines follow, fainter and closer together, up to an edge at $\qty{364.6}{nm}$. Between the lines the atoms send out nothing. The faint light between them, near $\qty{600}{nm}$ for example, comes from hydrogen molecules that the current has not split.

The question of this chapter: a hydrogen atom glows at $\qty{656.28}{nm}$ in air and never at $\qty{600}{nm}$. Why these numbers, and can we compute them to four figures?

Niels Bohr gave the answer in 1913 [@bohr1913]. He kept the nucleus of Chapter 6, and he broke classical physics in two places. The electron stays only on certain orbits, and it sends out light only when it jumps from one orbit to another. With these rules and the Planck constant he computed the constant of Balmer's formula, which had waited 28 years for a reason. Bohr's picture of an electron on a circle is wrong, as Volume Q2 shows. But his energies of hydrogen are right to about one part in $10^5$. The constant of his formula is now one of the most precisely known constants of physics.

Section 1 collects the lines of hydrogen into series and finds the rules of Rydberg and Ritz (@sec:bhr-hydrogen-lines). Section 2 builds Bohr's model and derives the radii, the speeds and the energies of the orbits (@sec:bhr-bohr-model). Section 3 computes the Rydberg constant from the constants of nature and tells how it is measured today (@sec:bhr-rydberg-constant). Section 4 lets the proton move and finds heavy hydrogen (@sec:bhr-reduced-mass). In Section 5 you compute the four visible lines and compare them with the measured ones, the milestone of this volume (@sec:bhr-milestone). Section 6 shows where the model fails (@sec:bhr-limits), and Section 7 finds the same lines in the Sun and in flames. In the lab of Section 8 you measure them in sunlight and in a salted flame, and Section 9 collects six misconceptions.

## Goals

- Write the Rydberg formula for the series of hydrogen, and convert between wavelengths in vacuum and in air.
- State Bohr's postulates of 1913, and derive the radii, the speeds and the energies of the orbits.
- Compute the Rydberg constant $R_\infty$ from the constants, and explain why it is known so precisely.
- Use the reduced mass to get the constants $R_\mathrm{H}$ and $R_\mathrm{D}$, and explain how Urey found deuterium.
- Predict the Balmer lines with the reduced mass and match NIST to four significant figures, and name what is left over.
- Use the model for ions with one electron, and say where it fails.
- Explain why a gas absorbs only the lines that start on a filled level, and fit the levels of sodium with the quantum defect.
- Measure lines in sunlight and in a salted flame with a cubic calibration, and combine correlated uncertainties.

## Prerequisites

You need from Chapter 1 Balmer's formula and the collapse of a classical atom (@sec:cri-atoms). From Chapter 2 you need the electronvolt (@sec:fst-units), and from Chapter 4 the energy of a photon, $E = h\nu$ (@eq:pho-photon-energy). From Chapter 6 you need the nucleus and the Coulomb force on the electron (@eq:rth-coulomb). From M1 you need the acceleration on a circle (@sec:circular-motion) and the angular momentum of a particle (@sec:angular-momentum-of-a-particle). The mathematics is the sum of a series and its limit (math3:N1, Chapter 15).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. The lines of hydrogen crowd together towards $\qty{364.6}{nm}$. Is there a line at $\qty{350}{nm}$?
2. An electron is bound more tightly in a small orbit. Does it then move faster or more slowly than in a large orbit?
3. Hydrogen at room temperature lets visible light through without a dark line. Why does it not absorb its own red line?
4. Light of a line has a wavelength in air and another in vacuum. In which figure of $\qty{656.28}{nm}$ do the two differ?

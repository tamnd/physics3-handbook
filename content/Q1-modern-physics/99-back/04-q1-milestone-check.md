---
title: The milestone check
---

The milestone of this book has two halves. In the first you get the Planck constant from Millikan's data of 1916 and from your LEDs. Then you compare both with the exact value (Chapter 4). In the second you compute the four visible lines of hydrogen from Bohr's model and compare them with the measured lines (Chapter 8). This page puts the results side by side. Before you read a row, find the result of your own run, or redo the analysis on paper. If a row puzzles you, read the section in brackets again.

## The Planck constant

| Source | Method | $h$ ($10^{-34}\ \mathrm{J\,s}$) | Gap from the exact value |
| --- | --- | --- | --- |
| Millikan 1916, fitted in @sec:pho-millikan | the end of the current against the frequency, for sodium and six lines of mercury | $6.683 \pm 0.091$ | 0.86 percent high, 0.63 standard errors |
| Millikan 1916, his own value | the same data, with his value of $e$ from 1913 | $6.569$ | 0.86 percent low |
| sample record of @lab:pho-led-planck, simulated | the turn-on voltages of six LEDs | $7.47 \pm 0.55$ | 12.8 percent high, 1.5 standard errors |

The exact value is $h = \const[full]{h}$. Millikan's line agrees with it within its standard error. His own value was low mainly because his $e$ was 0.61 percent low (@sec:pho-millikan).

The LED record is simulated, so only your own LEDs test the method. In the sample the result is high because the offset $eV_\mathrm{on} - h\nu$ differs between the two materials of the LEDs. The LEDs show that the energy of a photon grows in proportion to its frequency, to about 15 percent. Their standard error is six times that of Millikan's line.

## The lines of hydrogen

| Line | Bohr, in air (nm) | NIST, in air (nm) | Residual (ppm) | Residual in standard uncertainties |
| --- | --- | --- | --- | --- |
| H-alpha | 656.2883 | 656.279(3) | 14.2 | 3.1 |
| H-beta | 486.1380 | 486.135(5) | 6.1 | 0.6 |
| H-gamma | 434.0510 | 434.0472(6) | 8.7 | 6.3 |
| H-delta | 410.1777 | 410.1734(6) | 10.6 | 7.2 |

The model needs only two constants of @sec:q1-table-of-constants, $R_\infty$ and the ratio $m_\mathrm{e}/m_\mathrm{p}$ for the reduced mass, and Edlén's formula for the air (@sec:bhr-milestone). The residual is computed minus measured, in parts per million of the wavelength [@kramida2026]. Each line agrees with NIST within one unit of the fifth significant figure, better than the four figures that the milestone asked for.

But all four computed lines are too long, and two of them by more than six standard uncertainties. Chance does not do that. Bohr's model leaves out the fine structure, which shifts each level by a share of order $\alpha^2$. The centres of the fine structure, from the NIST levels, agree with the measured lines within 1.5 standard uncertainties.

## What the two halves share

In each half a model built from a few constants meets a measurement, and the size of the miss tells what the model leaves out. For Millikan's line the miss lies inside the error, so the data see nothing beyond Einstein's equation. For the LEDs the miss comes from the materials, which the rule $eV_\mathrm{on} \approx h\nu$ ignores. For hydrogen it is the fine structure, which Volume Q2 adds to the Schrödinger equation.

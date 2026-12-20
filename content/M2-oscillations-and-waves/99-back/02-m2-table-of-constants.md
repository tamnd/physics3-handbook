---
title: The constants
---

This table gives the constants that the volume uses, with all their digits. The values come from `constants.yaml`, the same file that gives the values in the text (@sec:m2-how-to-use). An exact value has no uncertainty. For a measured value, the digits in brackets are the standard uncertainty of the last digits.

## Exact by the definition of the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| speed of light in vacuum | $c$ | $\const[full]{c}$ | SI Brochure, 9th edition, 2019 |

## Measured

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| atomic mass constant | $m_\mathrm{u}$ | $\const[full]{m_u}$ | CODATA 2022 |

The atomic mass constant is one twelfth of the mass of an atom of carbon 12. Chapter 1 and Chapter 4 use it for the masses of the atoms in a molecule, given in the unit $\mathrm{u}$.

## Exact by convention

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| acceleration of free fall at the surface of the Earth, a typical value | $g$ | $\const[full]{g}$ | $g_\mathrm{n} = \const[full]{g_n}$ of CODATA 2022, rounded to 3 digits |

## Values that are not constants

The speed of sound in air is not a constant of the book. It changes with the temperature and with the water in the air, so each value holds at one temperature. In dry air at $\qty{20}{°C}$ it is $\qty{343.4}{m/s}$, and it grows by about $\qty{0.6}{m/s}$ for each degree. These values come from the data set `speed-of-sound-air`, which uses the formula of Cramer [@cramer1993]. The density of water, the tension of a string and the depth of a pond are also values for one case, and not constants.

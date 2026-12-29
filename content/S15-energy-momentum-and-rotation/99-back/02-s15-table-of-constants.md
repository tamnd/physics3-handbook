---
title: The constants
---

This table gives the constants that the book uses, with all their digits. The values come from `constants.yaml`, the same file that gives the values in the text. The book uses the typical value $g$ of the acceleration of free fall in almost every chapter. The standard value $g_\mathrm{n}$ is in the table because Chapter 5 uses it for the definition of the metric horsepower. The two radii of the Earth come in Chapters 8, 10 and 12. The first three values are exact, because people chose them: they are not measurements. The mean radius is calculated from a reference shape of the Earth that people agreed on.

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| acceleration of free fall at the surface of the Earth, a typical value | $g$ | $\const[full]{g}$ | $g_\mathrm{n}$ rounded to 3 digits |
| standard acceleration of free fall | $g_\mathrm{n}$ | $\const[full]{g_n}$ | CODATA 2022 |
| nominal equatorial radius of the Earth | $R_\oplus$ | $\const[full]{R_E}$ | IAU 2015 Resolution B3 |
| mean radius of the Earth | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | IUGG, Geodetic Reference System 1980 |

The local value of $g$ changes a little with the place on the Earth, from about \qty{9.78}{m/s^2} at the equator to about \qty{9.83}{m/s^2} at the poles. Use $g$ for a falling body or a weight, and $g_\mathrm{n}$ only for the definition of a unit. The Earth is not a perfect sphere: its radius at the equator is about \qty{21}{km} larger than its radius at the poles. Chapter 10 uses the radius at the equator, for the speed of a point on the ground. Chapters 8 and 12 use the mean radius, which treats the Earth as a sphere. The mean radius is $(2a + b)/3$, where $a = \qty{6378137}{m}$ is the radius at the equator and $b = \qty{6356752.3141}{m}$ the radius at the poles of the reference shape.

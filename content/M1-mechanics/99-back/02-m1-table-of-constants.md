---
title: The constants
---

This table gives the constants that the volume uses, with all their digits. The values come from `constants.yaml`, the same file that gives the values in the text (@sec:m1-constants). An exact value has no uncertainty. For a measured value, the digits in brackets are the standard uncertainty of the last digits.

## Exact by the definition of the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| speed of light in vacuum | $c$ | $\const[full]{c}$ | SI Brochure, 9th edition, 2019 |
| Planck constant | $h$ | $\const[full]{h}$ | SI Brochure, 9th edition, 2019 |

## Measured

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| Newtonian constant of gravitation | $G$ | $\const[full]{G}$ | CODATA 2022 |
| electron mass | $m_\mathrm{e}$ | $\const[full]{m_e}$ | CODATA 2022 |
| proton mass | $m_\mathrm{p}$ | $\const[full]{m_p}$ | CODATA 2022 |

## Exact by convention

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| standard acceleration of free fall | $g_\mathrm{n}$ | $\const[full]{g_n}$ | CODATA 2022 |
| standard atmosphere | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| acceleration of free fall at the surface of the Earth, a typical value | $g$ | $\const[full]{g}$ | $g_\mathrm{n}$ rounded to 3 digits |

The local value of $g$ is from $\qty{9.78}{m/s^2}$ at the equator to $\qty{9.83}{m/s^2}$ at the poles (@fig:m1-g-latitude). Use $g$ for a falling body or a weight, and $g_\mathrm{n}$ only for the definition of a unit or a standard.

## Astronomy

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| astronomical unit | $\mathrm{au}$ | $\const[full]{au}$ | IAU 2012 Resolution B2 |
| nominal solar mass parameter | $(GM)_\odot$ | $\const[full]{GM_sun}$ | IAU 2015 Resolution B3 |
| nominal solar radius | $R_\odot$ | $\const[full]{R_sun}$ | IAU 2015 Resolution B3 |
| nominal terrestrial mass parameter | $(GM)_\oplus$ | $\const[full]{GM_E}$ | IAU 2015 Resolution B3 |
| nominal equatorial radius of the Earth | $R_\oplus$ | $\const[full]{R_E}$ | IAU 2015 Resolution B3 |

A nominal value is exact by convention. It is a unit for astronomy, and not a measurement of the Sun or the Earth. The product $GM$ is known far better than $G$, so the volume gives the mass of the Sun or the Earth through $GM$.

## Geodesy

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| mean radius of the Earth | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | IUGG, Geodetic Reference System 1980 [@moritz2000] |

The mean radius is $(2a + b)/3$, from the equatorial radius $a$ and the polar radius $b$ of the reference ellipsoid of the Earth. It is exact by convention, as a nominal value is. Use it for a round Earth, and $R_\oplus$ for a height above the equator.

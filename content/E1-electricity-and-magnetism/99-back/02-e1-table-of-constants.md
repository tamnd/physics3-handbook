---
title: The constants
---

This table gives the constants that the volume uses, with all their digits. The values come from `constants.yaml`, the same file that gives the values in the text (@sec:e1-how-to-use). An exact value has no uncertainty. For a measured value, the digits in brackets are the standard uncertainty of the last digits.

## Exact by the definition of the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| speed of light in vacuum | $c$ | $\const[full]{c}$ | SI Brochure, 9th edition, 2019 |
| elementary charge | $e$ | $\const[full]{e}$ | SI Brochure, 9th edition, 2019 |
| Boltzmann constant | $k_\mathrm{B}$ | $\const[full]{k_B}$ | SI Brochure, 9th edition, 2019 |
| Avogadro constant | $N_\mathrm{A}$ | $\const[full]{N_A}$ | SI Brochure, 9th edition, 2019 |
| reduced Planck constant | $\hbar$ | $\const[full]{hbar}$ | CODATA 2022, from the exact $h$ of the SI |

## Measured

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| vacuum electric permittivity | $\varepsilon_0$ | $\const[full]{epsilon_0}$ | CODATA 2022 |
| vacuum magnetic permeability | $\mu_0$ | $\const[full]{mu_0}$ | CODATA 2022 |
| electron mass | $m_\mathrm{e}$ | $\const[full]{m_e}$ | CODATA 2022 |
| proton mass | $m_\mathrm{p}$ | $\const[full]{m_p}$ | CODATA 2022 |
| atomic mass constant | $m_\mathrm{u}$ | $\const[full]{m_u}$ | CODATA 2022 |
| Bohr radius | $a_0$ | $\const[full]{a_0}$ | CODATA 2022 |
| Bohr magneton | $\mu_\mathrm{B}$ | $\const[full]{mu_B}$ | CODATA 2022 |
| Newtonian constant of gravitation | $G$ | $\const[full]{G}$ | CODATA 2022 |

Since the SI of 2019, $c$ and $e$ are exact, and $\varepsilon_0$ and $\mu_0$ are measured. The two are not free of each other: $\varepsilon_0\mu_0 c^2 = 1$ holds exactly, so a measurement of one gives the other. The value of $\mu_0$ differs from the old exact value $4\pi \times 10^{-7}$ in $\mathrm{N/A^2}$ by less than one part in $10^9$.

## Exact by convention

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| standard atmosphere | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| acceleration of free fall at the surface of the Earth, a typical value | $g$ | $\const[full]{g}$ | $g_\mathrm{n} = \const[full]{g_n}$ of CODATA 2022, rounded to 3 digits |

## Astronomy

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| nominal terrestrial mass parameter | $(GM)_\oplus$ | $\const[full]{GM_E}$ | IAU 2015 Resolution B3 |
| nominal equatorial radius of the Earth | $R_\oplus$ | $\const[full]{R_E}$ | IAU 2015 Resolution B3 |

A nominal value is exact by convention. It is a unit for astronomy, and not a measurement of the Earth.

## Geodesy

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| mean radius of the Earth | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | IUGG, Geodetic Reference System 1980 [@moritz2000] |

The mean radius is $(2a + b)/3$, from the equatorial radius $a$ and the polar radius $b$ of the reference ellipsoid of the Earth. It is exact by convention, as a nominal value is. Use it for a round Earth, and $R_\oplus$ for a height above the equator.

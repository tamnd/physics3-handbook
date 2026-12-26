---
title: Units and constants
---

Astronomy keeps a few units of its own, because a metre is too small for the sky. This page gives each of them in SI units, and then the constants that the book uses, with all their digits. The values of the constants come from `constants.yaml`, the same file that gives the values in the text (@sec:a1-how-to-use). An exact value has no uncertainty. For a measured value, the digits in brackets are the standard uncertainty of the last digits.

## The units of astronomy

| Unit | Symbol | SI value | Definition |
| --- | --- | --- | --- |
| astronomical unit | $\mathrm{au}$ | $\const[full]{au}$ | exact, IAU 2012 Resolution B2 [@iau2012] |
| parsec | $\mathrm{pc}$ | $\qty{3.085677581e16}{m}$ | $648\,000/\pi\ \mathrm{au} = \qty{206264.806}{au}$ |
| kiloparsec, megaparsec | $\mathrm{kpc}$, $\mathrm{Mpc}$ | $10^3$ and $10^6\ \mathrm{pc}$ | |
| light-year | $\mathrm{ly}$ | $\qty{9460730472580800}{m}$ | the path of light in a Julian year; exact |
| Julian year | $\mathrm{yr}$ | $\qty{31557600}{s}$ | 365.25 days of $\qty{86400}{s}$; exact |
| arcsecond | $''$ | $\qty{4.84813681e-6}{rad}$ | $\pi/648\,000\ \mathrm{rad}$ |
| milliarcsecond | $\mathrm{mas}$ | $\qty{4.84813681e-9}{rad}$ | $0.001''$ |
| electronvolt | $\mathrm{eV}$ | $\qty{1.602176634e-19}{J}$ | the charge $e$ times one volt; exact |
| solar mass | $M_\odot$ | $\qty{1.98841(4)e30}{kg}$ | $(GM)_\odot/G$ |
| solar radius | $R_\odot$ | $\const[full]{R_sun}$ | nominal, IAU 2015 Resolution B3 [@prsa2016] |
| solar luminosity | $L_\odot$ | $\qty{3.828e26}{W}$ | nominal, IAU 2015 Resolution B3 [@prsa2016] |
| mass of the Earth | $M_\oplus$ | $\qty{5.97217(13)e24}{kg}$ | $(GM)_\oplus/G$ |
| mass of Jupiter | $M_\mathrm{J}$ | $\qty{1.89812(4)e27}{kg}$ | $(GM)_\mathrm{J}/G$, with the nominal $(GM)_\mathrm{J} = \qty{1.2668653e17}{m^3/s^2}$ [@prsa2016] |
| radius of Jupiter | $R_\mathrm{J}$ | $\qty{7.1492e7}{m}$ | nominal, at the equator [@prsa2016] |

A few relations come up again and again. One parsec is 3.2616 light-years, and one light-year is 63 241 astronomical units. A billion years is $10^9$ Julian years. The Hubble constant is quoted in $\mathrm{km\,s^{-1}\,Mpc^{-1}}$, and
$$ 1\ \mathrm{km\,s^{-1}\,Mpc^{-1}} = \qty{3.24078e-20}{s^{-1}} = \frac{1}{\qty{9.778e11}{yr}} . $$
So $H_0 = 70$ in these units gives a Hubble time of $977.8/70 = 14.0$ billion years (@sec:bbg-age-and-fate).

The masses of the Sun, the Earth and Jupiter carry the uncertainty of $G$, 22 parts in a million. Their products with $G$ are known far better, so the book works with $(GM)$ when it can.

## Exact by the definition of the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| speed of light in vacuum | $c$ | $\const[full]{c}$ | SI Brochure, 9th edition, 2019 [@bipm2019] |
| Planck constant | $h$ | $\const[full]{h}$ | SI Brochure, 9th edition, 2019 |
| elementary charge | $e$ | $\const[full]{e}$ | SI Brochure, 9th edition, 2019 |
| Boltzmann constant | $k_\mathrm{B}$ | $\const[full]{k_B}$ | SI Brochure, 9th edition, 2019 |

## Exact, derived from the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| reduced Planck constant | $\hbar$ | $\const[full]{hbar}$ | CODATA 2022 [@mohr2025] |
| Stefan-Boltzmann constant | $\sigma$ | $\const[full]{sigma}$ | CODATA 2022 |
| Wien constant | $b$ | $\const[full]{b}$ | CODATA 2022 |

These three follow from $c$, $h$ and $k_\mathrm{B}$, so they are exact too. Their digits never end, and the table stops after ten.

## Measured

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| Newtonian constant of gravitation | $G$ | $\const[full]{G}$ | CODATA 2022 |
| electron mass | $m_\mathrm{e}$ | $\const[full]{m_e}$ | CODATA 2022 |
| proton mass | $m_\mathrm{p}$ | $\const[full]{m_p}$ | CODATA 2022 |
| atomic mass constant | $m_\mathrm{u}$ | $\const[full]{m_u}$ | CODATA 2022 |

## Exact by convention

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| standard atmosphere | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| acceleration of free fall at the surface of the Earth, a typical value | $g$ | $\const[full]{g}$ | $g_\mathrm{n}$ of CODATA 2022, rounded to 3 digits |
| astronomical unit | $\mathrm{au}$ | $\const[full]{au}$ | IAU 2012 Resolution B2 |
| nominal solar mass parameter | $(GM)_\odot$ | $\const[full]{GM_sun}$ | IAU 2015 Resolution B3 |
| nominal solar radius | $R_\odot$ | $\const[full]{R_sun}$ | IAU 2015 Resolution B3 |
| nominal terrestrial mass parameter | $(GM)_\oplus$ | $\const[full]{GM_E}$ | IAU 2015 Resolution B3 |
| nominal equatorial radius of the Earth | $R_\oplus$ | $\const[full]{R_E}$ | IAU 2015 Resolution B3 |
| mean radius of the Earth | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | Geodetic Reference System 1980 [@moritz2000] |

A nominal value is a unit for astronomy, and not a measurement of the Sun or the Earth. The true radius of the Sun differs from $R_\odot$ by a few parts in ten thousand. The true radius of the Earth changes from the equator to the pole. Use $\bar{R}_\oplus$ for a round Earth, and $R_\oplus$ for a height above the equator.

---
title: Units and constants
---

The kitchen, the road and the doctor use units of their own beside the SI. This page gives each unit of daily life that the book meets in SI units. Then it gives the constants that the book uses, with all their digits. The values of the constants come from `constants.yaml`, the same file that gives the values in the text (@sec:b1-how-to-use). An exact value has no uncertainty.

## Units of daily life

| Unit | Symbol | SI value | Where the book meets it |
| --- | --- | --- | --- |
| degree Celsius | $\mathrm{°C}$ | a reading $\theta$ is the temperature $\theta + \qty{273.15}{K}$; exact | the kitchen and the weather, Chapters 4, 6, 7 and 11 |
| degree Fahrenheit | $\mathrm{°F}$ | a reading $\theta_\mathrm{F}$ is $(\theta_\mathrm{F} - 32)/1.8$ in degrees Celsius; exact | roasting times, the wind chill and the heat index of the United States, Chapters 4, 6 and 11 |
| kilocalorie | $\mathrm{kcal}$ | $\qty{4184}{J}$; exact | food labels, Chapter 4 |
| metabolic equivalent | $\mathrm{MET}$ | $\qty{1}{kcal/(kg.h)} = \qty{1.162}{W/kg}$ | the power of an activity, Chapter 4 (@eq:bdy-met) |
| millimetre of mercury | $\mathrm{mmHg}$ | $\qty{133.322387415}{Pa}$; exact by convention | blood pressure, Chapter 4 |
| litre | $\mathrm{L}$ | $\qty{0.001}{m^3}$; exact | volumes of water and air |
| kilometre per hour | $\mathrm{km/h}$ | $1/3.6\ \mathrm{m/s} = \qty{0.2778}{m/s}$; exact by definition of the hour | bicycles, cars and wind, Chapters 5, 11 and 12 |
| mile per hour | $\mathrm{mph}$ | $\qty{0.44704}{m/s}$; exact | running speeds, the wind chill and the risk studies, Chapters 4 and 12 |
| inch | $\mathrm{in}$ | $\qty{25.4}{mm}$; exact | the width of a guitar wire and the pixels of a screen, Chapters 9 and 10 |
| hectopascal | $\mathrm{hPa}$ | $\qty{100}{Pa}$; exact | weather maps, Chapter 11 |
| electronvolt | $\mathrm{eV}$ | $\qty{1.602176634e-19}{J}$; exact | the energy of a molecule or a photon, Chapters 6 and 7 |
| decibel | $\mathrm{dB}$ | the level $20\log_{10}(p/p_0)$ for a pressure amplitude $p$, with $p_0 = \qty{20}{µPa}$ | loudness, Chapter 9 (@eq:mus-decibel) |

A few relations come up again and again. A speed of $\qty{100}{km/h}$ is $\qty{27.8}{m/s}$, and 30 miles per hour is $\qty{48.3}{km/h}$. A day of food at $\qty{2000}{kcal}$ is $\qty{8.37}{MJ}$, a mean power of $\qty{96.9}{W}$. A change of $\qty{1}{K}$ is a change of $\qty{1}{°C}$, and of 1.8 degrees Fahrenheit.

## Exact by the definition of the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| speed of light in vacuum | $c$ | $\const[full]{c}$ | SI Brochure, 9th edition, 2019 [@bipm2019] |
| Planck constant | $h$ | $\const[full]{h}$ | SI Brochure, 9th edition, 2019 |
| Boltzmann constant | $k_\mathrm{B}$ | $\const[full]{k_B}$ | SI Brochure, 9th edition, 2019 |
| Avogadro constant | $N_\mathrm{A}$ | $\const[full]{N_A}$ | SI Brochure, 9th edition, 2019 |

## Exact, derived from the SI

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| molar gas constant | $R$ | $\const[full]{R}$ | CODATA 2022 [@mohr2025] |
| Stefan-Boltzmann constant | $\sigma$ | $\const[full]{sigma}$ | CODATA 2022 |

The gas constant is $N_\mathrm{A} k_\mathrm{B}$, and $\sigma$ follows from $c$, $h$ and $k_\mathrm{B}$, so both are exact too. Their digits never end, and the table stops after ten.

## Exact by convention

| Constant | Symbol | Value | Source |
| --- | --- | --- | --- |
| standard acceleration of free fall | $g_\mathrm{n}$ | $\const[full]{g_n}$ | CODATA 2022 |
| standard atmosphere | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| acceleration of free fall at the surface of the Earth, a typical value | $g$ | $\const[full]{g}$ | $g_\mathrm{n}$ rounded to 3 digits |
| mean radius of the Earth | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | Geodetic Reference System 1980 [@moritz2000] |

The book uses $g$ for a falling body or a weight. The local value lies between $\qty{9.78}{m/s^2}$ at the equator and $\qty{9.83}{m/s^2}$ at the poles, so three digits are all that a home lab can use. Chapter 12 uses $g_\mathrm{n}$, because crash tests and the limits of helmets count accelerations in units of $g_\mathrm{n}$.

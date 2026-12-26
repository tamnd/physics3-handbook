---
title: The Sun, the planets and the stars
---

These tables collect the numbers that the chapters use again and again. Look here when a problem needs the radius of Mars or the distance of Sirius. Each table names its source. The values agree with those of the chapters, which cite the same sources.

## The Sun

The radius, the luminosity and the temperature are the nominal values of IAU 2015 Resolution B3 [@prsa2016]. They are exact by definition, and close to the measured values. The mass follows from the nominal $(GM)_\odot$ and the measured $G$, so it carries the uncertainty of $G$, 22 parts in a million.

| Quantity | Value |
| --- | --- |
| mass | $M_\odot = (GM)_\odot/G = \qty{1.98841e30}{kg}$ |
| radius | $R_\odot = \const[full]{R_sun}$ |
| luminosity | $L_\odot = \qty{3.828e26}{W}$ |
| effective temperature | $T_\odot = \qty{5772}{K}$ |
| mean density | $\qty{1410}{kg/m^3}$ |
| gravity at the surface | $(GM)_\odot/R_\odot^2 = \qty{274}{m/s^2}$ |
| angular diameter at $\qty{1}{au}$ | $2R_\odot/\qty{1}{au} = \qty{0.533}{°}$ |
| time for light to cross $\qty{1}{au}$ | $\qty{499.0}{s}$ |
| flux at $\qty{1}{au}$ | $L_\odot/(4\pi \cdot \qty{1}{au}^2) = \qty{1361}{W/m^2}$ |

## The planets

The masses, the radii and the densities come from the planetary fact sheet of NASA [@williams2026], in the data set `nasa-planets`. The radius is the radius at the equator. The semi-major axis $a$ and the eccentricity $e$ are the mean elements of J2000 [@standish2026], in the data set `planet-orbits`. The period is the sidereal period, from the rate of the mean longitude in the same table.

| Planet | Mass ($M_\oplus$) | Radius (km) | Density ($\mathrm{kg/m^3}$) | $a$ (au) | $e$ | Period (yr) |
| --- | --- | --- | --- | --- | --- | --- |
| Mercury | 0.0553 | 2440 | 5429 | 0.387 | 0.206 | 0.2409 |
| Venus | 0.816 | 6052 | 5243 | 0.723 | 0.007 | 0.6152 |
| Earth | 1 | 6378 | 5514 | 1.000 | 0.017 | 1.0000 |
| Mars | 0.108 | 3396 | 3934 | 1.524 | 0.093 | 1.881 |
| Jupiter | 318 | 71 492 | 1326 | 5.203 | 0.048 | 11.86 |
| Saturn | 95.1 | 60 268 | 687 | 9.537 | 0.054 | 29.45 |
| Uranus | 14.5 | 25 559 | 1270 | 19.19 | 0.047 | 84.02 |
| Neptune | 17.1 | 24 764 | 1638 | 30.07 | 0.009 | 164.8 |

The mass of the Earth is $M_\oplus = (GM)_\oplus/G = \qty{5.9722e24}{kg}$. The inner four planets have densities of 3900 to 5500 kilograms per cubic metre, the densities of rock and iron. The giants are less dense than rock, and Saturn is less dense than water.

## The nearest stars

The table lists the stars within $\qty{3.3}{pc}$ of the Sun. They come from the 10 parsec sample of Reylé and her colleagues [@reyle2021], in the data set `nearby-stars`. Most of the parallaxes come from Gaia. Stars of one system share a number. The two distances of Sirius come from two satellites, Hipparcos for A and Gaia for B, and they differ by 1 percent, although the stars are close together. A blank $V$ means that the catalogue gives no visual magnitude. In the last column, M is a red dwarf, and DA a white dwarf. L, T and Y are brown dwarfs, too light to burn hydrogen.

| No. | Star | Distance (pc) | Distance (ly) | $V$ | Type |
| --- | --- | --- | --- | --- | --- |
| 1 | Proxima Centauri | 1.302 | 4.25 | 11.13 | M5.5 |
| 1 | Alpha Centauri A (Rigil Kentaurus) | 1.346 | 4.39 | 0.01 | G2 |
| 1 | Alpha Centauri B (Toliman) | 1.346 | 4.39 | 1.33 | K1 |
| 2 | Barnard's Star | 1.828 | 5.96 | 9.51 | M3.5 |
| 3 | Luhman 16 A and B | 1.994 | 6.50 | 16.2 | L7.5, T0.5 |
| 4 | WISE J0855-0714 | 2.28 | 7.43 | | Y |
| 5 | Wolf 359 | 2.409 | 7.86 | 13.51 | M6 |
| 6 | Lalande 21185 | 2.546 | 8.30 | 7.52 | M1.5 |
| 7 | Sirius A | 2.637 | 8.60 | $-1.46$ | A1 |
| 7 | Sirius B | 2.670 | 8.71 | 8.44 | DA |
| 8 | UV Ceti and BL Ceti | 2.675, 2.720 | 8.72, 8.87 | | M6, M5 |
| 9 | Ross 154 | 2.976 | 9.71 | 10.43 | M3.5 |
| 10 | Ross 248 | 3.160 | 10.31 | | M5 |
| 11 | Epsilon Eridani (Ran) | 3.220 | 10.50 | 3.73 | K2 |
| 12 | Lacaille 9352 | 3.288 | 10.72 | 7.34 | M2 |

Of the 17 bodies in the table, only four are bright enough to see with the eye. They are Alpha Centauri A and B, Sirius A and Epsilon Eridani. Most of the neighbours of the Sun are red dwarfs too faint to see without a telescope (Chapter 6).

## The brightest stars

The table lists the 15 brightest stars of the night sky, from the Bright Star Catalogue [@hoffleit1991], in the data set `bright-stars`. The distances come from the parallaxes of the new reduction of Hipparcos [@vanleeuwen2007], in the data set `nearby-stars`. Alpha Centauri takes the distance of the table above. The last column gives the uncertainty of the distance.

| Star | $V$ | Distance (pc) | Distance (ly) | Uncertainty |
| --- | --- | --- | --- | --- |
| Sirius | $-1.46$ | 2.64 | 8.6 | 0.4 % |
| Canopus | $-0.72$ | 95 | 310 | 5 % |
| Alpha Centauri, A and B | $-0.29$ | 1.35 | 4.4 | 0.2 % |
| Arcturus | $-0.04$ | 11.3 | 36.7 | 0.6 % |
| Vega | 0.03 | 7.68 | 25.0 | 0.3 % |
| Capella | 0.08 | 13.1 | 42.8 | 0.6 % |
| Rigel | 0.12 | 260 | 860 | 9 % |
| Procyon | 0.38 | 3.51 | 11.5 | 0.4 % |
| Achernar | 0.46 | 42.8 | 139 | 2 % |
| Betelgeuse | 0.50 | 150 | 500 | 13 % |
| Hadar | 0.61 | 120 | 390 | 6 % |
| Acrux | 0.76 | 99 | 320 | 5 % |
| Altair | 0.77 | 5.13 | 16.7 | 0.3 % |
| Aldebaran | 0.85 | 20.4 | 66.6 | 1.6 % |
| Antares | 0.96 | 170 | 550 | 17 % |

Betelgeuse and Antares are red supergiants whose brightness changes, and their large disks make their parallaxes hard to measure. Of the 15 stars, 7 lie within $\qty{15}{pc}$. Most of the others are giants and supergiants, up to hundreds of parsecs away. We see them because they are hundreds or thousands of times more luminous than the Sun (Chapter 8).

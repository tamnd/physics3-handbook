---
title: The census
---

Each method finds some planets easily and misses others. A count of all known planets is therefore not a fair sample of the planets that exist. To learn what planets are common, we must read the census together with the biases of the methods that made it.

## The archive

The NASA Exoplanet Archive keeps the list of all planets that have been confirmed, with their measured properties [@akeson2013; @christiansen2025]. The book keeps a copy taken on 23 December 2026, in `data/A1/exoplanet-archive/`. It lists 6488 planets. Of these, 4803 were found by transits, 1207 by the wobble, 296 by microlensing and 99 by imaging. Pulsar timing found 8, and the positions on the sky 17. The other 58 were found in other ways, most of them from shifts in the times of transits and eclipses. Only 46 planets were known by the end of 2000, and 498 by the end of 2010. Kepler and TESS brought most of the rest.

@fig:exo-census-mass draws the mass of each planet against its period, coloured by the method that found it. @fig:exo-census-radius draws the radius against the period for the planets that transit. The planets of the Solar System are marked for comparison. Switch the methods on one at a time in the moving figure, and watch each one fill its own corner.

::: figure fig:exo-census-mass {fig=a1-13-census-mass width=1 interactive=exo-census}
The mass of each confirmed planet with a measured mass, 2987 in all, against its period, on logarithmic axes, coloured by the method that found it. For planets found by the wobble only, the mass is the minimum mass. One planet, with a period of about a million years, lies beyond the right edge. The letters mark the planets of the Solar System. Data: NASA Exoplanet Archive, 23 December 2026 [@christiansen2025].
:::

::: figure fig:exo-census-radius {fig=a1-13-census-radius width=1}
The radius of each planet found by its transit against its period, on logarithmic axes, with the planets of the Solar System marked. Data: the same archive as @fig:exo-census-mass [@christiansen2025].
:::

## Hot Jupiters

In the top left of @fig:exo-census-mass lies a crowd of hot Jupiters, with masses near that of Jupiter and periods of a few days. Of the 43 planets found by the wobble before 2001, 10 have periods shorter than 10 days. Are such planets common, then? No. A careful count around nearby stars like the Sun finds a hot Jupiter around only about 1 percent of them [@wright2012]. They were found so early because both the wobble and the transits favour them.

Compare a hot Jupiter with Jupiter itself, for the wobble. Its period of a few days takes only a few nights to cover, while Jupiter's takes 12 years. By @eq:exo-k its semi-amplitude is larger by the cube root of the ratio of the periods. For the mass of Jupiter and a period of 4 days, that gives $\qty{128}{m/s}$ instead of $\qty{12.5}{m/s}$. For the transit, its chance is 1 in 11 instead of 1 in 1100, and it transits every few days. A survey of a few months can catch ten of its transits, and none of Jupiter's.

## The radius valley

Most planets found by Kepler are smaller than Neptune, which has four Earth radii. The Solar System has no planet between the Earth and Neptune in size. Yet such planets are the most common in the galaxy. In 2017 Benjamin Fulton and his colleagues measured the radii of the stars of Kepler more precisely, and so the radii of their planets [@fulton2017]. They found a valley between 1.5 and 2 Earth radii. Near 1.8 Earth radii there are only about half as many planets as on either side (@fig:exo-valley).

The gap splits the small planets into two kinds. Below it are super-Earths, made of rock and iron. Above it are mini-Neptunes, with a core wrapped in a thick layer of hydrogen and helium. The likely cause is the heat of the star. Close to their stars, planets that start with a thin layer of gas lose it, and shrink below the gap.

::: figure fig:exo-valley {fig=a1-13-valley width=0.8}
The number of planets in bins of radius, for the 900 planets of Kepler with well measured stars in the sample of @fulton2017. The valley lies between 1.5 and 2 Earth radii. Data: VizieR, catalogue J/AJ/154/109.
:::

## Biases

Every method sees a different part of the plane of @fig:exo-census-mass:

- the wobble finds heavy planets close in, since $K$ grows with $m$ and with $1/P^{1/3}$, and the record must cover a few periods;
- transits find large planets close in, since the chance is $R_\star/a$, and a search needs at least two or three transits;
- imaging finds young giant planets far out, tens of au from their star;
- microlensing finds planets at 1 to 10 au, around faint stars far away;
- the positions on the sky find giant planets far out, since $\alpha$ grows with $a$.

An Earth on an orbit of one year around a star like the Sun is hard for all of them. It gives a wobble of $\qty{0.09}{m/s}$ and a transit depth of 84 parts in a million. Its transit comes once a year, with a chance of 1 in 215. Planets like it are not rare in the census because they are rare, but because they are hard to find.

## How common are planets?

To count how common planets are, astronomers correct for the biases. For transits they divide each planet by its chance, $R_\star/a$, and by the chance that the search would catch it. Microlensing gives a count of its own, almost free of the biases of the others. It finds on average more than one planet for each star of the galaxy [@cassan2012]. Planets are the rule, not the exception.

Small planets are more common than large ones, and mini-Neptunes most of all. How many stars like the Sun have a planet of about the size of the Earth that could hold liquid water? From the data of Kepler, Steve Bryson and his colleagues find between 0.4 and 0.6 such planets for each star [@bryson2021]. Only a few such planets have been seen, so each number is uncertain by a factor of about two. The next section asks what such a planet needs.

::: check chk:exo-census
1. Why are most planets in the archive found by transits, when only a small share of planets transit?
2. A hot Jupiter has a period of 4 days, and Jupiter of 11.86 years. Find the ratio of their semi-amplitudes for the same mass around the same star.
3. What kind of planet lies on each side of the radius valley?
4. Why is the share of hot Jupiters in the archive larger than their share among stars?
:::

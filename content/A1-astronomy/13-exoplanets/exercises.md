---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless the problem gives other values, take these:

- the Sun: $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.989e30}{kg}$ and $T_\odot = \qty{5772}{K}$;
- the planets: $M_\mathrm{J} = \qty{1.898e27}{kg}$, $R_\mathrm{J} = \qty{7.149e7}{m}$, $M_\oplus = \qty{5.972e24}{kg}$ and $R_\oplus = \qty{6.371e6}{m}$;
- the units: $\qty{1}{au} = \qty{1.496e11}{m}$, $\qty{1}{yr} = \qty{3.156e7}{s}$ and $\qty{1}{d} = \qty{86400}{s}$.

## The wobble

::: exercise exr:exo-read-curve (Reading a velocity curve) {level=1 kind=computation}
@fig:exo-exr-rv shows the radial velocity of a star of $0.95\,M_\odot$ over 40 days. (a) Read the period $P$ and the semi-amplitude $K$ from the curve. (b) Find the minimum mass of the planet by @eq:exo-min-mass, in Earth masses and in Jupiter masses. (c) Find the radius of its orbit by @eq:hrd-third-law.
:::

::: figure fig:exo-exr-rv {fig=a1-13-exr-rv width=0.8}
The radial velocity of a star of $0.95\,M_\odot$, with the velocity of its barycentre taken away, measured on 30 nights over 40 days. Simulated data, with error bars of $\qty{3}{m/s}$.
:::

::: exercise exr:exo-saturn (Jupiter and Saturn together) {level=2 kind=computation}
Saturn has the mass $\qty{5.683e26}{kg}$, at $\qty{9.537}{au}$ from the Sun, with the period 29.46 years. (a) Find the semi-amplitude of the Sun's swing from Saturn alone, seen edge on. (b) What is the largest swing that Jupiter and Saturn give together? (c) The pattern of @fig:exo-exr-saturn repeats when Jupiter and Saturn line up again. Find that time from their periods, as in @eq:kep-synodic-inner. (d) How long must astronomers far away watch the Sun to find both planets?
:::

::: figure fig:exo-exr-saturn {fig=a1-13-exr-saturn width=1}
The radial velocity of the Sun seen edge on over 60 years, from Jupiter and Saturn together. The thin line is the swing from Jupiter alone.
:::

::: exercise exr:exo-proxima (The nearest planet) {level=2 kind=computation}
The star Proxima Centauri, $\qty{1.30}{pc}$ away, has the mass $0.122\,M_\odot$ and the luminosity $0.00155\,L_\odot$. The spectrograph ESPRESSO found a swing with $K = \qty{1.24}{m/s}$ and $P = \qty{11.19}{d}$ [@faria2022]. (a) Find the minimum mass of the planet Proxima b. (b) Find the radius of its orbit. (c) What flux does it get, in units of the flux of the Earth?
:::

## Transits

::: exercise exr:exo-read-transit (Reading a light curve) {level=1 kind=computation}
@fig:exo-exr-transit shows two transits of a planet across a star of $0.80\,R_\odot$ and $0.85\,M_\odot$. (a) Read the depth and the period. (b) Find the radius of the planet in Earth radii. (c) Find the radius of its orbit. (d) Find the duration of a central transit by @eq:exo-duration, and compare it with the curve.
:::

::: figure fig:exo-exr-transit {fig=a1-13-exr-transit width=1}
Two transits of a planet seen by a space telescope. The flux is divided by its level outside the transits. Simulated data, with a scatter of 400 parts in a million for each point.
:::

::: exercise exr:exo-red-dwarf (Why red dwarfs) {level=1 kind=computation}
A planet of the size of the Earth transits two stars: the Sun, and TRAPPIST-1, with $R_\star = 0.119\,R_\odot$ (@fig:exo-exr-red-dwarf). (a) Find the depth of each transit. (b) A planet in the habitable zone of TRAPPIST-1 orbits at $\qty{0.03}{au}$. Find its chance of a transit, and compare it with that of the Earth. (c) Give two reasons why small planets are easier to find around red dwarfs.
:::

::: figure fig:exo-exr-red-dwarf {fig=a1-13-exr-red-dwarf width=0.8}
A planet of the size of the Earth in front of the Sun (left) and in front of TRAPPIST-1 (right), drawn to the same scale.
:::

::: exercise exr:exo-kepler-count (What Kepler should find) {level=2 kind=estimation}
Kepler watched about 150 000 stars. Take them all to be like the Sun. (a) A hot Jupiter at $\qty{0.05}{au}$ orbits about 1 percent of them. How many transiting hot Jupiters should Kepler find? (b) Suppose that 30 percent of the stars have a planet of the size of the Earth at $\qty{1}{au}$. How many of those should transit? (c) Kepler watched for four years. How many transits could it see of each such planet? (d) A star of the 12th magnitude gives Kepler a scatter of about 30 parts in a million over six hours. Could Kepler see one transit of such a planet?
:::

::: exercise exr:exo-star-density (Weighing a star with a clock) {level=2 kind=computation}
A planet with $k = R_\mathrm{p}/R_\star = 0.10$ makes central transits ($b = 0$) every 3.0 days, each lasting 2.5 hours. (a) Use @eq:exo-duration to find $a/R_\star$. (b) Find the density of the star by @eq:exo-star-density, and compare it with that of the Sun, $\qty{1410}{kg/m^3}$. (c) Is the star more likely a dwarf of class K or a giant?
:::

::: exercise exr:exo-program (A light curve by program) {level=3 kind=computation}
Write a program that draws the light curve of a transit. Cover the disk of the planet with a grid of small squares, add up the brightness $1 - u\,(1 - \cos\theta)$ of the star behind each square that lies on the disk of the star, and divide by the light of the whole star. (a) For $u = 0$ and $k = 0.1$, check that the depth is $k^2$ when the planet lies fully on the disk. (b) For $u = 0.6$ and $b = 0$, find the depth at the middle and compare it with $k^2$. (c) Find the duration from the first to the fourth contact for $a/R_\star = 10$, $P = \qty{3}{d}$ and $b = 0.5$, and compare it with @eq:exo-duration.
:::

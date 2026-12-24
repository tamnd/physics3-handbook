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
The star Proxima Centauri, $\qty{1.30}{pc}$ away, has the mass $0.122\,M_\odot$ and the luminosity $0.00155\,L_\odot$. The spectrograph ESPRESSO found a swing with $K = \qty{1.24}{m/s}$ and $P = \qty{11.19}{d}$ [@faria2022]. (a) Find the minimum mass of the planet Proxima b. (b) Find the radius of its orbit. (c) What flux does it get, in units of the flux of the Earth? (d) Find its equilibrium temperature for $A = 0.30$, and decide whether it lies in the habitable zone of @eq:exo-hz.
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

## Other ways to find planets

::: exercise exr:exo-pulsar-mass (The planets of a pulsar) {level=2 kind=computation}
The pulses of PSR B1257+12 run early and late by $\pm\qty{1.31}{ms}$ with the period 66.54 days [@konacki2003]. Take the mass of the pulsar to be $1.4\,M_\odot$. (a) How far does the pulsar move along the line of sight from its mean place? This is $a_\star \sin i$. (b) Find the radius $a$ of the planet's orbit. (c) Find $m \sin i$ in Earth masses. (d) The orbit is inclined by $i = \qty{53}{°}$. Find the true mass.
:::

::: exercise exr:exo-contrast (How faint is a planet?) {level=2 kind=estimation}
A planet of radius $R_\mathrm{p}$ at the distance $a$ reflects toward us about $p\,(R_\mathrm{p}/a)^2$ of the light of its star, where the factor $p$ is about 0.5 for Jupiter and 0.37 for the Earth. (a) Find this ratio for Jupiter and for the Earth. (b) Find the angle between each and the Sun, seen from $\qty{10}{pc}$. (c) A young planet of $1.2\,R_\mathrm{J}$ glows at $\qty{1000}{K}$ beside a star of $1.5\,R_\odot$ at $\qty{7400}{K}$. Find the ratio of their luminosities by @eq:str-luminosity-radius. (d) Why do direct images use the infrared?
:::

## The census

::: exercise exr:exo-archive (The bias of the transits) {level=2 kind=data}
Use the file of the NASA Exoplanet Archive in `data/A1/exoplanet-archive/`. (a) Among the planets found by transits, what share have periods shorter than 10 days? (b) Compute the chance of a transit, $R_\star/a$, for a planet at the period of 4 days and at 400 days around a star like the Sun. (c) A search of 27 days needs at least two transits. Which periods can it find? (d) Explain the share of (a) with (b) and (c).
:::

::: exercise exr:exo-hot-jupiters (Why hot Jupiters came first) {level=1 kind=computation}
Compare a planet of the mass of Jupiter at $\qty{0.05}{au}$ from a star like the Sun with Jupiter itself. (a) Find the period of each. (b) Find the ratio of their semi-amplitudes by @eq:exo-k. (c) Find the ratio of their chances of a transit. (d) Why were the first planets found around stars like the Sun hot Jupiters, although they are rare?
:::

## Could there be life?

::: exercise exr:exo-teq-giants (Hot giants) {level=1 kind=computation}
(a) 51 Pegasi has the luminosity $1.37\,L_\odot$, and its planet orbits at $\qty{0.052}{au}$. Find the equilibrium temperature of the planet for $A = 0.10$. (b) HD 209458 has $T_\star = \qty{6091}{K}$, and its planet has $a/R_\star = 8.76$. Find the equilibrium temperature of HD 209458 b for $A = 0$, by the second form of @eq:exo-teq.
:::

::: exercise exr:exo-zones (Three zones) {level=1 kind=computation}
@fig:exo-exr-zones shows three stars of the luminosities $0.20$, $1.0$ and $25\,L_\odot$. (a) Find the edges of the habitable zone of each by @eq:exo-hz. (b) The star of $0.20\,L_\odot$ has the mass $0.70\,M_\odot$. Find the period of a planet in the middle of its zone. (c) The star of $25\,L_\odot$ will leave the main sequence after about 1 billion years. Why does that matter for life on its planets?
:::

::: figure fig:exo-exr-zones {fig=a1-13-exr-zones width=1}
The habitable zones of three stars of $0.20$, $1.0$ and $25\,L_\odot$, on one logarithmic scale of distance from 0.1 to 20 au.
:::

::: exercise exr:exo-scale-height (Air in transit) {level=2 kind=computation}
(a) WASP-39 b has the mass $89.3\,M_\oplus$ and the radius $14.3\,R_\oplus$. Its air of hydrogen and helium, with $\mu = 2.3$, is at about $\qty{1100}{K}$. Find its gravity and its scale height by @eq:exo-scale-height. (b) Find the change of depth for each scale height, $2 R_\mathrm{p} H/R_\star^2$, with $R_\star = 0.939\,R_\odot$. (c) Repeat for TRAPPIST-1 e, with $0.692\,M_\oplus$, $0.920\,R_\oplus$, an air of nitrogen with $\mu = 28$ at $\qty{250}{K}$, and $R_\star = 0.119\,R_\odot$. (d) Which air is easier to study, and why?
:::

## The lab

::: exercise exr:exo-lab-times (The period from the times) {level=1 kind=data}
The eight middles of the transits of HD 209458 b in the lab come at the times, in days, 2826.78091, 2830.30582, 2833.83044, 2837.35521, 2840.87987, 2844.40473, 2847.92942 and 2851.45407. (a) Find the period from the first and the last time alone. (b) Fit a straight line $t_n = T_0 + nP$ to all eight. (c) Plot the residuals in minutes, as in @fig:exo-exr-times. (d) Why does the fit of all eight times give a smaller uncertainty than the first and the last alone?
:::

::: figure fig:exo-exr-times {fig=a1-13-exr-times width=0.8}
The residuals of the eight transit times of HD 209458 b from a straight line, in minutes, against the number of the transit. Data: TESS, sector 56.
:::

::: exercise exr:exo-lab-limb (Why the uniform fit fails) {level=2 kind=computation}
The lab found $k = 0.1219$, $b = 0.53$ and $u = 0.42$. (a) At the middle of the transit, the planet lies at the distance $b$ from the centre of the disk, where $\cos\theta = \sqrt{1 - b^2}$. Find the brightness there, $1 - u\,(1 - \cos\theta)$. (b) The mean brightness of the whole disk is $1 - u/3$. Find the ratio of the brightness at the planet to the mean. (c) The depth at the middle is about $k^2$ times this ratio. Compare it with the 1.61 percent of the lab. (d) Why did step 4 of the lab give too large a $k$?
:::

::: exercise exr:exo-program (A light curve by program) {level=3 kind=computation}
Write a program that draws the light curve of a transit. Cover the disk of the planet with a grid of small squares, add up the brightness $1 - u\,(1 - \cos\theta)$ of the star behind each square that lies on the disk of the star, and divide by the light of the whole star. (a) For $u = 0$ and $k = 0.1$, check that the depth is $k^2$ when the planet lies fully on the disk. (b) For $u = 0.6$ and $b = 0$, find the depth at the middle and compare it with $k^2$. (c) Find the duration from the first to the fourth contact for $a/R_\star = 10$, $P = \qty{3}{d}$ and $b = 0.5$, and compare it with @eq:exo-duration.
:::

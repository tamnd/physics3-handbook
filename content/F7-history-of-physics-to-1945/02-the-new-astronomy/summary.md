---
title: Summary
---

- Three systems and a comet. An equant is a point off the centre of a planet's circle about which its angle grows at a uniform rate. Tycho Brahe rejected Ptolemy's equant, because a circular motion should be even about its own centre [@brahe1922, p. 156]. He rejected the moving Earth of Copernicus on grounds of physics and Scripture, reasons of his time. In his own system the Sun, the Moon and the stars go round the Earth, and the five planets go round the Sun [@brahe1922, p. 157]. Moving the origin from the Sun to the Earth leaves the vector $\mathbf{r}_\mathrm{P} - \mathbf{r}_\mathrm{E}$ unchanged, so no measurement of directions decides between the two systems. The daily parallax obeys $\sin\pi = (R/d)\sin z$ (@eq:nas-daily-parallax), so for $d \gg R$ and the same zenith angle it falls as $1/d$. The comet of 1577 was held back by 3′12″ in three hours, against a quarter of a degree at the Moon. That places it near 244 radii of the Earth by the $1/d$ rule (@eq:nas-comet-d), and no nearer than about 300 radii by Tycho's full computation [@brahe1922, p. 105].
- Kepler and the eight minutes. At opposition the Sun, the Earth and Mars lie on one line, if the tilt of the orbit is ignored. So an opposition gives the longitude of Mars seen from the Sun. Kepler's vicarious hypothesis is a circle with the Sun 11 332 parts and the equant 7 232 parts from the centre. It held all twelve oppositions of 1580 to 1604 within about 2′ [@kepler1860, p. 254]. Its distances from the Sun were wrong, so Kepler called it false. The bisected eccentricity puts the centre halfway between the Sun and the equant, 9 282 parts from each. It got the distances nearly right and missed the longitudes by up to 8′ [@kepler1860, p. 258]. For a small eccentricity the error of the bisected circle grows as $e^2$ and is largest at the octants. Kepler's ellipse has $e = 0.09264$ and a lunula of 429 parts [@kepler1860, pp. 328 and 400], and $e = \sqrt{1 - b^2/a^2}$ (@eq:nas-ecc) recovers $e$ from the lunula.
- Galileo's notes on the moons of Jupiter. Galileo tested the magnification of his telescope and measured the distances of the moons from Jupiter in minutes of arc. He claimed an error of one or two minutes [@galilei1892, pp. 61 to 62]. His hours count from sunset at Padua. A star at 9′ or more from Jupiter is the outer moon, if each moon keeps a fixed largest distance, and 27 distances qualify. The sine of @eq:nas-elongation fitted to them gives an elongation period of $\qty{16.613}{d} \pm \qty{0.159}{d}$, with the uncertainty from the covariance of $A$, $B$ and $T$. The same fit to Horizons gives $\qty{16.677}{d} \pm \qty{0.021}{d}$. Galileo's distances are on average 1.342 times those of Horizons. A common scale factor changes the amplitude and the scatter, but not the period or its uncertainty. The scatter of 1.35′ agrees with his claim.
- Marius and the third law. Marius dated his first night 29 December 1609 in the Julian calendar, which is 8 January 1610 in Galileo's Gregorian one [@marius1614; @galilei1896, p. 217]. Observers on the Earth count the returns of a moon to the line from the Earth through Jupiter, which over years turns with Jupiter, so they measure the synodic period, $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/T_\mathrm{J}$ (@eq:nas-synodic-moon). Marius's periods of 1614 lie within 4.2 minutes of the synodic periods, Galileo's of 1612 within 5.1 [@marius1614; @galilei1894, pp. 63 to 64]. His largest distances of 3, 5, 8 and 13 minutes count diameters of Jupiter. A weighted fit of $T = C a^k$ (@eq:nas-third-law) to them gives $k = 1.615 \pm 0.074$, 1.6 standard errors from Kepler's 3/2 [@kepler1866, p. 361]. Galileo's charge that Marius observed two years late rested on orbits parallel to the ecliptic. The orbits lie near Jupiter's equator, and the Earth crossed their plane in August and September 1611, so his reason fails and only a weaker conclusion survives. Marius named the moons Io, Europa, Ganymede and Callisto [@marius1614].
- The first readers. Kepler trusted the *Sidereus nuncius* before he could look, on the evidence of its author and its form [@kepler1859, pp. 490 to 491]. Horky looked through Galileo's own telescope at Bologna on 25 April 1610 and saw four spots, which Horizons puts at the four moons, 1.1′ to 5.7′ from Jupiter; he called them reflections [@galilei1892, p. 141]. Kepler saw the moons in September 1610 with drawings made apart, and his "twice as far" agrees with Horizons [@kepler1859, p. 511]. In April 1611 the Jesuit astronomers of Rome confirmed the moons and the phases of Venus [@galilei1901, pp. 92 to 93]. Neither shows that the Earth moves, since both fit Tycho's system.
- The lab. In binoculars, distances in diameters of Jupiter do not shrink as Jupiter moves away, and a point at 8 diameters or more can only be Callisto. A simulated record of 16 such nights gives $T = \qty{16.594}{d} \pm \qty{0.046}{d}$ and a scale factor of 0.913. The scale changes the amplitude, not the period. The scatter over the amplitude, 0.022 against Galileo's 0.113, sets the precision of the period.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e$ | the distance of the equant, and of the Earth or the Sun, from the centre of the circle, in units of its radius; for an ellipse, its eccentricity | @sec:nas-before-1600 |
| $M$ | the angle of a planet about the equant, which grows at a uniform rate | @sec:nas-before-1600 |
| $\pi$ | the daily parallax of a body | @sec:nas-before-1600 |
| $R$ | the radius of the Earth | @sec:nas-before-1600 |
| $d$ | the distance of a body from the centre of the Earth | @sec:nas-before-1600 |
| $z$ | the zenith angle of a body | @sec:nas-before-1600 |
| $a$ | the semi-major axis of an ellipse; for a moon of Jupiter, its largest or mean distance from Jupiter, in diameters of Jupiter | @sec:nas-mars, @sec:nas-marius |
| $b$ | the semi-minor axis of an ellipse | @sec:nas-mars |
| $x$ | the distance of a moon east of Jupiter, in minutes of arc | @sec:nas-moons |
| $t$ | the time in days | @sec:nas-moons |
| $T$ | the elongation period of a moon | @sec:nas-moons |
| $A$ | the coefficient of the sine in the fit of the elongation | @sec:nas-moons |
| $B$ | the coefficient of the cosine in the fit of the elongation | @sec:nas-moons |
| $s$ | the scatter of the points about a fitted curve | @sec:nas-moons |
| $T_\mathrm{sid}$ | the sidereal period of a moon, against the stars | @sec:nas-marius |
| $T_\mathrm{syn}$ | the synodic period of a moon, against the line from the Sun through Jupiter | @sec:nas-marius |
| $T_\mathrm{J}$ | the period of Jupiter round the Sun | @sec:nas-marius |
| $C$ | the factor in the law $T = C a^k$ | @sec:nas-marius |
| $k$ | the power in the law $T = C a^k$ | @sec:nas-marius |
| $u$ | the farthest point from Jupiter on a night of the lab, in diameters, east positive | @sec:nas-moons-lab |

---
title: "Lab: weighing the black hole"
---

For 25 years two groups have measured where the star S2 stands on the sky, against the radio source Sgr A*. Each night adds one line to a table: the date and two offsets in milliarcseconds. @sec:mwy-centre took the period and the size of the orbit from the papers and found four million suns. Can we find them ourselves, from nothing but the table, with a ruler and a least squares fit?

The orbit on the sky is not the true orbit. The plane of the orbit is tilted, and we see its shadow on the sky, an ellipse of another shape. This lab first fits that ellipse. Then it uses one fact about tilted ellipses to undo the tilt, and the third law in solar units, @eq:mwy-kepler-solar, gives the mass.

## The record

The table of Gillessen and his colleagues gives 145 positions of S2, from 1992.224 to 2016.530 [@gillessen2017]. The first 11 are from the NTT, 133 from the VLT and one from the Gemini telescope. The book keeps a copy in `data/A1/gravity-s2/`, in the file `extract/s2-astrometry.csv`. Each line holds the date in years, the offset $x$ in right ascension, positive to the east, the offset $y$ in declination, and their errors.

Six lines of the table:

| Date | $x$ (mas) | $\sigma_x$ (mas) | $y$ (mas) | $\sigma_y$ (mas) | Telescope |
| --- | --- | --- | --- | --- | --- |
| 1992.224 | $-9.9$ | 3.7 | 170.2 | 3.8 | NTT |
| 2001.502 | $-52.4$ | 3.2 | 22.0 | 1.6 | NTT |
| 2003.454 | 38.9 | 0.4 | 79.7 | 0.4 | VLT |
| 2007.687 | 0.4 | 0.6 | 173.9 | 0.6 | VLT |
| 2010.679 | $-34.2$ | 0.4 | 174.4 | 0.4 | VLT |
| 2016.530 | $-65.1$ | 0.5 | 62.7 | 0.5 | VLT |

The errors of the VLT are below a milliarcsecond, the size of a coin at $\qty{4000}{km}$. The orbit spans about 200 milliarcseconds, so each position is good to better than one percent of the orbit.

## A tilted ellipse

Seen at a slant, a circle looks like an ellipse, and an ellipse looks like another ellipse. Its centre goes to the centre of the new one. But the focus does not go to the focus. Sgr A* sits at the true focus, so on the sky it lies off the focus of the ellipse that we see.

One property survives the tilt. Points that lie on one straight line still do, and the ratios of lengths along that line stay the same. On the true orbit, the line from the centre through the focus runs to the pericentre. The focus lies a share $e$ of the way, since its distance from the centre is $ae$. On the sky, then, draw the line from the centre C of the ellipse through Sgr A*, and let it meet the ellipse at Q. The ratio of the two lengths is the true eccentricity:
$$ e = \frac{|\mathrm{C}\,\mathrm{Sgr\,A^*}|}{|\mathrm{CQ}|} . $$ {#eq:mwy-eccentricity}

The true size takes one more step. The arrow $\mathbf{p}$ from C to Q is the image of the true semi-major axis. The arrow $\mathbf{q}$ is half the chord through C parallel to the tangent at Q. It is the image of the true semi-minor axis, of length $a\sqrt{1-e^2}$. In space the two axes are at right angles, and each has a part $z$ along the line of sight that we cannot see. This gives three conditions for the three unknowns $a$, $z_1$ and $z_2$:
$$ p^2 + z_1^2 = a^2 , \qquad q^2 + z_2^2 = a^2(1-e^2) , \qquad \mathbf{p}\cdot\mathbf{q} + z_1 z_2 = 0 . $$
Take $z_1 z_2$ from the third, square it and put in the first two. Then
$$ (a^2 - p^2)\left(a^2(1-e^2) - q^2\right) = (\mathbf{p}\cdot\mathbf{q})^2 , $$ {#eq:mwy-deproject}
a quadratic equation for $a^2$. Its larger root gives $a$.

## The lab

::: lab lab:mwy-sgr-a-mass (Weighing the black hole at the centre of the galaxy) {kind=data data=gravity-s2}
*Goal.* Find the period and the semi-major axis of the orbit of S2 from its positions on the sky. Then find the mass of Sgr A* by the third law, @eq:kepler-third-law, in solar units.

*Kit.* A computer with a spreadsheet or Python.

*Data.* The 145 positions of S2 in `data/A1/gravity-s2/extract/s2-astrometry.csv` [@gillessen2017]. The columns are the date in years, $x$ and $y$ in milliarcseconds with their errors, and the telescope.

*Analysis.*

1. Plot $y$ against $x$, with $x$ growing to the left, as on the sky. Mark Sgr A* at the origin.
2. Take the 133 VLT points, since the older NTT points scatter more. Fit the ellipse $A x^2 + B xy + C y^2 + D x + E y = 1$ to them by least squares. The five unknowns enter in a linear way, so this is a linear fit. Find its centre, where the gradient of the left side is zero.
3. Draw the line from the centre through the origin to the ellipse, and find $e$ by @eq:mwy-eccentricity.
4. Find $\mathbf{p}$ and $\mathbf{q}$, and solve @eq:mwy-deproject for $a$ in milliarcseconds.
5. Find two stretches of the record, 16 years or so apart, where S2 passes the same part of the ellipse. The shift in time that lays one on the other is the period $P$.
6. Turn $a$ into astronomical units at $\qty{8.3}{kpc}$, and find $M$ by @eq:mwy-kepler-solar.

*Results.* @fig:mwy-lab-s2 shows the positions and the fitted ellipse. The centre of the ellipse lies $83.6\ \mathrm{mas}$ from Sgr A*, and the line through both meets the ellipse $95.5\ \mathrm{mas}$ from the centre. That gives $e = 83.6/95.5 = 0.875$. Then @eq:mwy-deproject gives $a = 121.4\ \mathrm{mas}$, with the orbit tilted 44 degrees to the sky. The NTT points of 1992 to 2000 fall on the VLT track of 16.04 years later, so $P = \qty{16.04}{yr}$. At $\qty{8.3}{kpc}$ the semi-major axis is $0.1214 \times 8300 = \qty{1008}{au}$, and $M = 1008^3/16.04^2 = 4.0 \times 10^6\,M_\odot$.

The full fits give $4.3 \times 10^6\,M_\odot$ [@gravity2022]. Our $a$ falls 3 percent short of the $125.5\ \mathrm{mas}$ of the full fit [@gillessen2017], and the cube makes the mass about 10 percent low. A plain fit to the positions gets within a tenth of the best value.

::: figure fig:mwy-lab-s2 {fig=a1-10-lab-s2 width=1}
The lab on the positions of S2 [@gillessen2017]. Left: the ellipse fitted to the 133 VLT positions, with its centre $C$, Sgr A* and the image $Q$ of the pericentre. Then $e = 83.6/95.5 = 0.875$, and the semi-diameters $\mathbf{p}$ and $\mathbf{q}$ give $a = 121.4\ \mathrm{mas}$. Right: the declination of S2 against time. The NTT points of the 1990s, moved later by 16.04 years, fall on the VLT track of 2008 to 2016.
:::

@fig:mwy-lab-kepler sets the result beside the planets. On log scales every orbit around one mass lies on a line of slope $3/2$, and the line moves with the mass. The planets lie on the line of one solar mass, as in @fig:kep-third-law. The S-stars lie on a line more than a million times higher in mass.

::: figure fig:mwy-lab-kepler {fig=a1-10-lab-kepler width=0.8}
Kepler's third law on log scales for three masses: the four large moons of Jupiter (hollow), the planets around the Sun, and ten S-stars around Sgr A*. Each dashed line is $P^2 = a^3/M$ for one mass, a line of slope $3/2$. The S-stars lie on the line of $4.4 \times 10^6\,M_\odot$, with S2 in colour. Compare @fig:kep-third-law.
:::

*What the method cannot do.* The positions by themselves cannot tell which side of the orbit is near us. The two tilts, toward us and away, give the same ellipse on the sky, and the radial velocities of @fig:mwy-s2-rv decide between them. The method also needs the distance. The mass grows as the cube of the distance, so the $\qty{0.1}{kpc}$ between 8.2 and $\qty{8.3}{kpc}$ changes it by 4 percent. The full fits use the radial velocities to find the distance too [@gravity2019]. Finally, Kepler's ellipse is the orbit of Newton's gravity. The turn of 12 minutes of arc in each orbit (@fig:mwy-precession) is too small to show in one and a half orbits.
:::

::: simulation sim:mwy-orbit (An orbit like that of S2) {sim=orbit}
The program `sims/M1/orbit` of M1 integrates two bodies under Newton's gravity, in units where $G = 1$. Run it with the eccentricity $e = 0.88$ of S2 and a small second mass, and plot one orbit from the file `track.csv`. The star covers most of its ellipse slowly and whips around the focus near pericentre. Its tests check that the period agrees with the third law to one part in a million.
:::

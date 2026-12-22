---
title: Problems
---

Give each answer with the number of significant figures of the data. Treat the parallaxes of stars as small angles, and take $\qty{1}{pc} = \qty{206265}{au} = \qty{3.2616}{ly}$, unless the problem gives other values.

## Parallax

::: exercise exr:dst-thumb (A friend's thumb) {level=1 kind=computation}
Your friend's eyes are $\qty{6.0}{cm}$ apart, and she holds up a thumb $\qty{70}{cm}$ from her eyes, @fig:dst-thumb. (a) Find the parallax of the thumb in radians and in degrees. (b) At what distance would an object have the parallax $\qty{1}{′}$ for her eyes? (c) The far wall is $\qty{3.0}{m}$ from her eyes. How far along the wall does the thumb jump when she changes eyes?
:::

::: exercise exr:dst-small-angle (How small is small?) {level=2 kind=derivation}
@eq:dst-tan is exact, and $\varpi = b/d$ is its small-angle form. (a) With a calculator, find the error $\tan\varpi/\varpi - 1$ for $\varpi = \qty{1}{°}$, $\qty{5}{°}$, $\qty{10}{°}$ and $\qty{30}{°}$. (b) The series $\tan x = x + x^3/3 + \ldots$ gives the error $\varpi^2/3$, with $\varpi$ in radians. Compare it with (a). (c) At what angle does the error reach 1 percent? (d) Find the error for Proxima Centauri, $\varpi = \qty{0.768}{″}$.
:::

::: exercise exr:dst-ellipse (Read the ellipse) {level=2 kind=data}
Over a year a star traces the path of @fig:dst-exr-ellipse against the far stars. (a) Find its parallax and its distance in parsecs. (b) Find its ecliptic latitude. Can the shape of the path tell whether the star lies north or south of the ecliptic? (c) Where on the sky would a star at the same distance trace a circle, and where a straight line?
:::

::: figure fig:dst-exr-ellipse {fig=a1-06-exr-ellipse width=0.5}
The path of a star against the far stars over a year, in arcseconds, with east on the left and the north pole of the ecliptic up. The dots mark the 21st day of each month (@exr:dst-ellipse).
:::

::: exercise exr:dst-bessel (Bessel against Gaia) {level=2 kind=data}
In 1838 Bessel found the parallax $\qty{0.3136}{″} \pm \qty{0.0202}{″}$ for 61 Cygni [@bessel1838]. Gaia DR3 gives $\qty{@@GAAS@@}{″}$ for 61 Cygni A, with an uncertainty below $\qty{0.0001}{″}$ [@vallenari2023]. (a) Find the distance from each value, in parsecs and in light-years. (b) Find the range of distances from Bessel's parallax minus one uncertainty to his parallax plus one uncertainty. Is the distance of Gaia in this range? (c) How many of Bessel's uncertainties is his value from that of Gaia? (d) Bessel's two comparison stars gave $\qty{0.3690}{″} \pm \qty{0.0283}{″}$ and $\qty{0.2605}{″} \pm \qty{0.0278}{″}$. The uncertainty of their difference is the square root of the sum of the squares of the two. By how many of these do the two values differ?
:::

::: exercise exr:dst-aberration (Aberration in a small field) {level=2 kind=computation}
(a) The Earth goes once around the Sun, on an orbit of radius $\qty{1}{au}$, in $\qty{365.26}{d}$. Find its speed and the constant of aberration $\kappa = v/c$ in arcseconds. (b) How many times the parallax of Proxima Centauri, $\qty{0.768}{″}$, is it? (c) The aberrations of two stars differ by at most $\kappa$ times the angle between them in radians. Bessel's star a was $\qty{8}{′}$ from 61 Cygni. Find this bound, and compare it with the parallax of 61 Cygni, $\qty{0.29}{″}$. Why does the difference of aberration not spoil Bessel's parallax?
:::

## The parsec

::: exercise exr:dst-mars (Parallax from Mars) {level=2 kind=computation}
An astronomer on Mars measures parallaxes on the baseline from the Sun to Mars, $\qty{1.524}{au}$, @fig:dst-exr-mars. (a) What parallax would Proxima Centauri show, at $\qty{1.302}{pc}$? (b) The astronomer defines a parsec of Mars as the distance at which $\qty{1.524}{au}$ covers $\qty{1}{″}$. How many of our parsecs is it? (c) Telescopes on the Earth and on Mars measure angles with the same uncertainty, 0.1 mas. How much farther does the one on Mars reach at the same relative uncertainty of the distance?
:::

::: figure fig:dst-exr-mars {fig=a1-06-exr-mars width=0.8}
The orbits of the Earth, of radius 1 au, and of Mars, of radius 1.524 au, about the Sun, and the lines from each planet to a far star. The angle at the star is the parallax for each baseline. Not to scale (@exr:dst-mars).
:::

::: exercise exr:dst-neighbourhood (How lonely is the Sun?) {level=3 kind=estimation}
The census of Reylé and co-workers lists 375 stars within $\qty{10}{pc}$ of the Sun [@reyle2021]. (a) Find the number of stars in each cubic parsec. (b) Find the volume for each star, and the side of a cube of that volume. (c) How many stars do you expect within $\qty{1.30}{pc}$ of a point, the distance of Proxima Centauri? (d) For stars scattered at random, the chance that none lies within a sphere is $e^{-N}$, where $N$ is the number expected in it. Find the chance that the nearest star to a point is farther than Proxima is from the Sun. Is the nearest neighbour of the Sun unusually close?
:::

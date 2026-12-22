---
title: Problems
---

Give each answer with the number of significant figures of the data. Treat the parallaxes of stars as small angles, and take the distance of a star as $d = 1/\varpi$, with $d$ in parsecs and $\varpi$ in arcseconds. Take $\qty{1}{pc} = \qty{206265}{au} = \qty{3.2616}{ly}$ and $M_{V,\odot} = 4.81$ for the Sun, unless the problem gives other values. Leave out the dimming by dust unless the problem asks for it.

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
In 1838 Bessel found the parallax $\qty{0.3136}{″} \pm \qty{0.0202}{″}$ for 61 Cygni [@bessel1838]. Gaia DR3 gives $\qty{0.28599}{″}$ for 61 Cygni A, with an uncertainty below $\qty{0.0001}{″}$ [@vallenari2023]. (a) Find the distance from each value, in parsecs and in light-years. (b) Find the range of distances from Bessel's parallax minus one uncertainty to his parallax plus one uncertainty. Is the distance of Gaia in this range? (c) How many of Bessel's uncertainties is his value from that of Gaia? (d) Bessel's two comparison stars gave $\qty{0.3690}{″} \pm \qty{0.0283}{″}$ and $\qty{0.2605}{″} \pm \qty{0.0278}{″}$. The uncertainty of their difference is the square root of the sum of the squares of the two. By how many of these do the two values differ?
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

## A billion parallaxes

::: exercise exr:dst-relative-error (Two stars of Gaia) {level=1 kind=computation}
Gaia gives two stars the parallaxes $\varpi_1 = 2.50 \pm 0.05$ mas and $\varpi_2 = 0.40 \pm 0.12$ mas. (a) Find the distance of the first star with its uncertainty. (b) Find the relative error of each parallax. (c) For the second star, find the distances that $\varpi_2 + 0.12$ mas and $\varpi_2 - 0.12$ mas give. Why is "$1/\varpi_2$ plus or minus one number" a poor summary of its distance?
:::

::: exercise exr:dst-dr4 (What DR4 gains) {level=2 kind=computation}
In Gaia DR3 a star of $G = 15$ has a parallax uncertainty of 0.031 mas, from 34 months of data; DR4 uses 66 months. Take the model in which the random errors fall as one over the square root of the time. (a) Find the uncertainty at $G = 15$ in DR4. (b) Out to what distance does DR4 measure the parallax of a star of $G = 15$ to 10 percent? Compare with @ex:dst-gaia-g15. (c) By what factor does the volume of space inside that distance grow? (d) Does the zero point of about $-17$ µas shrink in the same way? What does it mean for a star at $\qty{5}{kpc}$?
:::

::: exercise exr:dst-hyades-data (Twelve bright stars of the Hyades) {level=2 kind=data}
The table gives the parallaxes and their uncertainties in Gaia DR3 for the 12 brightest members of the Hyades in the data set `gaia-dr3-hyades` [@babusiaux2018; @vallenari2023], @fig:dst-exr-hyades-data.

| star | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\varpi$ (mas) | 20.91 | 18.39 | 21.62 | 20.72 | 21.09 | 20.63 | 22.47 | 21.49 | 18.77 | 21.87 | 19.40 | 21.98 |
| $\sigma_\varpi$ (mas) | 0.16 | 0.18 | 0.10 | 0.09 | 0.12 | 0.09 | 0.08 | 0.07 | 0.20 | 0.07 | 0.07 | 0.06 |

(a) Find the mean parallax, the standard deviation $s$ and the uncertainty of the mean. (b) Find the distance of the cluster with its uncertainty. (c) Find the mean of the 12 distances $1/\varpi_i$, and say why it is larger. (d) Compare your distance with that of all 514 stars in @lab:dst-hyades, $\qty{47.15}{pc} \pm \qty{0.24}{pc}$. (e) The uncertainty of the mean is about 4 times the median error bar of one star. Why is it not smaller?
:::

::: figure fig:dst-exr-hyades-data {fig=a1-06-exr-hyades-data width=0.8}
The parallaxes of the 12 brightest members of the Hyades in Gaia DR3 with their uncertainties, from the table of @exr:dst-hyades-data [@babusiaux2018; @vallenari2023]. Most error bars are shorter than the dots.
:::

## Stars move

::: exercise exr:dst-61cyg (The star of Bessel) {level=1 kind=computation}
61 Cygni A is one of the two stars of 61 Cygni, whose parallax Bessel measured (@sec:dst-parallax). In Gaia DR3 it has $\mu = \qty{5.282}{″}$ a year, $\varpi = 286.0$ mas and $v_\mathrm{r} = \qty{-65.97}{km/s}$ [@vallenari2023]. (a) Find its distance. (b) Find its tangential velocity. (c) Find its space velocity and the angle $\theta$ of the velocity from the line of sight. (d) How many years does it take to move $\qty{1}{°}$ across the sky?
:::

::: exercise exr:dst-barnard-close (How close Barnard's star comes) {level=2 kind=computation}
Barnard's star is at $d = \qty{1.828}{pc}$, with $v_\mathrm{r} = \qty{-110.47}{km/s}$ and $v_\mathrm{t} = \qty{90.1}{km/s}$ (@ex:dst-barnard-vt). Take the model of a straight path at a steady velocity, @fig:dst-exr-barnard-path. (a) Find its space velocity. (b) Show that the closest distance to the Sun is $d_\mathrm{min} = d\,v_\mathrm{t}/v$, and find it. (c) How many years from now does the star pass closest? (d) Find its proper motion at that time. (e) What does the model leave out?
:::

::: figure fig:dst-exr-barnard-path {fig=a1-06-exr-barnard-path width=0.8}
The straight path of Barnard's star past the Sun in the model of @exr:dst-barnard-close, to scale, in the plane that holds the Sun, the star and its velocity. The star is now at $\qty{1.83}{pc}$. Its velocity $v$ (accent) splits into $v_\mathrm{r}$ towards the Sun and $v_\mathrm{t}$ across. The dashed line from the Sun meets the path at a right angle, at the closest distance $d_\mathrm{min}$.
:::

::: exercise exr:dst-moving-cluster (A distance without a parallax) {level=3 kind=derivation}
A member of the Hyades of $G = 5.42$ has in Gaia DR3 the proper motion $\mu = 106.3$ mas/yr and the radial velocity $v_\mathrm{r} = \qty{39.83}{km/s}$ [@vallenari2023]. On the sky it lies $\qty{30.28}{°}$ from the convergent point of the cluster, @fig:dst-exr-convergent. (a) The star moves parallel to the velocity of the cluster. Show that $v_\mathrm{t} = v_\mathrm{r}\tan\theta$, where $\theta$ is its angle from the convergent point. (b) Find its distance from $v_\mathrm{t}$ and $\mu$. (c) Its parallax in DR3 is 21.87 mas. Compare. (d) The great circles of single members miss the convergent point by $\qty{0.9}{°}$ (rms). What uncertainty does this give to the distance of (b)?
:::

::: figure fig:dst-exr-convergent {fig=a1-06-exr-convergent width=0.8}
The moving-cluster method of @exr:dst-moving-cluster, a sketch not to scale. The velocity $v$ (accent) of a star of the cluster is parallel to the direction from the Sun to the convergent point (dashed). So it makes the same angle $\theta$ with the line of sight, and splits into $v_\mathrm{r}$ along it and $v_\mathrm{t}$ across it.
:::

## The true brightness of a star

::: exercise exr:dst-vega (Vega) {level=1 kind=computation}
Vega has $m_V = 0.03$ [@esa1997] and the parallax $\varpi = \qty{0.13023}{″} \pm \qty{0.00036}{″}$ [@vanleeuwen2007]. (a) Find its distance in parsecs and in light-years. (b) Find its distance modulus and its absolute magnitude. (c) How many times as much light in $V$ as the Sun does Vega send out?
:::

::: exercise exr:dst-sun-limit (How far could we see the Sun?) {level=1 kind=computation}
Take the limit of the eye in a dark sky as $m_V = 6$. (a) From what distance would the Sun be at the limit of the eye? (b) What magnitude would the Sun have, seen from Proxima Centauri, $\qty{1.30}{pc}$ away? (c) What magnitude would it have, seen from Deneb, about $\qty{433}{pc}$ away? Could an eye there see it? @fig:dst-exr-sun-limit draws the problem.
:::

::: figure fig:dst-exr-sun-limit {fig=a1-06-exr-sun-limit width=0.8}
The apparent magnitude of the Sun in $V$ against the distance on a log scale, from 0.1 pc to 1000 pc, with the fainter magnitudes up (@exr:dst-sun-limit). The dashed line is the limit of the eye, $m_V = 6$. The dotted lines mark the distances of Proxima Centauri [@reyle2021] and of Deneb [@vanleeuwen2007].
:::

::: exercise exr:dst-alpha-cen (The two stars of Alpha Centauri) {level=2 kind=computation}
In @ex:tel-double-star, Alpha Centauri A has $m_V = -0.01$ and B has $m_V = 1.33$ [@hoffleit1991], and the pair together has $m_V = -0.29$. The two stars share the parallax $\varpi = \qty{0.7430}{″}$ [@reyle2021]. (a) Find the distance and the distance modulus of the pair. (b) Find the absolute magnitudes of A and B. (c) How many times as much light in $V$ as the Sun does each star send out? What is the ratio of A to B? (d) Find the absolute magnitude of the pair in two ways: from its apparent magnitude, and from those of A and B with @eq:tel-sum.
:::

::: exercise exr:dst-antares (The distance of Antares) {level=2 kind=data}
In the Hipparcos catalogue Antares has $m_V = 1.06$ [@esa1997] and the parallax $\varpi = \qty{0.00589}{″} \pm \qty{0.00100}{″}$ [@vanleeuwen2007]. (a) Find the distance from $\varpi$, and the distances from $\varpi$ plus and minus its error. (b) Is the range of distances symmetric about the middle value? Use @fig:dst-exr-antares to say why. (c) Find the absolute magnitude for each of the three distances. (d) Compare the spread of (c) with the rule $2.17\, \sigma_\varpi / \varpi$ of @sec:dst-luminosity. Why does the rule do worse here than for Sirius?
:::

::: figure fig:dst-exr-antares {fig=a1-06-exr-antares width=0.8}
The distance $d = 1/\varpi$ against the parallax for Antares (@exr:dst-antares). The shaded band is the parallax of $\qty{0.00589}{″}$ plus and minus its error of $\qty{0.00100}{″}$ [@vanleeuwen2007], and the dashed lines carry its ends and its middle to the distance axis.
:::

::: exercise exr:dst-dust (Dust and the distance modulus) {level=3 kind=derivation}
The spectrum of a star tells its absolute magnitude, and the star has $m_V - M_V = 10.0$. (a) How far away is it, if no dust dims its light? (b) Dust between us and the star dims it by $A_V = 1.0$ magnitude. Find its distance now. By what factor was the answer of (a) wrong? (c) Suppose instead that the dust dims the light by $a = 1.0$ magnitude for each kiloparsec of path, so that $A_V = a\,d$. Show that the distance obeys $5 \log_{10}(d/\qty{10}{pc}) + a\,d = 10.0$, and solve it by trial to three figures. @fig:dst-exr-dust plots both sides.
:::

::: figure fig:dst-exr-dust {fig=a1-06-exr-dust width=0.8}
The difference $m_V - M_V$ against the distance on a log scale, from 100 pc to 2000 pc (@exr:dst-dust). Solid: space with no dust, @eq:dst-distance-modulus. Dashed: dust that dims the light by 1 magnitude for each kiloparsec. The level line marks $m_V - M_V = 10$.
:::

## Lab: parallax with a phone

::: exercise exr:dst-lab-calib (A goal as a ruler) {level=2 kind=data}
A reader calibrates a phone on the posts of a football goal, which the tape gives as $\qty{7.32}{m}$ apart. The reader stands square on to the goal, in line with its middle, takes a photo from each distance $d_\mathrm{c}$ below and reads the pixels $n_\mathrm{c}$ between the posts. The record is simulated, @fig:dst-exr-lab-calib.

| $d_\mathrm{c}$ (m) | 14.0 | 18.0 | 22.0 | 26.0 | 30.0 | 34.0 |
| --- | --- | --- | --- | --- | --- | --- |
| $n_\mathrm{c}$ | 1645 | 1285 | 1048 | 888 | 768 | 679 |

(a) Find $\theta_\mathrm{px}$ from the photo at $\qty{22.0}{m}$, in radians and in degrees a pixel. (b) Plot $n_\mathrm{c}$ against $\ell/d_\mathrm{c}$ and fit a line through the origin. What does its slope give? Compare with (a). (c) With this phone the reader takes five pairs of photos of a tower on a baseline of $\qty{4.00}{m}$. The mean shift is 52.0 pixels, to 1.0 pixel, against a mountain $\qty{25}{km}$ away. Find the distance of the tower and the uncertainty from the shift. Is the correction for the mountain needed? (d) Suppose the photos of the tower in (c) were taken at 2× zoom, which halves the angle of each pixel. How far is the tower then, and what would the scale at 1× give?
:::

::: figure fig:dst-exr-lab-calib {fig=a1-06-exr-lab-calib width=0.9}
The simulated record of @exr:dst-lab-calib: the pixels $n_\mathrm{c}$ between the posts of a goal, $\ell = \qty{7.32}{m}$ apart, against $\ell/d_\mathrm{c}$, for photos from $\qty{14}{m}$ to $\qty{34}{m}$.
:::

::: exercise exr:dst-lab-baseline (How long a baseline?) {level=1 kind=computation}
The sample phone of @lab:dst-phone-parallax has $\theta_\mathrm{px} = \qty{3.342e-4}{rad}$, known to 0.509 percent, and its shifts scatter by 2.30 pixels from pair to pair. A reader wants the distance of a radio mast about $\qty{1.2}{km}$ away, against a hill so far that it needs no correction. (a) How long a baseline makes the scatter of one pair 3 percent of the shift? (b) How long a baseline does the same for the mean of five pairs? (c) On a baseline of $\qty{20}{m}$, measured to 2 cm, how many pairs bring the uncertainty of the distance below 1 percent? (d) Can any number of pairs bring it below 0.5 percent?
:::

::: exercise exr:dst-lab-two-towers (Two towers, one phone) {level=3 kind=computation}
A reader with no calibration takes the scale from the field of view of the phone, $\theta_\mathrm{px} = \qty{3.325e-4}{rad}$, which may be off by 3 percent. From one baseline $b = \qty{6.00}{m}$, measured to 2 cm, the reader photographs two towers that stand in one line with the baseline, one behind the other. The mean shifts are $\Delta n_1 = 60.0$ and $\Delta n_2 = 24.0$ pixels, each to 0.6 pixel. Leave out the hill. (a) Find both distances with their uncertainties. (b) Find the ratio $d_2/d_1$ and its uncertainty. Why does it not need the scale? (c) Find the distance from one tower to the other, $d_2 - d_1$, and its uncertainty. What would you get if you took the errors of $d_1$ and $d_2$ as independent?
:::

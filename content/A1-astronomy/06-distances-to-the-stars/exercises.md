---
title: Problems
---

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

---
title: A billion parallaxes
---

Bessel measured the parallax of one star in 1838 (@sec:dst-parallax). After him, parallaxes came one star at a time from telescopes on the ground, and by the mid-1990s there were just over 8000 of them [@prusti2016]. Gaia gives parallaxes for 1.47 billion sources [@lindegren2021a]. This section shows how a spacecraft measures them, how good they are, and how to turn them into distances without a bias.

## Hipparcos

From the ground, the parallax of a star is measured against fainter stars in the same small field. These are farther away, but they have parallaxes of their own, so the result is a relative parallax. The air also blurs each image to about $\qty{1}{″}$ (@sec:tel-resolution), more than the parallax of any star.

The satellite Hipparcos of ESA measured the positions of stars from space. It was launched in August 1989 and worked until March 1993, and its catalogue of 1997 holds 118 218 stars [@esa2026hipparcos]. The median uncertainty of its parallaxes is about 1 mas [@esa1997]. Hipparcos gave absolute parallaxes, not relative ones, because it measured the angles between stars far apart on the sky [@prusti2016]. Two stars in different directions are shifted by different amounts by the orbit of the Earth at the same moment. So the angle between them, followed over a year, gives the parallax of each star, not only their difference.

## How Gaia scans the sky

Gaia was launched on 19 December 2013 and works near the point L2, about $\qty{1.5e6}{km}$ from the Earth on the side away from the Sun [@prusti2016]. It has two telescopes whose fields of view are $\qty{106.5}{°}$ apart, and it spins once in 6 hours, @fig:dst-gaia-scan. The two fields sweep one great circle of the sky. The spin axis is held at $\qty{45}{°}$ from the direction of the Sun, and it turns about that direction once in 63 days [@prusti2016]. Over the months the great circles cross every part of the sky in many directions.

::: figure fig:dst-gaia-scan {fig=a1-06-gaia-scan width=0.8}
How Gaia scans the sky, a sketch not to scale [@prusti2016]. Gaia spins once in 6 h about an axis held at $\qty{45}{°}$ from the direction of the Sun. Its two fields of view, $\qty{106.5}{°}$ apart, sweep the scan circle, a great circle of the sky. The axis turns about the direction of the Sun once in 63 days (dashed), so the scan circles cover the whole sky.
:::

Each time a star crosses a field, Gaia measures its place along the scan, together with stars of the other field $\qty{106.5}{°}$ away. Over the 5 years of the planned mission, each star is measured about 70 times [@prusti2016]. One fit of all the measurements of all the stars gives five numbers for each star: two for its position, two for its proper motion (@sec:dst-motions) and one for its parallax.

## How good is a parallax?

Gaia DR3, the third data release, uses 34 months of measurements. It gives the position, the parallax and the proper motion of 1.468 billion of its 1.812 billion sources [@lindegren2021a]. @fig:dst-gaia-precision shows the median uncertainty of the parallax, $\sigma_\varpi$, against the magnitude $G$ in the band of Gaia (@fig:tel-passbands). From $G = 9$ to 14 the uncertainty stays near 0.02 mas, 50 times smaller than that of Hipparcos. The brightest stars do worse, up to 0.07 mas at $G = 5$. Fainter stars have larger uncertainties: 0.03 mas at $G = 15$, 0.15 mas at $G = 18$ and 0.7 mas at $G = 20$.

For faint stars the photons set the limit. The centre of an image made of $N$ photons has an uncertainty that falls as $1/\sqrt{N}$. A star 5 magnitudes fainter sends 100 times fewer photons (@eq:tel-magnitude-difference), so its uncertainty grows 10 times. The dashed line of @fig:dst-gaia-precision is this model. The measured uncertainty grows faster, 22 times from $G = 15$ to 20, because noise that does not come from the star matters more when the star sends few photons.

::: figure fig:dst-gaia-precision {fig=a1-06-gaia-precision width=0.8}
The median uncertainty $\sigma_\varpi$ of the parallax in Gaia DR3 against the magnitude $G$, in bins 0.5 magnitude wide, computed from a random subset of the catalogue [@vallenari2023]. The dashed line is a model with the photons of the star as the only noise, $\sigma_\varpi \propto 10^{0.2G}$, drawn through the bin at $G = 15$. The dotted line is the median uncertainty of Hipparcos, about 1 mas [@esa1997].
:::

::: example ex:dst-gaia-g15 (The farthest good parallax at G = 15)
A star of $G = 15$ in Gaia DR3 has a parallax uncertainty of about 0.031 mas, @fig:dst-gaia-precision. What is the smallest parallax that Gaia measures to 10 percent at this magnitude, and how far away is such a star?

A relative uncertainty of 10 percent or less needs $\sigma_\varpi/\varpi \le 0.10$, so
$$ \varpi \ge \frac{\sigma_\varpi}{0.10} = \frac{0.031\ \mathrm{mas}}{0.10} = 0.31\ \mathrm{mas} . $$
By @eq:dst-parallax, with the parallax in arcseconds, the star is at $d = 1/0.00031 = \qty{3230}{pc}$, about $\qty{3.2}{kpc}$. For stars of $G = 15$, Gaia gives distances to 10 percent out to about $\qty{3}{kpc}$. Brighter stars reach farther, and fainter ones less far.
:::

## The zero point

Every parallax of Gaia has a small offset, the *parallax zero point*. Quasars are so far away that their true parallax is zero, yet their median parallax in DR3 is $-0.017$ mas, or $-17$ µas [@lindegren2021b]. The offset depends on the magnitude, the colour and the place of the star on the sky. Lindegren and colleagues give a recipe for it [@lindegren2021b]. The corrected parallax is $\varpi - Z$, where $Z$ is the zero point that the recipe gives for the star. For a star at $\qty{100}{pc}$, with a parallax of 10 mas, an offset of 0.017 mas is 0.2 percent. For a star at $\qty{5}{kpc}$, with a parallax of 0.2 mas, it is 8.5 percent.

The errors of Gaia also have a part that stars close together on the sky share. Lindegren and colleagues find that the parallax errors of two sources an angle $\theta$ apart have a covariance near $142\ \mathrm{µas^2}\ \mathrm{e}^{-\theta/16°}$ [@lindegren2021a]. The mean parallax of many stars in one patch of sky keeps this shared part, however many stars are averaged. So the uncertainty of a mean parallax has a floor, which @lab:dst-hyades finds for the Hyades.

## From parallax to distance

With the parallax in arcseconds, the distance in parsecs is $d = 1/\varpi$, @eq:dst-parallax. A small error $\delta\varpi$ of the parallax gives the error $\delta d = \delta\varpi/\varpi^2$ of the distance, the slope of $1/\varpi$ times $\delta\varpi$. Divided by $d = 1/\varpi$, this gives
$$ \frac{\delta d}{d} = \frac{\delta\varpi}{\varpi} : $$
the distance has the same relative error as the parallax. The rule holds when $\delta\varpi/\varpi$ is small, a few percent.

::: example ex:dst-ten-mas (A parallax of 10.0 mas)
A star has the parallax $\varpi = 10.0 \pm 0.2$ mas. Find its distance and the uncertainty of the distance.

In arcseconds $\varpi = \qty{0.0100}{″}$, so $d = 1/0.0100 = \qty{100.0}{pc}$. The relative error of the parallax is $0.2/10.0 = 0.02$, 2 percent, small enough for the rule above. So $\delta d = 0.02 \times \qty{100.0}{pc} = \qty{2.0}{pc}$, and
$$ d = \qty{100.0}{pc} \pm \qty{2.0}{pc} . $$
:::

## When 1/ϖ fails

Fainter and farther stars have larger relative errors. @fig:dst-inverse-bias is a model of a star at $\qty{1}{kpc}$, with a true parallax of 1 mas, measured with an error of 0.3 mas, or 30 percent. The measured parallaxes scatter in a symmetric bell curve. The distances $1/\varpi$ do not. A parallax 0.3 mas too large gives $\qty{0.77}{kpc}$, but one 0.3 mas too small gives $\qty{1.43}{kpc}$. In the model the curve of the distances peaks at $\qty{0.87}{kpc}$ and has a long tail: 4.8 percent of the distances lie beyond $\qty{2}{kpc}$. In 0.04 percent of the measurements the parallax is negative and gives no distance at all.

::: figure fig:dst-inverse-bias {fig=a1-06-inverse-bias width=0.8}
A model of the distance from a parallax with a 30 percent error: a star at $\qty{1}{kpc}$, with a true parallax of 1 mas, measured with a normal error of 0.3 mas. (a) The distribution of the measured parallax; the band is one standard deviation on each side, 0.7 to 1.3 mas. (b) The distribution of the distance $d = 1/\varpi$ that these parallaxes give. The same band runs from $\qty{0.77}{kpc}$ to $\qty{1.43}{kpc}$, not symmetric about the true distance (dashed), and the peak is at $\qty{0.87}{kpc}$.
:::

Even for small errors, $1/\varpi$ is too large on average. Write the measured parallax as $\varpi = \varpi_0(1 + \varepsilon)$, where $\varpi_0$ is the true parallax and $\varepsilon$ a random error with the mean 0 and the standard deviation $f = \sigma_\varpi/\varpi_0$. For small $\varepsilon$,
$$ \frac{1}{\varpi} = \frac{1}{\varpi_0} \frac{1}{1 + \varepsilon} \approx \frac{1}{\varpi_0}\left(1 - \varepsilon + \varepsilon^2\right) . $$
The mean of $\varepsilon$ is 0 and the mean of $\varepsilon^2$ is $f^2$, so the mean of $1/\varpi$ is about $(1 + f^2)/\varpi_0$. A relative error of 10 percent makes the distance 1 percent too large on average. At 30 percent the series no longer holds, and the long tail of @fig:dst-inverse-bias takes over. So the parallax, not the distance, is the measured quantity. Average parallaxes, not distances, and turn the mean parallax into a distance at the end. For one star with a relative error of 30 percent, $1/\varpi$ is a poor estimate of its distance.

## Gaia DR3 and DR4

Gaia DR3 has the same positions, parallaxes and proper motions as the early release before it, and adds the radial velocities of more than 33 million stars [@vallenari2023]. Gaia DR4, published in December 2026, uses 66 months of measurements, almost twice the 34 months of DR3 [@esa2026gaiarelease]. It holds about 2.8 billion sources [@esa2026gaiadr4]. In a model where the random errors fall as one over the square root of the time, as for photons added up over a longer time, DR4 shrinks them by the factor $\sqrt{34/66} = 0.72$. The shared errors and the zero point do not fall in this way. ESA plans the last release, DR5, for no earlier than the end of 2030 [@esa2026gaiarelease].

## The distance of the Hyades

The Hyades are a cluster of hundreds of stars in Taurus. Its members were born together, so they lie close together in space and move together. The cluster is near enough that Gaia measures each parallax to a few percent or better, and large enough that the stars spread in depth. This lab finds its distance from Gaia DR3.

::: lab lab:dst-hyades (The distance of the Hyades from Gaia DR3) {kind=data data=gaia-dr3-hyades}
*Goal.* Find the distance of the Hyades from the mean parallax of its stars, with the uncertainty of the mean and the spread of the cluster in depth.

*Data.* The data set `gaia-dr3-hyades` holds the 515 stars that Gaia Collaboration, Babusiaux and others (2018) list as members of the Hyades [@babusiaux2018], with their values in Gaia DR3 [@vallenari2023]. Of these, 514 have a parallax, with an uncertainty between 0.015 and 0.62 mas. For 448 of them the file also holds the zero point $Z$ of the recipe of Lindegren and colleagues [@lindegren2021b]. The script `fetch.py` downloads the same rows again from the archive of Gaia and checks them against the stored file.

*Method.* (1) Compute the mean parallax and the standard deviation $s$ of the $N$ parallaxes,
$$ \bar\varpi = \frac{1}{N}\sum_{i=1}^{N} \varpi_i , \qquad s = \sqrt{\frac{1}{N - 1}\sum_{i=1}^{N} (\varpi_i - \bar\varpi)^2} . $$
(2) The uncertainty of the mean is $s/\sqrt{N}$. (3) The distance is $d = 1/\bar\varpi$, with the relative error of $\bar\varpi$. (4) Correct for the zero point: subtract the mean of $Z$ over the stars that have it. (5) Draw a histogram of the parallaxes.

*Results.* The 514 parallaxes give $\bar\varpi = 21.210$ mas, $s = 2.444$ mas and $s/\sqrt{N} = 0.108$ mas, @fig:dst-hyades-hist. So $d = 1000/21.210 = \qty{47.15}{pc}$, and $\delta d = \qty{47.15}{pc} \times 0.108/21.210 = \qty{0.24}{pc}$:
$$ d = \qty{47.15}{pc} \pm \qty{0.24}{pc} . $$
The standard deviation is the spread of the cluster, not of the measurements. The median uncertainty of one parallax is 0.031 mas, 80 times smaller than $s$. So the stars spread in depth by $\qty{47.15}{pc} \times 2.444/21.210 = \qty{5.4}{pc}$ on each side, one standard deviation.

::: figure fig:dst-hyades-hist {fig=a1-06-hyades-hist width=1}
The parallaxes of the 514 members of the Hyades that have a parallax in Gaia DR3 [@babusiaux2018; @vallenari2023], in bins of 0.5 mas, each count with the error bar $\sqrt{N}$. The solid line is the mean, 21.21 mas, and the narrow band about it is its uncertainty, 0.11 mas on each side. The dashed lines are one standard deviation, 2.44 mas, on each side of the mean: the spread of the cluster in depth.
:::

The mean zero point of the 448 stars is $Z = -0.046$ mas. The corrected mean is $21.210 + 0.046 = 21.256$ mas, and $d = \qty{47.05}{pc} \pm \qty{0.24}{pc}$. The correction moves the distance by $\qty{0.10}{pc}$, less than half its uncertainty.

The errors that stars near each other share set a floor. With the covariance of Lindegren and colleagues [@lindegren2021a], the shared part of the mean parallax of these 514 stars is 0.009 mas. It adds to the random part as $\sqrt{0.108^2 + 0.009^2} = 0.108$ mas, so here it changes nothing. It is a floor all the same. More members would shrink $s/\sqrt{N}$, but not the shared part, and the uncertainty would never fall below 0.009 mas.

Why the mean of $\varpi$, and not the mean of the distances $1/\varpi_i$? The mean of the distances is $\qty{47.77}{pc}$, $\qty{0.62}{pc}$ more. The errors of measurement do not cause this. They are at most 2.5 percent of a parallax, so the bias $(1 + f^2)$ is below 0.07 percent. The depth of the cluster causes it: the mean of $1/x$ over numbers that spread is larger than one over their mean, here by the factor $1 + (s/\bar\varpi)^2 = 1.013$. We average the parallax because it is the measured quantity. Its errors are symmetric, and the uncertainty of its mean is $s/\sqrt{N}$. For a far cluster with large errors, the mean of $1/\varpi_i$ would gather the long tail of @fig:dst-inverse-bias from every star, and more stars would not remove it.

*Comparison.* Gaia DR2 gave the mean parallax $21.052 \pm 0.065$ mas for the Hyades [@babusiaux2018]. The mean of DR3 is larger by 0.158 mas, 1.25 times the combined uncertainty $\sqrt{0.108^2 + 0.065^2} = 0.126$ mas, so the two agree. DR2 is a different solution from fewer months of data, with its own zero point.

For 45 of the stars DR3 has a solution with six parameters, used where the colour of the star is not known well [@lindegren2021a]. Without them the mean becomes $21.232 \pm 0.114$ mas. Is this change larger than you would expect from leaving out 45 stars of a cluster with $s = 2.444$ mas?
:::

::: check chk:dst-gaia
1. A star has the parallax $\varpi = 4.0 \pm 0.4$ mas. Find its distance with the uncertainty. Is $1/\varpi$ safe here?
2. Gaia measures the parallax of a quasar as $-0.02$ mas. Is this a mistake?
3. Why does the mean parallax of $10\,000$ stars of one cluster not have an uncertainty 100 times smaller than that of one star?
:::

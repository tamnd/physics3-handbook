---
title: Problems
---

Give each answer with the number of significant figures of the data. Take the sidereal year as $T_\mathrm{yr} = \qty{365.256}{d}$ and \const{au} for the astronomical unit, and take the orbits as circles unless the problem says otherwise.

## The wanderers

::: exercise exr:kep-venus-period (The year of Venus) {level=1 kind=computation}
From 2010 to 2035 Venus passes between the Earth and the Sun every 583.9 days on average. (a) Use @eq:kep-synodic-inner to find the sidereal period of Venus. (b) How many times does Venus go around the Sun in one synodic period, and how many times does the Earth? (c) Five synodic periods of Venus are almost exactly eight years. What does this mean for the places of Venus in the sky eight years apart?
:::

::: exercise exr:kep-ceres (The synodic period of Ceres) {level=1 kind=computation}
The dwarf planet Ceres goes around the Sun in 4.60 years. (a) Find its synodic period in days. (b) By how many degrees does Ceres move along its orbit, as seen from the Sun, from one opposition to the next? (c) In which constellation of the zodiac is the next opposition, compared with the last one?
:::

::: exercise exr:kep-jupiter-gaps (The period of Jupiter from its oppositions) {level=2 kind=data}
The 23 gaps between the 24 oppositions of Jupiter from 2010 to 2035 have the mean 399.08 days, from JPL Horizons [@horizons2026]. The synodic period from the mean orbits is 398.88 days. (a) Find the sidereal period of Jupiter from each of the two values. (b) Show that a small change $\delta T_\mathrm{syn}$ in the synodic period of an outer planet changes its sidereal period by about $(T_\mathrm{sid}/T_\mathrm{syn})^2\,\delta T_\mathrm{syn}$, and find the factor for Jupiter and for Mars. (c) Suggest a better way to find the period of Jupiter from the sky.
:::

::: exercise exr:kep-retrograde-rate (How fast does Mars go backward?) {level=2 kind=estimation}
At opposition the Sun, the Earth and Mars are in a line, and the two planets move the same way, at right angles to the line. Take $\qty{29.8}{km/s}$ for the Earth at $\qty{1}{au}$ and $\qty{24.1}{km/s}$ for Mars at $\qty{1.524}{au}$. (a) Find the speed of Mars relative to the Earth, and its direction. (b) Find the angle per day by which Mars moves against the far stars, and its direction. (c) Horizons gives $\qty{0.40}{°}$ a day to the west on 16 January 2025, when Mars was $\qty{0.644}{au}$ from the Earth. Why is the real value larger than yours? (d) Do the same for Jupiter at $\qty{5.20}{au}$ with $\qty{13.1}{km/s}$.
:::

## The scale of Copernicus

::: exercise exr:kep-mercury-ellipse (The orbit of Mercury from its elongations) {level=2 kind=data}
The greatest elongations of Mercury from 2010 to 2035 run from $\qty{17.86}{°}$ to $\qty{27.83}{°}$ (@fig:kep-mercury-elongations). (a) Use @eq:kep-inner-radius to find the least and the largest distance of Mercury from the Sun. (b) The least and the largest distance of an ellipse are $a(1 - e)$ and $a(1 + e)$ (M1, @eq:apsides). Find $a$ and the eccentricity $e$ of the orbit of Mercury, and compare with 0.387 au and 0.206. (c) Which assumption of @der:kep-inner-radius fails for Mercury, and why do the numbers still come out close?
:::

::: exercise exr:kep-saturn-quadrature (The distance of Saturn from quadrature) {level=2 kind=data}
From 2010 to 2035 Saturn reaches eastern quadrature on average 88.34 days after opposition, and western quadrature on average 88.78 days before it, from JPL Horizons [@horizons2026]. Its synodic period is 378.09 days. (a) Find the radius of the orbit of Saturn from each of the two times. (b) Compare with the radius of today, $\qty{9.54}{au}$. (c) Show that an error of $\delta t$ in $\Delta t$ changes the radius by the fraction $\tan\theta \times \qty{360}{°} \times \delta t/T_\mathrm{syn}$, with the angle in radians, and find the error of $a$ for an error of one day. (d) Why is Mars a much better planet for this method than Saturn?
:::

::: exercise exr:kep-earth-from-mars (The Earth seen from Mars) {level=1 kind=computation}
An astronaut on Mars watches the Earth. (a) Is the Earth an inner or an outer planet for her? (b) Find the greatest elongation of the Earth from the Sun, seen from Mars. (c) What is the synodic period of the Earth seen from Mars? (d) When the Earth is at its inferior conjunction seen from Mars, where is Mars seen from the Earth?
:::

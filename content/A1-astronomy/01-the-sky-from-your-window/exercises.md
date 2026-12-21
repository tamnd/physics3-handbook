---
title: Problems
---

Give each answer with the number of significant figures of the data. Take the obliquity as $\varepsilon = \qty{23.44}{°}$, and leave out the refraction unless the problem asks for it. Latitudes are positive to the north, longitudes positive to the east.

## The celestial sphere

::: exercise exr:sky-pole-cities (The pole from three cities) {level=1 kind=computation}
Đà Nẵng is at $\qty{16.05}{°}$ N, Singapore at $\qty{1.35}{°}$ N and Tokyo at $\qty{35.68}{°}$ N, @fig:sky-exr-pole-cities. For each city, find (a) the altitude of the north celestial pole, (b) the declinations of the stars that never set and (c) the declinations of the stars that never rise.
:::

::: figure fig:sky-exr-pole-cities {fig=a1-01-exr-pole-cities width=0.9}
The meridian of the sky at Singapore, Đà Nẵng and Tokyo, three panels with the horizon level. The celestial pole stands at the latitude above the north point, and the shaded caps are the stars that never set and never rise (@exr:sky-pole-cities).
:::

::: exercise exr:sky-canopus (How far north is Canopus seen?) {level=1 kind=computation}
Canopus, the second brightest star of the night sky, has the declination $\delta = -\qty{52.70}{°}$. (a) Find its altitude on the meridian in Ho Chi Minh City ($\qty{10.82}{°}$ N) and in Hanoi ($\qty{21.03}{°}$ N). (b) What is the northernmost latitude from which it rises at all? (c) Refraction lifts a star on the horizon by about $\qty{0.57}{°}$. How does this change the answer to (b)?
:::

## Coordinates

::: exercise exr:sky-rotation-check (The matrix is a rotation) {level=1 kind=derivation}
Take the matrix $\mathsf{R}$ of @eq:sky-rotation. (a) Show that $\mathsf{R}^\mathsf{T}\mathsf{R}$ is the unit matrix and that $\det\mathsf{R} = 1$. (b) Turn the direction of the north celestial pole, $\delta = \qty{90}{°}$, into the horizon frame, and show that its altitude is $\phi$ and its azimuth is $\qty{0}{°}$. (c) Do the same for the point of the celestial equator with $H = \qty{90}{°}$. Where on the horizon is it?
:::

::: exercise exr:sky-arcturus (Arcturus in the evening) {level=2 kind=computation}
Arcturus has $\delta = \qty{19.18}{°}$. In Hanoi ($\phi = \qty{21.03}{°}$) one evening it is at the hour angle $H = +\qty{30}{°}$, @fig:sky-exr-arcturus. (a) Find its altitude from @eq:sky-sin-h. (b) Find its azimuth from @eq:sky-azimuth, with the quadrant. (c) Where is it at $H = -\qty{30}{°}$? Use the symmetry of the sky about the meridian.
:::

::: figure fig:sky-exr-arcturus {fig=a1-01-exr-arcturus width=0.8}
The daily circle of Arcturus over Hanoi, seen from above the north celestial pole, with the meridian and the hour angle $H = +\qty{30}{°}$ marked west of it (@exr:sky-arcturus).
:::

::: exercise exr:sky-rise-azimuth (Where the Sun rises) {level=2 kind=computation}
On the horizon $h = 0$, @eq:sky-azimuth gives $\cos A = \sin\delta/\cos\phi$ for the rising point. (a) Derive this from @eq:sky-azimuth and @eq:sky-rising. (b) Find the azimuth of the sunrise at the June solstice in Hanoi, in Ho Chi Minh City and at $\qty{60}{°}$ N. (c) At which latitude does the Sun of the June solstice rise due north-east, at $A = \qty{45}{°}$? @fig:sky-exr-rise-azimuth shows the rising points.
:::

::: figure fig:sky-exr-rise-azimuth {fig=a1-01-exr-rise-azimuth width=0.9}
The east horizon of Hanoi from above, with the points where the Sun rises at the June solstice, at the equinoxes and at the December solstice, and the angle $A$ from the north (@exr:sky-rise-azimuth).
:::

## Time

::: exercise exr:sky-star-earlier (A star rises earlier) {level=1 kind=computation}
(a) By how many minutes and seconds does a star rise earlier each solar day? (b) A star rises at 21:00 tonight. After how many days does it rise at 19:00? (c) How many sidereal days are there in 365 solar days of the calendar, to four figures?
:::

::: exercise exr:sky-mars-sol (The day on Mars and on Venus) {level=2 kind=computation}
Mars turns once relative to the stars in $\qty{24.6229}{h}$ and goes around the Sun in $\qty{686.98}{d}$ in the same sense, @fig:sky-exr-mars-sol. (a) Use @eq:sky-two-days to find the solar day of Mars, the sol, in hours, minutes and seconds. (b) Venus turns the other way: its sidereal day is $\qty{243.025}{d}$ in the retrograde sense, and its year is $\qty{224.701}{d}$. Write @eq:sky-two-days with a negative $T_\mathrm{sid}$ and find its solar day. Does the Sun rise in the east or in the west on Venus?
:::

::: figure fig:sky-exr-mars-sol {fig=a1-01-exr-mars-sol width=0.8}
Mars on its orbit at the start and the end of one sol, not to scale. After one turn relative to the stars it must turn a little more to bring the Sun back to its meridian (@exr:sky-mars-sol).
:::

::: exercise exr:sky-sirius-hcmc (Sirius over Ho Chi Minh City) {level=2 kind=computation}
Ho Chi Minh City is at $\qty{106.70}{°}$ E and $\qty{10.82}{°}$ N, on the time of UTC+7. Sirius crosses the meridian of Hanoi ($\qty{105.85}{°}$ E) at 23:58:28 on the night of 1 January 2027, at $\delta = -\qty{16.75}{°}$. (a) Find the local sidereal time in Ho Chi Minh City at 20:00 on that night. Take $\theta_\mathrm{G} = \qty{19.7304}{h}$. (b) At what time does Sirius cross the meridian of Ho Chi Minh City? (c) At what altitude?
:::

::: exercise exr:sky-sundial (A sundial in Ho Chi Minh City) {level=1 kind=computation}
In Ho Chi Minh City the mean Sun crosses the meridian at 11:53.2 by the clock. (a) Find the clock time at which a sundial shows noon on 11 February and on 3 November 2027, when the equation of time is $-\qty{14.2}{min}$ and $+\qty{16.4}{min}$. (b) On which days of 2027 does the sundial show noon at 12:00 by the clock? Read the equation of time from @fig:sky-eqtime.
:::

## The Sun through the year

::: exercise exr:sky-noon-shadow (The shadow at noon) {level=1 kind=computation}
A stick $\qty{1.00}{m}$ tall stands upright on level ground in Hanoi, @fig:sky-exr-noon-shadow. Find the length and the direction of its shadow at noon on 22 December and on 21 June 2027, when the noon Sun is at $\qty{45.54}{°}$ in the south and at $\qty{87.59}{°}$ in the north.
:::

::: figure fig:sky-exr-noon-shadow {fig=a1-01-exr-noon-shadow width=0.8}
A stick of $\qty{1.00}{m}$ in Hanoi with its noon shadow on the two solstices, seen from the east, to scale (@exr:sky-noon-shadow).
:::

::: exercise exr:sky-day-hcmc (The longest and shortest days of Ho Chi Minh City) {level=2 kind=computation}
(a) Find the length of the day at the June and the December solstices in Ho Chi Minh City ($\phi = \qty{10.82}{°}$), with the centre of the Sun at $-\qty{0.833}{°}$ at the rising and the setting. (b) Do the same without the refraction and the size of the Sun. How many minutes do they add? (c) At which northern latitude does the shortest day of the year last 8 h, without the refraction?
:::

::: exercise exr:sky-sunlight-60 (Sunlight at 60° N) {level=2 kind=computation}
Find the ratio of the power of the noon sunlight on a square metre of level ground in June and in December at $\qty{60}{°}$ N, outside the air. Compare it with the ratio of 1.40 for Hanoi in @ex:sky-sun-ratio. Why is the winter so much darker at $\qty{60}{°}$ N than the ratio at noon says?
:::

::: exercise exr:sky-midnight-sun (The midnight Sun) {level=2 kind=derivation}
(a) Show that a star of declination $\delta > 0$ crosses the meridian below the pole at the altitude $h = \phi + \delta - \qty{90}{°}$, for $\phi > 0$. (b) The Sun is seen at midnight when its centre is above $-\qty{0.833}{°}$ at this lower crossing. Find the lowest latitude at which the midnight Sun is seen at the June solstice. Compare it with the Arctic circle.
:::

## The moving axis

::: exercise exr:sky-sirius-date (Sirius carried to the date) {level=2 kind=computation}
The Bright Star Catalogue gives Sirius at $\alpha = \qty{101.287}{°}$, $\delta = -\qty{16.716}{°}$ for J2000, with the proper motion $-\qty{1.205}{″}$ a year in declination. Use the rate $n\cos\alpha$ of @ex:sky-polaris-drift, with $n = \qty{20.04}{″}$ a year, to find its declination on 1 January 2027. Compare it with the value $-\qty{16.75}{°}$ of `skychart`.
:::

::: exercise exr:sky-thuban (Thuban as the pole star) {level=3 kind=estimation}
Thuban is $\qty{23.64}{°}$ from the north pole of the ecliptic, and Vega $\qty{28.27}{°}$. In the model of @sec:sky-moving-axis the north celestial pole moves on a circle of radius $\varepsilon$ about the pole of the ecliptic, @fig:sky-exr-thuban. (a) How close does the pole come to each star? (b) The tilt $\varepsilon$ was about $\qty{24.0}{°}$ in 2800 BCE. How does this change the answer for Thuban?
:::

::: figure fig:sky-exr-thuban {fig=a1-01-exr-thuban width=0.7}
The circle of the north celestial pole about the pole of the ecliptic, of radius $\varepsilon$. It shows the pole today near Polaris and its motion, and Thuban and Vega at their distances from the pole of the ecliptic (@exr:sky-thuban).
:::

## The lab

::: exercise exr:sky-lab-hcmc (A result from Ho Chi Minh City) {level=2 kind=data}
A reader in Ho Chi Minh City makes the lab of @sec:sky-pole-lab and gets ten readings, @fig:sky-exr-lab-hcmc. They are 11.4, 11.9, 11.2, 11.6, 12.1, 11.5, 11.8, 11.3, 11.7 and $\qty{11.6}{°}$. The check on the table shows that the phone reads $\qty{0.1}{°}$ too high. The local sidereal time is $\qty{6.15}{h}$, and the refraction at $\qty{11.6}{°}$ is $\qty{0.08}{°}$. (a) Find the mean, the standard deviation and the uncertainty of the mean. (b) Find the latitude with its uncertainty. (c) Compare it with $\qty{10.82}{°}$.
:::

::: figure fig:sky-exr-lab-hcmc {fig=a1-01-exr-lab-hcmc width=0.8}
The ten readings of the reader in Ho Chi Minh City, in order, with their mean (@exr:sky-lab-hcmc).
:::

::: exercise exr:sky-crux-pole (How good is the Crux method?) {level=3 kind=data}
Take Gacrux at $\alpha = \qty{187.79}{°}$, $\delta = -\qty{57.11}{°}$ and Acrux at $\alpha = \qty{186.65}{°}$, $\delta = -\qty{63.10}{°}$, from the data set `bright-stars`. (a) Find the angle between them from the dot product of their unit vectors. (b) Follow the great circle from Gacrux through Acrux for four and a half more lengths, and find how far the point is from the south celestial pole. (c) What uncertainty does this give to a latitude from the southern option of the lab?
:::

::: exercise exr:sky-sun-program (A program for the Sun) {level=3 kind=computation}
Write a short program that takes a latitude and a date and draws the altitude of the Sun against the clock time over one day. Use $\sin\delta_\odot = \sin\varepsilon\sin\lambda_\odot$ with $\lambda_\odot$ growing by $360°/\qty{365.2422}{d}$ from the equinox of 20 March, and @eq:sky-sin-h. Leave out the equation of time. Compare your sunrise and sunset in Hanoi on 21 June 2027 with those of `skychart`, and explain the difference.
:::

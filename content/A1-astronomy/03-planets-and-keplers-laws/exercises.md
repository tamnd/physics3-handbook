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

## Kepler's laws

::: exercise exr:kep-seasons (The unequal halves of the year) {level=2 kind=derivation}
In 2025 the Sun took 186.4 days from the March equinox to the September equinox and 178.8 days back (@fig:kep-sun-speed). Take the line from the Sun through the two equinoxes at right angles to the major axis of the orbit of the Earth; in truth it is about $\qty{13}{°}$ off. (a) This line passes through the Sun, at the focus, a distance $ae$ from the centre. Show that it cuts the ellipse into two parts whose areas differ by about $4abe$ when $e$ is small. (b) Use the second law to show that the two halves of the year differ by about $4eT/\pi$. (c) Find the difference for $e = 0.0167$ and compare with 2025.
:::

::: exercise exr:kep-sedna (The year of Sedna) {level=1 kind=computation}
Sedna goes around the Sun on an orbit with $a = \qty{544}{au}$ and the perihelion distance $q = \qty{76.2}{au}$ [@sbdb2026kep]. (a) Find its period. (b) Find the eccentricity and the aphelion distance. (c) At the perihelion and the aphelion the velocity is at right angles to the radius. Use the second law to find the ratio of the speeds there. (d) How long does sunlight take to reach Sedna at its aphelion?
:::

## The astronomical unit

::: exercise exr:kep-mars-parallax (The parallax of Mars) {level=2 kind=computation}
Two observers $\qty{7000}{km}$ apart, at right angles to the line of sight, see Mars at opposition shifted by $\qty{25}{″}$ against the stars. Kepler's laws put Mars at $\qty{0.38}{au}$ from the Earth on that night. (a) Find the distance of Mars in kilometres. (b) Find the astronomical unit and the solar parallax. (c) An error of $\qty{2}{″}$ in the shift was usual in 1672. How large is the error of the astronomical unit?
:::

::: exercise exr:kep-radar-power (The radar echo of Venus) {level=1 kind=estimation}
The power of a radar echo from a planet falls as $1/d^4$ with its distance $d$: the beam spreads on the way out and the echo spreads on the way back. Venus is $\qty{0.27}{au}$ from the Earth at inferior conjunction and $\qty{1.73}{au}$ at superior conjunction (@fig:kep-radar-echo). (a) How much weaker is the echo at the larger distance? (b) Why was the first echo found near inferior conjunction? (c) With the astronomical unit fixed at $\qty{149597870700}{m}$ and the speed of light fixed at $\qty{299792458}{m/s}$, how long does light take for $\qty{1}{au}$?
:::

## Weighing the planets

::: exercise exr:kep-mars-mass (Mars weighed by Phobos) {level=1 kind=computation}
Phobos goes around Mars with $a = \qty{9375}{km}$ in $T = \qty{0.3187}{d}$ [@jplsatelem2026]. (a) Find the mass of Mars in kilograms. (b) Find it as a fraction of the mass of the Sun with @eq:kep-mass-ratio, in astronomical units and years. (c) Compare it with the mass of the Earth, $\qty{5.972e24}{kg}$.
:::

::: exercise exr:kep-newton-earth (Newton's Earth) {level=2 kind=computation}
The Moon goes around the Earth at 60.27 radii of the Earth in 27.32 days. (a) Use @eq:kep-mass-ratio and the solar parallax $\pi_\odot = \qty{8.794}{″}$ to find the mass of the Earth and the Moon as a fraction of the mass of the Sun. (b) Do the same with Newton's parallax, $\qty{10.5}{″}$. (c) Show that the ratio of the two results is the cube of the ratio of the parallaxes. (d) Newton gave $1/169\,282$. Is the parallax enough to explain his value?
:::

## A tour of the Solar System

::: exercise exr:kep-saturn-density (Saturn would float) {level=1 kind=computation}
Saturn has the mass $\qty{5.683e26}{kg}$ and the mean radius $\qty{58232}{km}$ [@jplplanphys2026]. (a) Find its mean density with @eq:kep-density. (b) Compare it with water. (c) How many times the mass of the Earth, $\qty{5.972e24}{kg}$, is Saturn, and how many times its volume? The mean radius of the Earth is $\qty{6371}{km}$.
:::

::: exercise exr:kep-resonances (The gaps of Kirkwood) {level=2 kind=computation}
Take $a_\mathrm{J} = \qty{5.203}{au}$ and $T_\mathrm{J} = \qty{11.862}{yr}$ for Jupiter. (a) Use @eq:kep-resonance to find the semi-major axes where an asteroid goes around the Sun 4, 3, 5, 7, 2 and 3 times while Jupiter goes around 1, 1, 2, 3, 1 and 2 times. (b) Compare them with @fig:kep-kirkwood. Which of them mark the two edges of the belt? (c) An asteroid at the gap of 3:1 meets Jupiter at a conjunction, in a line with the Sun. Find the time to the next conjunction, and show that the conjunctions fall at only two points of its orbit.
:::

::: exercise exr:kep-oort-comet (A comet from the Oort cloud) {level=1 kind=computation}
A comet falls in from the Oort cloud on an orbit with the aphelion distance $Q = \qty{50000}{au}$ and the perihelion distance $q = \qty{1.0}{au}$. (a) Find the semi-major axis and the eccentricity. (b) Find the period. (c) How many times could it have gone around in the 4.6 thousand million years since the Solar System formed? (d) Its speed at the perihelion is $\qty{42.1}{km/s}$. Use the second law to find its speed at the aphelion.
:::

## Lab: weighing Jupiter

::: exercise exr:kep-callisto (Callisto for two weeks) {level=2 kind=data}
@fig:kep-exr-callisto gives simulated readings of Callisto at 22:00 in Hanoi on 15 nights of February 2027, in diameters of Jupiter, east positive:

| Day | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $u$ | $-13.0$ | $-12.4$ | $-11.1$ | $-6.2$ | $-1.5$ | 3.2 | 7.6 | 10.6 | 13.3 | 12.9 | 11.3 | 8.0 | 3.9 | $-1.7$ | $-5.9$ |

(a) Find the two times when Callisto crosses Jupiter, by a straight line between the readings on each side, and from them the period. (b) Find the amplitude from the largest east and west readings. (c) Find the radius of the orbit and the mass of Jupiter. (d) Test the third law on the two moons: compare $(A_\mathrm{C}/A_\mathrm{G})^3$ with $(T_\mathrm{C}/T_\mathrm{G})^2$, with the results for Ganymede of @lab:kep-jupiter-mass. Why does this test need neither $G$ nor the diameter of Jupiter?
:::

::: figure fig:kep-exr-callisto {fig=a1-03-exr-callisto width=1}
Simulated readings of Callisto for @exr:kep-callisto, not measurements: the distance $u$ from the centre of Jupiter in diameters of Jupiter, east positive, at 22:00 in Hanoi from 3 to 17 February 2027. The error bars, 0.3 diameters, are smaller than the dots.
:::

::: exercise exr:kep-galileo-field (What Galileo did not see) {level=2 kind=data}
On 8 January 1610 at 16:00 UT Galileo recorded three stars west of Jupiter (@fig:kep-galileo). JPL Horizons puts Io, Europa and Ganymede 2.72, 3.96 and 6.45 diameters of Jupiter west of it, and Callisto 13.11 diameters east, with the disk of Jupiter $\qty{46.0}{″}$ across [@horizons2026]. (a) Find the distances of the four moons from Jupiter in minutes of arc. (b) How wide a field of view, centred on Jupiter, would have shown all four? (c) Give two reasons why Galileo may have missed Callisto. (d) On 7 January Horizons puts Io and Europa 2.95 and 3.22 diameters east, with the disk $\qty{46.1}{″}$ across. How far apart were they, and why did Galileo see only two stars east of Jupiter?
:::

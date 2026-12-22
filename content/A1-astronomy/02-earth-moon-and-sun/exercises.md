---
title: Problems
---

Give each answer with the number of significant figures of the data. Take the mean radius of the Earth as \const{R_E_mean} and the radius of the Moon as $\qty{1737.4}{km}$, and leave out the refraction unless the problem asks for it. Latitudes are positive to the north.

## The size of the Earth

::: exercise exr:ems-horizon-height (How far can you see?) {level=1 kind=computation}
(a) Use @eq:ems-horizon to find the distance to the horizon from a window $\qty{300}{m}$ above the sea, and from a mountain $\qty{1200}{m}$ high. (b) By what factor does the distance grow when the height grows four times? (c) From the window at $\qty{300}{m}$, how far away can you still see the top of a mast $\qty{40}{m}$ above the sea?
:::

::: exercise exr:ems-two-shadows (Hà Giang and Cần Thơ) {level=2 kind=computation}
Hà Giang ($\qty{22.82}{°}$ N) and Cần Thơ ($\qty{10.05}{°}$ N) lie within $\qty{1}{°}$ of the same meridian, $\qty{1414}{km}$ apart from north to south, @fig:ems-exr-two-cities. On a day near the March equinox, a stick $\qty{1.000}{m}$ tall casts a noon shadow of $\qty{0.425}{m}$ in Hà Giang and $\qty{0.181}{m}$ in Cần Thơ. (a) Find the angle of the Sun from the zenith in each city. (b) Find the circumference of the Earth. (c) Each shadow may be wrong by $\qty{2}{mm}$. Find the largest and the smallest circumference that the readings allow.
:::

::: figure fig:ems-exr-two-cities {fig=a1-02-exr-two-cities width=0.8}
A cut through the Earth along the meridian of Hà Giang and Cần Thơ, not to scale. Parallel rays of the noon Sun meet the two sticks at the angles $z_1$ and $z_2$ from the vertical, and their difference is the angle at the centre (@exr:ems-two-shadows).
:::

::: exercise exr:ems-posidonius (The size of the Earth from a star) {level=2 kind=context}
Cleomedes reports a second measurement, by Posidonius in the first century BCE [@bowen2004]. The star Canopus grazes the horizon at Rhodes, and at Alexandria it stands a quarter of a sign, $\qty{7.5}{°}$, high on the meridian. Rhodes is taken as 5000 stadia north of Alexandria. (a) What circumference does this give, in stadia? (b) Rhodes is at $\qty{36.43}{°}$ N and Alexandria at $\qty{31.20}{°}$ N. What should the difference of the two altitudes of Canopus be, and why does it not depend on the declination of the star? (c) Give two reasons why a star near the horizon is a poor choice for this measurement.
:::

## Phases and months

::: exercise exr:ems-quarter-lit (A Moon lit one quarter) {level=1 kind=computation}
One evening a quarter of the disc of the Moon is lit, $k = 0.25$, @fig:ems-exr-crescent. (a) Use @eq:ems-lit-fraction to find the phase angle and the elongation. Is the Moon a crescent? (b) Roughly how many days have passed since the new Moon, and roughly how long after the Sun does the Moon set? (c) A week later, is more or less of the disc lit, and where is the Moon at sunset?
:::

::: figure fig:ems-exr-crescent {fig=a1-02-exr-crescent width=0.8}
Left: the Sun, the Earth and the Moon seen from the north, with the elongation $E$ at the Earth and the phase angle $\psi$ at the Moon, not to scale. Right: the disc of the Moon with a quarter of its area lit (@exr:ems-quarter-lit).
:::

::: exercise exr:ems-other-months (Months on other planets) {level=1 kind=computation}
Ganymede goes around Jupiter in $\qty{7.15455}{d}$, and Jupiter goes around the Sun in $\qty{4332.59}{d}$, both in the same sense. Titan goes around Saturn in $\qty{15.9454}{d}$, and Saturn around the Sun in $\qty{10759.22}{d}$. (a) Use @eq:ems-synodic to find the synodic month of each moon. (b) By what fraction is each synodic month longer than the sidereal one? Compare with the Moon. (c) Why is the difference so much larger for the Moon?
:::

## Eclipses

::: exercise exr:ems-eclipse-year (The eclipse year) {level=2 kind=derivation}
The nodes of the orbit of the Moon move west along the ecliptic and go around once in $\qty{18.613}{yr}$. (a) The Sun moves east. Show that it comes back to the same node after the eclipse year $T_\mathrm{ecl}$ with $1/T_\mathrm{ecl} = 1/T_\mathrm{yr} + 1/T_\mathrm{node}$, and find $T_\mathrm{ecl}$ in days. Take $T_\mathrm{yr} = \qty{365.2422}{d}$, the year of the seasons, because the period of the nodes is counted from the equinox. (b) By how many days do the eclipse seasons come earlier each calendar year? After how many years have they moved by half a year? (c) Find the draconic month, from node to node, in the same way from the sidereal month $\qty{27.32166}{d}$; against the stars the nodes go around in $\qty{6793.5}{d}$. (d) Show that 19 eclipse years are close to the saros.
:::

::: exercise exr:ems-total-or-annular (Total or annular?) {level=2 kind=computation}
(a) Use @eq:ems-umbra-length for the Moon to find the length of its umbra when the Sun is $\qty{0.9833}{au}$, $\qty{1}{au}$ and $\qty{1.0167}{au}$ from the Moon. (b) An eclipse is total at the point of the Earth right under the Moon only if the umbra reaches it. How close must the centre of the Moon be to the centre of the Earth in each case? (c) On 6 February 2027 at 16:00 UT the Moon is $\qty{402700}{km}$ from the centre of the Earth and the Sun is at $\qty{0.98614}{au}$ [@horizons2026]. Find the angular diameters of the Moon, seen from the point under it, and of the Sun, @fig:ems-exr-annular. What fraction of the area of the Sun does the Moon cover there?
:::

::: figure fig:ems-exr-annular {fig=a1-02-exr-annular width=0.6}
The annular eclipse of 6 February 2027 at its middle, seen from the point under the Moon. The dark disc of the Moon inside the brighter disc of the Sun, with the two angular diameters drawn to scale (@exr:ems-total-or-annular).
:::

::: exercise exr:ems-shadow-speed (How fast does the shadow run?) {level=2 kind=estimation}
(a) The Moon moves around the Earth, relative to the line to the Sun, once a synodic month. At the mean distance $\qty{384400}{km}$, how fast does its shadow sweep across the Earth? (b) The ground turns east at $\qty{0.4651}{km/s}$ at the equator. Estimate the speed of the shadow over the ground at noon at the equator and at $\qty{60}{°}$ N, taking the shadow to move parallel to the ground, @fig:ems-exr-shadow-speed. (c) On 2 August 2027 the Moon is near the perigee, moves about 8 percent faster than at the mean distance, and makes an umbra $\qty{258}{km}$ wide. Estimate the totality at noon at the equator and at $\qty{60}{°}$ N. Where are the longest total eclipses, and why?
:::

::: figure fig:ems-exr-shadow-speed {fig=a1-02-exr-shadow-speed width=0.8}
The shadow of the Moon on the Earth at noon, seen from the north, not to scale. The shadow moves east faster than the ground turns, and the speed over the ground is the difference of the two arrows (@exr:ems-shadow-speed).
:::

::: exercise exr:ems-saros-next (The next eclipse of a saros) {level=1 kind=computation}
The total eclipse of 12 August 2026 has its greatest eclipse at about 17:46 UT, off the west coast of Iceland. (a) Add one saros, $\qty{6585.32}{d}$, and find the date and the time of the next eclipse of the same saros. Count the leap days. (b) By how many degrees of longitude does the path move, and which way? (c) After three saros the path comes back near the same longitude. Explain why, and find the date.
:::

## Distances

::: exercise exr:ems-small-angle-bound (How good is the small-angle rule?) {level=3 kind=derivation}
(a) Let $f(\theta) = \tan\theta - \theta$. Show that $f'(\theta) = \tan^2\theta$, and from this that $0 \le f(\theta) \le \theta^3$ for $0 \le \theta \le 0.1$. (b) Use the series $\arctan u = u - u^3/3 + \dots$ to show that $D/d$ overestimates the exact angle $2\arctan(D/2d)$ by the fraction $\theta^2/12$, to the lowest order. (c) Find this fraction for the full Moon and for an angle of $\qty{10}{°}$.
:::

::: exercise exr:ems-aristarchus-error (One tenth of a degree) {level=2 kind=computation}
(a) Use @eq:ems-aristarchus to find $d_\odot/d_M$ for $E = \qty{89.753}{°}$, $\qty{89.853}{°}$ and $\qty{89.953}{°}$, @fig:ems-exr-aristarchus-error. (b) The elongation of the Moon grows by about $\qty{12.19}{°}$ a day. To fix $E$ within $\qty{0.1}{°}$, how precisely must the moment of the half Moon be known? (c) Suppose Aristarchus had fixed the half Moon to within one hour. What range of ratios would he have found?
:::

::: figure fig:ems-exr-aristarchus-error {fig=a1-02-exr-aristarchus-error width=0.8}
The ratio $d_\odot/d_M = 1/\cos E$ for $E$ from $\qty{89.6}{°}$ to $\qty{89.99}{°}$ on a log scale, with the band $\qty{89.853}{°} \pm \qty{0.1}{°}$ shaded and its three marked values (@exr:ems-aristarchus-error).
:::

::: exercise exr:ems-aristarchus-numbers (Aristarchus with his own numbers) {level=3 kind=context}
Aristarchus took the Moon to cover one fifteenth of a sign of the zodiac, $\qty{2}{°}$, and the shadow of the Earth at the Moon to be two Moons wide [@heath1913]. With his ratio 19 for $d_\odot/d_M$, and the Sun and the Moon of the same angular size, use @eq:ems-hipparchus. (a) Show that the parallax of the Moon is $\pi_M = 3s \times 19/20$, where $s$ is the angular radius of the Moon. (b) Find the distance of the Moon in radii of the Earth, and the diameters of the Moon and the Sun in diameters of the Earth. (c) Archimedes reports that Aristarchus later took the Sun as $\qty{0.5}{°}$ across [@heath1913]. Redo (b) with $s = \qty{0.25}{°}$. Which results change, which do not, and why?
:::

::: exercise exr:ems-pinhole-moon (A pinhole image of the Moon) {level=1 kind=computation}
The full Moon covers $\qty{0.518}{°}$. (a) A hole $\qty{1.0}{mm}$ wide makes its image on a card $\qty{2.00}{m}$ away. Use @eq:ems-pinhole, with the width of the hole added, to find the width of the image, @fig:ems-exr-pinhole-moon. (b) At what distance of the card is the width of the hole one tenth of $\theta x$? (c) The image of the Moon is $\qty{18.1}{mm}$ wide at $\qty{2.00}{m}$ once the hole is taken off. Find the distance of the Moon from its diameter $\qty{3474.8}{km}$.
:::

::: figure fig:ems-exr-pinhole-moon {fig=a1-02-exr-pinhole-moon width=0.8}
Rays from the two edges of the Moon cross in a hole of width $a$ and make an image of width $\theta x + a$ on a card at the distance $x$, not to scale (@exr:ems-pinhole-moon).
:::

::: exercise exr:ems-llr-times (Light to the Moon and back) {level=1 kind=computation}
(a) Find the round-trip time of a laser pulse from the centre of the Earth to the centre of the Moon and back, at the distances $\qty{356700}{km}$, $\qty{384400}{km}$ and $\qty{406600}{km}$. Take \const{c}. (b) The Moon moves away by $\qty{38.30}{mm}$ a year [@williams2016]. By how much does the round-trip time grow each year? (c) A station times each return to $\qty{10}{ps}$. To what distance does this correspond?
:::

## Tides and the day

::: exercise exr:ems-tide-angles (The tide through the month) {level=2 kind=computation}
Take the equilibrium tides $h_M = \qty{0.538}{m}$ and $h_\odot = \qty{0.247}{m}$ of M1. (a) Use @eq:ems-tide-sum to find the range at the elongations $E = \qty{0}{°}$, $\qty{30}{°}$, $\qty{45}{°}$, $\qty{60}{°}$ and $\qty{90}{°}$. (b) About how many days after a new Moon is the range halfway between the spring and the neap range? (c) Why does @eq:ems-tide-sum have $2E$ and not $E$?
:::

::: exercise exr:ems-elatina (The Moon 620 million years ago) {level=3 kind=data}
The tidal layers at Elatina give 13.1 synodic months and 400 days in a year [@williams2000]. (a) Find the synodic month in days of the time, and in days of today, from the length of the year $\qty{8766.15}{h}$. (b) Find the sidereal month of the time, in days of today, with @eq:ems-synodic. (c) By the third law of Kepler the period of the Moon goes as $d^{3/2}$. Find the distance of the Moon then, as a fraction of today. (d) How does an error of 0.1 in the number of months change (c)?
:::

::: exercise exr:ems-clock-behind (The clock of the Earth falls behind) {level=2 kind=estimation}
(a) The day grows by $\qty{2.3}{ms}$ a century. By how many seconds does a clock run by the turning Earth fall behind a steady clock over one century, if the two agree at the start? (b) By how much is the day longer after a million years at this rate? (c) Over the last 27 centuries the day has grown by $\qty{1.8}{ms}$ a century on average [@stephenson2016]. By how many hours has the Earth fallen behind a steady clock since 700 BCE? By how many degrees of longitude does this move the path of an eclipse of that time?
:::

## The lab

::: exercise exr:ems-lab-hcmc (A shadow record from Ho Chi Minh City) {level=2 kind=data}
A reader in Ho Chi Minh City ($\qty{10.82}{°}$ N) runs @lab:ems-shadows on 15 October 2027 with a stick $\qty{1.000}{m}$ tall. The record below is simulated: it is the shadow of the model Sun with a reading error of $\qty{3}{mm}$, @fig:ems-exr-lab-data.

| time | 11:00 | 11:10 | 11:20 | 11:30 | 11:40 | 11:50 | 12:00 | 12:10 | 12:20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| shadow (m) | 0.399 | 0.376 | 0.358 | 0.348 | 0.350 | 0.355 | 0.361 | 0.381 | 0.397 |

(a) A parabola fitted to the record has its lowest point $\qty{0.349}{m}$ at 11:39. Find the angle of the noon Sun from the zenith. (b) The reader in Hanoi finds $z = \qty{29.455}{°}$ on the same day, and the meridian arc from Ho Chi Minh City to Hanoi is $\qty{1129}{km}$. Find the circumference of the Earth from the two cities. (c) The declination of the Sun at noon is $-\qty{8.421}{°}$. Find the latitude of the city from its own record. (d) Why does the shortest reading, $\qty{0.348}{m}$, give a worse value than the parabola?
:::

::: figure fig:ems-exr-lab-data {fig=a1-02-exr-lab-data width=0.8}
The simulated record of @exr:ems-lab-hcmc: the nine shadow lengths as dots, the fitted parabola and its lowest point at 11:39 (@exr:ems-lab-hcmc).
:::

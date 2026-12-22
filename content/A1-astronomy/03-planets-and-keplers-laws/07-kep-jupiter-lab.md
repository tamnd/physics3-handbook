---
title: "Lab: weighing Jupiter"
---

Can you weigh Jupiter yourself? In January 1610 Galileo turned his telescope on Jupiter and saw three small stars in a line beside it. The next night they had moved, and within a week he knew that four moons go around Jupiter. Binoculars on a tripod show the same four moons. In this lab you follow one of them for a week and fit its motion with a sine. Then you weigh Jupiter with @eq:kep-mass, as M1 does from the published orbits (M1, @sec:weighing).

## The moons in binoculars

The four large moons are Io, Europa, Ganymede and Callisto. Seen from the Earth their orbits are almost edge-on, because the Earth stays near the plane of Jupiter's equator. Each moon goes back and forth along one line through Jupiter. A moon on a circle of radius $a$, seen edge-on, is at the distance $a\sin(2\pi t/T + \varphi)$ from the centre of Jupiter. Here $\varphi$ sets the starting point. The distance swings like the shadow of a ball on a turning wheel. The largest distance is $a$ itself, and the time for a full swing is the period $T$.

You measure the distance not in kilometres but in diameters of Jupiter. The disk of Jupiter is in every sketch and every photo, so it is a ruler that comes with the picture. The equatorial diameter of Jupiter, $D_\mathrm{J} = \qty{142984}{km}$, measured by spacecraft [@jplplanphys2026], turns the ruler into kilometres.

Which moon? Io and Europa go around in 1.8 and 3.6 days, too fast to follow with one look each night. Callisto takes 16.7 days and needs more than two weeks of clear sky. Ganymede, with a period of about a week and a largest distance of 7.4 diameters, fits a week of evenings. It is also the brightest of the four, of magnitude 4.6.

## The lab

::: lab lab:kep-jupiter-mass (Weighing Jupiter with binoculars) {kind=home kit=extras}
*Goal.* Measure the period and the radius of the orbit of Ganymede, and find the mass of Jupiter.

*Kit.* Binoculars of 7 or 10 times, such as $7 \times 50$ or $10 \times 50$. A camera tripod with a clamp for the binoculars, or a steady wall or fence to rest them on. A phone with a clamp that holds its camera at an eyepiece, if you want photos. A red torch, a notebook, a pencil and a ruler. A second person.

*When.* Jupiter is opposite the Sun in February 2027 and stands high in the evening sky from January to April. In other years look up its next opposition in `skychart`: Jupiter is well placed for about three months around it. Plan nine evenings in a row, all at the same hour.

*Set-up.* Fix the binoculars on the tripod, @fig:kep-lab-setup (a), and point them at Jupiter, the brightest point in the evening sky after Venus. Focus until the stars are sharp points. In the field you see the small disk of Jupiter and up to four faint points on a line through it. Some nights one or two moons are hidden behind Jupiter, in front of it or in its glare.

::: figure fig:kep-lab-setup {fig=a1-03-lab-setup width=1}
The lab. (a) Binoculars on a tripod, with a clamp for a phone; not to scale. (b) A sketch of the view on 11 February 2027 at 22:00 in Hanoi. It is turned so that the line of the moons is level, with east on the left, as on a map of the sky. The places come from JPL Horizons [@horizons2026]: Io 2.3, Ganymede 5.0 and Callisto 12.9 diameters to the east, Europa 3.3 to the west. That night the disk of Jupiter is $\qty{45.2}{″}$ across.
:::

*Each night.*

1. Draw a short line for the line of the moons and a circle on it for Jupiter, 5 to 10 mm across. Mark each moon on the line at its distance from Jupiter, judged in diameters of the disk, as in @fig:kep-lab-setup (b). Write down the date, the time and which side is east. To find it, let Jupiter drift across the still field of the binoculars: it drifts to the west.
2. Or take a photo through one eyepiece with the phone in its clamp. Measure on the photo, in pixels, the diameter of the disk and the distance of each moon from its centre, and divide.
3. Name the moons with `skychart` or with the interactive version of @fig:kep-lab-results. Ganymede is usually the brightest.

*Analysis.*

1. Make a table of the distance $u$ of Ganymede from Jupiter, in diameters, with east positive, against the time $t$ in days. Plot it.
2. Find a first period from the plot. The moon crosses Jupiter twice in each period, so two crossings in the same direction are $T$ apart, and two in opposite directions $T/2$. Find a first amplitude $A$ as half the gap between the largest east and west distances.
3. Fit $u = A\sin(2\pi t/T + \varphi)$ to the points. A spreadsheet with a solver, or a few lines of Python, finds the best $A$, $T$ and $\varphi$. These make the sum of the squared differences between the points and the curve least. The fit also gives the scatter $s$ of the points about the curve and the uncertainties $\sigma_A$ and $\sigma_T$ of $A$ and $T$.
4. The radius of the orbit is $a = A D_\mathrm{J}$. Put $a$ in metres and $T$ in seconds into @eq:kep-mass. The mass of Ganymede is less than one ten-thousandth of the mass of Jupiter, so the result is the mass of Jupiter.
5. The mass goes as $a^3/T^2$. So a fractional error of $A$ counts three times and one of $T$ twice, and the two add as independent errors:
$$ \frac{\sigma_M}{M} = \sqrt{\left(3\,\frac{\sigma_A}{A}\right)^2 + \left(2\,\frac{\sigma_T}{T}\right)^2} . $$

*A sample record.* The table gives simulated readings for Ganymede for nine nights of February 2027 at 22:00 in Hanoi, 15:00 UT. They are the positions of JPL Horizons for those nights with a random error of 0.3 diameters added, rounded to 0.1. They are not a measurement. Make your own readings and use your own numbers.

| February | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $u$ (diameters) | $-6.5$ | $-1.7$ | 4.5 | 7.6 | 5.1 | $-1.2$ | $-6.4$ | $-6.8$ | $-2.7$ |

Ganymede crosses Jupiter from west to east between 8 and 9 February and back from east to west between 11 and 12 February. The two crossings are about 3.5 days apart, half a period, so $T$ is about 7 days. The readings run from $-6.8$ to $7.6$, so $A$ is about 7.2. The fit, @fig:kep-lab-results, gives $T = \qty{7.155}{d} \pm \qty{0.030}{d}$ and $A = 7.44 \pm 0.07$ diameters, with the scatter $s = 0.15$ diameters. Then
$$ a = 7.437 \times \qty{142984}{km} = \qty{1.063e6}{km} , $$
$$ M = \frac{4\pi^2 \times (\qty{1.063e9}{m})^3}{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{6.182e5}{s})^2} = \qty{1.86e27}{kg} . $$
The fractional errors are $3 \times 0.07/7.44 = 0.028$ and $2 \times 0.030/7.155 = 0.008$. Added in quadrature from the unrounded errors of the fit, they give $\sigma_M/M = 0.031$, and
$$ M = \qty{1.86(6)e27}{kg} . $$
The mass from the spacecraft, $\qty{1.898e27}{kg}$ [@jplplanphys2026], is within one uncertainty. A week of evenings with binoculars weighs Jupiter to 3 percent.

::: figure fig:kep-lab-results {fig=a1-03-lab-results width=1 interactive=jupiter-moons}
Simulated readings, not measurements. The dots are the distance $u$ of Ganymede from Jupiter in diameters of Jupiter, east positive, on nine nights of February 2027. The solid curve is the fitted sine and the dashed curve the positions of JPL Horizons [@horizons2026]. The fit has $T = \qty{7.155}{d}$ and $A = 7.44$ diameters. The error bars, the scatter of $0.15$ diameters, are smaller than the dots.
:::

*Your record.* Make the same table and the same fit with your own readings. Compare your scatter $s$ with $0.15$ diameters: a sketch by eye usually scatters more, a photo less.

*If it is cloudy.* The data set `horizons-sky` holds the positions of the four moons every 3 hours from 20 January to 5 March 2027. They come from JPL Horizons, east and north of the centre of Jupiter in seconds of arc, with the diameter of Jupiter each day [@horizons2026]. Take the rows of Ganymede at your hour on nine nights, divide the distance by the diameter, and do the same fit. A reader without binoculars can do the whole lab in this way, and a reader with binoculars can fill in the cloudy nights.

*Doubts.* Glare makes the disk of Jupiter look larger than it is, in the eye and in a photo. If the disk looks 10 percent too large, every distance in diameters comes out 10 percent too small. The mass then comes out 30 percent too small, an error that no fit can see. Check the ruler on a photo. The distance between two moons in pixels, and their distance in seconds of arc from Horizons, give the true size of a pixel. A moon near Jupiter is hard to place, so readings within about one diameter count less. And the sine assumes an orbit seen exactly edge-on, which holds to a few degrees.

::: safety
Observe at night only. Never point the binoculars or the phone at the Sun or near it, not even at sunset: the Sun through binoculars blinds in a moment. Set up before dark on safe, level ground that you know, away from roads and from the edge of water. Go out with another person. Use a red torch and watch your step. Do not climb onto a roof or a wall for a better view, and do not leave the tripod where people may trip over it.
:::
:::

## Galileo's nights

Galileo saw the moons on 7 January 1610 with a small telescope that, by his own account, made things look about thirty times nearer. Its field of view was narrow and its glass poor, and good binoculars on a tripod show the four moons as well as it did. He drew what he saw each night and published the drawings in March in *Sidereus Nuncius*, the *Starry Messenger* [@galilei1880]. @fig:kep-galileo sets his first nights beside the places of the moons that JPL Horizons computes for the same hours. On 7 January he saw two stars east of Jupiter and one west. Io and Europa were then less than a third of a diameter apart and looked like one star. On 8 January all three were west of Jupiter. Galileo feared that Jupiter had moved east past three fixed stars, against the tables of the astronomers. The next night was cloudy. On 10 January he saw only two, both east, and guessed that the third was hidden by Jupiter. Horizons puts Io one diameter west, in the glare. On 11 January he concluded that the stars move around Jupiter, as Venus and Mercury go around the Sun. On 13 January he saw four for the first time.

::: figure fig:kep-galileo {fig=a1-03-galileo width=1}
The four large moons on seven nights of January 1610. On the left are their places from JPL Horizons at 16:00 UT, about the first hour of the night at Padua. On the right is what Galileo recorded [@galilei1880]. East is on the left, as Galileo drew it. Open circles mark moons within 1.5 diameters of Jupiter, which are hard to see in its glare. On 8 January Callisto was 10 minutes of arc east of Jupiter, far from the others, and Galileo did not record it. The nights of 9 and 14 January were cloudy.
:::

Galileo gave his distances in minutes of arc, not in diameters of Jupiter. In *Sidereus Nuncius* he gave only a rough period for the outer moon, about half a month. He published the periods of all four two years later. His nights are in the data set too: `horizons-sky` holds the places of the moons for every night from 7 January to 2 March 1610. So you can fit Ganymede on Galileo's nights and weigh Jupiter as he could have.

For Galileo the moons mattered for more than the mass of Jupiter. The critics of Copernicus asked how a moving Earth could keep its Moon. Galileo answered in the same book: Jupiter, which moves in every system of the world, plainly keeps four [@galilei1880].

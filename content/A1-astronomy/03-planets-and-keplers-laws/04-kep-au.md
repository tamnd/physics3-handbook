---
title: The astronomical unit
---

How large is the Solar System in metres? Copernicus and Kepler gave its whole plan in one unit, the radius of the orbit of the Earth. Mars is 1.524 of these units from the Sun and Jupiter 5.203. Kepler's third law ties every period to a distance in the same unit. So the plan was exact in shape but unknown in size, and one distance in metres, any one, would fix all the others. This section follows the search for that distance, from the transits of Venus to radar and to the decision of 2012 that ended it.

## The scale problem

The **astronomical unit**, written au, is the unit of length of the Solar System, close to the mean distance of the Earth from the Sun. Before 1960 it was found from a parallax (Chapter 2). Two observers far apart on the Earth see a near body in two slightly different directions against the far background. That angle, with the distance between the observers, gives the distance of the body. Astronomers state the result as the solar parallax $\pi_\odot$, the angle that the equatorial radius of the Earth, $R_\oplus = \qty{6378}{km}$, makes when seen from $\qty{1}{au}$:
$$ \pi_\odot = \frac{R_\oplus}{\qty{1}{au}} , $$ {#eq:kep-solar-parallax}
in radians. Today's value is $\qty{8.794}{″}$. It is the angle of a coin of 2 cm seen from 470 metres, too small for any instrument before the telescope. The Sun cannot be measured directly: its edge is a blur, and no star can be seen next to it. So astronomers measured a nearer body and used Kepler's ratios. In 1672 Giovanni Domenico Cassini in Paris and Jean Richer in Cayenne, 7000 km apart, measured the direction of Mars at its opposition. Their parallax gave $\pi_\odot = \qty{9.5}{″}$, and an astronomical unit of 138 million km, only 7 percent short [@vanhelden1985].

## The transits of Venus

Venus passes between the Earth and the Sun at each inferior conjunction, so why does it not cross the Sun each time? Its orbit is tilted by $\qty{3.4}{°}$ to the ecliptic, so it usually passes above or below the Sun. Venus crosses the face of the Sun as a small black disc only when the conjunction falls near the line where the orbits cross. That is a **transit of Venus**. The transits come in pairs eight years apart, with gaps of 105.5 and 121.5 years between the pairs. The pairs since the telescope were 1631 and 1639, 1761 and 1769, 1874 and 1882, 2004 and 2012. The next pair is in 2117 and 2125.

In 1716 Edmond Halley showed how a transit could give the solar parallax [@halley1716]. Two observers far apart on the Earth see Venus cross the Sun along two different lines, @fig:kep-transit-chords, because Venus is much nearer than the Sun.

::: figure fig:kep-transit-chords {fig=a1-03-transit-chords width=1}
Halley's method, not to scale. (a) Two observers $N$ and $S$ are a distance $B$ apart across the line of sight. They see Venus against two different points of the face of the Sun. (b) Each sees Venus cross the Sun along a chord; the two chords are a small angle $\delta$ apart. The chord nearer the centre of the Sun is the longer one and takes longer to cross.
:::

::: derivation der:kep-transit-shift (The shift of Venus on the Sun)
Let the observers be a distance $B$ apart, at right angles to the line of sight. Let Venus be at the distance $d_\mathrm{V}$ and the Sun at $d_\odot$. The two lines of sight to Venus make the small angle $B/d_\mathrm{V}$ (in radians). The two lines to the centre of the Sun make the angle $B/d_\odot$. Venus is seen against the Sun, so what the observers can compare is the difference, the shift of Venus on the face of the Sun:
$$ \delta = \frac{B}{d_\mathrm{V}} - \frac{B}{d_\odot} . $$
At inferior conjunction, with circular orbits, $d_\odot = a_\oplus$ and $d_\mathrm{V} = a_\oplus - a$, where $a = 0.723\,a_\oplus$ is the radius of the orbit of Venus. Then
$$ \delta = \frac{B}{a_\oplus}\left(\frac{a_\oplus}{a_\oplus - a} - 1\right) = \frac{B}{a_\oplus}\,\frac{a}{a_\oplus - a} = 2.61\,\frac{B}{a_\oplus} . $$ {#eq:kep-transit-shift}
For two observers one radius of the Earth apart, $B/a_\oplus$ is the solar parallax, and $\delta = 2.61\,\pi_\odot = \qty{23}{″}$. The ratio $a/a_\oplus$ is known from Kepler's laws, so a measured $\delta$ gives $\pi_\odot$, and $\pi_\odot$ gives the astronomical unit.
:::

The shift is 23 seconds of arc on a Sun 1890 seconds of arc across, too small to measure with the instruments of 1716. Halley's idea was to time the transit instead. Venus crosses the face of the Sun at about $\qty{4}{′}$ an hour, so a transit lasts several hours. A chord nearer the centre of the Sun is longer, and a small shift of the chord changes the time by minutes. A clock could time it to seconds.

::: example ex:kep-transit-durations (Two durations of one transit)
Take the radius of the face of the Sun as $\qty{945}{″}$ and the speed of Venus across it as $\qty{240}{″}$ an hour. One observer sees Venus cross along a chord $\qty{600}{″}$ from the centre of the Sun; a second observer sees the chord shifted $\qty{23}{″}$ farther out. By how much do their durations differ?

A chord at the distance $y$ from the centre of a circle of radius $R$ has the length $2\sqrt{R^2 - y^2}$. For $y = \qty{600}{″}$ the chord is $2\sqrt{945^2 - 600^2} = 1460$ seconds of arc long, crossed in $1460/240 = 6.08$ hours. For $y = \qty{623}{″}$ it is $2\sqrt{945^2 - 623^2} = 1421$ seconds of arc, crossed in 5.92 hours. The durations differ by 0.16 hours, or 9.8 minutes. Timed to 10 seconds, this difference gives the shift of 23 seconds of arc, and so the solar parallax, to 2 percent.
:::

Halley died in 1742, before the transits of 1761 and 1769. For them the governments of Europe sent observers to Siberia, India, the Cape of Good Hope, Hudson Bay and Norway. James Cook sailed to Tahiti for the transit of 3 June 1769. The timings were worse than Halley had hoped. As Venus touched the edge of the Sun it seemed to stay joined to it by a dark band, the black drop. Observers side by side disagreed by up to a minute on when the contact came. In 1771 Thomas Hornsby used the transits of 1761 and 1769 to find the Sun's distance: 93 726 900 miles, 150.8 million km [@teets2003]. That is less than 1 percent too long, yet the results of different astronomers from the same timings spread over several percent. The transits of 1874 and 1882 were also photographed, and gave $\pi_\odot$ to better than 1 percent.

## Radar

Why measure an angle at all, when a clock can do better? In 1961 radar replaced the angles with a time. A transmitter sends a pulse of radio waves to Venus, and the pulse comes back as a faint echo. The time $\tau$ between the pulse and the echo is the time that light takes to go to Venus and back. The distance of Venus is then $d = c\tau/2$, in metres. Kepler's laws give the same distance on the same day in astronomical units, $d/\qty{1}{au}$, from the orbits of the Earth and Venus. The ratio of the two is the astronomical unit in metres.

::: example ex:kep-radar-echo (A radar echo from Venus)
At the inferior conjunction of 23 March 2025 Venus was $\qty{0.2806}{au}$ from the Earth [@horizons2026]. How long would a radar echo take? Take $\qty{1}{au} = \qty{1.496e11}{m}$ and $c = \qty{2.998e8}{m/s}$.

The distance is $d = 0.2806 \times \qty{1.496e11}{m} = \qty{4.198e10}{m}$, and $\tau = 2d/c = 2 \times \qty{4.198e10}{m} / \qty{2.998e8}{m/s} = \qty{280}{s}$, 4.67 minutes. The echo of 1961 had to be found in the noise after a delay of this size. Timing it to a microsecond fixes the distance to 150 m.
:::

@fig:kep-radar-echo shows the time of the echo over three years. Venus comes nearest at each inferior conjunction, and the echo is strongest there, since the power of the echo falls as $1/d^4$. The JPL radar at Goldstone, California, found the echo of Venus in the spring of 1961. It gave the astronomical unit as $\qty{149598845}{km}$, with an error of 250 km [@muhleman1962]. That is within 1000 km of the value of today, hundreds of times better than all the transits together. Later radar measurements of Venus, Mercury and Mars, with the tracking of spacecraft, brought the error down to metres. The value was then $\qty{149597870700}{m}$, with an error of 3 m [@pitjeva2009].

::: figure fig:kep-radar-echo {fig=a1-03-radar-echo width=1}
The time a radar echo from Venus would take, from July 2024 to December 2027, from the distances of JPL Horizons [@horizons2026]. The shortest delays, under 5 minutes, come at the inferior conjunctions. The longest, near 29 minutes, come at the superior conjunctions, when Venus is behind the Sun and cannot be reached.
:::

## The exact value of 2012

The table gives the main steps.

| Year | Who | Method | Astronomical unit (km) | Ratio to today |
| --- | --- | --- | --- | --- |
| 1672 | Cassini and Richer | parallax of Mars | 138 000 000 | 0.926 |
| 1771 | Hornsby | transits of 1761 and 1769 | 150 840 000 | 1.008 |
| 1962 | Muhleman, Holdridge and Block | radar of Venus, 1961 | 149 598 845 $\pm$ 250 | 1.000 006 5 |
| 2009 | Pitjeva and Standish | radar and spacecraft | 149 597 870.700 $\pm$ 0.003 | 1 |
| 2012 | International Astronomical Union | definition | 149 597 870.700 exactly | 1 |

Until 2012 the astronomical unit was defined through the Sun. It was the length for which the mass of the Sun gives a set period to a body on a circular orbit. So its value in metres had to be measured. In principle it even changed as the Sun lost mass and as the theory of the orbits improved. In 2012 the International Astronomical Union made it a fixed length [@iau2012]:
$$ \qty{1}{au} = \qty{149597870700}{m} \quad \text{exactly} . $$
Light crosses it in 499.005 seconds. The astronomical unit is now a unit, as the metre is, and not a measured distance. What is measured is the distance of each planet, in metres, by radar and spacecraft. The mean distance of the Earth from the Sun is close to $\qty{1}{au}$ but not exactly equal to it. Nothing in the Solar System has to change for the unit to stay the same.

::: check chk:kep-au
1. Why could the transits of Venus give the astronomical unit when nobody could measure the parallax of the Sun directly?
2. Two observers $\qty{8000}{km}$ apart across the line of sight watch a transit of Venus. Find the shift $\delta$ of Venus on the Sun, in seconds of arc.
3. A radar echo from Venus returns after 10.0 minutes. How far is Venus, in au?
4. Has the astronomical unit been measured more precisely since 2012?
:::

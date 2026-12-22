---
title: The moving axis
---

Will Polaris always mark the north? So far the axis of the Earth has been fixed: it points at Polaris, and the sky turns about it. Over one life this is close to true, but over centuries it is not. The axis turns slowly on a cone, and the poles of the sky move among the stars. We follow that motion from its discovery to the pole stars of the far past and future.

## Hipparchus and Spica

About 130 BCE the Greek astronomer Hipparchus measured the position of the bright star Spica. He found it about $\qty{6}{°}$ west of the autumn equinox, the point where the Sun crosses the celestial equator going south. Timocharis of Alexandria had measured the same star about 150 years earlier, and had found it $\qty{8}{°}$ west of the equinox [@ptolemy1998]. Other stars showed the same shift. So the stars had not moved toward one another: the whole frame of the equinoxes had slid along the ecliptic, @fig:sky-hipparchus. Hipparchus found that the shift was at least $\qty{1}{°}$ in a century.

::: figure fig:sky-hipparchus {fig=a1-01-hipparchus width=0.9}
Spica and the autumn equinox A on the ecliptic, at the times of Timocharis (about 280 BCE, top) and of Hipparchus (about 130 BCE, bottom). Spica stays in its place among the stars. The equinox moves west along the ecliptic by about $\qty{2}{°}$ in the 150 years between the two, so the distance from Spica to the equinox falls from about $\qty{8}{°}$ to about $\qty{6}{°}$.
:::

The slow westward slide of the equinoxes along the ecliptic is the **precession of the equinoxes**. Today it is measured to great accuracy: the equinoxes move by $\qty{50.288}{″}$ in a year [@capitaine2003].

::: example ex:sky-hipparchus-shift (The shift that Hipparchus saw)
At $\qty{50.288}{″}$ a year, the shift in the 150 years from Timocharis to Hipparchus is
$$ 150 \times \qty{50.288}{″} = \qty{7543}{″} = \qty{2.10}{°} . $$
This agrees with the $\qty{2}{°}$ of their two measures. It is $\qty{1.40}{°}$ in a century, so the "at least $\qty{1}{°}$" of Hipparchus was a safe lower bound.
:::

## The Earth is a spinning top

What makes the equinoxes slide? Newton found the cause, 1800 years later. The Earth spins, and the spin makes it bulge at the equator. The Sun and the Moon pull on the bulge and try to bring it into the plane of the orbit. But the torque is at right angles to the angular momentum of the spin, so the axis does not stand up. Instead it turns on a cone, as the axle of a spinning wheel does, @fig:sky-top. Volume M1 treats this in @sec:precession, where it finds the torque from the observed rate, and @fig:earth-precession shows the cone.

::: figure fig:sky-top {fig=a1-01-top width=0.8}
The Earth as a top, not to scale. The equatorial bulge is shaded. The pull of the Sun on the near side of the bulge is larger than on the far side, which gives a torque $\boldsymbol{\tau}$ into the page. The torque turns the angular momentum $\mathbf{L}$ of the spin on a cone of half angle $\qty{23.44}{°}$ about the normal to the orbit, the opposite way to the spin.
:::

The axis keeps its tilt to the plane of the orbit, $\varepsilon = \qty{23.44}{°}$, and turns about the normal to that plane, @fig:sky-top. On the sky the normal points at the north pole of the ecliptic, in Draco. So the north celestial pole draws a circle of radius $\qty{23.44}{°}$ about the pole of the ecliptic. The celestial equator is at right angles to the axis, so it turns with it. Its crossings with the ecliptic, the equinoxes, then slide along the ecliptic.

::: example ex:sky-precession-period (The period of the precession)
A full turn of $\qty{360}{°} = \qty{1296000}{″}$ at $\qty{50.288}{″}$ a year takes
$$ T = \frac{\qty{1296000}{″}}{\qty{50.288}{″/yr}} = \qty{25772}{yr} , $$
about 25 800 years. In 72 years, about one human life, the equinox moves by $\qty{1.0}{°}$, two widths of the full Moon. Since the star catalogues of the Greeks, about 2150 years ago, it has moved by $\qty{30}{°}$, one sign of the zodiac.
:::

The pull of the planets turns the plane of the orbit itself a little. The tilt $\varepsilon$ also swings between about $\qty{22.1}{°}$ and $\qty{24.5}{°}$ over 41 000 years. These change the circle of the pole by about a degree over the next ten thousand years, so we leave them out in this chapter.

## The pole stars of the past and the future

Where has the pole been, and where is it going? @fig:sky-pole-path shows the circle that the north celestial pole draws among the stars. Today the pole is near Polaris, and it is still coming closer. It passes nearest to Polaris about 2100, at a distance of $\qty{0.46}{°}$, @fig:sky-polaris-distance, and then moves away.

::: figure fig:sky-pole-path {fig=a1-01-pole-path width=1 interactive=sky-precession}
The path of the north celestial pole among the stars over one turn of the precession, a circle of radius $\qty{23.44}{°}$ about the pole of the ecliptic (cross), with the dates marked every 2000 years. The pole passes near Thuban in Draco about 2800 BCE, near Polaris about 2100 and near Vega about 14 000. The stars are drawn with the area of each dot growing with its brightness. The circle leaves out the slow change of the tilt, so the dates and the distances are good to about a degree.
:::

::: figure fig:sky-polaris-distance {fig=a1-01-polaris-distance width=0.9}
The angle between Polaris and the north celestial pole from 1000 to 3000, from the precession of Meeus [@meeus1998]. It was $\qty{6.2}{°}$ in the year 1000 and is $\qty{0.62}{°}$ in 2027. It is least, $\qty{0.46}{°}$, about 2100, and grows again to $\qty{2.3}{°}$ by 2500 and $\qty{5.0}{°}$ by 3000.
:::

The pole is not always near a bright star. When the pyramids of Giza were built, about 2600 BCE, the pole was near the faint star Thuban in Draco. Thuban was less than half a degree from the pole about 2800 BCE. In about 12 000 years the pole will be within about $\qty{5}{°}$ of Vega, the fifth brightest star of the night sky. For long stretches of the turn no bright star lies near the north pole. The south celestial pole today has no bright star near it at all. The nearest star that the eye can see is Polaris Australis, $\sigma$ Octantis, of magnitude 5.5, about $\qty{1.2}{°}$ from the pole.

## Coordinates with a date

The precession has a cost for every catalogue. The equinox V is the zero of right ascension, and the celestial equator is the zero of declination. Both move with the precession, so the right ascension and the declination of every star change slowly. A catalogue must therefore say for which date its frame holds, its epoch. The catalogues of today use the frame of the epoch J2000, the noon of 1 January 2000; a catalogue of 1950 used B1950. To find where a star is tonight, a program carries its position from the epoch to the date, as `skychart` does.

::: example ex:sky-polaris-drift (The drift of Polaris)
The precession changes the declination of a star by about $n\cos\alpha$ each year, where $n = \qty{20.04}{″}$ a year is the part of the precession along the meridians. Polaris is at $\alpha = \qty{37.95}{°}$ and $\delta = \qty{89.264}{°}$ for J2000. Its declination grows by $\qty{20.04}{″} \times \cos\qty{37.95}{°} = \qty{15.8}{″}$ a year. In the 27 years from 2000 to 2027,
$$ \delta = \qty{89.264}{°} + \frac{27 \times \qty{15.8}{″}}{\qty{3600}{″/°}} = \qty{89.264}{°} + \qty{0.119}{°} = \qty{89.383}{°} . $$
`skychart` gives $\qty{89.380}{°}$ for 1 January 2027. The small difference comes from the rough rate formula and from the aberration of light, which shifts every star by up to $\qty{20}{″}$ through the year. A star map of J2000 puts Polaris $\qty{0.12}{°}$ too far from the pole for tonight, a quarter of the width of the Moon.
:::

The precession also makes two kinds of year. The calendar follows the seasons, so it counts the tropical year, from one vernal equinox to the next: $\qty{365.2422}{d}$. The Earth goes once around the Sun relative to the stars in the sidereal year, $\qty{365.2564}{d}$. The equinox moves west to meet the Sun. So the tropical year is shorter by the time the Sun takes to cover $\qty{50.288}{″}$, about 20 minutes.

The precession is why the signs of the zodiac no longer match the constellations. The signs start at the vernal equinox, as they did when the Greeks drew them. Then the equinox was in Aries, but since then it has moved $\qty{30}{°}$ west into Pisces, and it reaches the border of Aquarius about 2600. The seasons stay in their months, because the calendar follows the equinoxes. It is the stars of each season that change. In 13 000 years the stars of the December nights will be up in the nights of June.

::: check chk:sky-moving-axis
1. Which is the north pole star in 2027, and is the pole moving toward it or away from it?
2. By how much does the right ascension of a star on the equator near the equinox V change in 100 years?
3. In 13 000 years, will the Sun at the June solstice be in Taurus, as it is now, or near the opposite side of the ecliptic?
:::

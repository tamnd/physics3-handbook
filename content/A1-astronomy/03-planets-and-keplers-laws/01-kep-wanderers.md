---
title: The wanderers
---

Five lights in the night sky do not keep their places among the stars. They are the planets bright enough to see without a telescope: Mercury, Venus, Mars, Jupiter and Saturn. How do they move? This section sorts them into two kinds by how they move relative to the Sun. Then it explains the loops of the opening and turns the time between two oppositions into the time of one orbit.

## The planets on the ecliptic

@fig:kep-evening is the sky of Hanoi at 19:00 on 22 January 2025, more than an hour after sunset. Four planets are up at once, and all four lie close to the dashed line. That line is the ecliptic, the path of the Sun among the stars (@sec:sky-sun-year). Why are they all near it? The orbits of the planets lie nearly in the plane of the orbit of the Earth, tilted to it by $\qty{7.0}{°}$ at most (Mercury). So the planets are never far from the ecliptic.

::: figure fig:kep-evening {fig=a1-03-evening width=0.8}
The sky of Hanoi at 19:00 (UTC+7) on 22 January 2025, as a dome seen from below. The zenith is at the centre and the horizon is the circle, with north at the top and east on the left. Venus and Saturn are low in the west-south-west, Jupiter high in the east near Aldebaran, and Mars in the east-north-east near Pollux. The dashed line is the ecliptic, and the Sun, $\qty{18.5}{°}$ below the horizon, is drawn outside the circle in its direction. The planets are from JPL Horizons [@horizons2026] and the stars from the Bright Star Catalogue [@hoffleit1991].
:::

From night to night the planets move along this band, most of the time to the east, as the Sun and the Moon do. Each goes around at its own pace: Mars takes about two years to go once around the sky, Jupiter twelve and Saturn thirty.

## Inner and outer planets

Mercury and Venus never stray far from the Sun: Venus at most $\qty{47}{°}$, Mercury at most $\qty{28}{°}$. They show after sunset or before sunrise, as an evening or a morning star, and never at midnight. Mars, Jupiter and Saturn can stand anywhere along the ecliptic, even opposite the Sun at midnight. Why the difference? With the Sun at the centre the answer is plain. Mercury and Venus are inner planets, with orbits inside the orbit of the Earth. The others are outer planets, with orbits outside it.

Each place of a planet relative to the Sun has a name, @fig:kep-configurations, and all the names rest on one angle. The angle at the Earth between the directions to the Sun and to a planet is the **elongation** of the planet. It is east when the planet is east of the Sun and follows it across the sky into the evening. It is west when the planet is in the morning sky. When the elongation is zero, the planet is at **conjunction** with the Sun, lost in its glare. An inner planet has two conjunctions: the inferior conjunction, between the Earth and the Sun, and the superior conjunction, behind the Sun. Between them it reaches its greatest eastern and western elongations. An outer planet can be at **opposition**, with the elongation $\qty{180}{°}$. Then the Earth is between it and the Sun, and the planet rises at sunset and is up all night. At quadrature the elongation of an outer planet is $\qty{90}{°}$.

::: figure fig:kep-configurations {fig=a1-03-configurations width=1}
The places of an inner and an outer planet relative to the Sun S and the Earth E, not to scale. The view is from above the north pole of the ecliptic. All the planets move anticlockwise. Seen from the Earth, looking toward the Sun, east is on the left. The inner planet is at inferior conjunction between the Earth and the Sun, and at superior conjunction behind the Sun. It is at its greatest elongations where the line of sight touches its orbit. The outer planet is at opposition behind the Earth, and at conjunction behind the Sun. It is at quadrature where the angle at the Earth between the Sun and the planet is $\qty{90}{°}$.
:::

## Retrograde loops

Most of the time a planet moves east among the stars, the way the Sun goes. Now and then it slows, stops, moves west for some weeks, stops again and goes on east, as Mars did in the opening. The westward part is **retrograde motion**, and the two places where the planet stands still are its stationary points. In 2024 and 2025 Mars stood still on 7 December and on 24 February. In the 79 days between, it moved $\qty{20.4}{°}$ west in right ascension, about $\qty{19}{°}$ along the ecliptic. The midpoint of the loop was the opposition of 16 January. Four days before it Mars passed closest to the Earth, $\qty{0.642}{au}$ away, which is why it shone so brightly. Every outer planet loops around its oppositions: Jupiter for four months, Saturn for four and a half. Venus and Mercury loop around their inferior conjunctions.

Why does a planet go backward? In Ptolemy's system the loops were real. Each planet rode on a small circle, the epicycle, whose centre went around the Earth on a large circle [@ptolemy1998]. Copernicus saw that the loops come from the motion of the Earth instead. @fig:kep-loop-geometry draws the orbits of the Earth and Mars from above, every 16 days for 128 days around the opposition. The Earth, on the inner orbit, moves at about $\qty{30}{km/s}$. Mars, then near the far end of its orbit, moves at about $\qty{23}{km/s}$. Far from opposition, the line of sight from the Earth to Mars turns anticlockwise, and Mars moves east on the sky. Near opposition the Earth overtakes Mars, and the line of sight swings back, clockwise, for some weeks. So Mars appears to move west against the far stars, though it never stops or turns on its orbit. A slower car that you pass on a road seems to move backward against the far hills in the same way.

::: figure fig:kep-loop-geometry {fig=a1-03-loop-geometry width=0.6 interactive=retrograde}
Why Mars loops. The orbits of the Earth and Mars from above, to scale, with their places every 16 days from 10 November 2024 to 18 March 2025. The line of sight from the Earth to Mars is drawn at each date. The Earth, moving faster on the inner orbit, overtakes Mars near place 5, the opposition. The band at the top shows the place of Mars on the sky at the same dates. East is on the left, and the latitude is stretched two times. From 3 to 8 Mars moves west. The positions come from JPL Horizons [@horizons2026].
:::

Why a loop, and not a path back over the same track? The orbit of Mars is tilted by $\qty{1.85}{°}$. So near opposition, when Mars is close, its path also moves north or south by a few degrees. It draws a loop, as in 2024 and 2025, or a zigzag, but the westward step comes every time.

## The synodic and the sidereal period

How long does a planet take to go around the Sun? The time to go once around, back to the same place among the stars as seen from the Sun, is its **sidereal period** $T_\mathrm{sid}$. From the Earth we cannot see that directly. What we see is the time from one opposition to the next, or from one conjunction to the next. Each time, the Sun, the Earth and the planet are back in one line. That time is the **synodic period** $T_\mathrm{syn}$ of the planet. The two periods are related as the two months of Chapter 2 are (@eq:ems-synodic), with the planet in place of the Moon.

::: derivation der:kep-synodic (The synodic period of a planet)
Take circular orbits, both run anticlockwise at a steady rate. As seen from the Sun, the Earth turns by $\qty{360}{°}/T_\mathrm{yr}$ a day. An outer planet turns by $\qty{360}{°}/T_\mathrm{sid}$ a day, less, because its period is longer. So the line from the Sun to the Earth gains on the line from the Sun to the planet by $\qty{360}{°}/T_\mathrm{yr} - \qty{360}{°}/T_\mathrm{sid}$ a day. From one opposition to the next the Earth gains one whole turn, $\qty{360}{°}$, in the time $T_\mathrm{syn}$, so $\qty{360}{°}/T_\mathrm{syn} = \qty{360}{°}/T_\mathrm{yr} - \qty{360}{°}/T_\mathrm{sid}$. Divided by $\qty{360}{°}$, this is the synodic period of an outer planet:
$$ \frac{1}{T_\mathrm{syn}} = \frac{1}{T_\mathrm{yr}} - \frac{1}{T_\mathrm{sid}} . $$ {#eq:kep-synodic-outer}
An inner planet turns faster than the Earth, and it is the planet that gains one turn from one inferior conjunction to the next. Its synodic period is
$$ \frac{1}{T_\mathrm{syn}} = \frac{1}{T_\mathrm{sid}} - \frac{1}{T_\mathrm{yr}} . $$ {#eq:kep-synodic-inner}
The second form is @eq:ems-synodic, where the Moon turns faster than the Sun moves around the sky. Both forms say that the rate at which the faster body gains on the slower is the difference of their rates.
:::

A planet with a period close to one year has a long synodic period, because the Earth gains on it slowly. A far planet hardly moves in a year, so the Earth comes back to it after a little more than a year. @fig:kep-synodic-curve draws @eq:kep-synodic-outer and @eq:kep-synodic-inner for all periods. Of the five planets, Mars has the longest synodic period, 780 days. Jupiter comes back to opposition every 399 days and Saturn every 378.

::: figure fig:kep-synodic-curve {fig=a1-03-synodic-curve width=0.8}
The synodic period of a planet against its sidereal period, both in years, by @eq:kep-synodic-outer and @eq:kep-synodic-inner. The sidereal period is on a logarithmic scale. Near the Earth's period of 1 year (dashed) the synodic period grows without end. A slow outer planet has a synodic period close to 1 year (dashed). A fast inner planet has one close to its sidereal period.
:::

::: example ex:kep-mars-period (The sidereal period of Mars)
Mars comes back to opposition after 780 days. Find its sidereal period.

Mars is an outer planet, and @eq:kep-synodic-outer gives
$$ \frac{1}{T_\mathrm{sid}} = \frac{1}{T_\mathrm{yr}} - \frac{1}{T_\mathrm{syn}} = \frac{1}{\qty{365.256}{d}} - \frac{1}{\qty{780}{d}} = \qty{0.00273781}{1/d} - \qty{0.00128205}{1/d} = \qty{0.00145576}{1/d} , $$
so $T_\mathrm{sid} = \qty{687}{d}$, or 1.881 years. The value from the orbit is $\qty{686.98}{d}$. A synodic period wrong by one day would move the answer by 0.8 days.
:::

The real time from one opposition to the next is not fixed, @fig:kep-opposition-gaps. The orbit of Mars is far from a circle, and Mars moves faster near the Sun, as Kepler's second law says (M1, @law:kepler-second). The twelve gaps between the thirteen oppositions from 2010 to 2035 run from 764 to 810 days. Their mean is 780.0 days, and it gives the sidereal period of 687 days. The gaps of Jupiter and Saturn change much less. For a far planet, though, @eq:kep-synodic-outer magnifies the errors. The synodic period of Jupiter is only 34 days more than a year. So an error of one day in it moves its sidereal period by more than 100 days. The periods of the far planets are better found from their slow motion among the stars over many years.

::: figure fig:kep-opposition-gaps {fig=a1-03-opposition-gaps width=1}
The time from one opposition to the next, against the year of the second, for the oppositions from 2010 to 2035, from JPL Horizons [@horizons2026]. (a) Mars: twelve gaps from 764 to 810 days about their mean, 780.0 days (dashed). (b) Jupiter, from 395 to 403 days about 399.1 days, and Saturn, from 377 to 379 days about 378.0 days.
:::

Now we can answer the Predict question. Mars came back to opposition on 20 February 2027, 765 days after 16 January 2025, not after 365 or 687 days. In that time the Earth went around twice and a little more, and Mars once and a little more.

::: simulation sim:kep-skychart (The planets for a date, a time and a place) {sim=skychart}
The program `sims/A1/skychart` of Chapter 1 also places the five planets from Mercury to Saturn. It places each planet and the Earth on their orbits from the mean elements of JPL [@standish2026], by Kepler's equation. Then it turns the direction from the Earth to the planet into a right ascension and a declination. Its tests check the planets against JPL Horizons [@horizons2026] (data set `horizons-sky`) at five instants of 2027. Mercury, Venus and Mars agree to $\qty{0.01}{°}$, Jupiter and Saturn to $\qty{0.08}{°}$. Run it for the evenings of a month around an opposition of Mars, and write down the right ascension of Mars each night. The loop of @fig:kep-opening comes out of the numbers.
:::

::: check chk:kep-wanderers
1. A planet is seen high in the south at midnight. Is it an inner or an outer planet, and where is it relative to the Sun and the Earth?
2. Venus is at its greatest eastern elongation. In which part of the sky is it at sunset, and does it set before or after the Sun?
3. Jupiter takes 11.86 years to go around the Sun. Find its synodic period in days.
4. In the drawing of @fig:kep-loop-geometry, which way does Mars move on its orbit while it moves west on the sky?
:::

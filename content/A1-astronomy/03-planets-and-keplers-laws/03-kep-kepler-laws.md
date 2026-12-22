---
title: Kepler's laws on the sky
---

Why were the circles of Copernicus not enough? They put Mars in the right place to within a few degrees. But Tycho Brahe measured Mars to 2 minutes of arc, and Kepler would not accept a model that missed his data by 8 minutes. After six years on the positions of Mars he found that the orbit is an ellipse with the Sun at one focus (M1, @xp:tycho-mars). Chapter 12 of M1 states the three laws that he drew from the data and derives them from Newton's law of gravitation. This section does not derive them again. Instead it reads them on the sky, first in the motion of the Sun through the year. Then come the periods of all the bodies that go around the Sun, and the orbits of the comets.

## The three laws, recalled

Kepler's laws, with their homes in M1:

1. Each planet moves on an ellipse with the Sun at one focus (M1, @law:kepler-first).
2. The line from the Sun to a planet sweeps out equal areas in equal times (M1, @law:kepler-second).
3. The square of the period is proportional to the cube of the semi-major axis, with the same constant for all the planets (M1, @law:kepler-third-circular). With Newton's gravitation the constant is $4\pi^2/G(M + m)$, @eq:kepler-third-law.

@fig:kepler-three-laws of M1 draws one picture for each law. Kepler found the first two laws in 1609 [@kepler1609] and the third in 1619 [@kepler1619], from the data only. Newton explained them in 1687. In M1, @lab:mars-orbit repeats Kepler's work on the positions of Mars from JPL Horizons. With a spreadsheet, a reader can find the ellipse in an evening.

If the orbits are ellipses, why did circles work so well? The orbits of the planets are nearly circles. The eccentricity $e$ of an ellipse is the distance from the centre to a focus divided by the semi-major axis $a$. It is 0.0167 for the Earth, 0.093 for Mars and 0.206 for Mercury, the largest among the planets. An ellipse with $e = 0.093$ drawn with a pencil looks like a circle: its short axis is shorter than its long one by $1 - \sqrt{1 - e^2} = 0.4$ percent. What shows is that the Sun is off the centre, by $ae$. The distance of the planet from the Sun runs from $a(1 - e)$ at the perihelion to $a(1 + e)$ at the aphelion. The perihelion is the point nearest the Sun, and the aphelion the point farthest away. This is why the circles of @sec:kep-copernicus-scale were good to a few percent. The scatter of @fig:kep-quadrature-times and @fig:kep-mercury-elongations is the size of $e$.

## The second law in the sky

Can we see the second law without a telescope? Yes, in the motion of the Sun. The Earth is nearest the Sun in early January and farthest in early July. By the second law it moves faster near the Sun. So the Sun, seen from the Earth, moves faster along the ecliptic in January than in July (@fig:kep-sun-speed).

::: figure fig:kep-sun-speed {fig=a1-03-sun-speed width=1}
How far the Sun moves along the ecliptic each day through 2025. The motion is fastest at the start of January, when the Earth is at its perihelion. It is slowest at the start of July, at the aphelion. The dashed line is the mean, $\qty{360}{°}$ in a year. The shaded part of the year, from the March equinox to the September equinox, is the longer one.
:::

How large is the effect? Take a small time $\mathrm{d}t$. The line from the Sun to the Earth turns by the small angle $\mathrm{d}\lambda$ and sweeps a thin triangle of area $\tfrac12 r^2\,\mathrm{d}\lambda$. Here $r$ is the distance from the Sun. The second law says that this area is the same for each day, so the daily angle goes as $1/r^2$. The ratio of the fastest to the slowest daily motion is then
$$ \frac{(1 + e)^2}{(1 - e)^2} = \left(\frac{1.0167}{0.9833}\right)^2 = 1.069 . $$
The Sun moves $\qty{1.019}{°}$ on 3 January 2025 and $\qty{0.953}{°}$ on 5 July 2025, and $1.019/0.953 = 1.069$. The orbit of the Earth is a circle to 1.4 parts in $10^4$. Yet the Sun sits off its centre, and this changes the speed of the Sun on the sky by 7 percent.

The seasons show it too. The Sun crosses the equator northward at the March equinox and southward at the September equinox, half a turn of the ecliptic later. In 2025 the first half of the turn, through the northern summer, took 186.4 days, and the second half took 178.8 days. The Earth is far from the Sun in the northern summer, moves more slowly, and needs a week more for the same half turn. Hipparchus knew of the unequal seasons in the second century BC. He explained them with a circle whose centre was off the Earth. To first order, this is the same idea as an ellipse with a small $e$.

## The third law for the whole Solar System

Does the third law hold beyond the planets? For a body much lighter than the Sun, $m \ll M_\odot$, @eq:kepler-third-law gives $T^2 = 4\pi^2 a^3/(GM_\odot)$. Write it for the Earth, with $T = \qty{1}{yr}$ and $a = \qty{1}{au}$, and divide. The constant drops out:
$$ \frac{T}{\qty{1}{yr}} = \left(\frac{a}{\qty{1}{au}}\right)^{3/2} . $$ {#eq:kep-third-years}
In years and astronomical units the third law needs no constants at all. It holds for every body that goes around the Sun, not only for the planets that Kepler knew. @fig:kep-third-law shows it for the eight planets, the dwarf planets Ceres, Pluto and Eris, comet Halley and the far body Sedna. Their semi-major axes run over a factor of 1400, and their periods over a factor of 50 000. On logarithmic axes the law is a straight line with the slope $3/2$ (math3:S18).

::: figure fig:kep-third-law {fig=a1-03-third-law width=1 interactive=third-law}
The period against the semi-major axis, on logarithmic scales, for the eight planets, three dwarf planets, comet 1P/Halley and Sedna. The line is @eq:kep-third-years, with the slope $3/2$. The planets are from the mean orbits of J2000 [@standish2026], the other bodies from the JPL Small-Body Database [@sbdb2026kep; @sbdb2026]. For the small bodies the database gives the period of the present orbit, so their points test the units, not the law. M1 tests the law on the planets, with residuals of a few parts in $10^4$ (M1, @fig:t2-a3-planets).
:::

::: example ex:kep-period-40au (A body at 40 au)
A body goes around the Sun on an orbit with the semi-major axis $\qty{40}{au}$. Find its period.

By @eq:kep-third-years, $T = 40^{3/2}\ \mathrm{yr} = 40 \times \sqrt{40}\ \mathrm{yr} = \qty{253}{yr}$. Pluto, with $a = \qty{39.59}{au}$, goes around in 249.1 years. It was found in 1930 and has not yet gone once around the Sun since.
:::

## Comets

What about orbits far from circles? The first law allows any $e$ below 1. The planets have small ones, and the comets have large ones. Comet 1P/Halley has $a = \qty{17.93}{au}$ and $e = 0.968$ [@sbdb2026]. Its perihelion is at $q = a(1 - e) = \qty{0.575}{au}$, inside the orbit of Venus, and its aphelion at $Q = a(1 + e) = \qty{35.28}{au}$, beyond the orbit of Neptune (M1, @fig:halley). Its period by @eq:kep-third-years is $17.93^{3/2} = 75.9$ years. Halley saw the comet of 1682 and found that the comets of 1531 and 1607 had nearly the same orbit. He took them as one comet and predicted its return for 1758, and it came back at the end of that year. It was last near the Sun in 1986 and will come back in 2061. The time between returns changes by a year or two from one turn to the next, because Jupiter and Saturn pull on the comet.

By the second law a comet races through its perihelion and creeps at its aphelion. How fast does it go? The speed at a distance $r$ from the Sun comes from the energy of the orbit, the vis-viva equation of M1, @eq:vis-viva: $v^2 = GM_\odot(2/r - 1/a)$.

::: example ex:kep-halley-speed (How fast is comet Halley?)
Find the speed of comet Halley at its perihelion and at its aphelion. Take $GM_\odot = \qty{1.327e20}{m^3/s^2}$, $\qty{1}{au} = \qty{1.496e11}{m}$, $a = \qty{17.93}{au}$, $q = \qty{0.575}{au}$ and $Q = \qty{35.28}{au}$.

At the perihelion $r = q = \qty{8.602e10}{m}$ and $a = \qty{2.682e12}{m}$, so
$$ \begin{aligned} v_q &= \sqrt{GM_\odot\left(\frac{2}{q} - \frac{1}{a}\right)} \\ &= \sqrt{\qty{1.327e20}{m^3/s^2} \times (\qty{2.325e-11}{1/m} - \qty{3.728e-13}{1/m})} = \qty{55.1}{km/s} . \end{aligned} $$
At the aphelion $r = Q = \qty{5.278e12}{m}$, $2/Q = \qty{3.789e-13}{1/m}$, and the two terms nearly cancel: $v_Q = \qty{0.90}{km/s}$. The ratio $v_q/v_Q = 61$ is the ratio $Q/q$, as the second law demands at the two ends of the long axis. There the velocity is at right angles to the line from the Sun. The Earth moves at $\qty{29.8}{km/s}$, so near the Sun the comet moves almost twice as fast as the Earth.
:::

::: check chk:kep-kepler-laws
1. Which law tells you that the Sun moves faster along the ecliptic in January than in July?
2. A body has the period 8 years. What is the semi-major axis of its orbit?
3. An orbit has $a = \qty{3.0}{au}$ and $e = 0.50$. Find the least and the largest distance from the Sun.
4. Why do the points of the small bodies in @fig:kep-third-law not test the third law?
:::

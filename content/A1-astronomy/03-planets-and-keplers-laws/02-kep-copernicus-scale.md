---
title: The scale of Copernicus
---

How far away is a planet? With the Earth at the centre, nothing fixed the answer. A loop could be drawn on a small circle near the Earth or on a large one far away. Both gave the same angles on the sky. With the Sun at the centre, the orbit of the Earth becomes a measuring rod. Each planet is seen from a moving Earth, and the angles at which it is seen fix the size of its orbit. That size comes in units of the orbit of the Earth. This section finds the orbits of the inner planets from their greatest elongations. It finds those of the outer planets from the time between opposition and quadrature. In this section the orbits are circles, and the radius of the orbit of the Earth is $a_\oplus = \qty{1}{au}$, the astronomical unit.

## The greatest elongation of an inner planet

How far from the Sun can an inner planet get? @fig:kep-venus-elongation follows Venus and Mercury from the middle of 2024 to the end of 2027. Venus swings slowly from the evening sky to the morning sky and back, once in each synodic period of 584 days. It never gets more than $\qty{47.2}{°}$ from the Sun. Mercury swings about three times a year and stays within $\qty{28}{°}$.

::: figure fig:kep-venus-elongation {fig=a1-03-venus-elongation width=1}
How far Venus and Mercury get east and west of the Sun, from July 2024 to December 2027. The curves show the difference $\Delta\lambda$ of the ecliptic longitudes of the planet and the Sun. It is positive in the evening sky and negative in the morning sky. The greatest elongations of Venus are marked with their values. The positions come from JPL Horizons [@horizons2026].
:::

The elongation of an inner planet is largest when the line of sight from the Earth touches the orbit of the planet, @fig:kep-elongation-geometry. A line that touches a circle is at right angles to the radius at the point of contact (math3:S16). So the angle at the planet in the triangle of the Sun, the planet and the Earth is a right angle.

::: figure fig:kep-elongation-geometry {fig=a1-03-elongation-geometry width=0.8 interactive=elongation}
The greatest elongation of Venus, to scale. At the greatest eastern elongation the line of sight from the Earth touches the orbit of Venus. The triangle of the Sun, Venus and the Earth then has a right angle at Venus. Its hypotenuse is the distance $\qty{1}{au}$ from the Earth to the Sun. The side opposite the angle $\varepsilon_\mathrm{max}$ is the radius $a$ of the orbit of Venus. The dashed line touches the orbit at the greatest western elongation.
:::

::: derivation der:kep-inner-radius (The radius of the orbit of an inner planet)
Let the orbits be circles about the Sun, of radius $a$ for the planet and $a_\oplus$ for the Earth. At the greatest elongation $\varepsilon_\mathrm{max}$ the line of sight from the Earth is tangent to the orbit of the planet. So the angle at the planet is $\qty{90}{°}$. In the right triangle the hypotenuse is the line from the Earth to the Sun, of length $a_\oplus$. The side opposite the angle $\varepsilon_\mathrm{max}$ at the Earth is the line from the Sun to the planet, of length $a$. So $\sin\varepsilon_\mathrm{max} = a/a_\oplus$, and
$$ a = a_\oplus \sin\varepsilon_\mathrm{max} . $$ {#eq:kep-inner-radius}
The sine is less than 1, so an inner planet is always nearer the Sun than the Earth is. Its greatest elongation is less than $\qty{90}{°}$. Only an inner planet has a greatest elongation: the line of sight cannot touch an orbit that surrounds the Earth.
:::

::: example ex:kep-venus-distance (How far is Venus from the Sun?)
The greatest elongation of Venus is about $\qty{46}{°}$. Find the radius of its orbit.

By @eq:kep-inner-radius, $a = \qty{1}{au} \times \sin\qty{46}{°} = \qty{0.72}{au}$. Venus is about three quarters as far from the Sun as the Earth is. The four greatest elongations of @fig:kep-venus-elongation, $\qty{47.2}{°}$, $\qty{45.9}{°}$, $\qty{45.9}{°}$ and $\qty{47.0}{°}$, give $\qty{0.734}{au}$, $\qty{0.718}{au}$, $\qty{0.718}{au}$ and $\qty{0.731}{au}$. The 32 greatest elongations from 2010 to 2035 give a mean of 0.7233, and the radius of the orbit of Venus is $\qty{0.7233}{au}$ [@standish2026].
:::

Why do the four values differ by 2 percent? The two large ones fall in January, when the Earth is nearest the Sun, $\qty{0.983}{au}$ away. Then Venus looks a little farther from the Sun. The orbit of Venus is nearly a circle, and the orbit of the Earth a little less so. For Mercury the effect is large, @fig:kep-mercury-elongations. Its 164 greatest elongations from 2010 to 2035 run from $\qty{17.9}{°}$ to $\qty{27.8}{°}$. Mercury itself is $\qty{0.307}{au}$ from the Sun at the nearest point of its orbit and $\qty{0.467}{au}$ at the farthest. Each greatest elongation measures the distance of Mercury on that day. The mean of the sines, 0.381, is close to the mean radius of its orbit, $\qty{0.387}{au}$. One planet with two different distances on two different days gives the first sign that its orbit is not a circle about the Sun.

::: figure fig:kep-mercury-elongations {fig=a1-03-mercury-elongations width=1}
The 164 greatest elongations of Mercury from 2010 to 2035, from JPL Horizons [@horizons2026]: east (evening sky) filled, west (morning sky) hollow. They lie between $\qty{17.9}{°}$ and $\qty{27.8}{°}$ (dashed). These are the values of @eq:kep-inner-radius for Mercury at its least distance from the Sun, $\qty{0.307}{au}$, and at its largest, $\qty{0.467}{au}$.
:::

## An outer planet, from opposition to quadrature

What can we use for an outer planet? It has no greatest elongation, but it has a moment when the angle at the Earth is a right angle. That moment is quadrature, when the elongation is $\qty{90}{°}$. Then the planet stands on the meridian at sunset (eastern quadrature) or at sunrise (western quadrature). Start at an opposition, when the Sun, the Earth and the planet are in a line. Then count the days $\Delta t$ to the next eastern quadrature, @fig:kep-quadrature.

::: figure fig:kep-quadrature {fig=a1-03-quadrature width=0.6}
The radius of the orbit of an outer planet, to scale for Mars. At opposition, at the top, the Sun, the Earth and Mars are in a line. The Earth moves faster, and 106 days later the angle at the Earth between the Sun and Mars is a right angle. Mars is then at eastern quadrature. Meanwhile the line from the Sun to the Earth has gained the angle $\theta$ on the line from the Sun to Mars, and $\cos\theta = \qty{1}{au}/a$.
:::

::: derivation der:kep-outer-radius (The radius of the orbit of an outer planet)
Let the orbits be circles about the Sun, of radius $a_\oplus$ for the Earth and $a$ for the planet. At opposition the lines from the Sun to the Earth and to the planet point the same way. By @der:kep-synodic, the line to the Earth gains one turn on the line to the planet in the synodic period $T_\mathrm{syn}$, at a steady rate. So after the time $\Delta t$ the angle between the two lines, at the Sun, is
$$ \theta = \qty{360}{°} \times \frac{\Delta t}{T_\mathrm{syn}} . $$ {#eq:kep-quadrature-angle}
At quadrature the angle at the Earth between the Sun and the planet is $\qty{90}{°}$. In this right triangle the hypotenuse is the line from the Sun to the planet, of length $a$. The side next to the angle $\theta$ is the line from the Sun to the Earth, of length $a_\oplus$. So
$$ \cos\theta = \frac{a_\oplus}{a} , \qquad a = \frac{a_\oplus}{\cos\theta} . $$ {#eq:kep-outer-radius}
The cosine is less than 1, so $a > a_\oplus$, as it must be for an outer planet.
:::

::: example ex:kep-mars-distance (How far is Mars from the Sun?)
Mars comes to eastern quadrature about 106 days after an opposition, and its synodic period is 780 days. Find the radius of its orbit.

By @eq:kep-quadrature-angle, $\theta = \qty{360}{°} \times 106/780 = \qty{48.9}{°}$. By @eq:kep-outer-radius, $a = \qty{1}{au}/\cos\qty{48.9}{°} = \qty{1}{au}/0.657 = \qty{1.52}{au}$. The radius of the orbit of Mars is $\qty{1.524}{au}$ [@standish2026].
:::

The 106 days of the example are a mean, and a single cycle can mislead, @fig:kep-quadrature-times. Mars was at opposition on 16 January 2025 and at eastern quadrature on 21 April, only 95 days later, which gives $\qty{1.39}{au}$. The other cycles from 2010 to 2035 give anything from $\qty{1.35}{au}$ to $\qty{2.13}{au}$. Why so wide a spread? The orbit of Mars is far from a circle: its distance from the Sun runs from $\qty{1.38}{au}$ to $\qty{1.67}{au}$, and it moves fastest when nearest. The mean of all 24 times, 106.16 days, gives $\qty{1.524}{au}$. For Jupiter the mean time, 87.5 days, gives $\theta = \qty{78.95}{°}$ and $a = \qty{5.22}{au}$, against $\qty{5.20}{au}$. For a far planet $\theta$ comes close to $\qty{90}{°}$, where the cosine is small and changes fast. So a small error in $\Delta t$ gives a large error in $a$: @exr:kep-saturn-quadrature tries Saturn.

::: figure fig:kep-quadrature-times {fig=a1-03-quadrature-times width=0.8}
The radius of the orbit of Mars from single cycles, by @eq:kep-outer-radius, for the oppositions from 2010 to 2035. Filled marks use the time from opposition to the next eastern quadrature, and hollow ones the time from the last western quadrature to opposition. The single values run from $\qty{1.35}{au}$ to $\qty{2.13}{au}$; the mean of all the times gives $\qty{1.524}{au}$ (dashed). The dates come from JPL Horizons [@horizons2026].
:::

## The table of Copernicus

How did Copernicus himself find the sizes? He did not time quadratures in this way. He took the circles of Ptolemy's models of the planets, from many centuries of observations. In each model, he saw, one circle is the orbit of the Earth seen from the planet. It is the large circle for Mercury and Venus, and the small one for Mars, Jupiter and Saturn. The ratio of the two circles is then the ratio of the two orbits [@copernicus1543; @goldstein2002]. The geometry is the geometry of this section, and the table gives the numbers he found against the values of today [@standish2026].

| Planet | Period, Copernicus | Sidereal period, today | Radius, Copernicus (au) | Radius, today (au) |
| --- | --- | --- | --- | --- |
| Mercury | 80 days | 88.0 days | 0.376 | 0.387 |
| Venus | 9 months | 224.7 days | 0.719 | 0.723 |
| Earth | 1 year | 365.26 days | 1 | 1 |
| Mars | 2 years | 1.88 years | 1.520 | 1.524 |
| Jupiter | 12 years | 11.86 years | 5.219 | 5.203 |
| Saturn | 30 years | 29.46 years | 9.174 | 9.537 |

The distances are good to 1 percent for all but Mercury and Saturn. The table also shows what Copernicus valued most in his system. The order of the planets by distance from the Sun is their order by period, from Mercury, fastest and nearest, to Saturn, slowest and farthest. In the system of Ptolemy nothing tied the period of a planet to its distance. Copernicus saw the order but found no rule that joins the two numbers. Kepler found it: the square of the period in years is the cube of the radius in astronomical units. For Mars, $1.881^2 = 3.54$ and $1.524^3 = 3.54$ (M1, @law:kepler-third-circular).

Kepler wanted more than a mean radius. The scatter of @fig:kep-quadrature-times and the band of @fig:kep-mercury-elongations show why: a circle about the Sun does not fit one planet on every date. Kepler took the observations of Mars by Tycho Brahe in pairs one Martian year apart. In each pair Mars was at the same point of its orbit, and the Earth at two points of its own. Triangles of the same kind as in this section then gave him the distance of Mars from the Sun at many points. The points lay on an ellipse (M1, @xp:tycho-mars).

::: check chk:kep-copernicus-scale
1. Seen from the Earth, a planet never gets more than $\qty{30}{°}$ from the Sun. How far is it from the Sun?
2. Why does @eq:kep-inner-radius not work for Mars?
3. An outer planet with the synodic period of 400 days reaches eastern quadrature 90 days after opposition. Find the radius of its orbit.
4. One greatest elongation of Mercury is $\qty{18}{°}$ and another is $\qty{27}{°}$. What does each one tell you?
:::

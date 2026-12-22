---
title: Kepler's laws
---

Follow Mars from night to night against the stars. For months it drifts to the east. Then it stops, moves back for some weeks, stops again and goes on to the east. For two thousand years astronomers explained such paths with circles, and with circles on circles. Kepler tried circles too. He spent six years on the positions of Mars that [Tycho Brahe]{.idx key="Brahe, Tycho"} had measured with the naked eye, to about 2 minutes of arc. No circle fitted them. An ellipse with the Sun at one focus did [@kepler1609]. The path of a body that moves around another body under gravity is its **orbit**. From these data and those of the other planets Kepler drew three rules for orbits, which we now call **Kepler's laws**. In this section they are laws of the data and nothing more. The rest of the chapter derives them from Newton's laws.

## The three laws {#sec:three-laws}

::: law law:kepler-first (Kepler's first law) {evidence=xp:tycho-mars lean="none: an empirical law; the derivation der:kepler-first-law carries the Lean tie"}
Each planet moves on an ellipse with the Sun at one focus.
:::

::: law law:kepler-second (Kepler's second law) {evidence=xp:tycho-mars lean="none: an empirical law; the derivation der:kepler-second-law carries the Lean tie"}
The line from the Sun to a planet sweeps out equal areas in equal times.
:::

::: law law:kepler-third-circular (Kepler's third law, circular orbits) {evidence=xp:planet-periods lean="none: an empirical law; the derivations der:circular-orbit and der:kepler-third-law carry the Lean ties"}
A body on a circular orbit of radius $r$ around a body of mass $M$ has the period $T$ with
$$ T^2 = \frac{4\pi^2 r^3}{GM}. $$ {#eq:kepler-third-circular}
For an elliptical orbit, the semi-major axis $a$ takes the place of $r$.
:::

Kepler wrote the third law in 1619 as a proportion [@kepler1619]. The square of the period of a planet is proportional to the cube of the size of its orbit, with the same constant for all the planets. Newton's gravitation gives the constant. For a circular orbit you can find it as in Chapter 11. Gravity, of size $GMm/r^2$, supplies the centripetal force $m(2\pi/T)^2 r$, and $m$ cancels. @fig:kepler-three-laws shows one picture for each law.

::: figure fig:kepler-three-laws {fig=m1-12-kepler-three-laws width=1.0 alt="Three panels. Left: an ellipse with the Sun at one focus, away from the centre; the other focus is empty. Middle: the same ellipse with two shaded slices from the Sun, a short wide one and a long thin one, swept in the same time and with the same area. Right: a graph of the period squared against the semi-major axis cubed for Mercury, Venus, the Earth and Mars; the four points lie on a straight line through the origin."}
Kepler's three laws. (a) An orbit is an ellipse with the Sun at one focus $S$; the other focus $F'$ is empty, and $C$ is the centre. (b) The two shaded sectors are swept in the same time and have the same area. (c) $T^2$ in years squared against $a^3$ in astronomical units cubed for Mercury, Venus, the Earth and Mars: the points lie on one line through the origin.
:::

The evidence for the laws comes from two kinds of data: the positions of one planet over many years, and the periods and sizes of the orbits of all the planets.

::: experiment xp:tycho-mars (The positions of Mars)
From 1580 to 1600 Tycho Brahe measured the direction of Mars on many nights, with quadrants and sextants of his own design, to about 2 minutes of arc. Kepler used pairs of nights one Martian year apart: Mars is then at the same point of its orbit, and the Earth is at two different points of its own. From such pairs he found the orbit of the Earth first, and then the distance of Mars from the Sun at many points of its orbit. A circle with the Sun off its centre missed some of the observed directions by 8 minutes of arc, four times the error of the data. An ellipse with the Sun at one focus fitted them, and the line from the Sun to Mars swept equal areas in equal times [@kepler1609]. Today JPL Horizons gives the position of Mars to within a few kilometres [@park2021; @horizons2026], and @fig:opening-mars-ellipse draws it.
:::

::: experiment xp:planet-periods (The periods and the sizes of the planetary orbits)
For each of the eight planets, $a$ and $T$ are averages over many orbits, measured from the positions that JPL Horizons gives [@park2021; @horizons2026]. $T$ is the time the planet takes to come back to the same direction from the Sun, and $a$ is half the sum of its least and its largest distance in each orbit. In astronomical units and the Earth's year the ratio $T^2/a^3$ is 1 for the four inner planets to 2 parts in $10^5$, and between 0.9983 and 0.9994 for the four giant planets. @fig:t2-a3-planets plots the data.
:::

## The shape of an ellipse {#sec:ellipse}

An [ellipse]{.idx} is the set of points whose distances to two fixed points, the [foci]{.idx key="focus"}, add up to the same length $2a$. You can draw one yourself. Put two pins in a board and tie the ends of a slack string to them. Then move a pencil that keeps the string tight. The longest diameter, through the two foci, is the major axis, of length $2a$. Half of it, $a$, is the **semi-major axis**. Half of the shortest diameter is the [semi-minor axis]{.idx} $b$. Each focus is at the distance $c$ from the centre, and the ratio
<!-- phb:allow U003 c is the distance from the centre to a focus here, not the speed of light -->
$$ e = \frac{c}{a} $$ {#eq:eccentricity-def}
is the **eccentricity**. A circle has $e = 0$, and a long, thin ellipse has $e$ close to 1. @fig:ellipse-geometry names the parts.

::: figure fig:ellipse-geometry {fig=m1-12-ellipse-geometry width=0.8 alt="An ellipse with its long axis across. The focus F is to the right of the centre C and the other focus F' to the left. Braces and dashed lines mark the semi-major axis a, the semi-minor axis b, the distance a e from C to F, the nearest distance r_p and the farthest distance r_a, and the half-width p straight above F. A line r from F to a point on the ellipse makes the angle theta with the axis."}
The parts of an elliptical orbit, here with $e = 0.6$. The attracting body is at the focus $F$, and $F'$ is the empty focus. $C$ is the centre, $a$ the semi-major axis, $b$ the semi-minor axis, and $ae$ the distance from the centre to a focus. The nearest point is at $r_p = a(1 - e)$ from $F$ and the farthest at $r_a = a(1 + e)$. The semi-latus rectum $p$ is the distance from $F$ to the orbit at right angles to the major axis. A point of the orbit is at the distance $r$ and the angle $\theta$ from $F$.
:::

The point of the orbit nearest the focus is the [periapsis]{.idx}, at the distance $r_p = a - c = a(1 - e)$. The farthest point is the [apoapsis]{.idx}, at $r_a = a(1 + e)$. For an orbit around the Sun they are the [perihelion]{.idx} and the [aphelion]{.idx}. At the end of the minor axis, the distances to the two foci are equal, so each one is $a$, and Pythagoras gives $b^2 + c^2 = a^2$ (@fig:ellipse-string):
$$ b = a\sqrt{1 - e^2}. $$ {#eq:semi-minor-axis}

::: figure fig:ellipse-string {fig=m1-12-ellipse-string width=1.0 alt="Two panels with the same ellipse and its two foci F and F'. Left: a string goes from F' to a point Q of the ellipse and on to F; the two parts r' and r add up to 2a. Right: at the top end B of the minor axis the two parts of the string are equal, each of length a; with the centre C they make a right triangle with the sides b, c and a, so b squared plus c squared is a squared."}
An ellipse drawn with a string and two pins, here with $e = 0.6$. (a) A string of length $2a$ has its ends at the pins $F'$ and $F$, and a pencil at $Q$ keeps it tight. The two parts $r'$ and $r$ of the string add up to $2a$ at each point of the ellipse. (b) At the end $B$ of the minor axis the two parts are equal, so each one is $a$. The centre $C$, the focus $F$ and $B$ make a right triangle with the sides $c = ae$, $b$ and $a$. So $b^2 + c^2 = a^2$.
:::

For orbits we measure from the focus, not from the centre. Put the attracting body at the origin, and measure the angle $\theta$ from the direction of the periapsis. Then the ellipse is
$$ r = \frac{p}{1 + e\cos\theta}, \qquad p = a(1 - e^2). $$ {#eq:ellipse-polar}
At $\theta = 0$ this gives $r_p = p/(1 + e)$, at $\theta = \pi$ it gives $r_a = p/(1 - e)$, and at $\theta = \pm\pi/2$ it gives $r = p$. math3:S24, Chapters 5 and 7, derives @eq:ellipse-polar from the definition with two foci. In Section 12.4 the same equation comes out of Newton's second law.

How hard was it to see that the orbit of Mars is not a circle? For the orbit on 1 January 2025, Horizons gives $r_p = 1.381\,37\ \mathrm{au}$ and $r_a = 1.666\,10\ \mathrm{au}$. So $a = (r_p + r_a)/2 = 1.5237\ \mathrm{au}$ and $e = (r_a - r_p)/(r_a + r_p) = 0.0934$. The ellipse is flattened by $1 - b/a = 1 - \sqrt{1 - e^2} = 0.0044$, less than half a percent, which the eye cannot see in @fig:opening-mars-ellipse. But the Sun is off the centre by $ae = 0.142\ \mathrm{au}$, 9 percent of $a$. For a small $e$ the offset of the focus is of first order in $e$ and the flattening is only of second order. This is why a circle with the Sun moved off its centre came so close to Tycho's data, and why it still missed by 8 minutes of arc. @fig:focus-offset plots the offset and the flattening against $e$.

::: figure fig:focus-offset {fig=m1-12-focus-offset width=1.0 alt="Two graphs against the eccentricity e. Two curves: c over a, the offset of the focus, a straight line equal to e; and 1 minus b over a, the flattening, which stays well below the line and rises steeply only near e = 1. Left: linear scales from 0 to 1. Right: logarithmic scales, where the offset is a line of slope 1 and the flattening is close to a line of slope 2 for small e. A dashed line marks Mars at e = 0.0934: offset 0.0934, flattening 0.0044."}
The offset of the focus and the flattening of an ellipse against its eccentricity $e$. The focus is off the centre by $c/a = e$. The ellipse is flattened by $1 - b/a = 1 - \sqrt{1 - e^2}$, which is close to $e^2/2$ for small $e$. (a) On linear scales the flattening stays well below the offset, and it rises steeply only near $e = 1$. (b) On logarithmic scales the offset is a line of slope 1, and for small $e$ the flattening is close to a line of slope 2. The dashed line is Mars, with $e = 0.0934$: the offset is 0.0934 and the flattening is 0.0044.
:::

## The third law in the data {#sec:third-law-data}

The planets span a factor of 78 in $a$ and of 680 in $T$. To see a power law over such a range, plot $\log T$ against $\log a$. If $T^2 = K a^3$, then $\log T = \tfrac32 \log a + \tfrac12 \log K$, a straight line with the slope $3/2$. @fig:t2-a3-planets (a) shows the eight planets on such a line.

::: figure fig:t2-a3-planets {fig=m1-12-t2-a3-planets width=1.0 alt="Two graphs against the logarithm of the semi-major axis. Left: the logarithm of the period; the eight planets lie on a straight line of slope three halves. Right: the small departure of a cubed over T squared from the value for the Sun with no planet mass, in thousandths, with error bars. The four inner planets sit on zero. The four giant planets sit about one half to two thousandths above zero. Saturn, Uranus and Neptune sit near hollow marks that give the mass of the planet and of the planets inside its orbit, as a fraction of the mass of the Sun. Jupiter sits below its mark."}
Kepler's third law for the eight planets, from the positions of JPL Horizons [@park2021; @horizons2026]. (a) The period against the semi-major axis on logarithmic scales; the dashed line has the slope 3/2. (b) What is left over: the quantity $4\pi^2a^3/(T^2 \cdot GM_\odot) - 1$, in thousandths. The error bars are one standard error of the mean over the span of the data. The inner planets sit on zero. The giant planets sit 0.6 to 1.7 thousandths above zero. Each hollow mark gives the mass of the planet and of the planets inside its orbit, as a fraction of the mass of the Sun. Saturn, Uranus and Neptune sit near their hollow marks, and Jupiter sits below its mark.
:::

A line fitted to the points has the slope 1.4998. Panel (b) looks closer. For each planet it computes $4\pi^2 a^3/T^2$, which @eq:kepler-third-circular says is $GM$ of the Sun, and divides it by the value $GM_\odot = \const{GM_sun}$ of the IAU [@prsa2016]. For Mercury to Mars the ratio is 1 to within $2 \times 10^{-5}$. For Jupiter it is $1 + (0.60 \pm 0.06) \times 10^{-3}$, ten standard errors from 1. So the third law holds for all the planets to two parts in a thousand. But for the giants it fails by a small amount that the data can see. Section 12.5 finds the cause. Jupiter has about one thousandth of the mass of the Sun, and the law with only $M$ leaves this mass out. The masses of Jupiter and of the four inner planets predict 0.96 thousandths, and the data give 0.60. At this level the pull of the other planets, which the law also leaves out, matters too.

::: example ex:mars-period (The period of Mars from its orbit)
The Earth has $a_\oplus = 1.000\,00\ \mathrm{au}$ and $T_\oplus = 365.256\ \mathrm{d}$. Mars has $a = 1.523\,69\ \mathrm{au}$. Find the period of Mars from the third law, and compare it with the measured 686.98 d.

The third law has the same constant for both planets, so $T^2/a^3$ is the same and
$$ T = T_\oplus \left( \frac{a}{a_\oplus} \right)^{3/2}. $$
The ratio of the axes is 1.523 69, and $1.523\,69^{3/2} = 1.880\,81$. So $T = 365.256\ \mathrm{d} \times 1.880\,81 = 686.98\ \mathrm{d}$.

The prediction agrees with the measured period to 0.01 d. You needed neither $GM_\odot$ nor $G$: in the form of a ratio the law asks only for the Earth's orbit. This is how Kepler could use it in 1619, long before anyone knew $G$.
:::

The same law works for the moons of a planet, with the mass of the planet as $M$. Take the Moon on a circle of radius $r = 3.844 \times 10^8\ \mathrm{m}$ around the Earth, with $GM_\oplus = \const{GM_E}$ [@prsa2016]. @eq:kepler-third-circular gives
$$ T = 2\pi \sqrt{\frac{r^3}{GM_\oplus}}, $$
which is $2.372 \times 10^6\ \mathrm{s} = 27.45\ \mathrm{d}$. The measured period of the Moon relative to the stars is 27.32 d. The gap of 0.5 percent is not an error of the data. It comes from the Moon's own mass, which is 1.2 percent of the Earth's. @eq:kepler-third-circular treats the Earth as fixed, but the Earth and the Moon both move around their common centre of mass. Section 12.5 puts the mass of the Moon in and gets 27.3 d.

::: check chk:keplers-laws
1. An orbit has $r_p = 7000\ \mathrm{km}$ and $r_a = 13\,000\ \mathrm{km}$. Find $a$, $e$, $b$ and $p$.
2. Comet Halley has $a = 17.9\ \mathrm{au}$. Find its period in years from the third law.
3. A planet of another star has $T^2/a^3$ four times that of the Earth, in years and astronomical units. What is the mass of its star, in solar masses?
4. Why could a circle with the Sun off its centre fit Tycho's positions of Mars to 8 minutes of arc, but not to 2?
:::

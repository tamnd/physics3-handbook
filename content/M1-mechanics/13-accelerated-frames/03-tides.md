---
title: Tides
---

Stay at the sea for a whole day, and on most coasts the water climbs the beach twice and goes back twice. You may guess that the Moon pulls the water toward itself, but then there would be one high water a day, not two. The answer begins with the whole Earth, which falls freely toward the Moon. More exactly, the Earth and the Moon both move around their common centre of mass (Chapter 7). The centre of the Earth has the acceleration $GM/d^2$ toward the Moon. Here $M$ is the mass of the Moon and $d$ its distance. In a frame that falls with the centre of the Earth, the pull of the Moon is cancelled at the centre. It is not cancelled at the surface. The sea feels what is left, twice a day, and so does the solid Earth.

## The tidal acceleration {#sec:tidal-acceleration}

Take the frame $S'$ whose origin stays at the centre of the Earth and whose axes do not turn relative to the stars. Its acceleration is the pull of the Moon at the centre, $\mathbf{A} = \mathbf{g}_M(\mathbf{0})$, where $\mathbf{g}_M(\mathbf{r})$ is the gravitational field of the Moon at the point $\mathbf{r}$ (Chapter 11). A body of mass $m$ at the point $\mathbf{r}$ feels the pull $m\mathbf{g}_M(\mathbf{r})$ of the Moon and, by @eq:linear-inertial-force, the inertial force $-m\mathbf{g}_M(\mathbf{0})$. Their sum is the **tidal force**
$$ \mathbf{F}_\text{tid} = m\left[ \mathbf{g}_M(\mathbf{r}) - \mathbf{g}_M(\mathbf{0}) \right]. $$ {#eq:tidal-force}
It is the difference of the pull of the Moon between the point and the centre of the Earth. @fig:tidal-field (a) shows the pull at three points. The near side N is pulled harder than the centre C, and the far side F is pulled less. Relative to the centre, the near side is pulled toward the Moon and the far side is left behind. Both move away from the centre.

::: figure fig:tidal-field {fig=m1-13-tidal-field width=0.9 interactive=tidal-field}
(a) The pull of the Moon per unit mass at the far side F, the centre C and the near side N of the Earth. The Moon is drawn at 6 radii of the Earth, not at 60, so that the differences show. (b) The tidal field: the pull at each point minus the pull at the centre, from @eq:tidal-acceleration. On the line to the Moon the arrows point outward on both sides; across it they point inward and are half as long. The field stretches the Earth along the line to the Moon and squeezes it across. On the site you move the Moon around the Earth, and the pattern turns with it.
:::

::: derivation der:tidal-acceleration (The tidal acceleration near the centre of a falling body)
Put the Moon on the axis $x$ at the distance $d$ from the centre of the Earth, and take a point $\mathbf{r} = (x, y, z)$ with $r \ll d$. The pull of the Moon per unit mass at the point is
$$ \mathbf{g}_M(\mathbf{r}) = GM\,\frac{\mathbf{d} - \mathbf{r}}{|\mathbf{d} - \mathbf{r}|^3}, \qquad \mathbf{d} = (d, 0, 0). $$
To first order in $r/d$, the distance to the Moon is $|\mathbf{d} - \mathbf{r}| = d - x$, and the binomial rule (math3:N1, Chapter 9) gives $(d - x)^{-3} = d^{-3}(1 + 3x/d)$. So
$$ \mathbf{g}_M(\mathbf{r}) = \frac{GM}{d^3}\left(1 + \frac{3x}{d}\right)(d - x,\ -y,\ -z) = \frac{GM}{d^2}\,(1, 0, 0) + \frac{GM}{d^3}\,(2x,\ -y,\ -z), $$
where we dropped the terms of order $r^2/d^2$. The first term is the pull at the centre. Subtract it, as in @eq:tidal-force:
$$ \mathbf{a}_\text{tid} = \frac{GM}{d^3}\,(2x,\ -y,\ -z) = \frac{GM}{d^3}\left[ 3(\mathbf{r}\cdot\hat{\mathbf{d}})\,\hat{\mathbf{d}} - \mathbf{r} \right]. $$ {#eq:tidal-acceleration}
:::

::: lean der:tidal-acceleration
Lean checks the first-order step in another way. It takes the pull $GM(\mathbf{d} - \mathbf{r})/|\mathbf{d} - \mathbf{r}|^3$ in any real inner product space, with $\mathbf{d} \ne \mathbf{0}$, and shows that its derivative at the centre $\mathbf{r} = \mathbf{0}$ is the linear map of @eq:tidal-acceleration. So the pull at $\mathbf{r}$ minus the pull at the centre is @eq:tidal-acceleration to first order in $r$. Lean does not use the binomial rule and does not bound the terms of order $r^2/d^2$.
:::

On the line to the Moon, at the distance $R$ from the centre, the tidal acceleration is $2GMR/d^3$ and points away from the centre, on the near side and on the far side alike. At right angles to that line it is $GMR/d^3$ and points to the centre. It falls as $1/d^3$, not as $1/d^2$: it is the change of the pull across the Earth, the derivative of $GM/d^2$ times the radius.

::: example ex:moon-sun-tides (The tidal accelerations of the Moon and the Sun)
Compare the tidal accelerations of the Moon and of the Sun at the surface of the Earth, on the line to each body. Use $G = \const[4]{G}$, the radius of the Earth $R = \const{R_E}$, the mass of the Moon $M_M = \qty{7.346e22}{kg}$ at the distance $d_M = \qty{3.844e8}{m}$ [@williams2024], and the mass of the Sun $M_S = \qty{1.989e30}{kg}$ at the distance $d_S = \const{au}$.

*Estimate.* The Sun is $2.7 \times 10^7$ times heavier than the Moon and about 390 times farther away. Its pull at the Earth is $2.7 \times 10^7/390^2 \approx 180$ times larger. Its tidal acceleration has one more factor $1/390$, so it is about half that of the Moon.

*Solution.* By @eq:tidal-acceleration on the line to each body,
$$ a_M = 2GM_M R/d_M^3 = \qty{1.10e-6}{m/s^2}, $$
$$ a_S = 2GM_S R/d_S^3 = \qty{5.06e-7}{m/s^2}. $$
The ratio is $a_M/a_S = 2.18$. With $g = \const{g}$, the tide of the Moon is $a_M/g = \qty{1.12e-7}{}$ of the gravity of the Earth.

*Check.* The Moon wins the tides though the Sun pulls the Earth 180 times harder. @fig:moon-sun-pulls draws the two comparisons. A difference of one part in $10^7$ in the weight of a body is below what a kitchen scale can see. The sea feels the tides because the horizontal part of the tidal force pushes on a whole ocean, over thousands of kilometres.
:::

::: figure fig:moon-sun-pulls {fig=m1-13-moon-sun-pulls width=1.0 alt="Two bar charts, each with a bar for the Moon and a bar for the Sun. Left: the pull at the centre of the Earth, in units of ten to the minus 3 metres per second squared. The Sun gives 5.93 and the Moon 0.033, a bar too thin to see. Right: the tidal acceleration at the surface, in units of ten to the minus 7 metres per second squared. The Moon gives 11.0 and the Sun 5.06, about half as much."}
The numbers of @ex:moon-sun-tides. (a) The pull per unit mass of the Moon and of the Sun at the centre of the Earth, $GM/d^2$. The Sun pulls about 180 times harder, and the bar of the Moon is too thin to see. (b) The tidal acceleration of each at the surface of the Earth, $2GMR/d^3$, on the line to the body. The Moon gives 2.18 times more.
:::

## Two bulges {#sec:two-bulges}

The tidal acceleration has a potential energy, as the gravity of the Earth has. The surface of a sea at rest is a surface on which the sum of the two potential energies is constant. Newton took an Earth covered by an ocean of great depth, with water that follows the tidal force at each instant [@newton1687]. He found that the surface takes the shape of a slightly long ball with its long axis on the line to the Moon. At the point whose direction makes the angle $\theta$ with the line to the Moon, the height of the sea above its mean level is
$$ h(\theta) = \frac{H}{2}\left( 3\cos^2\theta - 1 \right), \qquad H = \frac{M R^4}{M_E d^3}, $$ {#eq:equilibrium-tide}
where $M_E$ is the mass of the Earth. @exr:equilibrium-tide derives it. This is the equilibrium tide. It has two high points, under the Moon and on the far side, where $h = H$, and a low ring at $90^\circ$ from them, where $h = -H/2$. @fig:two-bulges draws it. For the Moon, $H = \qty{0.358}{m}$, so the range from high water to low water is $3H/2 = \qty{0.538}{m}$. For the Sun, the range is $\qty{0.247}{m}$.

::: figure fig:two-bulges {fig=m1-13-two-bulges width=0.9}
The equilibrium tide of the Moon. (a) The surface of the sea round the Earth, with one bulge toward the Moon and one on the far side, enlarged many thousand times. (b) The height of the sea at a point on the equator, with the Moon over the equator, over two days. The Earth turns under the bulges, so the point passes two highs and two lows in each lunar day of \qty{24.84}{h}. The height goes from $\qty{+0.36}{m}$ to $\qty{-0.18}{m}$.
:::

Now let the Earth turn once a day under the two bulges. Meanwhile the Moon moves on its orbit in the same sense, so a point of the Earth comes back under the Moon after \qty{24.84}{h}, a lunar day. In this time the point passes two high waters and two low waters. The high waters come every \qty{12.42}{h}. In most ports the part of the tide with this period of \qty{12.42}{h} is the largest, and tide tables call it M2.

## Spring and neap tides

Twice a month the tides are large and twice they are small, and the cause is the Sun. It makes its own pair of bulges, about half as tall, which follow it across the sky. At new moon and at full moon the Sun, the Earth and the Moon lie on one line, and the two pairs of bulges add. The range is then the sum of the two ranges, \qty{0.785}{m}: a [spring tide]{.idx}. At first and last quarter the Moon is at $90^\circ$ from the Sun. The high water of one pair falls on the low water of the other, and the range is the difference, \qty{0.291}{m}: a [neap tide]{.idx}. @fig:spring-neap shows the two cases. The phases of the Moon repeat every \qty{29.53}{d}, and spring tides come at new moon and at full moon. So the range goes up and down twice in a month, with a period of \qty{14.77}{d}.

::: figure fig:spring-neap {fig=m1-13-spring-neap width=1.0}
(a) Spring tide: the Sun, the Earth and the Moon on one line, at new moon or full moon. The bulges of the Moon and of the Sun add. (b) Neap tide: the Moon at $90^\circ$ from the Sun, at a quarter. The bulges cross and partly cancel. (c) The range of the equilibrium tide over a month, from \qty{0.785}{m} at new and full moon to \qty{0.291}{m} at the quarters. The drawings are not to scale.
:::

## A real tide gauge

In Boston harbour a [tide gauge]{.idx} of NOAA measures the height of the sea every six minutes [@noaa2026]. @fig:tide-gauge-record (a) shows its hourly heights over January 2025. The vertical lines mark the phases of the Moon from the US Naval Observatory [@usno2026]. They are first quarter on 6 January, full moon on 13 January, last quarter on 21 January and new moon on 29 January. @fig:tide-gauge-record (b) shows the range of each lunar day: the highest water minus the lowest water in it.

::: figure fig:tide-gauge-record {fig=m1-13-tide-gauge-record width=1.0}
The tide at Boston in January 2025, from the verified hourly heights of NOAA station 8443970 above mean sea level [@noaa2026]. The dashed lines are the phases of the Moon [@usno2026]. (a) The height of the sea, hour by hour. (b) The range of each lunar day of \qty{24.84}{h}. The highest and the lowest water come from a parabola through the three hourly readings at each extreme. The uncertainty of each range, from the spread of the six-minute readings, is \qty{0.004}{m} to \qty{0.016}{m}, smaller than the dots. The data are in the data set `boston-tide-2025`.
:::

The record agrees with the model of two bulges in two ways. There are two high waters and two low waters in each lunar day. And the range rises and falls twice in the month, with the phases of the Moon. It is largest near full moon and new moon: \qty{3.72}{m} on 13 January, at the full moon, and \qty{3.65}{m} on 30 January, a day after the new moon. It is smallest near the quarters: \qty{2.79}{m} on 6 January and \qty{2.16}{m} on 24 January.

The record also disagrees with the model in three ways. First, the range at Boston is about five times the range of the equilibrium tide. Second, the two neap tides differ: \qty{2.79}{m} and \qty{2.16}{m}. Third, the share of the Sun is too small. A fit of the five main periods of the tide to the record gives the amplitude of each period. The period \qty{12.42}{h} of the Moon (M2) has \qty{1.33}{m}, and the period \qty{12.00}{h} of the Sun (S2) has \qty{0.19}{m}. Their ratio is 0.14. In the equilibrium tide the ratio is $0.247/0.538 = 0.46$. So the ocean at Boston answers the Moon much more strongly than the Sun, for the same kind of force. The fit needs three more periods. One, of \qty{12.66}{h} and \qty{0.22}{m} (N2), comes from the change of the distance of the Moon over its elliptical orbit. The Moon was nearest to the Earth on 8 January, near the first quarter, and farthest on 21 January, at the last quarter. So N2 makes the first neap tide larger than the second. Two, near one day (K1 and O1), come from the tilt of the orbit of the Moon to the equator, and they make the two high waters of a day unequal. What is left after the fit has the root mean square \qty{0.15}{m}, from the weather and from the smaller periods of the tide.

Why does the model fail here? It neglects the inertia of the water and the shape of the oceans. In the model the bulge would move over the equator at $2\pi R/(\qty{24.84}{h}) = \qty{448}{m/s}$. A long wave in an ocean of depth \qty{4}{km} moves at $\sqrt{gh} = \qty{198}{m/s}$ (Volume M2). The water cannot keep up, and the continents block its way. The real tide is a forced oscillation of each ocean basin, as [Laplace]{.idx} first wrote it down in 1775. The Gulf of Maine, with the Bay of Fundy, has a natural period of sloshing a little longer than \qty{12.42}{h}. The period M2 is closer to it than the period S2, so the gulf answers M2 more strongly, as a driven oscillator answers near its resonance (Volume M2). The equilibrium tide gives the forces and the periods. The heights and the times of the tide in a port need the dynamics of its ocean, and a fit to the record of a gauge.

::: check chk:tides
1. Why are there two high tides a day and not one?
2. Mars has no large moon. Its moon Phobos has the mass $\qty{1.07e16}{kg}$ and orbits $\qty{9.38e6}{m}$ from the centre of Mars, whose radius is $\qty{3.39e6}{m}$. Find the tidal acceleration of Phobos at the surface of Mars, and compare it with that of the Moon at the Earth.
3. The Moon is 6 percent closer at perigee than its mean distance. By how many percent is its tidal acceleration larger there?
4. A tide table for a port gives high water at 10:00 one day. When do you expect high water the next day?
:::

---
title: Problems
---

Take $G = 6.674 \times 10^{-11}\ \mathrm{N\,m^2/kg^2}$, $GM_\odot = 1.327 \times 10^{20}\ \mathrm{m^3/s^2}$, $GM_\oplus = 3.986 \times 10^{14}\ \mathrm{m^3/s^2}$, $R_\oplus = 6371\ \mathrm{km}$ and $1\ \mathrm{au} = 1.496 \times 10^{11}\ \mathrm{m}$, unless a problem says otherwise. Treat the central body as fixed, as in @mod:kepler-problem.

## Kepler's laws

::: exercise exr:venus-period {level=1 kind=computation}
Venus moves on a nearly circular orbit with the semi-major axis $a = 0.7233\ \mathrm{au}$. Use the third law in the ratio form of @ex:mars-period, with the orbit of the Earth as the reference, to find the period of Venus in days. Compare it with the measured period of 224.70 d.
:::

::: exercise exr:ganymede-jupiter {level=1 kind=data source=horizons2026}
Ganymede, the largest moon of Jupiter, moves on a nearly circular orbit of radius $1.070 \times 10^6\ \mathrm{km}$ with the period 7.155 d [@horizons2026]. (a) Find $GM$ of Jupiter from @eq:kepler-third-circular. (b) Find the mass of Jupiter. (c) How many times the mass of the Earth, $5.972 \times 10^{24}\ \mathrm{kg}$, is it?
:::

::: exercise exr:mercury-apsides {level=1 kind=computation}
Mercury comes to $0.3075\ \mathrm{au}$ from the Sun at perihelion and goes out to $0.4667\ \mathrm{au}$ at aphelion, as in @fig:exr-mercury-apsides. Find (a) $a$ and $e$, (b) $b$ and $p$, (c) the ratio $v_p/v_a$ of its speeds at the two points, and (d) its period in days. For (d), use the third law with $a$ in place of $r$.
:::

::: figure fig:exr-mercury-apsides {fig=m1-12-exr-mercury-apsides width=0.5 alt="An ellipse that is visibly not a circle. The Sun sits on the long axis, to the right of the centre. Dashed lines along the axis mark the short distance r_p from the Sun to the right end and the long distance r_a from the Sun to the left end."}
The orbit of Mercury of @exr:mercury-apsides, to scale. The Sun $S$ is at a focus, and $C$ is the centre of the ellipse.
:::

## Central forces

::: exercise exr:free-body-areas {level=1 kind=derivation}
A body moves with no force on it, at the constant velocity $\mathbf{v}$, along a straight line at the distance $d$ from a point $O$ (@fig:exr-free-body-areas). The dots $P_0$ to $P_4$ are its positions at equal steps of time $\Delta t$. Show that the triangles $OP_0P_1$, $OP_1P_2$ and so on have equal areas, and find the area swept per second. Show that your result agrees with @eq:areal-velocity.
:::

::: figure fig:exr-free-body-areas {fig=m1-12-exr-free-body-areas width=0.8 alt="A point O below a horizontal straight line. Five dots on the line, equally spaced, mark the body at equal steps of time, and an arrow v along the line shows its velocity. Lines join O to each dot; the four thin triangles between them are shaded in turn. A dashed line from O meets the line at a right angle and has the length d."}
A free body and a point $O$ off its path, for @exr:free-body-areas. The dots are equal times apart.
:::

::: exercise exr:earth-areal-rate {level=1 kind=estimation}
Treat the orbit of the Earth as a circle of radius $1.496 \times 10^{11}\ \mathrm{m}$ that the Earth goes around in 365.26 d. (a) Estimate the area that the line from the Sun to the Earth sweeps each second. (b) Check your value with $\tfrac12 rv$ and the orbital speed $29.78\ \mathrm{km/s}$. (c) Find the angular momentum of the Earth about the Sun, with $m = 5.97 \times 10^{24}\ \mathrm{kg}$.
:::

## The effective potential

::: exercise exr:comet-bound {level=2 kind=computation}
A comet is at $1.50\ \mathrm{au}$ from the Sun and moves at $34.0\ \mathrm{km/s}$, at 60° to the line from the Sun to the comet. (a) Find its energy per unit mass. Is the comet bound? (b) Use @eq:turning-points to find its least and its greatest distance from the Sun. (c) Find $a$, $e$ and the period of the orbit.
:::

::: exercise exr:spring-orbit {level=3 kind=derivation}
A body of mass $m$ slides on a smooth level table. A spring of zero natural length ties it to a fixed point $O$ of the table, so that $\mathbf{F} = -k\mathbf{r}$. (a) Write the effective potential, as drawn in @fig:exr-spring-orbit, and show that every orbit is bound. (b) Find the radius $r_c$ of the circular orbit for a given $L$. (c) Find the angular frequency $\omega_r$ of small radial oscillations about $r_c$, and compare it with the angular speed $\dot\theta$ on the circle. What does the ratio tell you about the shape of the orbit?
:::

::: figure fig:exr-spring-orbit {fig=m1-12-exr-spring-orbit width=0.5 alt="A graph of energy against r. A dashed curve falls from the top near r = 0, a dashed parabola rises from zero, and their sum is a solid U-shaped well with its lowest point at r_c. A horizontal line E cuts the well at two points, r_1 and r_2."}
The effective potential of a body on a spring, for @exr:spring-orbit. The dashed curves are the barrier $L^2/(2mr^2)$ and the spring energy $\tfrac12 kr^2$. A level $E$ meets the well at two turning points.
:::

## The shape of the orbit

::: exercise exr:conic-force-law {level=2 kind=derivation}
This is the inverse problem that Newton solved. A body moves on the conic $r = p/(1 + e\cos\theta)$ under a central force from the focus, with the angular momentum $L$. Use the Binet equation for a general force from @sec:binet, $u'' + u = -m f(1/u)/(L^2u^2)$, to find $f(r)$. Does your answer depend on $e$?
:::

::: exercise exr:eccentricity-vector-satellite {level=2 kind=context}
A tracking station gives a satellite the position $\mathbf{r} = (7000, 0)\ \mathrm{km}$ from the centre of the Earth and the velocity $\mathbf{v} = (1.00, 7.80)\ \mathrm{km/s}$, both in the plane of the orbit. (a) Find the eccentricity vector with @eq:eccentricity-vector, and the direction of the periapsis. (b) Find $p$, $r_p$ and $r_a$. (c) The air at 200 km is thick enough to bring a satellite down in days. Does this orbit stay above it?
:::

::: exercise exr:hyperbola-turn {level=2 kind=computation}
A spacecraft passes a planet on a hyperbola with $e = 1.5$, as in @fig:exr-hyperbola-turn. (a) Far from the planet $r$ goes to infinity. Use @eq:orbit to find the angle $\theta_\infty$ of the asymptotes, measured from the periapsis. (b) Show that the planet turns the direction of motion by $\delta = 2\arcsin(1/e)$, and find $\delta$. (c) Which eccentricity gives a turn of 90°?
:::

::: figure fig:exr-hyperbola-turn {fig=m1-12-exr-hyperbola-turn width=0.5 alt="One branch of a hyperbola that bends around a focus F on its right. Two dashed straight lines, the asymptotes, cross at a point to the right of F. The body comes in from the lower left along one asymptote and leaves toward the upper left along the other. An angle mark delta at the crossing shows how far the direction of motion turns."}
A flyby on a hyperbola with $e = 1.5$, for @exr:hyperbola-turn. The planet is at the focus $F$. The direction of motion turns by the angle $\delta$ between the asymptotes.
:::

::: exercise exr:circle-through-centre {level=3 kind=derivation}
A body moves on a circle of radius $R$ that passes through the centre of force $O$, as in @fig:exr-circle-through-centre. This is Proposition 7 of Book 1 of the *Principia*. (a) Use the right angle at $P$ to show that $r = 2R\cos\theta$, with $\theta$ measured from the diameter $OD$. (b) Find the central force $f(r)$ with the Binet equation for a general force. (c) Find the speed as a function of $r$. What happens as the body comes near $O$?
:::

::: figure fig:exr-circle-through-centre {fig=m1-12-exr-circle-through-centre width=0.5 alt="A circle that passes through the point O on its left. Its centre C and the far point D lie on the diameter through O. A body P on the upper part of the circle is joined to O by a line of length r, at the angle theta to the diameter; the line from P to D meets OP at a right angle."}
A circular orbit through the centre of force, for @exr:circle-through-centre. The angle at $P$ in the triangle $OPD$ is a right angle, because $OD$ is a diameter.
:::

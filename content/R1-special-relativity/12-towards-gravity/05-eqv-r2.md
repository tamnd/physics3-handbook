---
title: Light that bends, and the step to curved spacetime
---

@sec:eqv-principle found that light which crosses a laboratory on the ground bends down by \qty{4.9e-16}{m}. This section follows that bend. It finds the path of a ray in a rocket, carries the rule to light that passes the Sun, and compares the answer with the eclipse of 1919. The equivalence principle gives half of the measured bend. The other half, and the tides of @sec:eqv-principle, lead to the idea of a curved spacetime, the subject of R2.

## Light across a rocket

A ray that crosses a rocket keeps its straight path in an inertial frame, while the rocket speeds up under it.

::: derivation der:eqv-light-bend (The path of light across a rocket)
Let the rocket have the proper acceleration $g$ and the width $L$, and let a lamp on one wall send a ray across, level with the floor. Take the inertial frame $S$ in which the rocket is at rest at the moment the ray leaves. In $S$ the ray runs straight across at $c$, and after the time $t$ it has crossed the distance $x = ct$. In that time the floor has risen by $\tfrac{1}{2}gt^2$, since the rocket is still slow in $S$. So in the rocket the ray is lower than the lamp by $\tfrac{1}{2}gt^2$. With $t = x/c$, the drop at the distance $x$ is

$$
y = \frac{g x^2}{2c^2} .
$$ {#eq:eqv-light-drop}

The path is a parabola, the path of a ball thrown level at the speed $c$. Its slope at $x$ is $gx/c^2$. At the far wall the ray points down by the angle

$$
\alpha = \frac{gL}{c^2} .
$$ {#eq:eqv-light-tilt}
:::

In a rocket \qty{3}{m} wide at $g$ the drop is \qty{4.9e-16}{m}, and the tilt is $3.3 \times 10^{-16}$ radian. Each metre of path turns the ray by $g/c^2 = 1.09 \times 10^{-16}$ radian. A ray kept on such a curve would go round a circle of radius $c^2/g$, 0.97 light year, the distance of the horizon of @sec:eqv-acceleration. By the equivalence principle, light in a laboratory on the Earth bends in the same way, toward the floor (@fig:eqv-light).

::: figure fig:eqv-light {fig=r1-12-light width=1}
Light that bends, not to scale. (a) In a rocket of proper acceleration $g$ and width $L$, a ray leaves the lamp level. It falls below the dashed level line along a parabola. It meets the far wall lower by $gL^2/(2c^2)$, tilted down by the angle $\alpha = gL/c^2$. (b) A ray from a distant star passes the Sun at the distance $b$ from its centre and bends toward it. The bend $\theta$ is the angle between the dotted line, which carries on the first direction of the ray, and the arriving ray. The Earth sees the star along the arriving ray, carried back by the dashed line. The star is far away, so it is seen shifted by the same angle $\theta$.
:::

## Light past the Sun

Near a star the pull changes along the ray, in size and in direction. Split the path into short pieces. Over each piece a freely falling frame is inertial, and @eq:eqv-light-tilt gives the turn from the part of the pull across the ray.

::: derivation der:eqv-sun-half (The bend of light past a star, by the equivalence principle)
Let the ray pass a star of mass $M$ at the least distance $b$ from its centre. Put $x$ along the straight path, with $x = 0$ at the point nearest the star. At $x$ the star is at the distance $r = \sqrt{b^2 + x^2}$, and its pull is $GM/r^2$. The part of the pull across the ray is $GMb/r^3$. By @eq:eqv-light-tilt a piece $dx$ of the path turns the ray by $GMb\,dx/(c^2 r^3)$. The bend is small, so add the turns along the straight path:

$$
\theta = \frac{GMb}{c^2} \int_{-\infty}^{\infty} \frac{dx}{(b^2 + x^2)^{3/2}} .
$$

The integral is $x/(b^2\sqrt{b^2 + x^2})$ taken between the limits, which gives $2/b^2$. So

$$
\theta = \frac{2GM}{c^2 b} .
$$ {#eq:eqv-sun-half}
:::

::: example ex:eqv-sun-light (Light past the edge of the Sun)
*Problem.* Take $GM_\odot = \qty{1.327e20}{m^3/s^2}$ for the Sun and its radius $R_\odot = \qty{6.957e8}{m}$. (a) By @eq:eqv-sun-half, find the bend of a ray that grazes the edge of the Sun, in radians and in arcseconds. (b) Find the bend of a ray that passes at five radii from the centre.

*Solution.* (a) With $b = R_\odot$,

$$
\theta = \frac{2 \times 1.327 \times 10^{20}}{(8.988 \times 10^{16}) \times (6.957 \times 10^8)} = 4.244 \times 10^{-6} .
$$

That is $4.244 \times 10^{-6}$ radian. One radian is \num{206265} arcseconds, so the bend is 0.875 arcsecond.

(b) The bend goes as $1/b$, so at five radii it is $0.875/5 = 0.175$ arcsecond.

*Check.* The bend is the ratio $2GM/(c^2 b)$ of two lengths. For the Sun $GM_\odot/c^2 = \qty{1476}{m}$, and $2 \times 1476/(6.957 \times 10^8) = 4.24 \times 10^{-6}$.
:::

Einstein found this half value in 1911 [@will2014]. In 1915 general relativity gave twice as much, 1.75 arcseconds at the edge of the Sun. Stars beside the Sun can be seen only in a total eclipse. On 29 May 1919 two British expeditions photographed the stars round the dark Sun, at Sobral in Brazil and on the island of Principe [@dyson1920]. They compared the places of the stars with plates of the same field taken at night some months before or after. The lens of 4 inches at Sobral gave 1.98 arcseconds, with a probable error of 0.12. The plates of Principe gave 1.61, with a probable error of 0.30. The value of Sobral lies 9 probable errors above 0.88 and 2 above 1.75. The value of Principe lies 2.4 probable errors above 0.88 and 0.5 below 1.75. So the plates of Sobral rule out the half value, and those of Principe favour the full value without ruling out the half. Will puts the accuracy of these first results at about 30 per cent [@will2014]. Today radio telescopes follow quasars whose waves pass near the Sun. They find the bend of general relativity to about 2 parts in $10^4$, and they see it even at $90°$ from the Sun, where it is about 4 milliarcseconds [@will2014].

## Why only half {#sec:eqv-half}

The equivalence principle compares a small region of the ground with a rocket. It brings in the rates of clocks, as in @sec:eqv-clocks, but it says nothing about lengths over a large region. General relativity finds that space near the Sun is also curved, and that this curvature bends light by as much again [@will2014]. For a slow ball the curvature of space adds only a part of the order of $v^2/c^2$ to the bend, so Newton's law is enough. Light moves at $c$, and both parts count equally. A particle that moves at $c$ and obeys Newton's mechanics gives the half value too (@exr:eqv-corpuscle), so neither the equivalence principle nor Newton finds the measured bend.

## Tides and curved spacetime

The tides of @sec:eqv-principle show what more is needed. Two balls let go side by side above the Earth each fall toward its centre, so they move closer as they fall (@fig:eqv-geodesics). Balls \qty{1}{m} apart that fall \qty{20}{m} end \qty{3.1}{\micro m} closer (@exr:eqv-ball-pair). In a frame that falls with one ball, the other starts at rest beside it, and nothing pushes it. Yet the gap shrinks, and no frame removes this.

::: figure fig:eqv-geodesics {fig=r1-12-geodesics width=1}
Paths that start parallel and meet, not to scale. (a) Two balls let go from rest side by side above the Earth, drawn small, fall along dashed lines to its centre. The dots mark equal steps of time, and the two rows come closer as the balls fall. (b) A sphere seen from a little above its equator. Two travellers start on the equator and go due north. Their paths start parallel, neither turns, and they meet at the pole.
:::

A sphere does the same to paths that start parallel. Two travellers on the equator walk due north, each straight ahead, and neither ever turns. Their paths start parallel, and yet they meet at the pole. On a flat sheet, straight lines that start parallel stay parallel. On the sphere they do not, and that is what it means for a surface to be curved. In a small patch the sphere looks flat, and each path looks like a straight line.

Einstein took the falling balls to be like the travellers. A small frame that falls freely is a flat patch of spacetime, in which special relativity holds and free bodies move on straight world lines. The patches join into one spacetime that is curved, and the tides measure its curvature. A free body moves on the straightest world line there is, and gravity becomes the shape of spacetime rather than a force.

The curvature at the ground is tiny. On a sphere of radius $a$, the gap $w$ between two such paths shrinks as $w_0\cos(s/a)$, where $s$ is the distance walked and $w_0$ the gap at the start. So the gap obeys $d^2 w/ds^2 = -w/a^2$. Two balls side by side, a small distance $w$ apart, are each pulled toward the centre, at the distance $r$. The parts of the pulls toward each other give $d^2 w/dt^2 = -(GM_E/r^3)\,w$. Count time as the distance $s = ct$ that light covers, as on a spacetime diagram. Then the two rules agree for $a = c\sqrt{r^3/(GM_E)}$. At the ground $\sqrt{r^3/(GM_E)} = \qty{805}{s}$, so $a = \qty{2.4e11}{m}$, 1.6 times the distance from the Earth to the Sun.

The clocks of this chapter fit the same picture. In flat spacetime the straight world line between two events has the longest proper time (@der:twn-longest). In curved spacetime the rule stays: between two events, the clock that falls freely counts more time than any clock on a nearby path. The clock thrown up in @exr:eqv-thrown-clock gains \qty{3.8e-16}{s} on a clock held at the height of the throw. The rates of clocks at two heights (@sec:eqv-clocks) are the start of the shape of spacetime near the Earth. R2 finds that shape from the mass of the Earth, and from it Newton's law of gravity at low speeds.

::: check chk:eqv-r2
1. A ray crosses a rocket \qty{30}{m} wide, with the proper acceleration $g$. By what angle is it tilted at the far wall?
2. By @eq:eqv-sun-half, what is the bend of a ray that passes the Sun at two solar radii from its centre? What does general relativity give?
3. A white dwarf has the mass of the Sun and the radius of the Earth, \qty{6371}{km}. Find the bend of a ray that grazes it, by @eq:eqv-sun-half, in arcseconds.
4. Why can no frame remove the approach of two balls that fall side by side?
:::

---
title: Aberrations
---

Every result so far rests on the paraxial approximation. A real lens takes rays far from the axis, and white light. What goes wrong then, and how do lens designers put it right? This section treats the two main faults of a simple lens: rays at different heights focus at different points, and so do different colours.

## Spherical aberration of a ball

How short does a ray far from the axis focus? We can trace a glass ball exactly by hand, so it shows the fault well. A ray parallel to the axis at the height $h$ meets the front surface at the angle of incidence $\theta_1$, with $\sin\theta_1 = h/R$. Inside the glass it makes the angle $\theta_2$ with the normal, where $\sin\theta_1 = n\sin\theta_2$. The ball is symmetric, so the ray meets the back surface at $\theta_2$ again and leaves at $\theta_1$. Each surface turns the ray by $\theta_1 - \theta_2$, so the ray crosses the axis at the angle $2(\theta_1 - \theta_2)$. The sine rule in the triangle of the centre, the exit point and the crossing gives its distance from the centre:
$$ z(h) = \frac{h}{\sin\big(2(\theta_1 - \theta_2)\big)} . $$ {#eq:lns-ball-exact}
For a small $h$ the sines become angles, $\theta_1 - \theta_2 \approx (h/R)(1 - 1/n)$, and $z$ tends to $nR/\big(2(n - 1)\big)$, the paraxial focus of @ex:lns-ball. For a larger $h$ the ray crosses closer to the ball. This is **spherical aberration**: a spherical surface brings the rays at different heights to different points on the axis. The distance from the paraxial focus to the crossing of a ray is its longitudinal spherical aberration.

::: example ex:lns-ball-aberration (The spherical aberration of a ball lens)
The glass ball of @ex:lns-ball has $D = \qty{10}{mm}$ and $n = 1.52$. A ray parallel to the axis enters at $h = \qty{3.0}{mm}$. How far short of the paraxial focus does it cross the axis?

*Estimate.* The single surface of @sec:lns-surface put a ray at \qty{3}{mm} about \qty{0.6}{mm} short. The ball has two surfaces and a shorter focus, so the shift is of the same size, somewhat less than \qty{1}{mm}.

*Solution.* With $R = \qty{5.0}{mm}$, $\sin\theta_1 = 3.0/5.0 = 0.600$, so $\theta_1 = 36.87^\circ$. Then $\sin\theta_2 = 0.600/1.52 = 0.3947$, so $\theta_2 = 23.25^\circ$. The ray crosses the axis at $2(\theta_1 - \theta_2) = 27.24^\circ$. @eq:lns-ball-exact gives $z = 3.0/\sin 27.24^\circ = 3.0/0.4577 = \qty{6.55}{mm}$ from the centre. The paraxial focus is at \qty{7.31}{mm}, so the ray crosses \qty{0.75}{mm} short.

*Check.* For small heights the shift grows as $h^2$. A trace at $h = \qty{1.0}{mm}$ gives a shift of \qty{0.080}{mm}, and nine times that is \qty{0.72}{mm}, close to \qty{0.75}{mm}. The ray at \qty{3}{mm} is not small, so the shift is a little larger than the $h^2$ law gives.
:::

@fig:lns-caustic shows the rays through the whole ball. They do not meet at one point. Their envelope is a bright curve, the caustic, with its tip at the paraxial focus. The same curve of light shows on the milk in a cup, where the rays reflect from the curved wall.

::: figure fig:lns-caustic {fig=e3-03-caustic width=1}
Parallel rays through a glass ball with $D = \qty{10}{mm}$ and $n = 1.52$, traced exactly with Snell's law. (a) The rays up to $h = \qty{3}{mm}$ cross the axis between \qty{6.55}{mm} and \qty{7.31}{mm} from the centre $C$. Their envelope is the caustic, and the narrowest waist of the bundle is the circle of least confusion. (b) The longitudinal spherical aberration against the height $h$. The exact trace (solid) and the $h^2$ law fitted at small heights (dashed) agree below about \qty{1.5}{mm}.
:::

## The circle of least confusion

Where is the sharpest image of a point when the rays do not meet? On a screen at the paraxial focus, the rays from $h = \qty{3}{mm}$ make a disc of radius \qty{0.39}{mm}. Move the screen towards the ball, and the disc shrinks, until the marginal rays cross over. The smallest disc is the circle of least confusion. A trace puts it about three quarters of the way to the marginal focus, for the rays up to $h = \qty{3}{mm}$. Its radius there is \qty{0.088}{mm}, four times smaller than at the paraxial focus.

The cure is a stop, a hole that blocks the rays far from the axis. The longitudinal shift grows as $h^2$, and the angle of the ray as $h$. So the radius of the blur grows as $h^3$. With the stop closed to $h = \qty{1.5}{mm}$, the circle of least confusion has a radius of \qty{0.0095}{mm}, nine times smaller. The price is light: half the radius lets through a quarter of the light. This is why a cheap camera lens gives sharper pictures when its aperture is closed down.

A lens designer can also change the shape. A plano-convex lens with its curved face towards the parallel light shares the bending between its two faces. Turned the other way, one face does all the bending, and the spherical aberration is several times larger. A surface that is not a sphere can remove the fault for one object distance. Ibn Sahl drew such a hyperbolic lens in the tenth century [@rashed1990], and phone lenses are moulded aspheric plastic.

## Chromatic aberration

Is the focal length the same for all colours? The index of glass falls from blue to red, as the prism of @sec:rfr-plates-prisms showed. By @eq:lns-lensmaker, $1/f$ is proportional to $n - 1$, so blue light focuses closer than red. This is **chromatic aberration**. A white point gives an image with coloured fringes. On one side of the best focus the fringe is red, and on the other it is blue.

Glass makers measure the spread of the index with the Abbe number,
$$ V_\mathrm{d} = \frac{n_\mathrm{d} - 1}{n_\mathrm{F} - n_\mathrm{C}} , $$ {#eq:lns-abbe}
where the indices are those at the yellow helium line d (\qty{587.6}{nm}), the blue hydrogen line F (\qty{486.1}{nm}) and the red hydrogen line C (\qty{656.3}{nm}). A small $V_\mathrm{d}$ means a large spread. With $1/f$ proportional to $n - 1$, the focal lengths in blue and red light differ by
$$ \Delta f = \frac{f}{V_\mathrm{d}} . $$ {#eq:lns-chromatic}
N-BK7 crown glass has $V_\mathrm{d} = 64.17$ [@schott2014nbk7]. So a lens of N-BK7 with $f = \qty{100}{mm}$ focuses blue light \qty{1.56}{mm} closer than red (@fig:lns-chromatic).

::: figure fig:lns-chromatic {fig=e3-03-chromatic width=1}
(a) A single lens of crown glass brings blue light (F, \qty{486.1}{nm}) to a focus closer than red light (C, \qty{656.3}{nm}). The figure exaggerates the spread. (b) An achromat: a converging lens of crown glass cemented to a weaker diverging lens of flint glass. The blue and the red rays meet at one focus.
:::

## The achromat

Two glasses with different Abbe numbers can cancel the fault. Take a converging lens of crown glass, with the power $P_1$ and the Abbe number $V_1$. Put it in contact with a diverging lens of flint glass, with $P_2$ and $V_2$. By @eq:lns-chromatic the power of each lens changes from red to blue by $P/V_\mathrm{d}$. The changes cancel when
$$ \frac{P_1}{V_1} + \frac{P_2}{V_2} = 0 , \qquad P_1 + P_2 = P . $$ {#eq:lns-achromat}
The two conditions give $P_1 = PV_1/(V_1 - V_2)$ and $P_2 = -PV_2/(V_1 - V_2)$. For an achromat of $P = 10.0\ \mathrm{D}$ from N-BK7, with $V_1 = 64.17$, and N-F2 flint, with $V_2 = 36.43$ [@schott2017nf2], this gives $P_1 = +23.13\ \mathrm{D}$ and $P_2 = -13.13\ \mathrm{D}$. The crown lens is more than twice as strong as the whole pair.

The achromat brings two colours to one focus, and the others land close by. Its strong inner faces also let the designer reduce the spherical aberration at the same time. The lens of a small telescope or of a pair of binoculars is such a doublet.

::: check chk:lns-aberrations
1. Use @eq:lns-ball-exact to find where a ray at $h = \qty{2.0}{mm}$ crosses the axis behind the ball of @ex:lns-ball-aberration.
2. A stop halves the radius of the beam. By what factor does the radius of the blur fall?
3. Why does blue light focus closer to a lens than red light?
4. A lens with $f = \qty{200}{mm}$ is made of a glass with $V_\mathrm{d} = 50$. Find the distance between the blue and the red focus.
5. In an achromat of crown and flint, which glass makes the converging lens, and why must it be stronger than the pair?
:::

---
title: Conformal maps
---

@sec:anf-flows solved the flow past a circle. A corner, a plate or a wing is harder to solve directly. This section uses the maps of @sec:anf-maps to carry a solved flow, or a solved field, from one shape to another.

## The Laplace equation carried across

An analytic map with $f' \ne 0$ keeps the angles between curves (@sec:anf-derivative); such a map is a *conformal map*. It also carries harmonic functions. Let $w = g(z)$ be analytic in a region of the $z$ plane, and let $\Phi(w)$ be a complex potential in the region of the $w$ plane that $g$ maps it onto. Then $\Phi(g(z))$ is a function of $z$ with the derivative $\Phi'(g(z))\,g'(z)$ by the chain rule (math3:N2, math3:N5), so it is analytic, and its real part solves the Laplace equation in the $z$ plane (@eq:anf-laplace). A curve on which $\psi$ is constant in the $w$ plane comes from a curve on which $\psi$ is constant in the $z$ plane. So walls go to walls, and conductors go to conductors.

The method is then: find a map $g$ that takes the shape you want to a shape whose complex potential you know, such as a half-plane, a strip or the outside of a circle. The potential of your shape is the known potential of $g(z)$. Its field or its velocity follows from the chain rule, $\mathrm{d}\Phi/\mathrm{d}z = \Phi'(w)\,g'(z)$: the speed in the $z$ plane is the speed in the $w$ plane times the stretch $|g'(z)|$ of the map.

## The flow into a corner

The map $w = z^2$ doubles angles, so it opens the quarter plane $x > 0$, $y > 0$ into the upper half of the $w$ plane: the wall $x = 0$ goes to the negative $u$ axis and the floor $y = 0$ to the positive one. In the half-plane, a uniform flow along the wall $v = 0$ has $\Phi = Aw$ with a real constant $A$. Carried back,
$$ \Phi(z) = Az^2 , \qquad \psi = 2Axy , \qquad v_x - iv_y = 2Az . $$ {#eq:anf-corner}
The streamlines are the hyperbolas $xy = \text{const}$ of @fig:anf-opening, the images of the straight streamlines of the half-plane (@fig:anf-corner-map). The velocity is $v_x = 2Ax$, $v_y = -2Ay$: for $A > 0$ the liquid comes down along the wall, turns and leaves along the floor. The speed $2A|z|$ falls to zero in the corner, where $g' = 0$ and the map does not keep angles: the right angle of the corner opens to a straight angle. A corner of any angle $\alpha$ is opened by $w = z^{\pi/\alpha}$, and its flow $\Phi = Az^{\pi/\alpha}$ has the speed $(\pi/\alpha)A\,s^{\pi/\alpha - 1}$ at the distance $s$ from the corner. The speed tends to zero in a corner with $\alpha < \pi$ and grows without bound at a corner with $\alpha > \pi$, the outside of a step (@exr:anf-outside-corner).

::: figure fig:anf-corner-map {fig=f4-01-corner-map width=1}
The corner flow as the image of a uniform flow. (a) The upper half of the $w$ plane with the straight streamlines $v = 1$ to $6$ (ink) and the lines $u = -6$ to $6$ (dashed), in steps of $1$ and in units of $\mathrm{cm^2}$. (b) Their images in the quarter plane under the inverse of $w = z^2$: the hyperbolas $2xy = v$ and $x^2 - y^2 = u$, in \unit{cm}. They cross at right angles everywhere but in the corner (dot), as the lines of (a) do.
:::

::: example ex:anf-corner (A flow into a corner)
Water flows into a right-angled corner as in @eq:anf-corner. On the wall, at the height \qty{10}{cm}, it moves down at \qty{2.0}{cm/s}. Find $A$, the velocity at $(3.0, 4.0)\,\unit{cm}$, and the time that a drop on the streamline through $(1.0, 10)\,\unit{cm}$ takes to come down from the height \qty{10}{cm} to \qty{1.0}{cm}.

*Estimate.* The speed is in proportion to the distance from the corner. The point $(3, 4)\,\unit{cm}$ is \qty{5}{cm} away, half as far as the point on the wall, so the speed there should be about \qty{1}{cm/s}.

*Solution.* On the wall $v_y = -2Ay$, so $2A \times \qty{0.10}{m} = \qty{0.020}{m/s}$ and $A = \qty{0.10}{s^{-1}}$. At $z = 0.03 + 0.04i$ in metres, $v_x - iv_y = 2Az = 0.006 + 0.008i$ in \unit{m/s}: $\mathbf{v} = (0.60, -0.80)\,\unit{cm/s}$, of speed \qty{1.00}{cm/s}. Along a streamline $\mathrm{d}y/\mathrm{d}t = -2Ay$, so $y = y_0 e^{-2At}$, and the drop goes from \qty{10}{cm} to \qty{1.0}{cm} in $t = \ln 10/(2A) = \qty{11.5129}{s}$. Meanwhile $x = x_0 e^{2At}$ grows from \qty{1.0}{cm} to \qty{10}{cm}.

*Check.* The product $xy$ stays at \qty{10}{cm^2}, so the drop stays on its streamline $\psi = 2Axy$. The speed at $(3, 4)\,\unit{cm}$ agrees with the estimate. The drop never reaches the corner: each further fall by a factor of 10 takes another \qty{11.5}{s}.
:::

## The Joukowski map

The complex potential of the cylinder, @eq:anf-cylinder, is $U$ times the map
$$ w = z + \frac{a^2}{z} . $$ {#eq:anf-joukowski}
Nikolai Joukowski published this map in 1910 as a way to draw the profiles of wings [@joukowsky1910]. On the circle $z = ae^{i\theta}$ it gives $w = 2a\cos\theta$: the circle goes onto the segment $[-2a, 2a]$ of the real axis, run along once on top and once below. A circle $|z| = R$ with $R > a$ goes to an ellipse with the half-axes $R + a^2/R$ and $R - a^2/R$. The outside of the circle $|z| = a$ covers the whole $w$ plane but the segment once. So the flow past the cylinder is the uniform flow $Uw$ past a flat plate along the stream, a flow that the plate does not disturb.

The map has $w' = 1 - a^2/z^2$, which is zero at $z = \pm a$. There it doubles angles, and a circle that passes through $z = a$ at a smooth point goes to a curve with a sharp tip at $w = 2a$. A circle with its centre a little to the left of and above the origin, through $z = a$ and round $z = -a$, goes to a wing: round at the front, curved, sharp at the back (@fig:anf-joukowski). Take the flow of @eq:anf-circulation, move it to the centre of that circle, give it the radius of the circle, and turn the stream to an angle; carried by @eq:anf-joukowski, it is the flow past the wing. Of all the circulations, one puts the back stagnation point at the sharp tip, so that the liquid leaves the tip smoothly, as it does in a real stream. That circulation fixes the lift $\rho U\Gamma$ of the wing.

::: figure fig:anf-joukowski {fig=f4-01-joukowski width=1 interactive=joukowski}
The map $w = z + a^2/z$. (a) Three circles in the $z$ plane: $|z| = a$ (accent), $|z| = 1.25a$ (dashed), and the circle through $a$ with its centre at $(-0.1 + 0.1i)a$ (ink); the dots are $\pm a$, where $w' = 0$. (b) Their images: the segment from $-2a$ to $2a$ (accent), the ellipse with the half-axes $2.05a$ and $0.45a$ (dashed), and a wing with its sharp back edge at $2a$ (ink); the dots are $\pm 2a$, the images of $\pm a$. In the moving figure, the sliders set the centre of the circle, and the image goes from a plate to an arc and a wing.
:::

::: check chk:anf-conformal
1. Which map opens a corner of $60^\circ$ into a half-plane? Write the complex potential of the flow into it.
2. Find the image of the point $z = 2a$ under @eq:anf-joukowski, and of $z = ia$.
3. In @ex:anf-corner, find the speed at the point $(0, 5.0)\,\unit{cm}$ of the wall.
:::

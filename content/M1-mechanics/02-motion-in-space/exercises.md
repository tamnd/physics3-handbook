---
title: Exercises
---

Use $g = 9.81$ m/s² and ignore the air unless a problem says otherwise.

::: exercise exr:hiker-displacement {level=1 kind=computation}
A hiker walks 4.0 km east on flat ground. She then walks 3.0 km in the direction 60° north of west, measured on the map, and on this leg she climbs 0.50 km. Take $\hat{\mathbf{x}}$ east, $\hat{\mathbf{y}}$ north and $\hat{\mathbf{z}}$ up.

1. Find her displacement $\Delta\mathbf{r}$ in components, and its size.
2. Each leg is straight. Find the distance she walks, and compare it with $\lvert\Delta\mathbf{r}\rvert$.
:::

::: exercise exr:range-30-60 {level=1 kind=computation}
A stone leaves level ground at 20 m/s. Find the time of flight, the range and the greatest height for a launch at 30° and for a launch at 60°. Which numbers are the same for the two angles, and which are different?
:::

::: exercise exr:velocity-from-position {level=1 kind=computation}
A drone has the position $\mathbf{r}(t) = (1.5\,t^2)\,\hat{\mathbf{x}} + (4.0\,t)\,\hat{\mathbf{y}} - (0.20\,t^3)\,\hat{\mathbf{z}}$ in metres, with $t$ in seconds.

1. Find $\mathbf{v}(t)$ and $\mathbf{a}(t)$.
2. Find the speed and the size of the acceleration at $t = 2.0$ s.
3. Is the drone speeding up or slowing down at $t = 2.0$ s? Use the sign of $\mathbf{a} \cdot \mathbf{v}$.
:::

::: exercise exr:clear-the-wall {level=2 kind=computation}
A ball is kicked from the ground at 18 m/s toward a wall 4.0 m high and 20 m away, as in @fig:exr-wall. For which launch angles does the ball pass over the wall? Treat the ball as a point.
:::

::: figure fig:exr-wall {fig=m1-02-exr-wall width=0.6}
The ball of @exr:clear-the-wall and the wall, 20 m away and 4.0 m high. The path is drawn for one angle that clears the wall.
:::

::: exercise exr:stone-from-cliff {level=2 kind=computation}
A stone is thrown from the top of a cliff 25 m high at 12 m/s and 30° above the horizontal, as in @fig:exr-cliff. The ground below is flat.

1. How long is the stone in the air, and how far from the foot of the cliff does it land?
2. Find its speed and the direction of its velocity when it lands.
3. Check the speed with the fact that $v_x$ is constant and $v_y^2 = v_{0y}^2 + 2g \times 25$ m.
:::

::: figure fig:exr-cliff {fig=m1-02-exr-cliff width=0.55}
The stone of @exr:stone-from-cliff leaves the top of a cliff 25 m high at 12 m/s and 30° above the horizontal.
:::

::: exercise exr:curvature-top {level=2 kind=derivation}
A projectile is launched at the speed $v_0$ and the angle $\theta$.

1. Use @eq:acceleration-parts to show that the radius of curvature at the top of the path is $\rho = v_0^2\cos^2\theta/g$, as in @fig:exr-curvature-top.
2. Show that the radius of curvature at the launch point is $v_0^2/(g\cos\theta)$.
3. Compute both for 20 m/s at 60°. Where does the path bend more sharply?
:::

::: figure fig:exr-curvature-top {fig=m1-02-exr-curvature-top width=0.55}
A path at 20 m/s and 60°, to scale, with the circle that fits it best at the top. At the top $\mathbf{v}$ is horizontal and $\mathbf{g}$ points to the centre of the circle.
:::

::: exercise exr:galileo-folio {level=2 kind=data}
Use Galileo's numbers in @sec:galileo-folio.

1. Galileo could test his law without a fit. Scale the first pair: if $d \propto \sqrt{h}$, then $d = 800\sqrt{h/300}$ punti. Compute this for the other four heights and compare with the measured distances. Give each difference in percent.
2. The fit gives $A = 47.09(26)$ punti$^{1/2}$. If the ball rolls without slipping, $A = 2\sqrt{5H/7}$. What height $H$ of the table does the fit imply? Compare it with 828 punti.
3. Which do you trust more as a test of the parabola, the comparison of part 1 or the fit? Give one reason for each.
:::

::: exercise exr:fire-hose {level=2 kind=context}
A firefighter must send water through an open window. She holds the nozzle 1.0 m above the ground, 15 m from the wall, and the sill of the window is 10 m above the ground (@fig:exr-fire-hose). The water leaves the nozzle at 18 m/s. Ignore the air. At what angles must she aim so that the water reaches the sill? Which angle is better, and why? Consider the time the water takes and the direction in which it moves at the window.
:::

::: figure fig:exr-fire-hose {fig=m1-02-exr-fire-hose width=0.55}
The set-up of @exr:fire-hose, to scale: the nozzle 1.0 m up and 15 m from the wall, and a window whose sill is 10 m up.
:::

::: exercise exr:envelope {level=3 kind=derivation}
The envelope of the paths at one speed, @eq:safety-envelope, is $y = v_0^2/(2g) - gx^2/(2v_0^2)$.

1. Show that the focus of this parabola is the launch point.
2. Show that the path at the angle $\theta$ touches the envelope at one point, and find its $x$ coordinate.
3. Show that at this point the velocity of the projectile is at right angles to the velocity at launch.
:::

::: exercise exr:best-angle-height {level=3 kind=derivation}
A shot putter releases the shot at the height $h$ above level ground at the speed $v_0$.

1. Show that the range is largest when $\tan\theta = v_0/\sqrt{v_0^2 + 2gh}$, and that the largest range is $(v_0/g)\sqrt{v_0^2 + 2gh}$.
2. For $v_0 = 13$ m/s and $h = 2.0$ m, find the best angle and the largest range. How much range does a launch at 45° lose?
:::

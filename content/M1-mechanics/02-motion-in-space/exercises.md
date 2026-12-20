---
title: Exercises
---

Use $g = \const{g}$ and ignore the air unless a problem says otherwise.

::: exercise exr:hiker-displacement {level=1 kind=computation}
A hiker walks $\qty{4.0}{km}$ east on flat ground. She then walks $\qty{3.0}{km}$ in the direction 60° north of west, measured on the map, and on this leg she climbs $\qty{0.50}{km}$. Take $\hat{\mathbf{x}}$ east, $\hat{\mathbf{y}}$ north and $\hat{\mathbf{z}}$ up.

1. Find her displacement $\Delta\mathbf{r}$ in components, and its size.
2. Each leg is straight. Find the distance she walks, and compare it with $\lvert\Delta\mathbf{r}\rvert$.
:::

::: exercise exr:range-30-60 {level=1 kind=computation}
A stone leaves level ground at $\qty{20}{m/s}$. Find the time of flight, the range and the greatest height for a launch at 30° and for a launch at 60°. Which numbers are the same for the two angles, and which are different?
:::

::: exercise exr:velocity-from-position {level=1 kind=computation}
A drone has the position $\mathbf{r}(t) = (1.5\,t^2)\,\hat{\mathbf{x}} + (4.0\,t)\,\hat{\mathbf{y}} - (0.20\,t^3)\,\hat{\mathbf{z}}$ in metres, with $t$ in seconds.

1. Find $\mathbf{v}(t)$ and $\mathbf{a}(t)$.
2. Find the speed and the size of the acceleration at $t = \qty{2.0}{s}$.
3. Is the drone speeding up or slowing down at $t = \qty{2.0}{s}$? Use the sign of $\mathbf{a} \cdot \mathbf{v}$.
:::

::: exercise exr:air-one-percent {level=1 kind=computation}
A ball has the terminal speed $\qty{20}{m/s}$. Under quadratic drag, up to what speed is the acceleration from the air less than 1 percent of $g$? Less than 10 percent?
:::

::: exercise exr:washing-machine {level=1 kind=computation}
The drum of a washing machine has a radius of $\qty{0.25}{m}$ and turns 1400 times per minute when it spins. Find $\omega$ and $T$, the speed of the clothes at the wall of the drum, and their acceleration in units of $g$.
:::

::: exercise exr:plane-crosswind {level=1 kind=computation}
A small plane flies at $\qty{70}{m/s}$ relative to the air. The wind blows toward the south-east at $\qty{15}{m/s}$. The pilot wants to fly due north to a town $\qty{300}{km}$ away. In which direction must the plane head? Find its speed relative to the ground and the time of the flight.
:::

::: exercise exr:clear-the-wall {level=2 kind=computation}
A ball is kicked from the ground at $\qty{18}{m/s}$ toward a wall $\qty{4.0}{m}$ high and $\qty{20}{m}$ away, as in @fig:exr-wall. For which launch angles does the ball pass over the wall? Treat the ball as a point.
:::

::: figure fig:exr-wall {fig=m1-02-exr-wall width=0.6}
The ball of @exr:clear-the-wall and the wall, $\qty{20}{m}$ away and $\qty{4.0}{m}$ high. The path is drawn for one angle that clears the wall.
:::

::: exercise exr:stone-from-cliff {level=2 kind=computation}
A stone is thrown from the top of a cliff $\qty{25}{m}$ high at $\qty{12}{m/s}$ and 30° above the horizontal, as in @fig:exr-cliff. The ground below is flat.

1. How long is the stone in the air, and how far from the foot of the cliff does it land?
2. Find its speed and the direction of its velocity when it lands.
3. Check the speed with the fact that $v_x$ is constant and $v_y^2 = v_{0y}^2 + 2g \times \qty{25}{m}$.
:::

::: figure fig:exr-cliff {fig=m1-02-exr-cliff width=0.55}
The stone of @exr:stone-from-cliff leaves the top of a cliff $\qty{25}{m}$ high at $\qty{12}{m/s}$ and 30° above the horizontal.
:::

::: exercise exr:curvature-top {level=2 kind=derivation}
A projectile is launched at the speed $v_0$ and the angle $\theta$.

1. Use @eq:acceleration-parts to show that the radius of curvature at the top of the path is $\rho = v_0^2\cos^2\theta/g$, as in @fig:exr-curvature-top.
2. Show that the radius of curvature at the launch point is $v_0^2/(g\cos\theta)$.
3. Compute both for $\qty{20}{m/s}$ at 60°. Where does the path bend more sharply?
:::

::: figure fig:exr-curvature-top {fig=m1-02-exr-curvature-top width=0.55}
A path at $\qty{20}{m/s}$ and 60°, to scale, with the circle that fits it best at the top. At the top $\mathbf{v}$ is horizontal and $\mathbf{g}$ points to the centre of the circle.
:::

::: exercise exr:galileo-folio {level=2 kind=data}
Use Galileo's numbers in @sec:galileo-folio.

1. Galileo could test his law without a fit. Scale the first pair: if $d \propto \sqrt{h}$, then $d = 800\sqrt{h/300}$ punti. Compute this for the other four heights and compare with the measured distances. Give each difference in percent.
2. The fit gives $A = 47.09(26)$ punti$^{1/2}$. If the ball rolls without slipping, $A = 2\sqrt{5H/7}$. What height $H$ of the table does the fit imply? Compare it with 828 punti.
3. Which do you trust more as a test of the parabola, the comparison of part 1 or the fit? Give one reason for each.
:::

::: exercise exr:fire-hose {level=2 kind=context}
A firefighter must send water through an open window. She holds the nozzle $\qty{1.0}{m}$ above the ground, $\qty{15}{m}$ from the wall, and the sill of the window is $\qty{10}{m}$ above the ground (@fig:exr-fire-hose). The water leaves the nozzle at $\qty{18}{m/s}$. Ignore the air. At what angles must she aim so that the water reaches the sill? Which angle is better, and why? Consider the time the water takes and the direction in which it moves at the window.
:::

::: figure fig:exr-fire-hose {fig=m1-02-exr-fire-hose width=0.55}
The set-up of @exr:fire-hose, to scale: the nozzle $\qty{1.0}{m}$ up and $\qty{15}{m}$ from the wall, and a window whose sill is $\qty{10}{m}$ up.
:::

::: exercise exr:hammer-release {level=2 kind=computation}
In the last turn before the release, the ball of a hammer moves on a circle of radius $\qty{2.0}{m}$ at 2.2 turns per second. Treat the circle as horizontal. @fig:exr-hammer shows it from above.

1. Seen from above, which path, A, B or C, does the ball follow after the release? Give a reason.
2. Find the speed and the acceleration of the ball an instant before the release.
3. What is the acceleration of the ball an instant after the release? Ignore the air.
:::

::: figure fig:exr-hammer {fig=m1-02-exr-hammer width=0.5}
The circle of the ball in @exr:hammer-release, seen from above, and three paths that start at the point of release R.
:::

::: exercise exr:roundabout {level=2 kind=computation}
A car goes counterclockwise round a roundabout at $\qty{12}{m/s}$. Its acceleration has the size $\qty{4.0}{m/s^2}$ and makes the angle 40° with the line from the car to the centre, toward the back of the car, as in @fig:exr-roundabout. Find the radius of the roundabout and the rate $\mathrm{d}v/\mathrm{d}t$ at which the speed changes. Is the car speeding up or slowing down?
:::

::: figure fig:exr-roundabout {fig=m1-02-exr-roundabout width=0.5}
The car of @exr:roundabout, with its velocity and its acceleration. The dashed line goes to the centre of the roundabout.
:::

::: exercise exr:linear-drag-top {level=2 kind=derivation}
Use @eq:linear-drag-position for a body under linear drag.

1. Show that the greatest height is $y_\text{max} = (v_t/g)\,\bigl(v_{0y} - v_t\ln(1 + v_{0y}/v_t)\bigr)$.
2. Show that $y_\text{max} \to v_{0y}^2/(2g)$ as $v_t \to \infty$, the result in vacuum.
3. For $v_{0y} = \qty{10}{m/s}$ and $v_t = \qty{10}{m/s}$, find the time to the top and $y_\text{max}$, and compare them with the values in vacuum.
:::

::: exercise exr:polar-acceleration {level=2 kind=derivation}
A body moves in a plane, and $r(t)$ and $\theta(t)$ are its polar coordinates.

1. Differentiate @eq:velocity-polar to show that $\mathbf{a} = (\ddot{r} - r\dot{\theta}^2)\,\hat{\mathbf{r}} + (r\ddot{\theta} + 2\dot{r}\dot{\theta})\,\hat{\boldsymbol{\theta}}$.
2. Check that this gives @eq:circular-acceleration when $r$ is constant.
3. A bead slides outward along a straight rod at the constant rate $\dot{r} = u$, and the rod turns in a horizontal plane at the constant angular velocity $\omega$. Find the acceleration of the bead. Explain why it has a part along $\hat{\boldsymbol{\theta}}$, although $\omega$ is constant.
:::

::: exercise exr:rain-streaks {level=2 kind=data}
You ride in a train on a level track at $\qty{15.0}{m/s}$ and take a photo of the side window in the rain. There is no wind. The streaks of the drops on the glass slant back at the angle $\beta = 66^\circ$ from the vertical, as in @fig:exr-rain-streaks.

1. Find the speed at which the drops fall.
2. You can read $\beta$ on the photo to $\pm 2^\circ$. Find the range of fall speeds that this allows.
3. In still air, drops of 1.8, 2.0, 2.2 and $\qty{2.4}{mm}$ fall at 6.09, 6.49, 6.90 and $\qty{7.27}{m/s}$ [@gunn1949]. How large are the drops?
:::

::: figure fig:exr-rain-streaks {fig=m1-02-exr-rain-streaks width=0.6}
The side window of the train of @exr:rain-streaks. The train moves at $\mathbf{v}_\mathrm{T}$, and the streaks of the rain slant back at the angle $\beta$ from the vertical.
:::

::: exercise exr:spinner-limit {level=2 kind=data}
The slope of $a$ against $\omega^2$ in @lab:salad-spinner gives the distance $r$ of the sensor from the axis. In the sample record it is $\qty{0.0848}{m}$. The sensor of some phones cannot measure more than $\qty{30}{m/s^2}$.

1. Find the highest rate of turn, in radians per second and in turns per second, at which such a sensor stays inside its range.
2. At this rate, find the acceleration of a lettuce leaf at the rim of the basket, $\qty{0.11}{m}$ from the axis.
3. Do the same with the slope of your own record.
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
2. For $v_0 = \qty{13}{m/s}$ and $h = \qty{2.0}{m}$, find the best angle and the largest range. How much range does a launch at 45° lose?
:::

::: exercise exr:river-least-drift {level=3 kind=derivation}
A boat moves at the speed $v'$ relative to the water of a river of width $d$. The water flows at the speed $u$, larger than $v'$, the same at all points.

1. Show that the boat cannot cross the river at right angles to the banks.
2. Show that the boat lands the least distance downstream when its velocity relative to the water is at right angles to its velocity relative to the ground. Find that distance.
3. Take $d = \qty{60}{m}$, $u = \qty{2.0}{m/s}$ and $v' = \qty{1.2}{m/s}$. Find the heading, the least drift and the time of the crossing.
:::

---
title: Angular quantities
---

Up to now we treated each body as a point, or followed only its centre of mass. That is enough for a box that slides, but not for a wheel. A wheel on a fixed axle can turn fast while its centre stays at rest. To describe the turn we need new quantities: an angle that tells how far the body has turned, and its rates of change.

## The rigid body and its angle

::: definition def:rigid-body (Rigid body)
A **rigid body** is a body in which the distance between any two points stays the same while the body moves.
:::

No real body is rigid. A wheel bends a little under load, and a can of soup carries a liquid that flows. But for many bodies the change of shape is too small to matter, and the model of a rigid body gives good results. We first study a rigid body that turns about a fixed axis, such as a door on its hinges or a fan on its shaft.

When a rigid body turns about a fixed axis, each of its points moves on a circle about the axis. The circles lie in planes at right angles to the axis, and their centres lie on the axis. @fig:rigid-body-axis shows a flat body seen along its axis. Draw a line on the body from the axis O to a point P. While the body turns, the line turns with it. All lines of the body turn by the same angle in the same time, because the distances between the points do not change. So one angle describes the position of the whole body.

::: figure fig:rigid-body-axis {fig=m1-08-rigid-body-axis width=0.7}
A flat rigid body turns about a fixed axis through O, at right angles to the page. The line OP of the body makes the angle $\theta$ with a fixed reference line. The points P and Q move on circles about O. The faint copy shows the body a moment earlier.
:::

::: definition def:angular-position (Angular position)
The **angular position** $\theta$ of a body that turns about a fixed axis is the angle from a fixed reference line to a line fixed in the body, both at right angles to the axis. We choose one sense of turn as positive, counterclockwise in the figures of this chapter, and we measure $\theta$ in radians.
:::

The radian is the natural unit of angle. On a circle of radius $r$, an angle $\theta$ at the centre cuts an arc of length
$$ s = r\theta . $$ {#eq:arc-length}
@eq:arc-length is the definition of the angle in radians: $\theta = s/r$. One radian is the angle whose arc is as long as the radius, about $\qty{57.3}{°}$, as @fig:radian shows. A full turn has the arc $2\pi r$, so it is $2\pi$ rad. The radian is a ratio of two lengths, so it has no dimension, and we may drop the unit "rad" in a product. An angle in degrees does not obey @eq:arc-length. All the formulas of this chapter need the angle in radians.

::: figure fig:radian {fig=m1-08-radian width=0.75}
(a) An angle $\theta$ at the centre of a circle of radius $r$ cuts the arc $s = r\theta$. (b) One radian is the angle whose arc is as long as the radius, about $\qty{57.3}{°}$.
:::

## Angular velocity and angular acceleration

The body turns, and its angle changes with time. The angular velocity is the rate of change of the angle,
$$ \omega = \frac{\mathrm{d}\theta}{\mathrm{d}t} , $$ {#eq:angular-velocity}
in rad/s. It is positive when the body turns counterclockwise. Its size $\lvert\omega\rvert$ is the angular speed. Engineers often give the angular speed in turns per minute (rpm). One turn per minute is $2\pi/\qty{60}{s} = \qty{0.105}{rad/s}$.

::: definition def:angular-acceleration (Angular acceleration)
The **angular acceleration** of a body that turns about a fixed axis is the rate of change of its angular velocity,
$$ \alpha = \frac{\mathrm{d}\omega}{\mathrm{d}t} = \frac{\mathrm{d}^2\theta}{\mathrm{d}t^2} , $$ {#eq:angular-acceleration}
in rad/s².
:::

The three quantities $\theta$, $\omega$ and $\alpha$ play the parts of the position $x$, the velocity $v_x$ and the acceleration $a_x$ of motion on a line. The calculus is the same, so the results of Chapter 1 carry over with new letters. When $\alpha$ is constant, the integration of Chapter 1 gives
$$ \omega = \omega_0 + \alpha t, \qquad \theta = \theta_0 + \omega_0 t + \tfrac12\alpha t^2, \qquad \omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0) . $$ {#eq:constant-alpha}

::: example ex:fan-stops (A fan that stops)
A fan turns at 1200 rpm. You switch it off, and it stops in $t = \qty{8.0}{s}$ at a constant angular acceleration. Find $\alpha$, and the number of turns that the fan makes before it stops.

*Estimate.* 1200 rpm is 20 turns per second. At a mean of 10 turns per second for $\qty{8}{s}$, the fan makes about 80 turns.

*Solution.* The first angular velocity is $\omega_0 = 1200 \times 2\pi/\qty{60}{s} = \qty{125.7}{rad/s}$. The fan stops at $t = \qty{8.0}{s}$, so @eq:constant-alpha gives
$$ \alpha = \frac{0 - \omega_0}{t} = -\frac{\qty{125.7}{rad/s}}{\qty{8.0}{s}} = \qty{-15.7}{rad/s^2} . $$
The angle in that time is
$$ \theta - \theta_0 = \omega_0 t + \tfrac12\alpha t^2 = \qty{1005.31}{rad} - \qty{502.65}{rad} = \qty{502.7}{rad} , $$
which is $502.7/(2\pi) = 80.0$ turns. @fig:angular-kinematics-graphs shows $\alpha$, $\omega$ and $\theta$ against time.

*Check.* The angle is the mean angular velocity times the time, $\tfrac12 \times \qty{125.7}{rad/s} \times \qty{8.0}{s} \approx \qty{503}{rad}$, as for a car that brakes at a constant rate. The sign of $\alpha$ is opposite to the sign of $\omega$, so the fan slows down.
:::

::: figure fig:angular-kinematics-graphs {fig=m1-08-angular-kinematics-graphs width=1}
The fan of @ex:fan-stops. (a) The angular acceleration is $\qty{-15.7}{rad/s^2}$ until the fan stops at $\qty{8}{s}$. (b) The angular velocity falls on a straight line from $\qty{125.7}{rad/s}$ to zero. (c) The angle grows on a parabola and stops at $\qty{502.7}{rad}$, 80 turns.
:::

## The speed and the acceleration of a point

A point P of the body at the distance $r$ from the axis moves on a circle of radius $r$. Its arc length from the reference line is $s = r\theta$, and $r$ does not change. The derivatives of $s$ give the speed of P along its circle and the part of its acceleration along the circle.

::: derivation der:v-omega-r (The speed and the acceleration of a point of a turning body)
Differentiate $s = r\theta$ with respect to time, with $r$ constant:
$$ v = \frac{\mathrm{d}s}{\mathrm{d}t} = r\frac{\mathrm{d}\theta}{\mathrm{d}t} = \omega r . $$
The velocity of P points along its circle, at a right angle to the radius. Differentiate once more:
$$ a_\parallel = \frac{\mathrm{d}v}{\mathrm{d}t} = \alpha r . $$
The path of P is a circle of radius $r$, so its radius of curvature is $r$, and @eq:acceleration-parts gives the part of the acceleration toward the centre: $a_\perp = v^2/r = \omega^2 r$.
:::

So a point at the distance $r$ from the axis has
$$ v = \omega r, \qquad a_\parallel = \alpha r, \qquad a_\perp = \omega^2 r . $$ {#eq:v-omega-r}
All the points of a rigid body share one $\omega$ and one $\alpha$, but their speeds grow in proportion to their distance from the axis, as @fig:v-equals-omega-r shows. A point on the axis does not move. @fig:tangential-radial-accel shows the two parts of the acceleration of a point on the rim of a wheel that speeds up. The part $a_\parallel$ along the circle changes the speed. The part $a_\perp$ toward the axis turns the velocity. It is present even when $\omega$ is constant.

::: figure fig:v-equals-omega-r {fig=m1-08-v-equals-omega-r width=1 interactive=v-equals-omega-r}
(a) The velocities of points of a disc that turns counterclockwise. Each velocity is at a right angle to the radius, and its size is $\omega r$. (b) The speed $v$ against the distance $r$ from the axis is a straight line through the origin, with the slope $\omega$.
:::

::: figure fig:tangential-radial-accel {fig=m1-08-tangential-radial-accel width=0.55}
A point P on the rim of a wheel that turns counterclockwise and speeds up. Its acceleration $\mathbf{a}$ has a part $a_\parallel = \alpha r$ along the velocity and a part $a_\perp = \omega^2 r$ toward the axis.
:::

::: example ex:fan-tip (The tip of the fan blade)
The tips of the blades of the fan of @ex:fan-stops are at $r = \qty{0.15}{m}$ from the axis. At the instant when you switch the fan off, find the speed of a tip and the two parts of its acceleration.

<!-- phb:allow N001 phb does not read the subscripts \parallel and \perp, and the results are checked by hand -->
*Solution.* By @eq:v-omega-r, $v = \omega_0 r = \qty{125.66}{rad/s} \times \qty{0.15}{m} = \qty{18.85}{m/s}$, about $\qty{68}{km/h}$. The part toward the axis is $a_\perp = \omega_0^2 r = (\qty{125.7}{rad/s})^2 \times \qty{0.15}{m} = \qty{2370}{m/s^2}$, about $240\,g$. The part along the circle is $a_\parallel = \alpha r = \qty{-15.7}{rad/s^2} \times \qty{0.15}{m} = \qty{-2.36}{m/s^2}$.

*Check.* The part toward the axis is 1000 times larger than the part along the circle. The material of the blade must pull each tip toward the axis with a force of about $240$ times its weight. A fan that breaks throws the pieces along the tangent, at the speed $v$.
:::

## The angular velocity as a vector

A number with a sign is enough for a turn about one fixed axis. In space, the axis itself has a direction, and we use a vector. The vector $\boldsymbol{\omega}$ points along the axis, and its size is the angular speed. Its sense comes from the right-hand rule: curl the fingers of the right hand in the sense of the turn, and the thumb points along $\boldsymbol{\omega}$. A wheel that turns counterclockwise when you look down on it has $\boldsymbol{\omega}$ pointing up, as @fig:right-hand-rule shows.

::: figure fig:right-hand-rule {fig=m1-08-right-hand-rule width=0.75}
The sense of the angular velocity. (a) Seen from above, the disc turns counterclockwise, and $\boldsymbol{\omega}$ points up. (b) Seen from above, the disc turns clockwise, and $\boldsymbol{\omega}$ points down.
:::

With the vector, the velocity of a point at the position $\mathbf{r}$ from a point on the axis is $\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r}$. Its size is $\omega r\sin\phi$, where $r\sin\phi$ is the distance of the point from the axis, so it agrees with @eq:v-omega-r. For a fixed axis, the angular acceleration $\boldsymbol{\alpha} = \mathrm{d}\boldsymbol{\omega}/\mathrm{d}t$ also points along the axis: up when the body speeds up in the sense of @fig:right-hand-rule (a), and down when it slows down. Chapter 9 uses the vectors when the axis itself turns.

::: check chk:angular-quantities
1. A wheel turns through 3.0 turns. What is the angle in radians? A point on its rim is $\qty{0.30}{m}$ from the axis. How far does it move?
2. A drill turns at 3000 rpm. What is its angular velocity in rad/s?
3. Two points of a disc are at $\qty{5}{cm}$ and $\qty{10}{cm}$ from its axis. Compare their angular velocities, their speeds and their accelerations toward the axis.
4. A wheel turns at a constant angular velocity. Does a point of its rim have an acceleration? In which direction?
5. Seen from above, a merry-go-round turns clockwise. In which direction does $\boldsymbol{\omega}$ point?
:::

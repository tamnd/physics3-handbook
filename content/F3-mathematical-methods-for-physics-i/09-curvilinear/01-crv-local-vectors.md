---
title: Unit vectors that turn
---

On a flat map, east is the same direction everywhere. Round a centre it is not. Stand on a merry-go-round and point away from its axis: as the ride turns, your arm points to a new direction of the room each moment. Polar coordinates describe a point of the plane by its distance $r$ from the origin and its angle $\varphi$ from the $x$ axis, as in @eq:mul-polar. This section gives each point its own pair of directions, finds how they turn, and uses them to write the velocity and the acceleration of a body that moves on a curve.

## Two directions at each point

At a point with the polar coordinates $r$ and $\varphi$, two directions are natural. The first points away from the origin, the way the point moves when $r$ grows and $\varphi$ stays. The second points the way the point moves when $\varphi$ grows and $r$ stays: along the circle through the point, counterclockwise. Their unit vectors are
$$ \hat{\mathbf{r}} = \cos\varphi\,\hat{\mathbf{x}} + \sin\varphi\,\hat{\mathbf{y}} , \qquad \hat{\boldsymbol{\varphi}} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} . $$ {#eq:crv-polar-unit}
Each has the length $\sqrt{\cos^2\varphi + \sin^2\varphi} = 1$, and their dot product is $-\cos\varphi\sin\varphi + \sin\varphi\cos\varphi = 0$, so they are at right angles. They are **local unit vectors**: unit vectors that belong to a point and change with it. At $\varphi = 0$ they are $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$; at $\varphi = 90^\circ$ they are $\hat{\mathbf{y}}$ and $-\hat{\mathbf{x}}$ (@fig:crv-polar-vectors).

::: figure fig:crv-polar-vectors {fig=f3-09-polar-vectors width=0.8}
The pair $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ at four points of the plane. Each pair is at right angles, and the pairs at points with the same $\varphi$ are the same, whatever $r$ is.
:::

The pair depends on $\varphi$ only. Two points on one ray from the origin have the same $\hat{\mathbf{r}}$ and the same $\hat{\boldsymbol{\varphi}}$, and at the origin itself neither is defined. A vector at the point can be written in the pair as $\mathbf{F} = F_r\,\hat{\mathbf{r}} + F_\varphi\,\hat{\boldsymbol{\varphi}}$, with $F_r = \mathbf{F} \cdot \hat{\mathbf{r}}$ and $F_\varphi = \mathbf{F} \cdot \hat{\boldsymbol{\varphi}}$, because the pair is at right angles. The position of the point itself is $\mathbf{r} = r\,\hat{\mathbf{r}}$: it has no part along $\hat{\boldsymbol{\varphi}}$.

## How the pair turns

Differentiate @eq:crv-polar-unit with respect to $\varphi$. The derivative of $\cos\varphi$ is $-\sin\varphi$ and that of $\sin\varphi$ is $\cos\varphi$, so
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}\varphi} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} = \hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}\varphi} = -\cos\varphi\,\hat{\mathbf{x}} - \sin\varphi\,\hat{\mathbf{y}} = -\hat{\mathbf{r}} . $$ {#eq:crv-unit-derivatives}
@fig:crv-turning shows why. When the point moves round by the small angle $\mathrm{d}\varphi$, the unit vector $\hat{\mathbf{r}}$ turns by the same angle. Its tip moves along a circle of radius 1, by the small distance $\mathrm{d}\varphi$, in the direction of $\hat{\boldsymbol{\varphi}}$. The tip of $\hat{\boldsymbol{\varphi}}$ moves by $\mathrm{d}\varphi$ too, toward the origin, in the direction of $-\hat{\mathbf{r}}$. A unit vector cannot grow, so each change is at right angles to the vector itself.

::: figure fig:crv-turning {fig=f3-09-turning width=1 interactive=turning-vectors}
(a) A point moves round the origin by the angle $\mathrm{d}\varphi$, and its $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ turn with it. (b) The two vectors $\hat{\mathbf{r}}$ drawn from one point: their difference $\mathrm{d}\hat{\mathbf{r}}$ has the length $\mathrm{d}\varphi$ and points along $\hat{\boldsymbol{\varphi}}$. On the site you drag the point round the plane, and the pair follows it.
:::

Now let the point move with time, so that $r(t)$ and $\varphi(t)$ change. Write a dot for the derivative with respect to $t$: $\dot r = \mathrm{d}r/\mathrm{d}t$ and $\dot\varphi = \mathrm{d}\varphi/\mathrm{d}t$, the rate of turning. The unit vectors depend on $t$ through $\varphi$ only, so the chain rule and @eq:crv-unit-derivatives give
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot\varphi\,\hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}t} = -\dot\varphi\,\hat{\mathbf{r}} . $$ {#eq:crv-unit-rates}

## Velocity and acceleration

The position is $\mathbf{r} = r\,\hat{\mathbf{r}}$, a product of two things that change. The rule for the derivative of a product and @eq:crv-unit-rates give the velocity:
$$ \mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\,\frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot r\,\hat{\mathbf{r}} + r\dot\varphi\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-velocity}
The first part is the speed away from the origin. The second is the speed round it: a point at the distance $r$ that turns at $\dot\varphi$ moves along its circle at $r\dot\varphi$, as a point on a turning wheel does.

Differentiate once more, again as products. The first part gives $\ddot r\,\hat{\mathbf{r}} + \dot r\dot\varphi\,\hat{\boldsymbol{\varphi}}$. The second part, $r\dot\varphi\,\hat{\boldsymbol{\varphi}}$, has three factors that change, and gives $\dot r\dot\varphi\,\hat{\boldsymbol{\varphi}} + r\ddot\varphi\,\hat{\boldsymbol{\varphi}} - r\dot\varphi^2\,\hat{\mathbf{r}}$, where the last term comes from $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = -\dot\varphi\,\hat{\mathbf{r}}$. Collect the terms along each unit vector:
$$ \mathbf{a} = \bigl(\ddot r - r\dot\varphi^2\bigr)\,\hat{\mathbf{r}} + \bigl(r\ddot\varphi + 2\dot r\dot\varphi\bigr)\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-acceleration}
Each of the four terms has a meaning. $\ddot r$ is the rate at which the speed away from the origin grows. $-r\dot\varphi^2$ is the *centripetal* term: a body on a circle, with $r$ fixed, still has an acceleration toward the centre, of the size $v^2/r$ with $v = r\dot\varphi$. $r\ddot\varphi$ is the rate at which the speed round the circle grows when $\dot\varphi$ grows. $2\dot r\dot\varphi$ is the *Coriolis term*. It has two equal halves: one $\dot r\dot\varphi$ comes from the turning of $\hat{\mathbf{r}}$, which swings the outward velocity $\dot r\,\hat{\mathbf{r}}$ round, and the other from the growth of $r$, which makes the speed $r\dot\varphi$ round the circle larger at a fixed rate of turning.

::: example ex:crv-car (A car that speeds up on a curve)
A car drives round a curve that is an arc of a circle of radius $R = \qty{50}{m}$. At one moment its speed is $v = \qty{12.0}{m/s}$, and it speeds up at \qty{1.5}{m/s^2} (@fig:crv-car-curve). Find its acceleration at that moment.

*Estimate.* The turn by itself needs $v^2/R$, about $144/50 \approx 3$ in \unit{m/s^2}, toward the centre; the speeding up adds about 1.5 along the road. The total is a little more than 3, pointing inward and a little forward.

*Rates.* Put the origin at the centre of the arc. Then $r = R$ is constant, so $\dot r = \ddot r = 0$. The speed is $v = R\dot\varphi$, so $\dot\varphi = v/R = \qty{0.240}{rad/s}$, and the rate at which the speed grows is $R\ddot\varphi$, so $\ddot\varphi = (\qty{1.5}{m/s^2})/R = \qty{0.0300}{rad/s^2}$.

*Acceleration.* By @eq:crv-polar-acceleration,
$$ a_r = -R\dot\varphi^2 = -(\qty{50}{m})(\qty{0.240}{rad/s})^2 = \qty{-2.88}{m/s^2} , \qquad a_\varphi = R\ddot\varphi = \qty{1.50}{m/s^2} . $$
The Coriolis term is zero, because $\dot r = 0$. The size is $\sqrt{2.88^2 + 1.50^2} = \qty{3.25}{m/s^2}$, at the angle $\arctan(1.50/2.88) = 27.5^\circ$ from the direction to the centre, toward the front of the car.

*Check.* The radial part is $v^2/R = 144/50 = 2.88$ in \unit{m/s^2}, the centripetal acceleration of school physics. The tyres must give the whole force $m\,(\qty{3.25}{m/s^2})$ by friction, so on a flat road the coefficient of static friction must be at least $a/g = 0.33$, with $g = \const{g}$. Two seconds later, at \qty{15.0}{m/s}, the radial part by itself is \qty{4.50}{m/s^2}.
:::

::: figure fig:crv-car-curve {fig=f3-09-car-curve width=1 interactive=car-curve}
(a) A car on a curve of radius \qty{50}{m}, with its velocity along the road and its acceleration split into the part toward the centre and the part along the road. (b) The two parts and their sum as the car speeds up, against the speed. On the site a slider sets the speed, and the two parts and the angle of the sum follow.
:::

The car of the example moves on a circle, and two of the four terms vanish. A body that moves out along a turning arm, as a bead on a rod that turns, has $\dot r \ne 0$ and $\dot\varphi \ne 0$ at once, and needs the Coriolis term: the rod must push the bead sideways, at the rate $2\dot r\dot\varphi$ per unit of mass, to keep it on the rod. @exr:crv-turntable-walk asks for this push on a person who walks out on a turning platform.

::: check chk:crv-local-vectors
1. Write $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ at $\varphi = 180^\circ$ in terms of $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$.
2. Write the vector $\mathbf{F} = 3\,\hat{\mathbf{x}}$ in the pair $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\varphi}}$ at the point with $\varphi = 30^\circ$.
3. A body moves on the ray $\varphi = 45^\circ$ away from the origin at \qty{2.0}{m/s}. Which terms of @eq:crv-polar-acceleration are not zero?
4. A point moves on a circle of radius \qty{0.30}{m} at \qty{2.0}{rad/s}, at a steady rate. Find its acceleration from @eq:crv-polar-acceleration.
:::

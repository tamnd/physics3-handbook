---
title: Unit vectors that turn
---

Stand on a merry-go-round and point away from its axis. You keep your arm still, and yet it sweeps round: first it points at the ticket booth, then at the trees, then at the street. "Away from the axis" is one direction for you and a changing one for a friend on the ground. Polar coordinates have the same feature. They fix a point of the plane by its distance $r$ from the origin and its angle $\varphi$ from the $x$ axis (@eq:mul-polar), and at each angle "away from the origin" is another direction. So we give each point its own pair of directions and find how the pair turns. With it you can write the velocity and the acceleration of a body on a curve.

## Two directions at each point

Take a point with the polar coordinates $r$ and $\varphi$. Let $r$ grow and keep $\varphi$, and the point moves away from the origin. Let $\varphi$ grow and keep $r$, and it moves along its circle, counterclockwise. These are the two natural directions at the point, and their unit vectors are
$$ \hat{\mathbf{r}} = \cos\varphi\,\hat{\mathbf{x}} + \sin\varphi\,\hat{\mathbf{y}} , \qquad \hat{\boldsymbol{\varphi}} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} . $$ {#eq:crv-polar-unit}
Each has the length $\sqrt{\cos^2\varphi + \sin^2\varphi} = 1$, and their dot product is $-\cos\varphi\sin\varphi + \sin\varphi\cos\varphi = 0$, so they are at right angles. We call them **local unit vectors**, because they belong to one point and change from point to point. At $\varphi = 0$ they are $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$; at $\varphi = 90^\circ$ they are $\hat{\mathbf{y}}$ and $-\hat{\mathbf{x}}$ (@fig:crv-polar-vectors).

::: figure fig:crv-polar-vectors {fig=f3-09-polar-vectors width=0.8}
The pair $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ at four points of the plane. Each pair is at right angles, and the pairs at points with the same $\varphi$ are the same, whatever $r$ is.
:::

The pair depends on $\varphi$ only, so all points on one ray from the origin share the same two vectors. At the origin itself neither is defined. Any vector at the point can be written in the pair as $\mathbf{F} = F_r\,\hat{\mathbf{r}} + F_\varphi\,\hat{\boldsymbol{\varphi}}$, with $F_r = \mathbf{F} \cdot \hat{\mathbf{r}}$ and $F_\varphi = \mathbf{F} \cdot \hat{\boldsymbol{\varphi}}$, because the pair is at right angles. The position of the point is $\mathbf{r} = r\,\hat{\mathbf{r}}$, with no part along $\hat{\boldsymbol{\varphi}}$.

## How the pair turns

Differentiate @eq:crv-polar-unit with respect to $\varphi$. The derivative of $\cos\varphi$ is $-\sin\varphi$ and that of $\sin\varphi$ is $\cos\varphi$, so
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}\varphi} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} = \hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}\varphi} = -\cos\varphi\,\hat{\mathbf{x}} - \sin\varphi\,\hat{\mathbf{y}} = -\hat{\mathbf{r}} . $$ {#eq:crv-unit-derivatives}
You can see the same thing in @fig:crv-turning, without any derivative. When the point moves round by the small angle $\mathrm{d}\varphi$, the unit vector $\hat{\mathbf{r}}$ turns by the same angle. Its tip moves on a circle of radius 1, so it goes the small distance $\mathrm{d}\varphi$, in the direction of $\hat{\boldsymbol{\varphi}}$. The tip of $\hat{\boldsymbol{\varphi}}$ goes as far, but toward the origin, in the direction of $-\hat{\mathbf{r}}$. A unit vector can turn but cannot grow, so each change is at right angles to the vector itself.

::: figure fig:crv-turning {fig=f3-09-turning width=1 interactive=turning-vectors}
(a) A point moves round the origin by the angle $\mathrm{d}\varphi$, and its $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ turn with it. (b) The two vectors $\hat{\mathbf{r}}$ drawn from one point: their difference $\mathrm{d}\hat{\mathbf{r}}$ has the length $\mathrm{d}\varphi$ and points along $\hat{\boldsymbol{\varphi}}$.
:::

Now let the point move, so that $r(t)$ and $\varphi(t)$ change with time. A dot stands for the derivative with respect to $t$: $\dot r = \mathrm{d}r/\mathrm{d}t$, and $\dot\varphi = \mathrm{d}\varphi/\mathrm{d}t$ is the rate of turning. The unit vectors depend on $t$ through $\varphi$ only, so the chain rule and @eq:crv-unit-derivatives give
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot\varphi\,\hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}t} = -\dot\varphi\,\hat{\mathbf{r}} . $$ {#eq:crv-unit-rates}

## Velocity and acceleration

In $\mathbf{r} = r\,\hat{\mathbf{r}}$ both factors change, so the velocity comes from the product rule and @eq:crv-unit-rates:
$$ \mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\,\frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot r\,\hat{\mathbf{r}} + r\dot\varphi\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-velocity}
The first part is the speed away from the origin. The second is the speed round it. A point at the distance $r$ that turns at the rate $\dot\varphi$ moves along its circle at $r\dot\varphi$, like a point on a turning wheel.

Differentiate once more with the same rule. The first part gives $\ddot r\,\hat{\mathbf{r}} + \dot r\dot\varphi\,\hat{\boldsymbol{\varphi}}$. The second part, $r\dot\varphi\,\hat{\boldsymbol{\varphi}}$, has three factors that change, and gives $\dot r\dot\varphi\,\hat{\boldsymbol{\varphi}} + r\ddot\varphi\,\hat{\boldsymbol{\varphi}} - r\dot\varphi^2\,\hat{\mathbf{r}}$, where the last term comes from $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = -\dot\varphi\,\hat{\mathbf{r}}$. Now collect the terms along each unit vector:
$$ \mathbf{a} = \bigl(\ddot r - r\dot\varphi^2\bigr)\,\hat{\mathbf{r}} + \bigl(r\ddot\varphi + 2\dot r\dot\varphi\bigr)\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-acceleration}
Each of the four terms has a meaning. $\ddot r$ says how fast the speed away from the origin grows. $-r\dot\varphi^2$ is the *centripetal* term. A body on a circle, with $r$ fixed, still has this acceleration toward the centre, and its size is $v^2/r$ with $v = r\dot\varphi$. $r\ddot\varphi$ says how fast the speed round the circle grows when the turning speeds up. $2\dot r\dot\varphi$ is the *Coriolis term*, and it has two equal halves. One $\dot r\dot\varphi$ comes from the turning of $\hat{\mathbf{r}}$, which swings the outward velocity $\dot r\,\hat{\mathbf{r}}$ round. The other comes from the growth of $r$: farther out, the same rate of turning means a larger speed $r\dot\varphi$.

::: example ex:crv-car (A car that speeds up on a curve)
A car drives round a curve that is an arc of a circle of radius $R = \qty{50}{m}$. At one moment its speed is $v = \qty{12.0}{m/s}$, and it speeds up at \qty{1.5}{m/s^2} (@fig:crv-car-curve). Find its acceleration at that moment.

*Estimate.* The turn by itself needs $v^2/R$, about $144/50 \approx 3$ in \unit{m/s^2}, toward the centre. The speeding up adds about 1.5 along the road. So we expect a little more than 3, pointing inward and somewhat forward.

*Rates.* Put the origin at the centre of the arc. Then $r = R$ is constant, so $\dot r = \ddot r = 0$. The speed is $v = R\dot\varphi$, so $\dot\varphi = v/R = \qty{0.240}{rad/s}$, and the rate at which the speed grows is $R\ddot\varphi$, so $\ddot\varphi = (\qty{1.5}{m/s^2})/R = \qty{0.0300}{rad/s^2}$.

*Acceleration.* By @eq:crv-polar-acceleration,
$$ a_r = -R\dot\varphi^2 = -(\qty{50}{m})(\qty{0.240}{rad/s})^2 = \qty{-2.88}{m/s^2} , \qquad a_\varphi = R\ddot\varphi = \qty{1.50}{m/s^2} . $$
The Coriolis term is zero, because $\dot r = 0$. The size is $\sqrt{2.88^2 + 1.50^2} = \qty{3.25}{m/s^2}$, at the angle $\arctan(1.50/2.88) = 27.5^\circ$ from the direction to the centre, toward the front of the car.

*Check.* The radial part is $v^2/R = 144/50 = 2.88$ in \unit{m/s^2}, the centripetal acceleration of school physics. The tyres must give the whole force $m\,(\qty{3.25}{m/s^2})$ by friction, so on a flat road the coefficient of static friction must be at least $a/g = 0.33$, with $g = \const{g}$. Two seconds later, at \qty{15.0}{m/s}, the radial part by itself is \qty{4.50}{m/s^2}.
:::

::: figure fig:crv-car-curve {fig=f3-09-car-curve width=1 interactive=car-curve}
(a) A car on a curve of radius \qty{50}{m}, with its velocity along the road and its acceleration split into the part toward the centre and the part along the road. (b) The two parts and their sum as the car speeds up, against the speed.
:::

The car moves on a circle, so two of the four terms vanish. Now think of a bead that slides out along a turning rod. It has $\dot r \ne 0$ and $\dot\varphi \ne 0$ at once, and the Coriolis term is there. If the rod turns at a steady rate, it must push the bead sideways with the force $2\dot r\dot\varphi$ per unit of mass. In @exr:crv-turntable-walk you find this push for a person who walks out on a turning platform.

::: check chk:crv-local-vectors
1. Write $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ at $\varphi = 180^\circ$ in terms of $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$.
2. Write the vector $\mathbf{F} = 3\,\hat{\mathbf{x}}$ in the pair $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\varphi}}$ at the point with $\varphi = 30^\circ$.
3. A body moves on the ray $\varphi = 45^\circ$ away from the origin at \qty{2.0}{m/s}. Which terms of @eq:crv-polar-acceleration are not zero?
4. A point moves on a circle of radius \qty{0.30}{m} at \qty{2.0}{rad/s}, at a steady rate. Find its acceleration from @eq:crv-polar-acceleration.
:::

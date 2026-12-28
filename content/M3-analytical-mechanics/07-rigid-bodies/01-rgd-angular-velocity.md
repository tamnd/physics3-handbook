---
title: How a body turns
---

A tossed phone flies on a parabola while it turns, and every point of it moves in its own way. A corner may move at several metres per second while the centre hardly moves at the top of the throw. Still, the phone is rigid, so all these velocities must fit together. This section shows that six numbers give the place of a rigid body. One vector, the angular velocity, then gives the turning part of every velocity at once.

## Six numbers

A [[rigid-body|rigid body]] has six degrees of freedom (@sec:cns-degrees-of-freedom). Three give the place of one of its points, and three give the way it is turned. Pick a point $C$ of the body, often its centre of mass. Then pick three axes at right angles that are fixed in the body and turn with it. A point of the body has fixed coordinates $\mathbf{s}$ in these body axes. In the axes of the room its place is

$$ \mathbf{r} = \mathbf{r}_C + \mathsf{R}\,\mathbf{s} , $$ {#eq:rgd-place}

where $\mathsf{R}$ is the rotation matrix that takes the body axes to the room axes. Its columns are the three body axes, written in room coordinates. They are unit vectors at right angles, so $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{1}$, and they stay right-handed, so $\det\mathsf{R} = 1$. The nine entries of $\mathsf{R}$ obey six conditions: three lengths and three right angles. That leaves three numbers for the turn and three for $\mathbf{r}_C$, six in all.

How you pick the three numbers of the turn is a matter of taste. Chapter 8 uses the three angles of Euler. For the velocities you need no angles at all.

## The angular velocity

Take the rate of change of @eq:rgd-place. The coordinates $\mathbf{s}$ are fixed, so $\dot{\mathbf{r}} = \dot{\mathbf{r}}_C + \dot{\mathsf{R}}\,\mathbf{s}$. Write $\mathbf{s} = \mathsf{R}^\mathsf{T}(\mathbf{r} - \mathbf{r}_C)$, and the velocity of the point becomes

$$ \mathbf{v} = \mathbf{v}_C + \mathsf{W}(\mathbf{r} - \mathbf{r}_C) , \qquad \mathsf{W} = \dot{\mathsf{R}}\,\mathsf{R}^\mathsf{T} . $$

The matrix $\mathsf{W}$ has a special form, and that form is the whole point.

::: derivation der:rgd-omega (The turning part of a velocity is a cross product)
Take the rate of change of $\mathsf{R}\mathsf{R}^\mathsf{T} = \mathsf{1}$. It gives $\dot{\mathsf{R}}\mathsf{R}^\mathsf{T} + \mathsf{R}\dot{\mathsf{R}}^\mathsf{T} = 0$, that is $\mathsf{W} + \mathsf{W}^\mathsf{T} = 0$. So $\mathsf{W}$ is antisymmetric. Its diagonal is zero, and its entries below the diagonal are those above it with a minus sign. Only three numbers are left. Call them $\omega_1$, $\omega_2$, $\omega_3$ and place them as
$$ \mathsf{W} = \begin{pmatrix} 0 & -\omega_3 & \omega_2 \\ \omega_3 & 0 & -\omega_1 \\ -\omega_2 & \omega_1 & 0 \end{pmatrix} . $$
Multiply out $\mathsf{W}\mathbf{x}$ for any vector $\mathbf{x}$. The first entry is $\omega_2x_3 - \omega_3x_2$, which is the first entry of $\boldsymbol\omega\times\mathbf{x}$, and the other two follow in the same way. So $\mathsf{W}\mathbf{x} = \boldsymbol\omega\times\mathbf{x}$ for every $\mathbf{x}$.
:::

The vector $\boldsymbol\omega$ is the angular velocity of the body, and every point of the body moves with

$$ \mathbf{v} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C) . $$ {#eq:rgd-velocity}

The first term is the same for all points. The second is a turn about an axis through $C$ along $\boldsymbol\omega$, at the rate $\lvert\boldsymbol\omega\rvert$ (@fig:rgd-velocity (a)). For a turn about the fixed axis $z$ by the angle $\varphi(t)$, the matrix $\mathsf{W}$ has only the entries $\mp\dot\varphi$ in its corner, so $\boldsymbol\omega = (0, 0, \dot\varphi)$. A point at the distance $\rho$ from the axis then has the speed $\dot\varphi\rho$, the rule $v = \omega r$ of M1 (@eq:v-omega-r).

The vector $\boldsymbol\omega$ belongs to the body, not to the point $C$. Take another point $C'$ of the body. By @eq:rgd-velocity it moves with $\mathbf{v}_{C'} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r}_{C'} - \mathbf{r}_C)$. Put this into $\mathbf{v}_{C'} + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_{C'})$, and the terms in $\mathbf{r}_{C'}$ cancel. What is left is @eq:rgd-velocity again, with the same $\boldsymbol\omega$. A change of the point changes the first term and leaves the angular velocity as it was.

## Angular velocities add

A body often turns inside something that turns too: a wheel on a car in a bend, a gyroscope on a turning table. Let the frame turn with $\mathsf{R}_\mathrm{f}(t)$ and the body turn in it with $\mathsf{R}_\mathrm{b}(t)$, so that $\mathsf{R} = \mathsf{R}_\mathrm{f}\mathsf{R}_\mathrm{b}$. Then

$$ \dot{\mathsf{R}}\mathsf{R}^\mathsf{T} = \dot{\mathsf{R}}_\mathrm{f}\mathsf{R}_\mathrm{f}^\mathsf{T} + \mathsf{R}_\mathrm{f}\bigl(\dot{\mathsf{R}}_\mathrm{b}\mathsf{R}_\mathrm{b}^\mathsf{T}\bigr)\mathsf{R}_\mathrm{f}^\mathsf{T} . $$

The first term is the angular velocity $\boldsymbol\Omega$ of the frame. The second is the angular velocity of the body in the frame, written in room axes. So the two add as vectors, $\boldsymbol\omega = \boldsymbol\Omega + \boldsymbol\omega_\mathrm{rel}$. M1 used the same rule for a point in a turning frame, $\mathbf{v} = \mathbf{v}' + \boldsymbol\Omega\times\mathbf{r}$ (@eq:rotating-velocity). Finite turns do not add in this way, because two turns about different axes give different results in the two orders. Rates of turning do add, because over a short time each turn is small.

::: figure fig:rgd-velocity {fig=m3-07-velocity width=1}
(a) The velocities of four points of a phone in flight. Each is the velocity $\mathbf{v}_C$ of the centre plus the turning part $\boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C)$, which grows with the distance from the axis. (b) A wheel of radius \qty{0.30}{m} rolls at \qty{15}{m/s} round a bend of radius \qty{50}{m}, seen from behind. Its angular velocity is the spin along the axle plus the slow turn about the upright axis of the bend. The points of the wheel at rest at this instant lie on the dashed line. It runs from the contact point to the axis of the bend at the height of the hub.
:::

::: example ex:rgd-wheel (A wheel in a bend)
*Problem.* A car drives at $v = \qty{15}{m/s}$ round a bend of radius $\rho = \qty{50}{m}$ that turns left. A wheel has the radius $r = \qty{0.30}{m}$ and rolls without slipping. Find the angular velocity of the wheel and the velocity of its top point. Which points of the wheel are at rest at this instant?

*Estimate.* The wheel spins at $v/r = \qty{50}{rad/s}$, and the car turns at $v/\rho = \qty{0.30}{rad/s}$. The turn of the car is small, so $\boldsymbol\omega$ lies almost along the axle.

*Solution.* Take $x$ forward, $y$ to the left, toward the centre of the bend, and $z$ up, with the origin at the contact point. The spin is $(0, v/r, 0)$: with this sign the bottom of the wheel moves backward relative to the hub. The car turns left about the vertical, with $(0, 0, v/\rho)$. They add to
$$ \boldsymbol\omega = \Bigl(0, \frac{v}{r}, \frac{v}{\rho}\Bigr) = (0, 50, 0.30)\,\unit{rad/s} . $$
It points $\arctan(0.30/50) = 0.34^\circ$ above the axle. Take the contact point as $C$. It is at rest, so $\mathbf{v}_C = \mathbf{0}$, and the top point at $(0, 0, 2r)$ moves with
$$ \boldsymbol\omega\times(0, 0, 2r) = \Bigl(\frac{v}{r}\,2r, 0, 0\Bigr) = (30, 0, 0)\,\unit{m/s} , $$
twice the speed of the car. A point is at rest when $\boldsymbol\omega\times\mathbf{r} = \mathbf{0}$, that is when $\mathbf{r}$ lies along $\boldsymbol\omega$. These points form the line through the contact point along $\boldsymbol\omega$. It rises by $r/\rho$ for each unit across. So it reaches the axis of the bend, \qty{50}{m} to the left, at the height $\rho\times r/\rho = r$, the height of the hub (@fig:rgd-velocity).

*Check.* The hub at $(0, 0, r)$ moves with $\boldsymbol\omega\times(0, 0, r) = (v, 0, 0)$, the speed of the car. On a straight road, $\rho \to \infty$, the line of rest lies along the ground and the angular velocity along the axle, as in M1 (@sec:rolling). The units: $\unit{rad/s}\times\unit{m} = \unit{m/s}$.
:::

## Chasles's theorem

The point $C$ in @eq:rgd-velocity can be any point. Some choices make the motion look simpler than others, and one choice makes it as simple as it can be. Split $\mathbf{v}_C$ into a part along $\boldsymbol\omega$ and a part across it. The part across can always be removed by a better choice of $C$. Move from $C$ to the point $P$ with

$$ \mathbf{r}_P - \mathbf{r}_C = \frac{\boldsymbol\omega\times\mathbf{v}_C}{\omega^2} . $$

By @eq:rgd-velocity, $P$ moves with $\mathbf{v}_C + \boldsymbol\omega\times(\boldsymbol\omega\times\mathbf{v}_C)/\omega^2$. The double cross product is $\boldsymbol\omega(\boldsymbol\omega\cdot\mathbf{v}_C) - \omega^2\mathbf{v}_C$, so $\mathbf{v}_P = \boldsymbol\omega(\boldsymbol\omega\cdot\mathbf{v}_C)/\omega^2$, which lies along $\boldsymbol\omega$. Every point on the line through $P$ along $\boldsymbol\omega$ moves with the same velocity. Then the body as a whole moves as a screw does.

::: theorem thm:rgd-chasles (Chasles's theorem)
At each instant the motion of a rigid body is a turn about one line, the screw axis, together with a slide along that line. The slide has the speed $\boldsymbol\omega\cdot\mathbf{v}_C/\omega$, which is the same for every choice of $C$.
:::

This is **Chasles's theorem**. The ratio of slide to turn, $p = \boldsymbol\omega\cdot\mathbf{v}_C/\omega^2$, is the pitch of the screw, the distance it advances in one radian. For a body that moves in a plane, such as a wheel on a straight road, $\mathbf{v}_C$ lies across $\boldsymbol\omega$ and the pitch is zero. The screw axis is then the line of points at rest, the line through the contact point. A phone at the top of its throw has $\mathbf{v}_\mathrm{cm} = \mathbf{0}$, and its screw axis runs through its centre of mass. On the way up, its centre rises while it spins about a level axis. The screw axis then lies to one side of the centre.

::: check chk:rgd-angular-velocity
1. A body turns with $\boldsymbol\omega = (0, 0, 2)\,\unit{rad/s}$ about the origin. Find the velocity of the point $(0.5, 0, 0.3)$ in metres, and say why its height does not count.
2. In @ex:rgd-wheel, what is the velocity of the point of the wheel at the height of the hub, at the front?
3. Two turns about different axes give different results in different orders. Show it with a book: turn it $90^\circ$ about a vertical axis and then about a horizontal one, and then in the other order.
:::

---
title: Coordinates that fit
---

The bead on the hoop has one degree of freedom, yet in $x$ and $y$ it needs two numbers and an equation between them, $x^2 + y^2 = R^2$. Every step of a calculation must then keep the two numbers on the circle. It is easier to pick one number that stays on the circle by itself, the angle. This section makes that idea general, and then solves the bead both ways.

## The angle of the bead

Put the origin at the centre of the hoop, with $y$ up, and measure the angle $\theta$ of the bead from the lowest point, counterclockwise (@fig:cns-hoop-coordinates). Then

$$
x = R\sin\theta , \qquad y = -R\cos\theta .
$$ {#eq:cns-hoop-xy}

Any value of $\theta$ gives a point on the hoop, and every point of the hoop has a value of $\theta$. The constraint is built into the coordinate. You never need to write $x^2 + y^2 = R^2$ again, because $\sin^2\theta + \cos^2\theta = 1$ does it for you.

::: figure fig:cns-hoop-coordinates {fig=m3-01-hoop-coordinates width=0.6}
The bead on the hoop in two descriptions. In $x$ and $y$ it needs two numbers and the equation of the circle. In the angle $\theta$, measured from the lowest point, it needs one number, and every value of $\theta$ is a point on the hoop.
:::

## Generalized coordinates

A system with $n$ degrees of freedom needs $n$ numbers. A set of $n$ numbers $q_1, \ldots, q_n$ that fixes the position of every particle is a set of **generalized coordinates**. Each position is then a function of the $q_j$, and perhaps of the time if a constraint moves:

$$
\mathbf{r}_i = \mathbf{r}_i(q_1, \ldots, q_n, t) , \qquad i = 1, \ldots, N .
$$ {#eq:cns-positions}

The functions are chosen so that the constraints hold for every value of the $q_j$, as @eq:cns-hoop-xy does for the hoop. The $q_j$ need not be lengths or angles. They need not have one unit either. For a bead on a curved wire you may use the height, the arc length along the wire, or the $x$ of the bead, as long as each value fixes one place.

The time $t$ appears in @eq:cns-positions only when a constraint moves, as for a hoop that a motor turns. @sec:cns-holonomic comes back to that case. Until then the constraints are fixed, and the $\mathbf{r}_i$ depend on the $q_j$ and on nothing else.

## Configuration space

Each set of values of $q_1, \ldots, q_n$ is one configuration of the system, one way in which all its parts can be placed. The set of all configurations is the **configuration space** of the system. As the system moves, its configuration traces a path through this space. For the bead the configuration space is the circle of values of $\theta$, with $\theta$ and $\theta + 2\pi$ the same point.

The double pendulum of @ex:cns-double-pendulum-count has two angles, $\theta_1$ of the upper rod and $\theta_2$ of the lower rod, both from the downward vertical (@fig:cns-double-pendulum). Each angle runs round a circle. So a configuration is a point in a square of side $2\pi$, whose opposite edges are the same: leaving through the right edge, you come back through the left. Glue the opposite edges and the square becomes the surface of a ring, a torus (@fig:cns-torus).

::: figure fig:cns-double-pendulum {fig=m3-01-double-pendulum width=0.55}
The double pendulum with its two generalized coordinates, the angles $\theta_1$ and $\theta_2$ of the two rods from the downward vertical. The rods have the lengths $l_1$ and $l_2$, and the bobs the masses $m_1$ and $m_2$.
:::

::: figure fig:cns-torus {fig=m3-01-torus width=1}
The configuration space of the double pendulum. (a) The square of the two angles, from $-\pi$ to $\pi$. The edges with the same marks are one and the same, so a path that leaves through one edge comes back through the other. (b) Glued along those edges, the square becomes a torus. A path once round the torus the long way is a whirl of the upper rod over the top.
:::

The configuration space is not the space in which the bobs move. The bobs move in a plane; the configuration of the pair is a point on a torus. A path on the torus holds the whole motion of both bobs at once.

## Velocities and kinetic energy

How fast does each particle move when the $q_j$ change? Differentiate @eq:cns-positions along a motion. By the chain rule (math3:N2),

$$
\dot{\mathbf{r}}_i = \sum_{j=1}^{n} \frac{\partial\mathbf{r}_i}{\partial q_j}\,\dot q_j + \frac{\partial\mathbf{r}_i}{\partial t} .
$$ {#eq:cns-velocity}

The rates $\dot q_j$ are the generalized velocities. For the bead, @eq:cns-hoop-xy gives $\dot x = R\cos\theta\,\dot\theta$ and $\dot y = R\sin\theta\,\dot\theta$. So the speed is $R\dot\theta$, and the [[kinetic-energy|kinetic energy]] is

$$
K = \tfrac12 m R^2 \dot\theta^2 , \qquad U = -mgR\cos\theta ,
$$ {#eq:cns-hoop-energy}

with the potential energy $U$ measured from the height of the centre.

For fixed constraints, @eq:cns-velocity makes each $\dot{\mathbf{r}}_i$ a sum of terms in the $\dot q_j$. So $K = \sum_i \tfrac12 m_i \dot{\mathbf{r}}_i^{\,2}$ is a sum of products $\dot q_j \dot q_l$, with factors that may depend on the $q$. The double pendulum shows the pattern. Bob 1 is at $(l_1\sin\theta_1, -l_1\cos\theta_1)$, and bob 2 is a further $(l_2\sin\theta_2, -l_2\cos\theta_2)$ away. Square the velocities and add:

$$
K = \tfrac12 (m_1 + m_2)\, l_1^2 \dot\theta_1^2 + \tfrac12 m_2 l_2^2 \dot\theta_2^2 + m_2 l_1 l_2 \cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 ,
$$ {#eq:cns-double-pendulum-k}

$$
U = -(m_1 + m_2)\, g l_1 \cos\theta_1 - m_2 g l_2 \cos\theta_2 .
$$ {#eq:cns-double-pendulum-u}

The last term of $K$ couples the two angles. When the two rods swing together, $\cos(\theta_1 - \theta_2)$ is close to one, and the lower bob moves with the speed of both rods added.

## The bead, solved twice

Now the prediction of @fig:cns-predict. The bead starts at rest at the top, $\theta = \pi$, and slides on a smooth hoop.

::: example ex:cns-hoop-two-ways (The bead on the hoop, two ways)
*Problem.* Find the equation of motion of the bead, and the push of the wire at each angle.

*Solution by Newton's laws.* Two forces act on the bead (@fig:cns-two-ways, left): the weight $mg$ down, and the push $F_\mathrm{N}$ of the wire along the radius, counted positive toward the centre. On a circle of fixed radius $R$, @eq:polar-acceleration has the part $R\ddot\theta$ along the tangent and $R\dot\theta^2$ toward the centre. The second law along the tangent and along the radius gives

$$
mR\ddot\theta = -mg\sin\theta , \qquad mR\dot\theta^2 = F_\mathrm{N} - mg\cos\theta .
$$

That is two equations with two unknowns, $\theta(t)$ and $F_\mathrm{N}(t)$. Multiply the first by $\dot\theta$ and integrate from the top, where $\dot\theta = 0$: $R\dot\theta^2 = 2g(1 + \cos\theta)$. Put this into the second, and $F_\mathrm{N} = mg(2 + 3\cos\theta)$.

*Solution with one coordinate.* Use only $\theta$. The push of the wire is along the radius and the velocity is along the tangent, so the wire does no work. Only the weight does work, and the energy of @eq:cns-hoop-energy stays at its starting value $mgR$:

$$
\tfrac12 mR^2\dot\theta^2 - mgR\cos\theta = mgR .
$$

This gives $R\dot\theta^2 = 2g(1 + \cos\theta)$ at once. Its time derivative, divided by $mR^2\dot\theta$, is $\ddot\theta = -(g/R)\sin\theta$, the equation of the pendulum, @eq:sho-pendulum, with the length $R$. The force of the wire never appears.

*Check.* Both ways give the same motion. The second needs one equation, and no unknown force. It finds $F_\mathrm{N}$ only when you ask for it, from the radial equation and the motion it already knows.
:::

::: figure fig:cns-two-ways {fig=m3-01-two-ways width=0.9}
The bead on the hoop, two ways. Left: by Newton's laws, with the weight, the unknown push $F_\mathrm{N}$ of the wire, and the two parts of the acceleration. Right: with one coordinate, the angle $\theta$; the wire is only the circle on which $\theta$ lives, and no force of it is drawn.
:::

The push of the wire, $F_\mathrm{N} = mg(2 + 3\cos\theta)$, answers the prediction (@fig:cns-hoop-force). At the top, $\theta = \pi$, it is $-mg$: the wire pushes outward, which at the top is up, and holds the bead against its weight. At the bottom, $\theta = 0$, it is $5mg$, up toward the centre. It changes sign where $\cos\theta = -2/3$, which is $48.2^\circ$ from the top, at a height of $2R/3$ above the centre. Many readers guess $90^\circ$, the side of the hoop. At the side the push is $2mg$ inward, since the bead needs a force toward the centre to turn.

::: figure fig:cns-hoop-force {fig=m3-01-hoop-force interactive=cns-hoop width=0.75}
The push of the wire on the bead, in units of the weight, against the angle from the lowest point, for a bead let go at rest from the top. It is $-1$ at the top (outward), zero at $48.2^\circ$ from the top, $2$ at the side and $5$ at the bottom.
:::

In the moving version of @fig:cns-hoop-force, a slider sets the point where the bead starts from rest, and a second slider moves the bead round the hoop. The figure gives the push of the wire and the speed, and its graph shows where the push changes sign.

::: check chk:cns-coordinates
1. A bead slides on a wire bent into the curve $y = x^2/(2a)$. Use $x$ as its generalized coordinate, and show that $K = \tfrac12 m(1 + x^2/a^2)\dot x^2$.
2. What is the configuration space of a spherical pendulum? Of two beads on one hoop that can pass through each other?
3. For the double pendulum, check @eq:cns-double-pendulum-k in the case where the two rods stay in one straight line, $\theta_1 = \theta_2$.
4. In @ex:cns-hoop-two-ways, at what angle is the bead fastest, and what is its speed there on a hoop of radius \qty{0.20}{m}?
:::

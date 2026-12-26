---
title: Exercises
---

## From d'Alembert to Lagrange

::: exercise exr:lag-total-derivative {level=2 kind=derivation}
Let $F(q, t)$ be any smooth function of the coordinates and the time, and let $\mathcal{L}' = \mathcal{L} + \mathrm{d}F/\mathrm{d}t$. (a) Show that $\partial(\mathrm{d}F/\mathrm{d}t)/\partial\dot q_j = \partial F/\partial q_j$. (b) Show that $\mathcal{L}'$ and $\mathcal{L}$ give the same Lagrange equations. (c) For a ball thrown up, take $\mathcal{L}' = \tfrac12 m\dot z^2 + mgt\dot z$. Find $F$, and check that $\mathcal{L}'$ gives $\ddot z = -g$. So a system has more than one Lagrangian.
:::

::: exercise exr:lag-units-slip {level=1 kind=context}
A student works @ex:lag-parabola and gets $(1 + x^2/a^2)\,\ddot x + x\dot x^2/a + (g/a)\,x = 0$. (a) Find the slip with a check of units. (b) Which limit would not catch it, and why?
:::

## The recipe

::: exercise exr:lag-slope-atwood {level=1 kind=computation}
A block of \qty{2.0}{kg} slides on a smooth slope of $30^\circ$. A string from it runs up the slope, over a light pulley at the top, and down to a hanging mass of \qty{1.5}{kg}. (a) Write the Lagrangian with one coordinate, and find the acceleration. (b) Check the limits of a vertical slope and of a level table.
:::

::: exercise exr:lag-spring-pendulum {level=3 kind=derivation}
A bob of \qty{0.20}{kg} hangs from a light spring of stiffness \qty{20}{N/m} and natural length \qty{0.30}{m}, and swings and bounces in a vertical plane. (a) Use the length $r$ of the spring and its angle $\theta$ from the downward vertical as coordinates, and write $\mathcal{L}$. (b) Find the two Lagrange equations. (c) Find the length at rest, and the angular frequencies of small bounces and of small swings. (d) Check the limit of an infinitely stiff spring.
:::

::: exercise exr:lag-cylinder-pipe {level=3 kind=derivation}
A solid cylinder of radius $r = \qty{5.0}{cm}$ rolls without slipping inside a fixed horizontal pipe of radius $R = \qty{20}{cm}$ (@fig:lag-exr-cylinder). Let $\theta$ be the angle of the line from the axis of the pipe to the axis of the cylinder, from the downward vertical. (a) Show that the cylinder turns at the rate $(R - r)\dot\theta/r$. (b) Write $\mathcal{L}$, and show that small rolls have $\omega^2 = 2g/(3(R - r))$. (c) Find the period, and compare it with a small bead that slides without friction on the same circle of radius $R - r$.
:::

::: figure fig:lag-exr-cylinder {fig=m3-02-exr-cylinder width=0.45}
A solid cylinder of radius $r$ rolls without slipping inside a fixed pipe of radius $R$. Its axis is at the angle $\theta$ from the lowest point, on a circle of radius $R - r$.
:::

::: exercise exr:lag-turning-parabola {level=3 kind=derivation}
The wire of @ex:lag-parabola turns about the vertical axis through its lowest point at the steady rate $\Omega$, with $a = \qty{0.50}{m}$. (a) Write $\mathcal{L}$ with the coordinate $x$, the distance of the bead from the axis. (b) Find the effective potential, and show that the bottom is stable for $\Omega^2 < g/a$. (c) At $\Omega^2 = g/a$ the bead can rest anywhere on the wire. Find this rate, and explain the result with the forces on the bead in the turning frame.
:::

## Systems that Newton makes long

::: exercise exr:lag-wedge {level=3 kind=derivation}
A block of mass $m = \qty{1.0}{kg}$ slides on the smooth slope of a wedge of mass $M = \qty{3.0}{kg}$ and angle $30^\circ$. The wedge slides on a smooth floor (@fig:lag-exr-wedge). (a) Use the position $X$ of the wedge and the distance $s$ of the block down the slope, and write $\mathcal{L}$. (b) Find $\ddot X$ and $\ddot s$. (c) Check the limit $M \to \infty$, and show that the horizontal momentum stays zero if both start at rest.
:::

::: figure fig:lag-exr-wedge {fig=m3-02-exr-wedge width=0.6}
A block slides down the smooth slope of a wedge, and the wedge slides on a smooth floor. The coordinates are the position $X$ of the wedge and the distance $s$ of the block along the slope.
:::

::: exercise exr:lag-double-atwood {level=3 kind=computation}
A fixed light pulley carries a mass $m_1 = \qty{3.0}{kg}$ on one side and a light movable pulley on the other. Over the movable pulley hang $m_2 = \qty{1.0}{kg}$ and $m_3 = \qty{2.0}{kg}$ (@fig:lag-exr-double-atwood). (a) Count the degrees of freedom, and choose coordinates. (b) Write $\mathcal{L}$ and the two Lagrange equations. (c) Find the acceleration of each mass. (d) Check the limit $m_2 = m_3$.
:::

::: figure fig:lag-exr-double-atwood {fig=m3-02-exr-double-atwood width=0.45}
A double Atwood machine. The fixed pulley carries $m_1$ on one side and a movable pulley on the other, and $m_2$ and $m_3$ hang over the movable pulley. The coordinate $x$ is the depth of $m_1$ below the fixed pulley, and $y$ is the depth of $m_2$ below the movable pulley.
:::

::: exercise exr:lag-point-double {level=2 kind=derivation}
A double pendulum has two equal bobs of mass $m$ on light rods of length $L$. (a) Write its Lagrangian with @eq:cns-double-pendulum-k and @eq:cns-double-pendulum-u. (b) Find the two Lagrange equations. (c) Keep first-order terms, and show that the normal angular frequencies are those of @eq:cpl-double-pendulum.
:::

::: exercise exr:lag-crane {level=2 kind=context}
A gantry crane has a trolley of \qty{500}{kg} on its rail, and a container of \qty{2000}{kg} hangs \qty{10}{m} below it. Treat the container as a point and the cables as a light rod. (a) Find the period of small swings if the trolley rolls freely, and if the drive holds it still. (b) Why does a crane driver keep the brakes of the trolley on while the load swings?
:::

::: exercise exr:lag-push-bolt {level=2 kind=computation}
The rulers of @fig:lag-predict hang at rest, and a finger pushes the bolt sideways with a small force $F$. (a) Find the generalized forces $Q_1$ and $Q_2$. (b) Find $\ddot\theta_1$ and $\ddot\theta_2$ at the first instant. (c) Find the acceleration of the lower end. Compare it with the acceleration of the bolt when the push is at the lower end, as in @sec:lag-worked-systems.
:::

## The turning hoop

::: exercise exr:lag-hoop-numbers {level=1 kind=computation}
A bead is on a hoop of radius \qty{0.10}{m} that turns at \qty{12}{rad/s}. (a) Find $\Omega_\mathrm{c}$, and say whether the bottom is stable. (b) Find the angle where the bead rests, and its angular frequency of small swings there. (c) The bead starts a little off the bottom. At what rate does its angle grow at first?
:::

::: exercise exr:lag-governor {level=2 kind=context}
The governor ball of @ex:lag-hoop-rates rides at the height $h = R - g/\Omega^2$ above its lowest point. (a) Derive this from $\cos\theta_\mathrm{b} = g/(R\Omega^2)$. (b) Find $\mathrm{d}h/\mathrm{d}\Omega$ at $1.2\,\Omega_\mathrm{c}$ and at $2\,\Omega_\mathrm{c}$. (c) The collar moves with the balls and works the valve. At which of the two rates does the governor hold the speed more tightly, and why does it then respond more slowly?
:::

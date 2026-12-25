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

## Forces of constraint from multipliers

::: exercise exr:lag-can-dome {level=2 kind=computation}
A full can of soup rolls like a solid cylinder. It starts at rest on top of a large round log that lies on the ground. It rolls without slipping. (a) Keep the distance $r$ of its axis from the axis of the log, and write $\mathcal{L}$ as in @ex:lag-dome. (b) Show that the push of the log is $\lambda = mg(7\cos\theta - 4)/3$. (c) Where does the can leave the log? Compare it with the ice and the marble of @ex:lag-dome.
:::

::: exercise exr:lag-swing-tension {level=1 kind=context}
A child of \qty{20}{kg} sits on a swing that hangs from two chains of \qty{2.0}{m}. (a) The swing is let go at $40^\circ$. Find the tension in each chain at the bottom. (b) The child pumps until the swing would turn back at $120^\circ$, above the level of the bar, if the chains stayed tight. At what angle do the chains go slack?
:::

::: exercise exr:lag-atwood-tension {level=2 kind=derivation}
Treat the Atwood machine of @sec:lag-recipe, with a light pulley, in two coordinates: the depths $d_1$ and $d_2$ of the masses below the pulley, tied by $f = d_1 + d_2 - \ell = 0$. (a) Write $\mathcal{L}$ and the two equations of @eq:lag-multiplier. (b) Find the acceleration and $\lambda$. (c) Show that $-\lambda$ is the tension of the string, and find it for \qty{1.0}{kg} and \qty{1.5}{kg}.
:::

::: exercise exr:lag-turning-push {level=3 kind=derivation}
A bead is let go at the top of the hoop of @sec:lag-turning-hoop, which turns at the steady rate $\Omega$. (a) Keep the distance $r$ from the centre in the Lagrangian @eq:lag-hoop, and find $\lambda$. (b) Use the constant of the motion of @sec:lag-turning-hoop to show that the push toward the centre, in the plane of the hoop, is $mg\,[2 + 3\cos\theta + 2(\Omega/\Omega_\mathrm{c})^2\sin^2\theta]$. (c) For $\Omega = \Omega_\mathrm{c}$, find where the push is largest, and its value. Check your answers with the moving version of @fig:lag-multiplier.
:::

::: exercise exr:lag-motor-torque {level=3 kind=derivation}
On the turning hoop, keep the angle $\phi$ of the hoop about the vertical axis as a coordinate, tied by $f = \phi - \Omega t = 0$. (a) Write $\mathcal{L}$ with $\theta$ and $\phi$, and show that $\lambda = 2mR^2\Omega\sin\theta\cos\theta\,\dot\theta$. (b) Explain why $\lambda$ is the torque of the hoop on the bead about the axis. (c) Show that the power $\lambda\Omega$ is the rate of change of $K + U$ of the bead. (d) Is the torque positive or negative while the bead rises from the bottom?
:::

::: exercise exr:lag-rim-friction {level=3 kind=derivation}
A puck slides on an air table, where the table gives no friction, and runs round the inside of a circular rim of radius $R$. The rim pushes the puck toward the centre, and rubs it with the friction $\mu_\mathrm{k}$ times that push. (a) Keep $r$, and find the push from the multiplier of $f = r - R$. (b) Write @eq:lag-nonpotential for $\theta$ with the friction, and show that $\dot\theta = \omega_0 e^{-\mu_\mathrm{k}\theta}$. (c) For $\mu_\mathrm{k} = 0.10$, by what factor does the speed fall in one turn? Why do the radius and the start speed not matter?
:::

## Forces from no potential

::: exercise exr:lag-sliding-drag {level=2 kind=derivation}
The block of @ex:lag-sliding-support feels a drag $-b\dot x$ from the rail. (a) Write $\mathcal{F}$ and the two equations of @eq:lag-dissipation. (b) Show that $p_x$ of @ex:lag-sliding-support is no longer constant, and find its rate. (c) Check @eq:lag-energy-loss: find $\mathrm{d}E/\mathrm{d}t$.
:::

::: exercise exr:lag-shaken-pendulum {level=3 kind=derivation}
A hand moves the top of a pendulum of length $l$ to and fro along a level line, with $x_\mathrm{s} = a\cos\omega t$ (@fig:lag-exr-shaken). (a) Write the position of the bob and $\mathcal{L}$, and show that $\ddot\theta + (g/l)\sin\theta = (a\omega^2/l)\cos\omega t\,\cos\theta$. (b) Keep first-order terms, and find the steady swing. (c) For $l = \qty{0.50}{m}$, $a = \qty{1.0}{cm}$ and $\omega = 0.8\sqrt{g/l}$, find its amplitude in degrees. Does the bob move with the hand or against it?
:::

::: figure fig:lag-exr-shaken {fig=m3-02-exr-shaken width=0.5}
A pendulum of length $l$ whose top is moved to and fro along a level line by a hand, with $x_\mathrm{s} = a\cos\omega t$. The angle $\theta$ is measured from the vertical through the moving top.
:::

## The lab

::: exercise exr:lag-bolt-mass {level=3 kind=derivation}
Add a point mass $m_\mathrm{j} = \mu m$ at the joint of the ideal rulers of @ex:lag-rulers. (a) Find the two new terms of $\mathcal{L}$. (b) Show that the matrices of @ex:lag-ruler-modes become $\bigl(\begin{smallmatrix} 8 + 6\mu & 3 \\ 3 & 2 \end{smallmatrix}\bigr)$ and $(g/l)\bigl(\begin{smallmatrix} 9 + 6\mu & 0 \\ 0 & 3 \end{smallmatrix}\bigr)$. (c) For $\mu = 1/2$ and $l = \qty{0.30}{m}$, find the two angular frequencies. (d) Which mode changes more, and why?
:::

::: exercise exr:lag-lab-angles {level=1 kind=computation}
In one frame Tracker gives the top bolt at $(0, 0)$, the joint at $(0.096, -0.263)$ and the lower end at $(0.318, -0.450)$, in metres. (a) Find $\theta_1$ and $\theta_2$ with @eq:lag-lab-angles. (b) Find the distances from the top bolt to the joint and from the joint to the lower end. What do they tell you about the marks?
:::

::: exercise exr:lag-lab-frames {level=1 kind=context}
(a) How many frames does one period of each mode of the lab take at 240 frames a second, and at 30? (b) In a large swing the lower end moves at up to about \qty{4}{m/s}. How far does it move between two frames at each rate, and through what angle can the lower ruler turn? (c) Why does the lab need slow motion?
:::

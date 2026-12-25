---
title: A bead on a turning hoop
---

The steam engines of the nineteenth century held their speed with a flyball governor. Two heavy balls hang on hinged arms from a spindle that the engine turns. When the engine runs faster, the balls swing out and rise, and a collar on the spindle rises with them and closes the steam valve. When the engine slows, the balls fall and the valve opens. Each ball moves on a circle of fixed radius in a plane that turns with the spindle: it is the bead on the turning hoop of Chapter 1. At what rate do the balls start to rise, and how high do they ride at a given rate?

Chapter 1 found the equation of motion of the bead with d'Alembert's principle, @eq:cns-turning-hoop-motion, and the places where it can rest, @fig:cns-turning-balance. This section gets the same equation from a Lagrangian in two lines, and then reads the whole motion off one curve: the effective potential.

## A constraint that moves

The hoop has the radius $R$ and turns about its vertical diameter at the steady rate $\Omega$, driven by a motor. The bead is at the angle $\theta$ from the bottom, and its position @eq:cns-turning-hoop is
$$ \mathbf{r} = R\,(\sin\theta\cos\Omega t,\ \sin\theta\sin\Omega t,\ -\cos\theta) . $$
The constraint moves, since the position depends on $t$ as well as on $\theta$. The step to @eq:lag-lagrange-k allowed this, so the recipe holds as it stands.

The velocity has two parts at right angles: $R\dot\theta$ along the wire, and $R\Omega\sin\theta$ across the hoop, from the turning. The bead is at the distance $\rho = R\sin\theta$ from the axis. So
$$
\mathcal{L} = \tfrac12 mR^2\dot\theta^2 + \tfrac12 mR^2\Omega^2\sin^2\theta + mgR\cos\theta .
$$ {#eq:lag-hoop}
Then $\partial\mathcal{L}/\partial\dot\theta = mR^2\dot\theta$ and $\partial\mathcal{L}/\partial\theta = mR^2\Omega^2\sin\theta\cos\theta - mgR\sin\theta$. Lagrange's equation is
$$ mR^2\ddot\theta = mR^2\Omega^2\sin\theta\cos\theta - mgR\sin\theta , $$
which is @eq:cns-turning-hoop-motion again. Chapter 1 needed the acceleration of the bead in three dimensions and its part along the wire. Here the speed was enough.

Two things about @eq:lag-hoop are new. The kinetic energy holds a term with no $\dot\theta$ in it, $\tfrac12 mR^2\Omega^2\sin^2\theta$, which comes from the motion of the constraint. And the time does not appear in $\mathcal{L}$, although it appears in $\mathbf{r}$: the hoop looks the same at every instant.

## The effective potential

The term of $K$ with no $\dot\theta$ acts like a potential energy, and it is useful to move it there. Write @eq:lag-hoop as
$$ \mathcal{L} = \tfrac12 mR^2\dot\theta^2 - U_\mathrm{eff}(\theta) , $$
with the [effective potential]{.idx}
$$
U_\mathrm{eff}(\theta) = -mgR\cos\theta - \tfrac12 mR^2\Omega^2\sin^2\theta .
$$ {#eq:lag-hoop-ueff}
The bead now moves like a bead on a fixed hoop, in the potential $U_\mathrm{eff}$ instead of $U$. The second term is the centrifugal potential of M1, @eq:centrifugal-potential, with $\rho = R\sin\theta$. Lagrange's equations found it from the speed of the bead in the ground frame, with no turning frame and no centrifugal force.

Multiply the equation of motion by $\dot\theta$, and it becomes the rate of a constant:
$$ \tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta) = \text{constant} . $$
This is not the energy $K + U$. The two differ by $mR^2\Omega^2\sin^2\theta$, which changes as the bead moves, because the motor does work on the hoop to keep its rate. Chapter 4 shows where the constant comes from: the time is missing from $\mathcal{L}$.

The bead can rest where $U_\mathrm{eff}$ has a level tangent, and it rests stably where $U_\mathrm{eff}$ has a minimum, as a ball rests in the bottom of a bowl (@fig:lag-hoop-potential). The derivatives are
$$ U_\mathrm{eff}' = mR\sin\theta\,(g - R\Omega^2\cos\theta) , \qquad U_\mathrm{eff}'' = mgR\cos\theta - mR^2\Omega^2\cos 2\theta . $$
The first is zero at the bottom, at the top, and where $\cos\theta_\mathrm{b} = g/(R\Omega^2)$. At the bottom $U_\mathrm{eff}'' = mR^2(g/R - \Omega^2)$, which is positive below $\Omega_\mathrm{c} = \sqrt{g/R}$ and negative above it. At the tilted places, use $g = R\Omega^2\cos\theta_\mathrm{b}$ and $\cos 2\theta = 2\cos^2\theta - 1$:
$$ U_\mathrm{eff}''(\theta_\mathrm{b}) = mR^2\Omega^2\sin^2\theta_\mathrm{b} , $$
which is always positive. Above $\Omega_\mathrm{c}$ the bottom of the bowl rises into a hump, and two new hollows open on its sides.

::: figure fig:lag-hoop-potential {fig=m3-02-hoop-potential interactive=lag-hoop-potential width=0.8}
The effective potential @eq:lag-hoop-ueff of a bead on a turning hoop, in units of $mgR$, at four rates. At $0.5\,\Omega_\mathrm{c}$ and at $\Omega_\mathrm{c}$ it has one minimum, at the bottom. At $1.5\,\Omega_\mathrm{c}$ and $2\,\Omega_\mathrm{c}$ the bottom is a hump, and the minima, marked with dots, sit at $\cos\theta_\mathrm{b} = (\Omega_\mathrm{c}/\Omega)^2$.
:::

In the moving version of @fig:lag-hoop-potential, a slider sets the rate from zero to $2.5\,\Omega_\mathrm{c}$. The curve changes shape as you move it, and the figure gives the angle of the stable places of rest and the frequency of small swings about them.

## How fast the bead swings

The curvature of $U_\mathrm{eff}$ at a minimum gives the frequency of small swings about it. Near a minimum at $\theta_0$, $U_\mathrm{eff} \approx U_\mathrm{eff}(\theta_0) + \tfrac12 U_\mathrm{eff}''(\theta_0)\,(\theta - \theta_0)^2$. This is the potential of a spring, so the bead swings with
$$
\omega^2 = \frac{U_\mathrm{eff}''(\theta_0)}{mR^2} .
$$ {#eq:lag-hoop-omega}
Below $\Omega_\mathrm{c}$, about the bottom, $\omega^2 = g/R - \Omega^2$. Above $\Omega_\mathrm{c}$, about the tilted places, $\omega = \Omega\sin\theta_\mathrm{b}$. These are the results of @exr:cns-turning-small, found here from one curve.

::: example ex:lag-hoop-rates (A governor ball on an arm of \qty{0.15}{m})
*Problem.* Model a governor ball as a bead on a hoop of radius $R = \qty{0.15}{m}$. Find the rate $\Omega_\mathrm{c}$ at which the ball starts to rise. Then find its angle, its height above the lowest point, and its frequency of small swings at the rate $2\Omega_\mathrm{c}$.

*Solution.* The ball starts to rise where the bottom stops being a minimum, at $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{8.09}{rad/s}$, or 77 turns a minute. At $2\Omega_\mathrm{c} = \qty{16.2}{rad/s}$, $\cos\theta_\mathrm{b} = (\Omega_\mathrm{c}/\Omega)^2 = 1/4$, so $\theta_\mathrm{b} = 75.5^\circ$. The ball rides at $R(1 - \cos\theta_\mathrm{b}) = \qty{0.11}{m}$ above its lowest point. It swings about this place with $\omega = \Omega\sin\theta_\mathrm{b} = (\qty{16.2}{rad/s})(0.968) = \qty{15.7}{rad/s}$.

*Check.* At the tilted place the ball goes round a horizontal circle with the spindle, at the angle $\theta_\mathrm{b}$ from the vertical on an arm of length $R$. That is a conical pendulum. By @eq:conical-pendulum it turns once in $2\pi\sqrt{R\cos\theta_\mathrm{b}/g}$, which gives $\Omega^2 = g/(R\cos\theta_\mathrm{b})$, the same condition.
:::

@fig:lag-hoop-frequency plots @eq:lag-hoop-omega against the rate. Two limits check it. A little above $\Omega_\mathrm{c}$ the hollows are shallow and close to the bottom, $\theta_\mathrm{b}$ is small, and $\omega$ falls to zero: the bead drifts slowly. Far above $\Omega_\mathrm{c}$ the bead rides near the level of the centre, $\sin\theta_\mathrm{b} \to 1$, and $\omega \to \Omega$. The weight no longer matters there, and the hoop acts on the bead like a horizontal turntable.

::: figure fig:lag-hoop-frequency {fig=m3-02-hoop-frequency width=0.75}
The angular frequency of small swings of a bead on a turning hoop, against the rate $\Omega$, both in units of $\Omega_\mathrm{c} = \sqrt{g/R}$. Below $\Omega_\mathrm{c}$ the bead swings about the bottom, with $\omega^2 = g/R - \Omega^2$. Above it the bead swings about a tilted place, with $\omega = \Omega\sin\theta_\mathrm{b}$, and $\omega$ approaches $\Omega$ (dashed line). The dot marks @ex:lag-hoop-rates.
:::

The governor uses the hollows above $\Omega_\mathrm{c}$, where each rate has its own height of the balls. Near $\Omega_\mathrm{c}$ the height changes fast with the rate, but the balls respond slowly, since $\omega$ is small. Far above $\Omega_\mathrm{c}$ they respond fast, but the height barely changes. A real governor is built to run between these two.

## The view from the turning frame

M1 treated motion seen from a turning frame with the centrifugal and Coriolis forces (@sec:inertial-force). Seen from the hoop, the bead moves on a fixed circle. The centrifugal force has the potential @eq:centrifugal-potential, the second term of $U_\mathrm{eff}$. What does the Coriolis force do? It is $-2m\boldsymbol{\Omega}\times\mathbf{v}$, at right angles to the plane of the hoop, since $\mathbf{v}$ lies in that plane. The wire takes it up, and it does no work along the wire. So the turning frame gives the same $U_\mathrm{eff}$ and the same equation.

Lagrange's equations did this with no frame to choose and no inertial force to add. The ground frame was enough, because the turning of the hoop sits inside the speed of the bead. That is the use of a Lagrangian when a constraint moves: write the speed in an inertial frame, and the forces that a moving frame would need come out of $\partial K/\partial q$.

::: check chk:lag-turning-hoop
1. A bead is on a hoop of radius \qty{0.10}{m}. Find $\Omega_\mathrm{c}$, and find the frequency of small swings about the bottom at $\Omega = \qty{5.0}{rad/s}$.
2. Show that $U_\mathrm{eff}$ of @eq:lag-hoop-ueff has the same value at $\theta$ and at $-\theta$. What does this say about the two tilted places?
3. At what rate does the ball of @ex:lag-hoop-rates ride at $\theta_\mathrm{b} = 60^\circ$?
4. Is the top of the hoop ever a stable place of rest? Use $U_\mathrm{eff}''$ at $\theta = 180^\circ$.
:::

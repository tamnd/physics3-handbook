---
title: Cyclic coordinates
---

Chapter 2 met two systems with a coordinate missing from the Lagrangian. The block under a pendulum slid along a rail, and its $x$ was missing (@ex:lag-sliding-support). A particle moved under a central force, and its angle $\phi$ was missing (@ex:lag-polar). Each time, Lagrange's equation for the missing coordinate said that a certain quantity stays constant. This section makes that a rule and uses it on the marble in the bowl.

## The momentum of a coordinate

For each generalized coordinate $q_j$ of a Lagrangian $\mathcal{L}(q, \dot q, t)$, define the **generalized momentum**

$$ p_j = \frac{\partial\mathcal{L}}{\partial\dot q_j} . $$ {#eq:noe-momentum}

With it, Lagrange's equation @eq:lag-euler-lagrange reads

$$ \frac{\mathrm{d}p_j}{\mathrm{d}t} = \frac{\partial\mathcal{L}}{\partial q_j} . $$ {#eq:noe-lagrange-p}

This looks like Newton's second law, with $\partial\mathcal{L}/\partial q_j$ in the place of the force. For a particle in Cartesian coordinates it is that law: $\mathcal{L} = \tfrac12 m\dot x^2 - U(x)$ gives $p_x = m\dot x$ and $\dot p_x = -U'(x)$.

In other coordinates the generalized momentum is often not a mass times a speed. In polar coordinates $p_\phi = mr^2\dot\phi$, the angular momentum about the origin, in joule seconds. For the pendulum on a sliding block, $p_x = (M + m)\dot x + ml\cos\theta\,\dot\theta$, the momentum of two bodies along the rail. The kind of quantity follows the kind of coordinate: a length gives a momentum, and an angle gives an angular momentum.

## Cyclic coordinates

A coordinate that does not appear in $\mathcal{L}$ is a **cyclic coordinate**. Its rate $\dot q_j$ may appear, but $q_j$ itself does not. Then $\partial\mathcal{L}/\partial q_j = 0$, and @eq:noe-lagrange-p gives at once

$$ p_j = \frac{\partial\mathcal{L}}{\partial\dot q_j} = \text{constant} . $$ {#eq:noe-cyclic}

The name comes from angles such as $\phi$, which go round in cycles, but any coordinate can be cyclic. The rule asks for no forces and no free-body diagram. Write $\mathcal{L}$, look for a coordinate that is missing, and read off a constant of the motion.

## The marble in the bowl

Model the marble of @fig:noe-opening as a small ball that slides with no friction in a round bowl of radius $R$. A real marble rolls, and its spin takes a share of the energy, but the idea is the same. Its place is set by the angle $\theta$ from the lowest point and the angle $\phi$ round the vertical axis. It is at the distance $\rho = R\sin\theta$ from the axis and at the height $R(1 - \cos\theta)$ above the bottom. Its velocity has the part $R\dot\theta$ down the bowl and the part $\rho\dot\phi$ round it, at right angles. So

$$ \mathcal{L} = \tfrac12 mR^2\bigl(\dot\theta^2 + \sin^2\theta\,\dot\phi^2\bigr) + mgR\cos\theta . $$ {#eq:noe-bowl-lagrangian}

The angle $\phi$ is missing, so it is cyclic, and

$$ p_\phi = mR^2\sin^2\theta\,\dot\phi = m\rho v_\phi = \text{constant} , $$ {#eq:noe-bowl-p}

with $v_\phi = \rho\dot\phi$ the speed round the bowl. This is the angular momentum about the axis. As $\rho$ shrinks, $v_\phi = p_\phi/(m\rho)$ grows.

::: example ex:noe-bowl (A marble at two heights)
*Problem.* A marble of \qty{5.0}{g} moves in a bowl of radius $R = \qty{0.15}{m}$. It starts at half height, \qty{0.075}{m} above the bottom, moving level round the bowl at \qty{0.60}{m/s}. Find its speed round the bowl and its whole speed when it is \qty{0.030}{m} above the bottom.

*Solution.* At half height $\cos\theta = 1/2$, so $\rho = R\sin 60^\circ = \qty{0.130}{m}$ and $p_\phi = m\rho v = \qty{3.9e-4}{J.s}$. At \qty{0.030}{m} above the bottom $\cos\theta = 0.8$, so $\rho = 0.6R = \qty{0.090}{m}$. Then $v_\phi = (\qty{0.130}{m})(\qty{0.60}{m/s})/\qty{0.090}{m} = \qty{0.87}{m/s}$. The bowl does no work, so the energy gives the whole speed: $v^2 = v_0^2 + 2g\,(\qty{0.045}{m})$, and $v = \qty{1.12}{m/s}$. The rest of it, \qty{0.70}{m/s}, is down the bowl.

*Check.* The speed round, \qty{0.87}{m/s}, is less than the whole speed, \qty{1.12}{m/s}, so the marble does reach this height. A height where $v_\phi$ came out larger than $v$ could not be reached.
:::

::: figure fig:noe-bowl {fig=m3-04-bowl width=1}
The marble of @ex:noe-bowl, computed for \qty{1.7}{s}. (a) Its distance $\rho$ from the axis, between \qty{0.062}{m} and \qty{0.130}{m}. (b) The rate $\dot\phi$ at which it goes round, which swings between \qty{4.6}{rad/s} and \qty{20}{rad/s}. (c) $p_\phi/m = \rho^2\dot\phi$, which stays level at \qty{0.078}{m^2/s}.
:::

This answers the question of @fig:noe-predict. Lower down, the marble goes round faster: the same $m\rho v_\phi$ needs a larger $v_\phi$ at a smaller $\rho$. In @fig:noe-bowl the rate round the bowl changes by a factor of four, while $p_\phi$ does not change at all. A cyclic coordinate keeps its momentum, not its rate.

## One coordinate left

With $p_\phi$ known, the motion in $\theta$ can be found on its own. Lagrange's equation for $\theta$ is $mR^2\ddot\theta = mR^2\sin\theta\cos\theta\,\dot\phi^2 - mgR\sin\theta$. Put $\dot\phi = p_\phi/(mR^2\sin^2\theta)$ into it. It becomes $mR^2\ddot\theta = -\mathrm{d}U_\mathrm{eff}/\mathrm{d}\theta$, with

$$ U_\mathrm{eff}(\theta) = \frac{p_\phi^2}{2mR^2\sin^2\theta} - mgR\cos\theta . $$ {#eq:noe-bowl-ueff}

The first term is the kinetic energy of the motion round the bowl, written with the constant $p_\phi$. It grows without bound near the axis, so a marble with any $p_\phi$ other than zero never reaches the bottom. Put $\dot\phi$ into the equation, not into $\mathcal{L}$. Put into $\mathcal{L}$, the first term would enter with the wrong sign, as @exr:noe-wrong-sign shows.

The bowl does no work, so $\tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta)$ is the energy, and it stays fixed. The marble moves between the two angles where $U_\mathrm{eff}$ equals the energy, as in the energy diagrams of M1 (@fig:noe-bowl-ueff). For the marble of @ex:noe-bowl these are $60^\circ$, where it started, and $24.5^\circ$, which is \qty{0.0135}{m} above the bottom. There it moves level round the bowl at \qty{1.25}{m/s}. It swings from the top to the bottom and back in \qty{0.42}{s}, while it goes $215^\circ$ round the axis. So its path does not close.

::: figure fig:noe-bowl-ueff {fig=m3-04-bowl-ueff interactive=noe-bowl width=0.75}
The effective potential @eq:noe-bowl-ueff of the marble of @ex:noe-bowl, per unit mass, against $\theta$. The level line is its energy. The marble moves between $24.5^\circ$ and $60^\circ$, where the line meets the curve. The dot marks the bottom of the curve, at $38^\circ$, where a marble with this $p_\phi$ could go round at one height.
:::

In the moving version of @fig:noe-bowl-ueff, you set the speed of the marble at the start. Below about \qty{1.49}{m/s} it sinks from the start, and above that speed it climbs. The figure gives the angle where it turns back and its speed there.

## A coordinate can hide a symmetry

Whether a coordinate is cyclic depends on the choice of coordinates. A free puck moves in a straight line at a steady speed. In Cartesian coordinates $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2)$, and both $x$ and $y$ are cyclic: $p_x$ and $p_y$ are constant. In polar coordinates only $\phi$ is cyclic, and $p_\phi = mr^2\dot\phi$ is constant. The coordinate $r$ appears in $\mathcal{L}$, so $p_r = m\dot r$ changes, though no force acts (@fig:noe-polar).

::: figure fig:noe-polar {fig=m3-04-polar width=1}
A free puck at \qty{2.0}{m/s} on a line \qty{0.50}{m} from the origin. (a) Its places at equal times, and the triangles swept by the line from the origin, all of the same area. (b) Against time: the distance $r$, the rate $\dot\phi$ and $r^2\dot\phi$, which stays at \qty{1.0}{m^2/s}.
:::

So a missing coordinate shows a symmetry, but a symmetry need not show as a missing coordinate. The puck's momentum is kept in any coordinates. In polar coordinates it is hidden among $r$, $\phi$ and their rates. The later sections find the conserved quantities from the symmetry itself, whatever the coordinates.

::: check chk:noe-cyclic
1. Find the generalized momentum of the angle $\theta$ of a pendulum, $\mathcal{L} = \tfrac12 ml^2\dot\theta^2 + mgl\cos\theta$. Is $\theta$ cyclic?
2. A marble of \qty{5.0}{g} goes round a bowl \qty{0.10}{m} from the axis at \qty{0.80}{m/s}. Find $p_\phi$, and its speed round the bowl when it is \qty{0.050}{m} from the axis.
3. Why does a marble with $p_\phi \neq 0$ never pass through the bottom of the bowl?
4. In @fig:noe-polar, the puck's $\dot\phi$ is largest when it is closest to the origin. Find that largest value.
:::

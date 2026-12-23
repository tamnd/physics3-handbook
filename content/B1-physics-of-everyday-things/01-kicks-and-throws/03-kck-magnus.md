---
title: The Magnus force
---

The drag of @sec:kck-drag points against the motion. It slows a ball, but it cannot turn it to the side. A spinning ball also feels a force across its path. This force bends a free kick around a wall, and in this section we find its size, its direction and the curve that it gives.

## A spinning ball turns the air

Picture a ball that moves to the right and spins, seen from the side, as in @fig:kck-magnus-flow. In the frame of the ball the air flows past it from right to left. The ball has backspin: its top surface moves to the left, with the air, and its bottom surface moves to the right, against the air.

The surface drags the boundary layer with it. On the top, where the surface and the air move the same way, the boundary layer stays on the ball longer and leaves it farther back. On the bottom, where they move against each other, it leaves earlier. So the wake behind the ball is not straight back: it is turned down. The ball pushes the air of the wake down. By Newton's third law the air pushes the ball up. This sideways push on a spinning ball is the **Magnus force**, named after Gustav Magnus, who measured it on a spinning cylinder in a stream of air and published his results in 1853 [@magnus1853].

::: figure fig:kck-magnus-flow {fig=b1-01-magnus-flow width=0.8}
A ball with backspin in a stream of air, in the frame of the ball, drawn, not computed. The ball moves to the right, so the air flows past it to the left. The top surface moves with the air, and the flow stays on it longer; the bottom surface moves against the air, and the flow leaves it earlier. The wake is turned down, and the force $\vec F_\mathrm{M}$ on the ball points up.
:::

## The size and the direction

The Magnus force has the same form as the drag, with a new coefficient. The ratio of the speed of the surface to the speed of the ball measures how fast the ball spins. A ball of radius $r$ that spins at the angular speed $\omega$ has the **spin parameter**
$$ S = \frac{r\omega}{v} . $$ {#eq:kck-spin-parameter}
The spin parameter has no unit. $S = 0$ is a ball with no spin, and at $S = 1$ the surface on one side does not move relative to the air.

::: model mod:kck-magnus (The Magnus force)
A ball of cross-section area $A$ moves through still air at the velocity $\vec v$ and spins at the angular velocity $\vec\omega$. Besides the drag, the air pushes on it with the force
$$ \vec F_\mathrm{M} = \tfrac12 \rho C_\mathrm{L} A v^2 \, (\hat\omega \times \hat v) , $$ {#eq:kck-magnus}
where $\hat\omega$ and $\hat v$ are the unit vectors along $\vec\omega$ and $\vec v$. The **lift coefficient** $C_\mathrm{L}$ is a number that depends on the spin parameter $S$, on the Reynolds number and on the surface of the ball. It is zero at $S = 0$ and grows with $S$. When the spin axis is at right angles to the velocity, $|\hat\omega \times \hat v| = 1$; at the angle $\psi$, the size is $\sin\psi$. The model assumes a steady flow and a ball whose spin and speed change slowly compared with the time the air takes to pass it.
:::

The cross product gives the direction. The force is at right angles both to the velocity and to the spin axis, and it points to the side toward which the front of the ball turns. @fig:kck-spin-directions shows three cases. Backspin lifts the ball, topspin pushes it down, and spin about a vertical axis pushes it to one side.

::: figure fig:kck-spin-directions {fig=b1-01-spin-directions width=1}
The direction $\hat\omega \times \hat v$ of the Magnus force for three spins. (a) Backspin, seen from the side: the force points up. (b) Topspin, seen from the side: the force points down. (c) Spin about a vertical axis, seen from above, against the turn of the hands of a clock: the force points to the left of the motion. In each drawing the spin axis points out of the page or into it.
:::

For a football the lift coefficient comes from wind-tunnel tests. Asai and his colleagues measured the side force on spinning footballs [@asai2007]. The coefficient grew with $S$. It was about 0.1 at $S = 0.1$. For a ball in flight with $S$ near 0.18 they estimated about 0.25. We take $C_\mathrm{L} = 0.25$ as a model value for a free kick with $S$ near 0.2. The lab of this chapter measures $C_\mathrm{L}$ for a light ball.

::: example ex:kck-spin (The spin of a free kick)
A football of radius $r = \qty{0.11}{m}$ leaves the foot at $\qty{25}{m/s}$ and spins at 8 turns a second about a vertical axis. Find the spin parameter, the Magnus force with $C_\mathrm{L} = 0.25$, and its ratio to the weight.

The angular speed is $\omega = 2\pi \times \qty{8}{s^{-1}} = \qty{50.3}{rad/s}$, so
$$ S = \frac{r\omega}{v} = \frac{\qty{0.11}{m} \times \qty{50.3}{rad/s}}{\qty{25}{m/s}} = 0.221 . $$
With $A = \qty{0.0380}{m^2}$, @eq:kck-magnus gives
$$ F_\mathrm{M} = \tfrac12 \times \qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2} \times (\qty{25}{m/s})^2 = \qty{3.56}{N} . $$
The weight is $\qty{0.43}{kg} \times \const{g} = \qty{4.22}{N}$, so the sideways force is 0.84 of the weight. The force points to the side of the turn of the front of the ball, by the rule of @fig:kck-spin-directions (c).
:::

## A force that turns but does not slow

The Magnus force is at right angles to the velocity. This one fact fixes the shape of the curve.

::: derivation der:kck-no-work (A force at right angles to the velocity keeps the speed)
The power of a force $\vec F$ on a body of velocity $\vec v$ is $P = \vec F \cdot \vec v$. For the Magnus force, $\hat\omega \times \hat v$ is at right angles to $\hat v$, so $\vec F_\mathrm{M} \cdot \vec v = 0$. The force does no work, and the kinetic energy $\tfrac12 m v^2$ does not change. The speed stays constant, and only the direction of the velocity turns.

A force of constant size at right angles to the velocity, in a fixed plane, gives motion on a circle at constant speed. Its size is $m v^2/R$, as for any circular motion, so
$$ R = \frac{m v^2}{F_\mathrm{M}} = \frac{m v^2}{\tfrac12 \rho C_\mathrm{L} A v^2} = \frac{2m}{\rho C_\mathrm{L} A} . $$ {#eq:kck-curve-radius}
:::

The radius holds under these conditions: a constant $C_\mathrm{L}$, a spin axis at right angles to the plane of the turn, and no other force in that plane. For a kick with a vertical spin axis on a nearly level path, gravity acts out of the plane of the turn, and the drag only slows the ball. The speed cancels from @eq:kck-curve-radius. So with a constant $C_\mathrm{L}$ the radius does not change as the drag slows the ball.

The radius has the form of the drag length of @eq:kck-drag-length with $C_\mathrm{L}$ in place of $C_\mathrm{D}$: $R = L_\mathrm{D}\, C_\mathrm{D}/C_\mathrm{L}$. For a football with $C_\mathrm{D} = C_\mathrm{L} = 0.25$ the two lengths are equal.

How far does the ball move to the side? Take the start at the origin, moving along $x$, with the centre of the circle at $(0, R)$.

::: derivation der:kck-shift (The sideways shift on a circle)
The circle is $x^2 + (y - R)^2 = R^2$. On the part near the start, $y = R - \sqrt{R^2 - x^2}$. Multiply and divide by $R + \sqrt{R^2 - x^2}$:
$$ y = \frac{x^2}{R + \sqrt{R^2 - x^2}} . $$
For $0 \le x \le R$, $\sqrt{R^2 - x^2} \le R$, and $\sqrt{R^2 - x^2} \ge R - x^2/R$, since $(R - x^2/R)^2 = R^2 - x^2 - x^2(1 - x^2/R^2) \le R^2 - x^2$. So
$$ \frac{x^2}{2R} \le y \le \frac{x^2}{2R}\,\frac{1}{1 - x^2/(2R^2)} . $$
For $x$ much less than $R$ both bounds are close to
$$ y \approx \frac{x^2}{2R} . $$ {#eq:kck-shift}
:::

The parabola of @eq:kck-shift is a little below the circle. The relative error is less than $x^2/(2R^2)$ divided by $1 - x^2/(2R^2)$, which is under 6 percent for $x < R/3$.

::: example ex:kck-curve-radius (How far a free kick curves)
For the football of @ex:kck-spin, with $C_\mathrm{L} = 0.25$, find the radius of the curve and the sideways shift at the wall, $\qty{9.15}{m}$ away, and at the goal, $\qty{25}{m}$ away.

By @eq:kck-curve-radius,
$$ R = \frac{2 \times \qty{0.43}{kg}}{\qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2}} = \qty{75.4}{m} . $$
At the wall @eq:kck-shift gives $y = (\qty{9.15}{m})^2/(2 \times \qty{75.4}{m}) = \qty{0.555}{m}$. At the goal it gives $y = \qty{4.14}{m}$, and the circle gives $\qty{4.26}{m}$. The ball moves sideways by little at the wall and by more than half the width of the goal, $\qty{7.32}{m}$ [@ifab2026], at the goal line, because the shift grows with the square of the distance. A kick aimed about $\qty{4}{m}$ outside the target bends back onto it.
:::

@fig:kck-curve compares the circle and the parabola for $C_\mathrm{L} = 0.15$, $0.25$ and $0.35$. With $C_\mathrm{L} = 0.25$ the ball has turned through $x/R = \qty{0.33}{rad}$, or $\qty{19}{°}$, by the goal line.

::: figure fig:kck-curve {fig=b1-01-curve width=0.9 interactive=kck-magnus}
A football seen from above, starting along the $x$ axis, for $C_\mathrm{L} = 0.15$, $0.25$ and $0.35$, with the radii of @eq:kck-curve-radius. The solid curves are the circles, and the dashed curves are the parabolas $y = x^2/(2R)$. The vertical lines mark the wall at $\qty{9.15}{m}$ and the goal line at $\qty{25}{m}$. In the moving figure, sliders set the lift coefficient and the tilt of the spin axis, and the force arrow and the path from above change.
:::

This answers the Predict question. Seen from above, the ball spins against the turn of the hands of a clock, so $\vec\omega$ points up. The ball moves up the page, and $\hat\omega \times \hat v$ points to the left. The ball follows path A. At twice the speed with the same spin, $S$ is half as large. Asai and his colleagues found that at a fixed spin the side-force coefficient fell as the speed grew [@asai2007]. So $C_\mathrm{L}$ is smaller, the radius larger, and the ball curves to the left on a wider arc.

## The reverse Magnus effect

The model says that $C_\mathrm{L}$ is positive whenever the ball spins. This is not always so. Near the drag crisis, at a low spin, a smooth ball can be pushed the other way. On the side where the surface moves against the air, the speed of the surface relative to the air is the larger. There the boundary layer turns turbulent first and stays on the ball longer. The wake is then turned the other way, and so is the force. Kim and his colleagues measured this reverse Magnus effect on a spinning sphere in a wind tunnel and found the conditions of speed and spin in which it occurs [@kim2014]. Outside those conditions, at the higher spins of a curled free kick, the force has the direction of @eq:kck-magnus.

::: check chk:kck-magnus
1. A tennis ball moves to the right with topspin. Its top surface moves forward. In which direction is the Magnus force?
2. A ball has $C_\mathrm{L} = 0.25$ and the drag length $\qty{40}{m}$ with $C_\mathrm{D} = 0.5$. Find the radius of its curve.
3. A ball curves on a circle of radius $\qty{60}{m}$. How far has it moved to the side after $\qty{12}{m}$?
:::

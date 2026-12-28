---
title: Collisions in a plane
---

On a pool table, a ball that hits another ball off centre sends both balls away at angles. Their velocities no longer lie on one line, but the conservation of momentum still holds, once for each direction.

## Momentum in x and y

Momentum is a vector in the direction of the velocity, $\mathbf{p} = m\mathbf{v}$ (@eq:imp-momentum). On a table, draw the $x$ axis and the $y$ axis, and split each momentum into two components, as a force was split in @sec:fan-components. A momentum of size $p$ at the angle $\theta$ from the positive $x$ axis has the components $p_x = p\cos\theta$ and $p_y = p\sin\theta$, by @eq:fan-components. Each component is a number with a sign.

Take the two balls as the system. The table is level, so the weights and the push of the table balance, and friction has little effect during the short hit. So the system is closed, and its total momentum is the same vector before and after the hit. Two vectors are equal only if their $x$ components are equal and their $y$ components are equal. So @eq:mom-conservation holds for each component on its own:
$$ \begin{aligned} m_1 v_{1x} + m_2 v_{2x} &= m_1 v_{1x}' + m_2 v_{2x}' , \\ m_1 v_{1y} + m_2 v_{2y} &= m_1 v_{1y}' + m_2 v_{2y}' . \end{aligned} $$ {#eq:mom-components}
The two lines do not mix, because a push along $y$ cannot change the total momentum along $x$. So a collision in a plane gives two equations, and they can find two unknowns.

## Ball on ball

A hit off centre is a glancing collision, and the two balls move off on the two sides of the first path. The push between the balls acts along the line through their centres, so the ball at rest moves off along that line.

::: example ex:mom-pool (Two pool balls)
A pool ball rolls at \qty{2.0}{m/s} along the positive $x$ axis and hits an equal ball at rest off centre, @fig:mom-pool. After the hit, ball 1 moves at \qty{30}{°} above the $x$ axis and ball 2 at \qty{60}{°} below it. Find the two speeds after the hit, and compare the kinetic energy before and after. The calculator is set to degrees.

Inputs: $m_1 = m_2 = m$; $v_1 = \qty{2.0}{m/s}$ along $x$; $v_2 = 0$; $\theta_1 = \qty{30}{°}$; $\theta_2 = \qty{-60}{°}$.

Estimate: each ball carries part of the motion along $x$, so both speeds are less than \qty{2.0}{m/s}.

*The two lines.* Divide every term of @eq:mom-components by the mass $m$, and note that only ball 1 moves before the hit. With $\cos(\qty{-60}{°}) = \cos\qty{60}{°}$ and $\sin(\qty{-60}{°}) = -\sin\qty{60}{°}$, and speeds in metres per second,
$$ \begin{aligned} x : \quad 2.0 &= v_1' \cos\qty{30}{°} + v_2' \cos\qty{60}{°} , \\ y : \quad 0 &= v_1' \sin\qty{30}{°} - v_2' \sin\qty{60}{°} . \end{aligned} $$

*Substitution.* The $y$ line gives $v_2' = v_1' \sin\qty{30}{°} / \sin\qty{60}{°} = 0.577\, v_1'$. Put this into the $x$ line:
$$ 2.0 = v_1' \,(0.866 + 0.577 \times 0.500) = 1.155\, v_1' . $$
So $v_1' = 2.0 / 1.155 = \qty{1.73}{m/s}$, or \qty{1.7}{m/s}, and $v_2' = 0.577 \times \qty{1.73}{m/s} = \qty{1.0}{m/s}$.

*The kinetic energy.* The masses are equal, so compare $v^2$ in $\frac12 m v^2$. Before the hit $(\qty{2.0}{m/s})^2 = \qty{4.0}{m^2/s^2}$. After it $(\qty{1.73}{m/s})^2 + (\qty{1.0}{m/s})^2 = \qty{3.0}{m^2/s^2} + \qty{1.0}{m^2/s^2} = \qty{4.0}{m^2/s^2}$. The kinetic energy is the same, so the collision is elastic.

Units: each term of the two lines is a speed in metres per second, and the factors $\sin$ and $\cos$ have no unit.

Check: the $x$ components after the hit are $1.73 \cos\qty{30}{°} = 1.50$ and $1.0 \cos\qty{60}{°} = 0.50$, which add to 2.0. With the unrounded $v_1' = 1.732$, the $y$ components are $0.866$ and $-0.866$, which cancel, @fig:mom-pool-parts. The two paths make $\qty{30}{°} + \qty{60}{°} = \qty{90}{°}$.
:::

::: figure fig:mom-pool {fig=s15-07-pool width=1 interactive=mom-glancing}
The pool balls of @ex:mom-pool, seen from above, (a) before and (b) after the hit. Ball 2 leaves along the line through the centres at the moment of the hit.
:::

::: figure fig:mom-pool-parts {fig=s15-07-pool-parts width=0.9}
The momenta after the hit of @ex:mom-pool, divided by $m$, with their components. The $y$ components have the same size and opposite signs. The $x$ components add to the momentum before the hit.
:::

## Equal masses at right angles

Why do the two paths in @ex:mom-pool make a right angle? With ball 2 at rest, the law reads $m\mathbf{v}_1 = m\mathbf{v}_1' + m\mathbf{v}_2'$. Divide it by $m$: then $\mathbf{v}_1 = \mathbf{v}_1' + \mathbf{v}_2'$, so the three velocities form a triangle, @fig:mom-triangle. If the collision is also elastic, the kinetic energy gives
$$ v_1^2 = v_1'^2 + v_2'^2 . $$
This is the theorem of Pythagoras for the triangle, which holds only if the angle between the sides $\mathbf{v}_1'$ and $\mathbf{v}_2'$ is a right angle.

::: figure fig:mom-triangle {fig=s15-07-triangle width=0.7}
The velocities of @ex:mom-pool placed tip to tail: $\mathbf{v}_1'$ and $\mathbf{v}_2'$ add to $\mathbf{v}_1$. The angle between them is a right angle, so the triangle obeys the theorem of Pythagoras.
:::

So in an elastic glancing collision of a moving body with an equal body at rest, the two bodies leave at \qty{90}{°} to each other. A head-on hit is the limit: ball 1 stops, and ball 2 takes all the velocity, as the equal carts of @sec:mom-elastic did. Pool players use the rule to aim the cue ball. Real balls lose a little kinetic energy, so the angle is a little under \qty{90}{°}. A real cue ball also spins, and the spin bends its path after the hit.

The rule also works as a test: equal pucks on an air table that leave at much less than \qty{90}{°} have lost kinetic energy.

::: check chk:mom-two-dimensions
1. A ball of \qty{0.50}{kg} moves at \qty{4.0}{m/s} at \qty{30}{°} above the positive $x$ axis. Find $p_x$ and $p_y$.
2. Before a collision, the total momentum of two bodies has $p_x = \qty{3.0}{kg m/s}$ and $p_y = \qty{-1.0}{kg m/s}$. After it, body 1 has $p_x = \qty{1.0}{kg m/s}$ and $p_y = \qty{0.50}{kg m/s}$. Find both components of the momentum of body 2.
3. A puck hits an equal puck at rest, elastically, and leaves at \qty{40}{°} to its first path. Find the direction of the second puck.
4. A pool ball at \qty{3.0}{m/s} hits an equal ball at rest, elastically, and leaves at \qty{60}{°} to its first path. Find both speeds after the hit.
5. Two equal pucks leave at \qty{70}{°} to each other after one hits the other at rest. Say if the kinetic energy stayed the same.
:::

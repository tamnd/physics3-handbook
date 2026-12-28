---
title: The motion of the centre of mass
---

Watch a gymnast do a somersault. Her arms swing, her knees come up to her chest, and her head goes round. Yet one point moves in a smooth arc, as a thrown ball does. That point is her centre of mass, and this section shows why its motion is so simple.

## Internal forces cancel

Take a system of bodies, such as two skaters on ice. A force from another part of the system is an internal force, and a force from outside is an external force, as in @sec:mom-two-carts. By the third law, @sec:trd-third-law, each internal force has a partner inside the system, of the same size and in the opposite direction. So the internal forces cancel in pairs when we add the forces on all the parts, as in @sec:trd-systems.

Now write the second law, @eq:snd-second-law, for each part and add: $m_1 a_1 + m_2 a_2 + \dots$ equals the net external force. The centre of mass is the weighted mean of the positions, @eq:cmo-line. The mean changes with the same weights as the positions, so the left side is $M a_\text{cm}$, with $M$ the total mass:
$$ M a_\text{cm} = F_\text{net} , $$ {#eq:cmo-motion}
where $F_\text{net}$ is the net external force on the system. This is the rule for the **motion of the centre of mass**. The point moves like one body of mass $M$ pushed only by the external forces, while the parts move in any way. In a plane the rule holds for each direction, @eq:cmo-plane.

The velocities follow the same weighted mean, $v_\text{cm} = (m_1 v_1 + m_2 v_2 + \dots)/M$. Multiply by $M$, and the top is the total momentum:
$$ p_\text{total} = M v_\text{cm} . $$ {#eq:cmo-momentum}
In a closed system the net external force is zero, so $v_\text{cm}$ stays the same. This is the conservation of momentum, @eq:mom-conservation, seen from one point.

::: example ex:cmo-skaters (Two skaters push off)
Two skaters stand at rest on smooth ice, palms together, @fig:cmo-skaters. They push, and the second skater moves off at \qty{1.1}{m/s}. Find the velocities of the first skater and of the centre of mass. The positive direction is to the right.

Inputs: $m_1 = \qty{55}{kg}$; $m_2 = \qty{45}{kg}$; $v_2' = \qty{1.1}{m/s}$; both at rest before.

Estimate: the first skater is heavier, so she moves left at less than \qty{1.1}{m/s}.

*The first skater.* The pushes are internal, and smooth ice gives no friction along it, so the system is closed. By @eq:mom-recoil,
$$ v_1' = -\frac{m_2}{m_1} v_2' = \qty{-0.90}{m/s} . $$

*The centre of mass.* With $M = m_1 + m_2 = \qty{100}{kg}$, @eq:cmo-momentum gives
$$ v_\text{cm} = \frac{m_1 v_1' + m_2 v_2'}{M} = \frac{\qty{-49.5}{kg m/s} + \qty{49.5}{kg m/s}}{\qty{100}{kg}} = 0 , $$
the same as before the push.

Units: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$.

Check: after \qty{2.0}{s} the skaters have moved \qty{1.80}{m} left and \qty{2.20}{m} right. Both $\qty{55}{kg} \times \qty{1.80}{m}$ and $\qty{45}{kg} \times \qty{2.20}{m}$ are \qty{99}{kg m}, so the centre of mass stays put. Equal masses would give equal speeds.
:::

::: figure fig:cmo-skaters {fig=s15-08-skaters width=1}
The skaters of @ex:cmo-skaters (a) before and (b) \qty{2.0}{s} after the push, drawn to one scale. Look at the centre of mass, which stays on the dashed line, and at the two arrows of momentum, which have the same length.
:::

## A body in free fall

Once the gymnast leaves the floor, her weight is the only external force on her, if we leave out air drag. Her total weight is $M g$, @eq:wgt-weight, so @eq:cmo-motion gives $a_\text{cm} = g$, straight down. That is the acceleration of one thrown ball. So her centre of mass follows the parabola of a projectile, @sec:tdm-independent, set by the launch, @eq:fan-launch-xy. The tuck, the twist and the swing of the arms are internal motions. They change how the body turns about its centre of mass, but not the parabola, @fig:cmo-gymnast. The dot of a gymnast or a diver keeps its parabola until a push from outside, such as the floor at the landing, changes it.

::: figure fig:cmo-gymnast {fig=s15-08-gymnast width=0.9}
A front somersault in a tuck, without air, with the body drawn to scale at four equal times. Look at the centre of mass of each body: all four lie on one parabola while the body turns and curls.
:::

## A shell that bursts

What does a burst do to the centre of mass? The burst of a firework shell pulls the shell apart with large forces, but they are internal forces. They cannot change the total momentum, so the centre of mass of the parts goes on along the old parabola. This holds until the first part lands and the ground pushes on it.

::: example ex:cmo-shell (A shell that bursts at the top)
A shell is fired from flat ground at \qty{20}{m/s} and \qty{60}{°}, the other launch angle found in @ex:fan-kick. At the top it bursts into two equal parts, @fig:cmo-firework. One part stops and falls straight down. Find where the other part lands, without air.

Inputs: $v_0 = \qty{20}{m/s}$; $\theta = \qty{60}{°}$; $g = \const{g}$.

Estimate: the first part lands short of the full range, so the second part lands beyond it.

*The whole shell.* By @eq:fan-range,
$$ R = \frac{v_0^2 \sin 2\theta}{g} = \qty{35.31}{m} \approx \qty{35.3}{m} . $$
The first part lands below the top, at $x_1 = R/2$.

*The second part.* Both parts leave the top with no vertical velocity, so they land together. Then the centre of mass lands where the whole shell would have, at $x_\text{cm} = R$. For equal parts $x_\text{cm} = (x_1 + x_2)/2$, by @eq:cmo-line, so
$$ x_2 = 2R - \frac{R}{2} = \frac{3R}{2} = \qty{53}{m} . $$

Units: $(\mathrm{m/s})^2 \div \mathrm{m/s^2} = \mathrm{m}$.

Check: one half now carries all the momentum along the ground, so it moves at twice the speed of the shell. In the time of the fall it covers $R$, not $R/2$, and lands at $3R/2$. A burst that gave both parts the same velocity would land both at $R$.
:::

::: figure fig:cmo-firework {fig=s15-08-firework width=1 interactive=cmo-firework}
The shell of @ex:cmo-shell, without air. The parabola of the centre of mass is in the accent colour, and the paths of the parts are dashed. Look at the centre of mass at three times after the burst: it stays on the parabola, halfway between the parts.
:::

M1 chapter 5 treats the centre of mass of many bodies at university level, with vectors and calculus.

::: check chk:cmo-motion
1. Carts of \qty{2.0}{kg} and \qty{1.0}{kg} rest on a level track with a squeezed spring between them. The spring is let go, and the \qty{1.0}{kg} cart moves off at \qty{0.60}{m/s}. Find $v_\text{cm}$ and the velocity of the other cart.
2. A cart of \qty{3.0}{kg} at \qty{2.0}{m/s} hits a cart of \qty{1.0}{kg} at rest, and they stick. Find $v_\text{cm}$ before and after the hit.
3. True or false: a diver can rise higher by pulling in her knees after she leaves the board. Explain.
4. A shell would land \qty{60}{m} from its launch point. It bursts at the top into two equal parts, and one part falls straight down. Where does the other part land?
5. A system of total mass \qty{4.0}{kg} has its centre of mass moving at \qty{0.50}{m/s}. Find its total momentum, and the net external force that gives its centre of mass an acceleration of \qty{2.0}{m/s^2}.
:::

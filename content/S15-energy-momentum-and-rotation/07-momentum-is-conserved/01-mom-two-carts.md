---
title: Momentum is conserved
---

Roll a cart along a level track into a second cart at rest. The first cart slows down or bounces back, and the second cart moves off, so momentum passes from one cart to the other. This section shows that none of it is lost or made on the way, as long as one condition holds.

## Two pushes, two impulses

While the carts touch, each cart pushes on the other, @fig:mom-contact. As in @sec:trd-interactions, write $F_{12}$ for the push of cart 1 on cart 2 and $F_{21}$ for the push of cart 2 on cart 1. With the positive direction to the right, $F_{12}$ is positive and $F_{21}$ is negative. By the third law, @eq:trd-third-law, the two pushes have the same size and opposite directions at each instant:
$$ F_{21} = -F_{12} . $$
Both pushes start when the carts touch and stop when they separate, so both act for the same time $\Delta t$. An impulse is a mean force times $\Delta t$, @eq:imp-impulse, so the two impulses are also equal and opposite: the two shaded areas of @fig:mom-contact (b).

What else acts on each cart? The Earth pulls it down and the track pushes it up, and these two forces balance. Friction from the track is small, and the hit is short, so the impulse of friction is small too, and we leave it out. So the push of the other cart gives each cart its whole change of momentum. Write $p_1 = m_1 v_1$ and $p_2 = m_2 v_2$ for the momenta of the carts. By the impulse-momentum theorem, @eq:imp-theorem,
$$ \Delta p_1 = F_{21}\,\Delta t , \qquad \Delta p_2 = F_{12}\,\Delta t , $$
with the mean pushes during the hit. The sum is $\Delta p_1 + \Delta p_2 = (F_{21} + F_{12})\,\Delta t = 0$. What one cart gains, the other loses.

::: figure fig:mom-contact {fig=s15-07-contact width=1}
(a) Two carts during a hit, with the positive direction to the right. Each push starts at the face where the carts touch, and the two arrows have the same length. (b) The two pushes against the time. Look at the shaded areas, the impulses: they have the same size and opposite signs.
:::

## The total stays the same

Take the two carts together as the system, inside the dashed box of @fig:mom-contact. The pushes $F_{12}$ and $F_{21}$ act between two parts of the system, so they are internal forces, @sec:trd-systems. The weights and the pushes of the track are external forces, and they add to zero. A system with no net external force on it is a **closed system**.

The total momentum of the carts is $p_\text{total} = m_1 v_1 + m_2 v_2$ before the hit and $p_\text{total}' = m_1 v_1' + m_2 v_2'$ after it. The two changes of momentum add to zero, so $p_\text{total}' = p_\text{total}$:
$$ m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2' . $$ {#eq:mom-conservation}
Each velocity carries its sign, and a prime marks a value after the hit. This is the **conservation of momentum**: the total momentum of a closed system stays the same [@urone2022, Section 8.3]. The internal forces pass momentum from one body to the other, but they cannot change the total. The law holds however the bodies push on each other, so carts that bounce and carts that stick both obey it.

::: example ex:mom-two-carts (A cart that bounces back)
A cart of \qty{0.50}{kg} rolls along a level track at \qty{0.60}{m/s} and hits a cart of \qty{1.0}{kg} at rest, @fig:mom-two-carts. After the hit, the first cart moves back at \qty{0.20}{m/s}. Find the velocity of the second cart. The positive direction is to the right.

Inputs: $m_1 = \qty{0.50}{kg}$; $v_1 = \qty{0.60}{m/s}$; $m_2 = \qty{1.0}{kg}$; $v_2 = 0$; $v_1' = \qty{-0.20}{m/s}$, negative because cart 1 moves back.

Estimate: cart 2 has twice the mass, so it moves off more slowly than cart 1 came in.

*The total before.* Cart 2 is at rest, so
$$ p_\text{total} = m_1 v_1 + m_2 v_2 = \qty{0.50}{kg} \times \qty{0.60}{m/s} + 0 = \qty{0.30}{kg m/s} . $$

*The second cart.* After the hit, cart 1 has $m_1 v_1' = \qty{-0.10}{kg m/s}$. By @eq:mom-conservation the total after the hit is the same, so
$$ m_2 v_2' = p_\text{total} - m_1 v_1' = \qty{0.30}{kg m/s} - (\qty{-0.10}{kg m/s}) = \qty{0.40}{kg m/s} , $$
$$ v_2' = \frac{\qty{0.40}{kg m/s}}{\qty{1.0}{kg}} = \qty{0.40}{m/s} . $$
Cart 2 moves to the right at \qty{0.40}{m/s}.

*The changes of momentum.* Cart 1 goes from \qty{0.30}{kg m/s} to \qty{-0.10}{kg m/s}, so $\Delta p_1 = \qty{-0.40}{kg m/s}$. Cart 2 goes from 0 to \qty{0.40}{kg m/s}, so $\Delta p_2 = \qty{0.40}{kg m/s}$. The two changes are equal and opposite, as the third law says.

Units: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$.

Check: if cart 1 stopped at the hit, cart 2 would take all of the \qty{0.30}{kg m/s} and move at \qty{0.30}{m/s}. Cart 1 bounces back, so cart 2 must move faster than that, and \qty{0.40}{m/s} is faster.
:::

::: figure fig:mom-two-carts {fig=s15-07-two-carts width=1}
The carts of @ex:mom-two-carts, with the positive direction to the right. (a) Before the hit, after it, and the changes of momentum: look at the two equal and opposite arrows of the bottom row. (b) The momentum of each cart. After the hit the bar of cart 1 goes below the axis, and the total stays at the dashed line.
:::

## When the system is not closed

If a hand holds cart 2 during the hit, its push is an external force, and the total momentum of the carts changes. A falling ball has its weight as an external force, so its momentum grows as it falls. Take the ball and the Earth as the system, and it is closed again. The Earth gains as much momentum upward as the ball gains downward, but its large mass keeps its change of velocity too small to notice.

Friction stops both carts within a few seconds, so their total momentum falls to zero after the hit. Over the short time of the hit, its impulse is small. So the law compares the momenta immediately before and after a hit.

One cart by itself is not a closed system either, because the push of the other cart is external to it. So the momentum of each cart changes, while the total of the two carts does not. Chapter 8 comes back to this law with the centre of mass, which moves on at a steady velocity through any collision.

::: check chk:mom-two-carts
1. Two carts collide on a level track. Name the internal and the external forces on the system of the two carts.
2. In a hit, the momentum of cart 1 changes by \qty{-0.60}{kg m/s}. Find the change of momentum of cart 2.
3. Positive is to the right. Cart A of \qty{1.0}{kg} moves at \qty{0.50}{m/s}, and cart B of \qty{2.0}{kg} at \qty{-0.25}{m/s}. Find their total momentum. After they collide, cart A moves at \qty{-0.30}{m/s}. Find the velocity of cart B.
4. Is the momentum of a falling ball conserved? Name a closed system that holds the ball.
5. Friction on two carts is \qty{0.20}{N} in all, and their hit lasts \qty{0.010}{s}. Compare the impulse of friction with a total momentum of \qty{0.30}{kg m/s}.
:::

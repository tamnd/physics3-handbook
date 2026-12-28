---
title: Sticky collisions
---

Press a lump of modelling clay onto the front of a cart, or a strip of Velcro, and roll it into a second cart. The carts meet, stick and roll on as one body. This is the simplest collision to work out, because after the hit there is only one velocity to find.

## One common velocity

The two carts on a level track form a closed system, as in @sec:mom-two-carts, so @eq:mom-conservation holds. After the hit both carts move with the same velocity $v'$, so $v_1' = v_2' = v'$, and the right side of the law becomes $(m_1 + m_2)\,v'$. Solve for $v'$:
$$ v' = \frac{m_1 v_1 + m_2 v_2}{m_1 + m_2} . $$ {#eq:mom-sticky}
The top is the total momentum before the hit, and the bottom is the total mass, which moves on together. A collision in which the bodies stick and move on together is a **perfectly inelastic collision**. In this book, a sticky collision means a perfectly inelastic one.

::: example ex:mom-sticky (Two carts that stick)
A cart of \qty{2.0}{kg} rolls at \qty{3.0}{m/s} into a cart of \qty{1.0}{kg} at rest, and Velcro joins them, @fig:mom-sticky. Find the velocity of the joined carts, and the kinetic energy before and after the hit. The positive direction is to the right.

Inputs: $m_1 = \qty{2.0}{kg}$; $v_1 = \qty{3.0}{m/s}$; $m_2 = \qty{1.0}{kg}$; $v_2 = 0$.

Estimate: the same momentum is now shared by more mass, so the carts move on more slowly than \qty{3.0}{m/s}.

*The common velocity.* The total momentum is $m_1 v_1 = \qty{6.0}{kg m/s}$, and the total mass is \qty{3.0}{kg}. By @eq:mom-sticky,
$$ v' = \frac{\qty{6.0}{kg m/s}}{\qty{3.0}{kg}} = \qty{2.0}{m/s} . $$

*The kinetic energy.* By @eq:kpe-kinetic, before the hit only cart 1 moves:
$$ K = \tfrac12 m_1 v_1^2 = \tfrac12 \times \qty{2.0}{kg} \times (\qty{3.0}{m/s})^2 = \qty{9.0}{J} . $$
After the hit the two carts move together:
$$ K' = \tfrac12 (m_1 + m_2)\, v'^2 = \tfrac12 \times \qty{3.0}{kg} \times (\qty{2.0}{m/s})^2 = \qty{6.0}{J} . $$
So $\Delta K = K' - K = \qty{-3.0}{J}$: a third of the kinetic energy is gone.

Units: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$, and $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$.

Check: the momentum after the hit is $\qty{3.0}{kg} \times \qty{2.0}{m/s} = \qty{6.0}{kg m/s}$, the same as before. If cart 2 had almost no mass, cart 1 would roll on at nearly \qty{3.0}{m/s} and keep nearly all its kinetic energy.
:::

::: figure fig:mom-sticky {fig=s15-07-sticky width=1}
The carts of @ex:mom-sticky, with the positive direction to the right. (a) Before and after the hit: look at the two arrows of total momentum, which have the same length. (b) The kinetic energy before and after. The dashed part of the second bar is the kinetic energy that the hit takes away.
:::

## Where the kinetic energy goes

The lost kinetic energy has not vanished. The Velcro hooks bend and the clay squashes, and this deformation warms them a little. A small part leaves as the sound of the hit. Friction does the same to a sliding block, @sec:cen-friction: kinetic energy becomes internal energy, and the total energy stays the same. A collision in which the kinetic energy after is less than before is an **inelastic collision**. A sticky collision loses as much kinetic energy as the conservation of momentum allows.

So the two laws behave differently. Momentum is always conserved in a collision of a closed system, but kinetic energy is conserved only sometimes. A common mistake keeps $K$ the same in a sticky collision. With \qty{9.0}{J} shared by \qty{3.0}{kg}, the joined carts would move at \qty{2.4}{m/s} and carry \qty{7.3}{kg m/s}. That is more than the \qty{6.0}{kg m/s} that came in, and nothing outside the carts pushed on them to supply it.

## The share that stays

How much of the kinetic energy survives the hit? Take a target at rest, $v_2 = 0$. Put $v' = m_1 v_1/(m_1 + m_2)$ into $K' = \tfrac12 (m_1 + m_2)\,v'^2$, and divide by $K = \tfrac12 m_1 v_1^2$:
$$ \frac{K'}{K} = \frac{m_1}{m_1 + m_2} = \frac{1}{1 + m_2/m_1} . $$
Only the ratio of the masses enters, not the speed. For the carts of @ex:mom-sticky, $m_2/m_1 = 0.5$ gives $K'/K = \frac{2}{3}$, as we found. Two equal carts keep half, and a light cart that sticks to a heavy one keeps little, @fig:mom-k-lost. The rule holds only when the second body is at rest before the hit.

::: figure fig:mom-k-lost {fig=s15-07-k-lost width=0.6}
The share of the kinetic energy that stays after a sticky collision with a body at rest, against the ratio of the masses. Look at how the share falls as the target gets heavier.
:::

## A car hits a parked car

The same law works for cars. In many crashes the cars lock together and move on as one, so we can treat the crash as sticky.

::: example ex:mom-parked (A car hits a parked car)
A car of \qty{1500}{kg} drives through a town at \qty{50}{km/h} and hits a parked car of \qty{1000}{kg}. The two cars lock together, @fig:mom-parked. Find their velocity after the crash, and the kinetic energy that the crash takes. The masses and the speed are typical values, not data from a real crash. The positive direction is the direction of the moving car.

Inputs: $m_1 = \qty{1500}{kg}$; $v_1 = \qty{50}{km/h} = \qty{13.9}{m/s}$; $m_2 = \qty{1000}{kg}$; $v_2 = 0$.

Estimate: the moving car has more than half of the total mass, so the pair moves on at more than half of its speed.

*The common velocity.* By @eq:mom-sticky,
$$ v' = \frac{\qty{1500}{kg} \times \qty{13.9}{m/s}}{\qty{2500}{kg}} = \qty{8.34}{m/s} , $$
about \qty{8.3}{m/s}, or \qty{30}{km/h}.

*The kinetic energy.* Before the crash,
$$ K = \tfrac12 \times \qty{1500}{kg} \times (\qty{13.9}{m/s})^2 = \qty{145}{kJ} , $$
and after it
$$ K' = \tfrac12 \times \qty{2500}{kg} \times (\qty{8.34}{m/s})^2 = \qty{87}{kJ} . $$
The crash takes \qty{58}{kJ}, or 40 percent of the kinetic energy. The share kept, 0.60, is $m_1/(m_1 + m_2)$, as the rule for a target at rest says.

Units: $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$, and \qty{1}{kJ} is \qty{1000}{J}.

Check: the parked car is the lighter one, so the pair keeps more than half of the speed and of the kinetic energy. If the parked car were much heavier, the moving car would nearly stop.
:::

::: figure fig:mom-parked {fig=s15-07-parked width=0.9}
The crash of @ex:mom-parked, with the positive direction to the right. Before the crash the parked car is at rest. After it the two cars move on as one: look at the crushed fronts, where the lost kinetic energy goes.
:::

Most of the lost \qty{58}{kJ} goes into bent metal at the fronts of the cars. Crumple zones are built to take it there, and slowly enough to lower the forces on the people inside, @sec:imp-crashes. The road pushes on the tyres of the parked car with friction, an external force. Over the tenth of a second of the crash, its impulse is small next to the \qty{21000}{kg m/s} of the moving car. For the short time of the crash, the two cars form a closed system, as the two carts did. M1 chapter 7 treats collisions at university level.

::: check chk:mom-sticky
1. A cart of \qty{1.0}{kg} at \qty{2.0}{m/s} sticks to a cart of \qty{1.0}{kg} at rest. Find $v'$, $K$ and $K'$.
2. Two carts of \qty{1.0}{kg} roll toward each other at \qty{1.0}{m/s} each and stick. Find $v'$ and the kinetic energy lost. Where does it go?
3. A lump of clay of \qty{0.020}{kg} flies at \qty{5.0}{m/s} into a cart of \qty{0.48}{kg} at rest and sticks. Find $v'$ and the share of the kinetic energy that stays.
4. True or false: in a sticky collision some momentum is lost as heat. Explain.
5. A cart of \qty{1.5}{kg} at \qty{0.40}{m/s} catches up with a cart of \qty{0.50}{kg} at \qty{0.20}{m/s} and sticks to it. Find $v'$.
:::

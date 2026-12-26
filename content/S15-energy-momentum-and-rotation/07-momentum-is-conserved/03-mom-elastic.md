---
title: Elastic collisions
---

Fix a springy bumper to the front of a cart, and let it run into a second cart. The bumper squeezes and pushes back, and the carts fly apart. With good bumpers almost no kinetic energy is lost. This section finds the velocities after such a collision from two conservation laws at once.

## Two laws, two equations

Take the two carts on a level track as the closed system, and leave out friction during the short hit. The total momentum is then the same before and after every collision, by @eq:mom-conservation. In a sticky collision, @sec:mom-sticky, part of the kinetic energy becomes internal energy. A collision in which the total kinetic energy after equals the total kinetic energy before is an **elastic collision**:
$$ \frac12 m_1 v_1^2 + \frac12 m_2 v_2^2 = \frac12 m_1 v_1'^2 + \frac12 m_2 v_2'^2 . $$ {#eq:mom-elastic-k}
During the contact the bumpers store elastic energy, as a spring does (@eq:kpe-spring), and then they give all of it back, @fig:mom-contact. Real collisions are at best nearly elastic, but steel balls and magnet bumpers come close [@urone2022, Section 8.4].

::: figure fig:mom-contact {fig=s15-07-contact width=1}
The carts of @ex:mom-elastic-carts (a) before, (b) at the moment of most squeeze, when they move together, and (c) after. Compare the bars: the kinetic energy that goes into the bumpers in (b) comes back out in (c).
:::

An elastic collision so gives two equations for the two unknowns $v_1'$ and $v_2'$, and elimination solves them (math3:S14, Chapters 7 and 8).

::: derivation der:mom-elastic-1d (The velocities after an elastic collision)
Two carts of masses $m_1 > 0$ and $m_2 > 0$ move on a straight track, with the positive direction to the right. Their velocities are $v_1$ and $v_2$ before the collision and $v_1'$ and $v_2'$ after it. The net external force on the pair is zero, and the collision is elastic.

By @eq:mom-conservation, with the terms of cart 1 on the left side and those of cart 2 on the right side,
$$ m_1 (v_1 - v_1') = m_2 (v_2' - v_2) . $$
Do the same with @eq:mom-elastic-k, multiplied by 2:
$$ m_1 (v_1^2 - v_1'^2) = m_2 (v_2'^2 - v_2^2) . $$
Write each difference of two squares as a product, $a^2 - b^2 = (a - b)(a + b)$:
$$ m_1 (v_1 - v_1')(v_1 + v_1') = m_2 (v_2' - v_2)(v_2' + v_2) . $$
The carts did collide, so the velocity of cart 1 changed and $v_1 - v_1' \ne 0$. Both sides of the first equation are then not zero, and we may divide by them:
$$ v_1 + v_1' = v_2 + v_2' , \quad \text{so} \quad v_1 - v_2 = v_2' - v_1' . $$ {#eq:mom-elastic-rel}
Now let cart 2 be at rest first, $v_2 = 0$. Then $v_2' = v_1 + v_1'$. Put this into the first equation, $m_1 v_1 - m_1 v_1' = m_2 v_1 + m_2 v_1'$, and collect the terms in $v_1'$:
$$ v_1' = \frac{m_1 - m_2}{m_1 + m_2}\, v_1 , $$ {#eq:mom-elastic-1}
$$ v_2' = v_1 + v_1' = \frac{2 m_1}{m_1 + m_2}\, v_1 . $$ {#eq:mom-elastic-2}
In each step both sides have the same unit, and a fraction of two masses has no unit.
:::

Here $v_1 - v_2$ is the speed at which the carts come together, the speed of approach. $v_2' - v_1'$ is the speed at which they move apart, the speed of separation. So by @eq:mom-elastic-rel, carts in an elastic collision separate as fast as they approached.

::: example ex:mom-elastic-carts (Two carts with springy bumpers)
A cart of \qty{2.0}{kg} moves at \qty{3.0}{m/s} on a level track and hits a cart of \qty{1.0}{kg} at rest. These are the carts of @sec:mom-sticky with springy bumpers, and the collision is elastic, @fig:mom-collide. The positive direction is to the right. Find the velocities after the collision, and check both laws.

Inputs: $m_1 = \qty{2.0}{kg}$; $m_2 = \qty{1.0}{kg}$; $v_1 = \qty{3.0}{m/s}$; $v_2 = 0$.

Estimate: the heavy cart pushes the light one ahead, faster than itself, and goes on more slowly. So $v_2'$ is above \qty{3.0}{m/s}, and $v_1'$ is below it.

*The velocities.* By @eq:mom-elastic-1 and @eq:mom-elastic-2,
$$ v_1' = \frac{m_1 - m_2}{m_1 + m_2}\, v_1 = \qty{1.0}{m/s} , \qquad v_2' = \frac{2 m_1}{m_1 + m_2}\, v_1 = \qty{4.0}{m/s} . $$
Both are positive, so both carts move to the right.

*The momentum.*
$$ p_\text{total} = m_1 v_1 = \qty{6.0}{kg m/s} , \qquad p_\text{total}' = m_1 v_1' + m_2 v_2' = \qty{6.0}{kg m/s} . $$

*The kinetic energy.* By @eq:kpe-kinetic,
$$ K = \frac12 m_1 v_1^2 = \qty{9.0}{J} , \qquad K' = \frac12 m_1 v_1'^2 + \frac12 m_2 v_2'^2 = \qty{9.0}{J} . $$
Of $K'$, cart 1 has \qty{1.0}{J} and cart 2 has \qty{8.0}{J}.

Units: $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$, and the fractions of masses have no unit.

Check: the carts approach at \qty{3.0}{m/s} and separate at $v_2' - v_1' = \qty{3.0}{m/s}$, as @eq:mom-elastic-rel says. With sticky pads they would move on together at \qty{2.0}{m/s} with only \qty{6.0}{J} (@eq:mom-sticky). At the moment of most squeeze, the bumpers hold the other \qty{3.0}{J}.
:::

::: figure fig:mom-collide {fig=s15-07-collide width=1 interactive=mom-collide}
The carts of @ex:mom-elastic-carts (a) before and (b) after the elastic collision. Compare the bars: the total momentum and the total kinetic energy stay the same, but each cart has a new share.
:::

In the moving version of @fig:mom-collide you set the two masses, the two velocities and the bounciness $e$ of @sec:mom-restitution.

## Equal carts swap

What does a moving cart do when it hits an equal cart at rest? Put $m_1 = m_2$ into @eq:mom-elastic-1 and @eq:mom-elastic-2. Then $v_1' = 0$ and $v_2' = v_1$: the moving cart stops dead, and the other cart leaves with its velocity, @fig:mom-swap. This answers the Predict of the opening. Equal carts swap their velocities even when both move at first, since the swap keeps both totals. Newton's cradle passes the swap along a row of equal steel balls, and a pool ball that hits another head on nearly stops.

::: figure fig:mom-swap {fig=s15-07-swap width=0.8}
Two equal carts in an elastic collision, (a) before and (b) after. Cart 1 stops, and cart 2 leaves with the velocity that cart 1 had.
:::

## Heavy and light carts

@fig:mom-mass-ratio plots both velocities after the collision against the share of the total mass in cart 1. A heavy cart that hits a light one at rest hardly slows down, and it sends the light cart off at nearly $2 v_1$. A light cart that hits a heavy one bounces back at nearly its own speed, $v_1' \approx -v_1$, and the heavy cart hardly moves. A ball that bounces off a wall is the end of this line, and @sec:mom-restitution takes it up.

The carts of @sec:mom-two-carts lie between these limits: \qty{0.50}{kg} at \qty{0.60}{m/s} hits \qty{1.0}{kg} at rest. @eq:mom-elastic-1 and @eq:mom-elastic-2 give $v_1' = \qty{-0.20}{m/s}$ and $v_2' = \qty{0.40}{m/s}$, the values found there. The kinetic energy is \qty{0.090}{J} before, and \qty{0.010}{J} plus \qty{0.080}{J} after, so that collision was elastic.

::: figure fig:mom-mass-ratio {fig=s15-07-mass-ratio width=0.9}
The velocities after an elastic collision with cart 2 at rest, as fractions of $v_1$, against the share of the mass in cart 1. The dots mark the carts of @sec:mom-two-carts, equal carts and the carts of @ex:mom-elastic-carts. Follow the lines to the two ends.
:::

::: check chk:mom-elastic
1. A cart of \qty{1.0}{kg} at \qty{2.0}{m/s} hits an equal cart at rest elastically. Find both velocities after the hit.
2. A cart of \qty{3.0}{kg} at \qty{2.0}{m/s} hits a cart of \qty{1.0}{kg} at rest elastically. Find $v_1'$ and $v_2'$.
3. For the carts of question 2, show that the total momentum and the total kinetic energy do not change.
4. A table-tennis ball at \qty{5.0}{m/s} hits a bowling ball at rest head on, elastically. Say what each ball does.
5. Two carts approach each other at \qty{4.0}{m/s} and collide elastically. Find the speed at which they separate.
:::

---
title: The ballistic pendulum
---

A musket ball crosses a room in a few thousandths of a second. In 1742 no clock could time so short a flight. Benjamin Robins caught the ball in a heavy block that hung like a pendulum, and he measured how far the block swung. How can a slow swing give the speed of a fast ball?

## Two stages, two laws

A **ballistic pendulum** is a heavy block that hangs from a pivot and catches a fast body. A ball of mass $m$ at the speed $v$ hits the block, of mass $M$, at rest, @fig:mom-ballistic. The motion has two stages, and a different law holds in each.

::: figure fig:mom-ballistic {fig=s15-07-ballistic width=1}
The two stages of a ballistic pendulum, with the positive direction to the right. (a) Before the hit, the ball carries all the momentum. (b) Right after the hit, the block and the ball carry the same momentum at a far lower speed. (c) At the top of the swing, the block has risen by $h$, and the chord $c$ joins the middle of the block at its lowest and highest places.
:::

*The hit.* Take the ball and the block as the system. The ball sticks in the block, so this is a sticky collision (@sec:mom-sticky). The hit is so short that the block has not yet moved away from below the pivot. The string still pulls straight up, so no external force acts along the line of the hit. Momentum along that line is conserved, and by @eq:mom-sticky the block moves off at
$$ v' = \frac{m}{m+M}\,v . $$
Kinetic energy is not conserved: the block keeps only the share $m/(m+M)$ of it, and the rest goes into the wood.

*The swing.* Now take the block, the ball and the Earth as the system. The pull of the string and the weight give a net force on the block, so the momentum of the block is not conserved. But the string pulls at right angles to the motion and does no work. If we leave out the drag of the air, mechanical energy is conserved (@eq:cen-conservation). The block rises by $h$, so as in @sec:cen-pendulum, $v' = \sqrt{2gh}$. The two stages together give the speed of the ball:
$$ v = \frac{m+M}{m}\sqrt{2gh} . $$ {#eq:mom-ballistic}

The method replaces a fast flight that no one can time with a slow swing that anyone can measure, through the large factor $(m+M)/m$. The two laws must not change places. If we wrongly keep the kinetic energy equal across the hit, we get $v = \sqrt{(m+M)/m}\,\sqrt{2gh}$. That has the square root of the right factor, so the speed comes out far too small.

## Robins's pendulum

Robins described his machine in *New Principles of Gunnery* [@robins1742, Proposition VIII], @fig:mom-robins. An iron pendulum hung by an axis from a frame of poles. A thick piece of wood on its lower part caught the ball. A narrow ribbon, fixed to the bottom of the pendulum, passed between two steel edges that a screw pressed together. The swing pulled out a length of ribbon, and that length is the chord $c$ of the arc.

::: figure fig:mom-robins {fig=s15-07-robins width=0.8}
A sketch of Robins's pendulum, after his words, not a copy of his plate. The dashed outline is the pendulum at the top of its swing. Look at the ribbon: the length that the swing pulls through the steel edges is the chord $c$.
:::

The chord gives the rise. Let a point of the block, at the distance $L$ from the axis, move out sideways by $x$ as it rises by $h$. Pythagoras gives $x^2 + (L-h)^2 = L^2$ for the triangle at the axis. The chord gives a second triangle, with $c^2 = x^2 + h^2$. Together they give $c^2 = 2Lh$, an exact result:
$$ h = \frac{c^2}{2L} . $$

::: example ex:mom-robins (The speed of a musket ball from Robins's swing)
Robins fired a musket ball of a twelfth of a pound. The iron swings about its axis, so he worked out the mass that acts at the centre of the wood, where the ball struck: 42 pounds and half an ounce. That centre was 66 inches below the axis, and the chord there was nearly 16 inches. Find the speed of the ball.

Inputs: $m = \qty{0.03780}{kg}$; $M = \qty{19.065}{kg}$; $L = \qty{1.6764}{m}$; $c = \qty{0.4064}{m}$; $g = \const{g}$.

Estimate: the factor $(m+M)/m$ is about 500, and a swing of a few centimetres needs about \qty{1}{m/s}, so $v$ is near \qty{500}{m/s}.

*The swing.* The block rose by
$$ h = \frac{c^2}{2L} = \qty{0.04926}{m} , $$
so right after the hit it moved at $v' = \sqrt{2gh} = \qty{0.9831}{m/s}$.

*The hit.* The factor is $(m+M)/m = 505.4$, so by @eq:mom-ballistic
$$ v = \frac{m+M}{m}\,v' = \qty{497}{m/s} . $$

Units: $\sqrt{\mathrm{m/s^2} \times \mathrm{m}} = \mathrm{m/s}$, and the factor has no unit.

Check: a block of no mass gives $v = \sqrt{2gh}$, the speed of a ball thrown up to the height $h$. Ours is about 1630 feet per second. Robins found 1641, about \qty{500}{m/s}, because he rounded the swing up to three and a quarter feet per second. The ball brought \qty{4.67}{kJ}, and the swing had only \qty{9.23}{J}, the share $1/505.4$. Keeping the kinetic energy across the hit would give \qty{22.1}{m/s}, more than twenty times too small.
:::

::: check chk:mom-ballistic-pendulum
1. Name the system in each stage of a ballistic pendulum. What is conserved in each stage, and why?
2. A ball of \qty{0.010}{kg} sticks in a block of \qty{1.99}{kg}, and the block rises by \qty{0.050}{m}. Find $v'$ and $v$.
3. In question 2, what fraction of the kinetic energy of the ball does the block keep right after the hit?
4. A student puts the kinetic energy of the ball of question 2 equal to that of the block after the hit. What speed does she find, and what is wrong?
5. A ball of twice the mass hits the block of question 2 at the same speed. About how many times higher does the block rise?
:::

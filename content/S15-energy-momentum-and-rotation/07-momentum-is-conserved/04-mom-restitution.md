---
title: How bouncy?
---

Drop a tennis ball on a hard floor and listen. The clicks of the bounces come faster and faster, like a drum roll that dies away. This section puts one number on how bouncy a collision is, and reads it from those clicks.

## The coefficient of restitution

Most collisions are neither sticky nor elastic: the bodies separate, but more slowly than they approached. An elastic collision makes the two speeds equal (@eq:mom-elastic-rel), so we compare them, @fig:mom-restitution. The **coefficient of restitution** $e$ is the speed of separation divided by the speed of approach:
$$ e = \frac{v_2' - v_1'}{v_1 - v_2} . $$ {#eq:mom-restitution}

Cart 1 is the cart behind, so $v_1 - v_2$ is positive while the carts approach. A sticky collision has $e = 0$, because the carts move on at one velocity (@eq:mom-sticky), and an elastic collision has $e = 1$. A value of $e$ belongs to a pair of bodies: a tennis ball bounces well on concrete and badly on sand.

Could $e$ be larger than 1? The bodies would then separate faster than they approached, with more kinetic energy than before. That needs a store of energy inside them, such as a squeezed spring that the hit sets free.

::: figure fig:mom-restitution {fig=s15-07-restitution width=0.9}
The speeds that define $e$. (a) Two carts before (top row) and after (bottom row) the collision. (b) A ball comes down to the floor and goes up again.
:::

## A ball on the floor

When a ball bounces, the second body is the floor, fixed to the Earth. Take the ball and the Earth as the system. The pull of the Earth and the push of the floor are internal, so the system is closed. The Earth takes the opposite change of momentum. Its mass is so large that its change of velocity is far too small to see. So $v_2 = v_2' = 0$ in @eq:mom-restitution, and
$$ e = -\frac{v_1'}{v_1} . $$
The ball moves down before the bounce and up after it, so $e$ is positive. It is the speed up after the bounce over the speed down before it.

Times and heights are easier to measure than speeds. We leave out the drag of the air, so the ball comes back to the floor at the speed $v$ with which it left. It stays in the air for $t = 2v/g$ (@eq:ffa-time-in-air) and rises to $h = v^2/(2g)$ (@eq:ffa-max-height). So the ratio of two times between bounces is $e$, and the ratio of two heights is $e^2$. The ball of @ex:cen-bounce fell from \qty{1.0}{m} and rose to \qty{0.60}{m}, so its $e$ is $\sqrt{0.60}$, about 0.77. The two equations together give the height of a bounce from its time in the air:
$$ h = \frac{g t^2}{8} . $$ {#eq:mom-bounce-height}

The phyphox experiment "Inelastic Collision" records the clicks with the microphone of a phone and finds the heights from the times [@phyphox-inelastic-collision]. The air slows a light ball such as a table-tennis ball more, so the method is less exact for it.

::: example ex:mom-tennis-e (The bounce of a tennis ball)
A tennis ball is let go from rest \qty{1.00}{m} above a hard floor, @fig:mom-bounce. The times between the first three clicks are \qty{0.677}{s} and \qty{0.508}{s}. These readings are simulated, but typical. Find $e$ from the two times, and again from the heights.

Inputs: $h_0 = \qty{1.00}{m}$; $t_1 = \qty{0.677}{s}$; $t_2 = \qty{0.508}{s}$; $g = \const{g}$.

Estimate: the second flight is about three quarters of the first, so $e$ is near 0.75.

*From the times.* The ball leaves the second bounce with $e$ times the speed of the first, so
$$ e = \frac{t_2}{t_1} = 0.750 . $$

*From the heights.* By @eq:mom-bounce-height, the first bounce rises to
$$ h_1 = \frac{g t_1^2}{8} = \qty{0.562}{m} . $$
The ball reaches the floor at $\sqrt{2 g h_0}$ and leaves at $\sqrt{2 g h_1}$, so
$$ e = \sqrt{\frac{h_1}{h_0}} = 0.750 . $$

Units: $\mathrm{m/s^2} \times \mathrm{s^2} = \mathrm{m}$, and $e$ has no unit.

Check: the two values come from different bounces and agree, so $e$ is nearly the same at each bounce. The second bounce rises to $h_2 = g t_2^2/8 = \qty{0.316}{m}$, which is $e^2 h_1$. The tennis rules ask for a rebound of \qty{134.62}{cm} to \qty{147.32}{cm} from \qty{254}{cm} onto concrete [@itf2024]. That is $e$ from 0.73 to 0.76, and our ball lies inside.
:::

::: figure fig:mom-bounce {fig=s15-07-bounce width=0.9 interactive=mom-bounce}
The height of the ball of @ex:mom-tennis-e against time; each dot is a click. Each time between clicks is $e$ times the one before, and each height is $e^2$ times the one before.
:::

In the moving version of @fig:mom-bounce you set $e$ and watch the heights and the times change. The lab of this chapter measures $e$ with a phone in this way. B1 chapter 3 finds $e$ for the balls of four sports, and M1 chapter 7 takes it further.

::: check chk:mom-restitution
1. A ball hits the floor at \qty{5.0}{m/s} and leaves it at \qty{4.0}{m/s}. Find $e$.
2. A cart at \qty{0.60}{m/s} hits a cart at rest. After the hit, the carts move on at \qty{0.10}{m/s} and \qty{0.40}{m/s}. Find $e$.
3. A ball let go from \qty{2.0}{m} rises to \qty{1.28}{m}. Find $e$.
4. The times between the first three clicks of a bouncing ball are \qty{0.80}{s} and \qty{0.60}{s}. Find $e$ and the height of the first bounce.
5. What is $e$ for two carts that stick together? Why can $e$ not be above 1 for carts with no store of energy?
:::

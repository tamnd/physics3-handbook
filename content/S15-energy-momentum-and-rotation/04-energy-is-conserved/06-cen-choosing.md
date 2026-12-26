---
title: Forces or energy?
---

Many problems of motion can be solved in two ways. Newton's second law gives the acceleration, and the equations of motion of S14 then give speeds and times. The energy of a system gives speeds in one step, with no acceleration at all. Which way should you choose? This section solves one slide both ways and compares them.

## The same slide, two ways

@ex:cen-two-ways takes a block on a rough ramp. The first route uses the forces of Chapter 1 and the second law of S14, and the second uses @eq:cen-friction-energy.

::: example ex:cen-two-ways (A block on a rough ramp, two ways)
A block of \qty{2.0}{kg} starts from rest and slides \qty{2.0}{m} down a ramp at $30^\circ$, with a coefficient of kinetic friction $\mu_k = 0.20$, @fig:cen-two-ways. Find its speed at the foot of the ramp, first with forces and then with energy. Leave out the drag of the air.

Inputs: $m = \qty{2.0}{kg}$; $d = \qty{2.0}{m}$; $\theta = 30^\circ$; $\mu_k = 0.20$; $g = \const{g}$.

Estimate: the ramp is $d \sin 30^\circ = \qty{1.0}{m}$ high, so with no friction $v = \sqrt{2 g h} \approx \sqrt{20} \approx \qty{4.5}{m/s}$. Friction is $\mu_k$ times the normal force, and the normal force is $\cos 30^\circ / \sin 30^\circ \approx 1.7$ times the pull down the slope. So friction takes about $0.2 \times 1.7 \approx 35$ % of the energy. With 65 % of the energy left, the speed is about $\sqrt{0.65} \times \qty{4.5}{m/s} \approx \qty{3.6}{m/s}$.

*By forces.* The parts of the weight along and across the slope come from @eq:fan-slope-parts and @eq:fan-normal:
$$ F_\parallel = m g \sin\theta = \qty{2.0}{kg} \times \const{g} \times \sin 30^\circ = \qty{9.81}{N} , $$
$$ F_N = m g \cos\theta = \qty{2.0}{kg} \times \const{g} \times \cos 30^\circ = \qty{16.9914}{N} . $$
Kinetic friction acts up the slope, with $F_{f,k} = \mu_k F_N = 0.20 \times \qty{16.9914}{N} = \qty{3.3983}{N}$ by @eq:frc-kinetic. The net force down the slope is $\qty{9.81}{N} - \qty{3.3983}{N} = \qty{6.4117}{N}$, so by Newton's second law (@law:snd-second-law)
$$ a = \frac{F_\text{net}}{m} = \frac{\qty{6.4117}{N}}{\qty{2.0}{kg}} = \qty{3.2059}{m/s^2} . $$
The acceleration is steady, so @eq:acc-v2 with $v_0 = 0$ gives
$$ v = \sqrt{2 a d} = \sqrt{2 \times \qty{3.2059}{m/s^2} \times \qty{2.0}{m}} = \qty{3.5810}{m/s} \approx \qty{3.6}{m/s} . $$

*By energy.* The system is the block, the Earth and the ramp, with the level of zero at the foot. The height of the start is $h = d \sin\theta = \qty{1.0}{m}$, so at the top
$$ U_1 = m g h = \qty{2.0}{kg} \times \const{g} \times \qty{1.0}{m} = \qty{19.62}{J} . $$
The thermal energy comes from @eq:cen-thermal, with $F_{f,k} = \qty{3.3983}{N}$ as above:
$$ \Delta E_\text{th} = F_{f,k}\,d = \qty{3.3983}{N} \times \qty{2.0}{m} = \qty{6.7966}{J} . $$
@eq:cen-friction-energy with $K_1 = 0$ and $U_2 = 0$ leaves $K_2 = U_1 - \Delta E_\text{th} = \qty{19.62}{J} - \qty{6.7966}{J} = \qty{12.8234}{J}$, so
$$ v = \sqrt{\frac{2 K_2}{m}} = \sqrt{\frac{2 \times \qty{12.8234}{J}}{\qty{2.0}{kg}}} = \qty{3.5810}{m/s} \approx \qty{3.6}{m/s} . $$

Units: a newton per kilogram is $\mathrm{m/s^2}$, and a joule per kilogram is $\mathrm{m^2/s^2}$, whose square root is $\mathrm{m/s}$.

Check: the two routes agree to the last digit, as they must, and the estimate of \qty{3.6}{m/s} agrees too. With $\mu_k = 0$, both routes give $v = \sqrt{2 g h} = \qty{4.4294}{m/s}$. With $\mu_k = \tan 30^\circ = 0.577$, friction equals the pull down the slope, and the block gains no speed at all.
:::

::: figure fig:cen-two-ways {fig=s15-04-two-ways width=1}
The block of @ex:cen-two-ways. (a) The forces on the block: the weight, the normal force and the kinetic friction up the slope, which the route by forces adds. (b) The energy bars at the top and at the foot, with the level of zero at the foot. The route by energy shares the \qty{19.6}{J} of $U_g$ between $K$ and $E_\text{th}$.
:::

## When energy is quicker

Compare the two routes. The route by forces needed the parts of the weight, the net force, the acceleration and an equation of motion. The route by energy needed only the heights, the thermal energy and $K = \frac{1}{2} m v^2$. With friction, the routes are close in length, since both need $F_N$ to find the friction. With no friction, the energy route takes one line, $v = \sqrt{2 g h}$.

Energy is much quicker when the path curves, as on a curved slide, a roller coaster or a pendulum. There the normal force changes direction at every point, so the acceleration changes too, and the equations for a steady acceleration do not apply. The energy route does not care about the shape of the path. It needs only the heights at the two moments, as in @sec:cen-roller-coaster and @sec:cen-pendulum. Energy has no direction, so there are no parts to find.

Choose energy when a problem asks for a speed at a given height or after a given distance. Choose forces when it asks for an acceleration, a force at one moment, or a time.

## What energy cannot give

Energy gives speeds, but not times, as @fig:cen-same-height shows with two smooth ramps of the same height, \qty{1.0}{m}. By energy, a block reaches the foot of each at the same speed, $\sqrt{2 g h} = \qty{4.43}{m/s}$, but not in the same time. On the steep ramp the acceleration $g \sin\theta$ (@eq:fan-smooth) is larger, and the path is shorter.

To find a time, you need the acceleration. On a straight ramp from rest, the mean speed is half the final speed (@eq:acc-x-mean), so the time is $t = 2d/v$. The gentle ramp of $30^\circ$ is \qty{2.0}{m} long, so the slide takes $2 \times \qty{2.0}{m} / \qty{4.4294}{m/s} = \qty{0.90}{s}$. The steep ramp of $60^\circ$ is \qty{1.1547}{m} long, so its slide takes \qty{0.52}{s}. Energy also gives no direction of motion, so it cannot tell you where a ball lands, only how fast it moves when it gets there.

::: figure fig:cen-same-height {fig=s15-04-same-height width=1}
Two smooth ramps of the same height, \qty{1.0}{m}, drawn to the same scale. A block that slides from the top of either reaches the foot at the same speed, \qty{4.43}{m/s}, as energy says. The times differ: \qty{0.90}{s} down the gentle ramp and \qty{0.52}{s} down the steep one.
:::

::: check chk:cen-choosing
1. A skier starts from rest at the top of a curved, icy hill \qty{12}{m} high. Which route gives her speed at the bottom more quickly? Find the speed, with no friction or drag.
2. In @ex:cen-two-ways, the block took \qty{1.1170}{s} to slide down. How long would it take with no friction?
3. Why can the energy of a pendulum not tell you how long one swing takes?
4. A crate slides down a rough ramp. Explain why the energy route still needs the normal force.
5. Two balls slide without friction from the same height, one down a gentle ramp and one down a steep ramp. Which reaches the bottom first, and which is faster there?
:::

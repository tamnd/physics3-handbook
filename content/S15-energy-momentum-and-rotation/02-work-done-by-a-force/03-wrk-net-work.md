---
title: The work of all the forces
---

A body usually feels several forces at once, and each force does its own work. Their works add as plain numbers, since work has no direction. This section shows that the sum is the work of the net force. In Chapter 3 this sum tells how the speed of the body changes, so it is worth a section of its own.

## The sum of the works

Take a body that moves as a whole, without turning, so that every force acts at a point with the same displacement $d$. Each force does the work of its component along the displacement, times $d$. Add these works, and the components along the displacement add first:
$$ W_\text{net} = W_1 + W_2 + W_3 + \dots = F_{\text{net},\parallel}\, d . $$ {#eq:wrk-net}

Here $F_{\text{net},\parallel}$ is the component of the net force along the displacement. So the sum of the works of all the forces, the **net work**, equals the work of the net force. The rule holds for constant forces and a straight displacement, the same for every force. The components across the displacement do no work, and they drop out.

::: example ex:wrk-net-sledge (The net work on the sledge)
Find the net work on the sledge of @ex:wrk-sledge in two ways: from the table of works, and from the net force of @ex:fan-sledge.

*From the works.* The table gives
$$ W_\text{net} = \qty{5196.15}{J} - \qty{926.25}{J} + 0 + 0 = \qty{4269.90}{J} \approx \qty{4270}{J} . $$

*From the net force.* @ex:fan-sledge found the net forward force, $F_\text{net} = \qty{85.398}{N}$, along the displacement. By @eq:wrk-net,
$$ W_\text{net} = F_\text{net}\, d = \qty{85.398}{N} \times \qty{50}{m} = \qty{4269.90}{J} . $$

Check: the two ways agree to the last digit, as @eq:wrk-net says they must.
:::

@fig:wrk-sledge-bars draws the four works of the sledge as bars. The bar of the rope rises above the axis, and the bar of friction hangs below it. The bars of the weight and the normal force have no height. The last bar, the net work, is the sum of the other four.

::: figure fig:wrk-sledge-bars {fig=s15-02-sledge-bars width=0.9}
The works of the four forces on the sledge of @ex:wrk-sledge over \qty{50}{m}, and their sum. The tension does $+\qty{5196}{J}$, friction $-\qty{926}{J}$, and the weight and the normal force do none. The net work is $+\qty{4270}{J}$.
:::

A body that moves at a steady velocity has zero net force (@sec:inr-equilibrium). What is its net work? By @eq:wrk-net it is zero too, since the net force is zero. The bag of @ex:wrk-lift rose at a steady speed. The hands did $+\qty{94.2}{J}$ of work on it, and gravity did $-\qty{94.2}{J}$, so the net work was zero.

## The work of gravity

The weight of a body points straight down, so only a change of height counts. When the body rises by a height $h$, the component of its displacement along the weight is $-h$, so the weight does the work
$$ W_g = -m g h . $$ {#eq:wrk-gravity}

When the body falls by $h$, the work of gravity is $+m g h$. The rule holds near the surface of the Earth, where the weight stays the same.

Now push the body up a smooth ramp, at the angle $\alpha$ to the horizontal, to the same height $h$. Does gravity do less work along the gentler path? The path is longer: the ramp has the length $L = h/\sin\alpha$, by @eq:fan-slope-ratios. But the weight pulls against the motion with only its component along the ramp, $m g\sin\alpha$, by @eq:fan-slope-parts. The work of gravity is then
$$ W_g = -m g\sin\alpha \times \frac{h}{\sin\alpha} = -m g h . $$

The $\sin\alpha$ cancels, so the work of gravity depends only on the change of height, not on the slope of the path.

::: example ex:wrk-ramps (Three ramps of the same height)
The bag of @ex:wrk-lift, \qty{12}{kg}, is pushed at a steady speed up a smooth ramp to a table \qty{0.80}{m} high, @fig:wrk-ramps. The push acts along the ramp. Compare ramps at \qty{15}{°}, \qty{30}{°} and \qty{60}{°} with a straight lift. For each, find the push, the length of the path and the work of the push.

Inputs: $m = \qty{12}{kg}$; $h = \qty{0.80}{m}$; $g = \const{g}$.

Estimate: the work of the push should be the \qty{94.2}{J} of @ex:wrk-lift each time.

*The push.* The ramp is smooth and the speed is steady, so the push balances the component of the weight down the ramp: $F = m g\sin\alpha$.

*The length.* $L = h/\sin\alpha$.

*The work.* The push and the displacement both point up the ramp, so $W = F L$.

| Path | Push (N) | Length (m) | Work of the push (J) |
| --- | --- | --- | --- |
| ramp at \qty{15}{°} | 30.47 | 3.091 | 94.18 |
| ramp at \qty{30}{°} | 58.86 | 1.600 | 94.18 |
| ramp at \qty{60}{°} | 101.95 | 0.924 | 94.18 |
| straight lift | 117.72 | 0.800 | 94.18 |

Units: newtons times metres give joules.

Check: the work is the same for every path, because gravity does $-m g h = -\qty{94.18}{J}$ on each, and the net work is zero at a steady speed. The normal force of the ramp is at right angles to the motion and does no work.
:::

::: figure fig:wrk-ramps {fig=s15-02-ramps width=1 interactive=wrk-ramps}
Three smooth ramps of the same height, \qty{0.80}{m}, at \qty{15}{°}, \qty{30}{°} and \qty{60}{°}, and a straight lift. The arrow along each ramp is the push needed to move the bag of @ex:wrk-ramps at a steady speed, drawn to scale. A gentle ramp needs a small push over a long path.
:::

In the moving version of @fig:wrk-ramps, one slider sets the angle of the ramp and another sets its height. The push, the length and the two works change with them. At a fixed height the work of the push stays the same at every angle.

A ramp does not save work, but it trades force for distance: a smaller push over a longer path. This is why a ramp helps a person who cannot lift a load straight up. A real ramp has friction, and then the push does more work than $m g h$, as the lab of @sec:wrk-ramp-lab shows.

::: check chk:wrk-net-work
1. Three forces on a box do $+\qty{40}{J}$, $-\qty{15}{J}$ and \qty{0}{J}. Find the net work.
2. A lift carries a person of \qty{60}{kg} up by \qty{12}{m}. Find the work of gravity on the person.
3. A car moves at a steady velocity on a level road. What is the net work on it?
4. A ball of \qty{0.50}{kg} falls \qty{3.0}{m}. Find the work of gravity on it.
5. A smooth ramp at \qty{20}{°} and a smooth ramp at \qty{40}{°} both rise by \qty{1.0}{m}. On which ramp does gravity do more work on a box pushed up it?
:::

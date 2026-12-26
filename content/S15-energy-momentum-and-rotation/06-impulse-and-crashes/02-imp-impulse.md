---
title: Impulse
---

A tennis ball stays on the strings of a racket for a few thousandths of a second. In that short time it stops, and then it flies back faster than it came. A large force must act on it, but only for a moment. This section measures the effect of a force by the force and its time together.

## Force times time

Multiply both sides of @eq:imp-newton by $\Delta t$ to get $F_\text{net} \Delta t = \Delta p$. The left side is a force times the time for which it acts. Let $F_\text{avg}$ be the mean value of a force over the time $\Delta t$. The **impulse** of the force is this mean value times the time:
$$ \mathbf{J} = \mathbf{F}_\text{avg} \Delta t . $$ {#eq:imp-impulse}
Impulse is a vector in the direction of the force, and on a line $J$ carries a sign, as $p$ does. The unit of impulse is the newton second, N s, the same unit as the unit of momentum, because $\mathrm{N\,s} = \mathrm{kg\,m/s^2} \times \mathrm{s} = \mathrm{kg\,m/s}$.

The impulse of the net force on a body equals the change of the momentum of the body. This is the **impulse-momentum theorem**:
$$ \mathbf{J} = \Delta \mathbf{p} . $$ {#eq:imp-theorem}
So a small force for a long time and a large force for a short time can give the same change of momentum [@urone2022, Section 8.2]. Often one force is much larger than all the others, as the push of a racket on a ball. Then the impulse of that force by itself is close to $\Delta p$.

::: example ex:imp-racket (A ball on a racket)
A tennis ball of \qty{0.057}{kg} comes in at \qty{30}{m/s}. It leaves the racket at \qty{40}{m/s} the other way, after \qty{4.0}{ms} on the strings, @fig:imp-racket. These are typical values for a hard shot. The positive direction is the way the ball leaves. Find the change of momentum of the ball, and the mean force of the racket on it.

Inputs: $m = \qty{0.057}{kg}$; $v_\text{initial} = \qty{-30}{m/s}$; $v_\text{final} = \qty{40}{m/s}$; $\Delta t = \qty{4.0}{ms}$.

Estimate: the velocity changes by 70 m/s, and about 0.06 kg times 70 m/s is some 4 kg m/s. Over 4 ms, that needs a mean force of about 1000 N.

*The momenta.* By @eq:imp-momentum,
$$ p_\text{initial} = m v_\text{initial} = \qty{0.057}{kg} \times (\qty{-30}{m/s}) = \qty{-1.71}{kg m/s} , $$
$$ p_\text{final} = m v_\text{final} = \qty{0.057}{kg} \times \qty{40}{m/s} = \qty{2.28}{kg m/s} . $$

*The change.*
$$ \Delta p = p_\text{final} - p_\text{initial} = \qty{2.28}{kg m/s} - (\qty{-1.71}{kg m/s}) = \qty{3.99}{kg m/s} . $$
The sign of $p_\text{initial}$ matters here: the ball turns back, so the change is the sum of the two sizes, not their difference.

*The mean force.* By @eq:imp-impulse and @eq:imp-theorem,
$$ F_\text{avg} = \frac{\Delta p}{\Delta t} = \frac{\qty{3.99}{kg m/s}}{\qty{0.0040}{s}} = \qty{1.0}{kN} . $$
It is positive, so the racket pushes the ball the way it leaves.

Units: $(\mathrm{kg\,m/s}) / \mathrm{s} = \mathrm{kg\,m/s^2} = \mathrm{N}$.

Check: the weight of the ball is about \qty{0.56}{N}, less than a thousandth of the push of the racket. So the push is almost the whole net force. If the ball stopped on the strings, the change would be only \qty{1.71}{kg m/s}.
:::

::: figure fig:imp-racket {fig=s15-06-racket width=1}
The ball of @ex:imp-racket before, during and after its time on the strings, with the positive direction to the right. Compare the momentum arrows: the ball turns back, so the change of momentum $\Delta p$, drawn at the same scale under (c), is longer than either of them.
:::

## The area under a force-time graph

The force of a racket or a foot is not steady: it rises from zero to a peak and falls back to zero. @fig:imp-area plots such a force against time, a force-time graph. For a steady force over a time $\Delta t$, the graph is a rectangle, and its area is the impulse $F \Delta t$. Cut a changing force into thin strips of time, each with a nearly steady force. The area of each strip is the impulse in its short time, and the strips add up to the whole area. So the impulse of a force is the area under its force-time graph [@urone2022, Section 8.2]. The same rule gave the displacement from the area under a velocity-time graph, @sec:acc-area, and the work from the area under a force-distance graph, @sec:wrk-graphs.

The mean force is then the height of a rectangle with the same base and the same area, $F_\text{avg} = J / \Delta t$.

::: example ex:imp-kick (A kick from a graph)
A football of \qty{0.43}{kg} lies at rest. A kick pushes it with a force that rises in a straight line to \qty{2000}{N}, @fig:imp-area. The force then falls back to zero in the same way, \qty{8.0}{ms} after the start. These are typical values, not measured ones. Leave out the other forces during the kick. Find the impulse, the mean force and the speed of the ball after the kick.

Inputs: $m = \qty{0.43}{kg}$; $\Delta t = \qty{8.0}{ms}$; a peak of \qty{2000}{N}.

Estimate: the force is about 1000 N on average, for about 0.01 s. That gives some 10 N s, and a speed of about 10 N s over 0.4 kg, some 25 m/s.

*The impulse.* The graph is a triangle with a base of \qty{8.0}{ms} and a height of \qty{2000}{N}:
$$ J = \frac12 \times \qty{0.0080}{s} \times \qty{2000}{N} = \qty{8.0}{N s} . $$

*The mean force.*
$$ F_\text{avg} = \frac{J}{\Delta t} = \frac{\qty{8.0}{N s}}{\qty{0.0080}{s}} = \qty{1000}{N} , $$
half the peak.

*The speed.* The ball starts at rest, so $p_\text{initial} = 0$ and $\Delta p = m v_\text{final}$. By @eq:imp-theorem,
$$ v_\text{final} = \frac{J}{m} = \frac{\qty{8.0}{N s}}{\qty{0.43}{kg}} = \qty{18.6}{m/s} \approx \qty{19}{m/s} . $$

Units: $\mathrm{N\,s} / \mathrm{kg} = (\mathrm{kg\,m/s}) / \mathrm{kg} = \mathrm{m/s}$.

Check: for a triangle the mean force is half the peak, as the dashed rectangle of @fig:imp-area shows. With the same peak and twice the time, the impulse and the speed would both double.
:::

::: figure fig:imp-area {fig=s15-06-area width=0.8}
The force of the kick of @ex:imp-kick against time. The shaded triangle is the impulse, and the dashed rectangle at the mean force has the same base and the same area.
:::

## A bounce and a stop

Throw a ball of clay at a wall, and it stops. Throw a rubber ball, and it bounces back. Which ball gets the larger impulse from the wall? The wall must first stop each ball, and to send the rubber ball back, it must then give it a momentum the other way. So a bounce has a larger change of momentum than a stop, and a larger impulse, @fig:imp-bounce.

::: example ex:imp-bounce (A stop and a bounce)
A ball of \qty{0.50}{kg} hits a wall at \qty{6.0}{m/s}. In one case it stops, and in the other it bounces back at \qty{4.0}{m/s}. The positive direction is away from the wall. Find the change of momentum of the ball in each case, and so the impulse from the wall.

Inputs: $m = \qty{0.50}{kg}$; $v_\text{initial} = \qty{-6.0}{m/s}$; $v_\text{final} = 0$ for the stop, and $v_\text{final} = \qty{4.0}{m/s}$ for the bounce.

Estimate: the stop takes away 0.5 kg times 6 m/s, some 3 kg m/s. The bounce also adds 0.5 kg times 4 m/s, so it gives about 5 kg m/s.

*The stop.* With $v_\text{final} = 0$, by @eq:imp-theorem,
$$ J = m (v_\text{final} - v_\text{initial}) = \qty{0.50}{kg} \times \qty{6.0}{m/s} = \qty{3.0}{kg m/s} . $$

*The bounce.* With $v_\text{final} = \qty{4.0}{m/s}$,
$$ J = m (v_\text{final} - v_\text{initial}) = \qty{0.50}{kg} \times \qty{10.0}{m/s} = \qty{5.0}{kg m/s} . $$
Both impulses are positive: the wall pushes the ball away from itself.

Units: kg times m/s gives kg m/s, which is the same as N s.

Check: a ball that came back at its full \qty{6.0}{m/s} would get \qty{6.0}{kg m/s}, twice the impulse of the stop. A ball that came back at almost zero speed would get almost the impulse of the stop, and real balls lie between these two limits.
:::

::: figure fig:imp-bounce {fig=s15-06-bounce width=0.9 interactive=imp-bounce}
The ball of @ex:imp-bounce: (a) it stops at the wall; (b) it bounces back. Compare the change of momentum in the bottom row of each panel: the bounce has the longer arrow.
:::

If the two contacts last the same time, the ball that bounces feels the larger mean force. In the moving version of @fig:imp-bounce you set the speed of the bounce, and the change of momentum and the impulse follow it. The volume B1 comes back to bounces and rackets in its Chapter 3, and M1 treats impulse at university level in its Chapter 5.

@eq:imp-impulse also works the other way round. For a given change of momentum the impulse is fixed, so a longer time means a smaller mean force, $F_\text{avg} = \Delta p / \Delta t$. @sec:imp-crashes uses this idea for crumple zones and airbags.

::: check chk:imp-impulse
1. A force of \qty{50}{N} pushes a cart for \qty{0.20}{s}. Find the impulse of the force.
2. Show that the newton second is the same unit as the kilogram metre per second.
3. A force rises in a straight line from zero to \qty{600}{N} and falls back to zero in the same way, \qty{0.010}{s} in all. Find its impulse and its mean force.
4. A ball of \qty{0.20}{kg} hits a wall at \qty{10}{m/s} and bounces back at \qty{10}{m/s}. Find the size of its change of momentum. What would it be if the ball stopped?
5. The same change of momentum, \qty{3.0}{kg m/s}, happens once in \qty{0.010}{s} and once in \qty{0.10}{s}. Find the mean force each time.
:::

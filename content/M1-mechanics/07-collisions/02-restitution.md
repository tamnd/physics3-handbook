---
title: The coefficient of restitution
---

Drop a tennis ball on a stone floor. It does not stick to the floor, and it does not come back all the way to your hand. Most collisions are like this: they lie between the two limits of @sec:collisions-in-1d. To describe such a collision we need one more number, and @eq:relative-velocity-reverses suggests which one. In an elastic collision the bodies move apart as fast as they came together. In a sticky collision they do not move apart at all. In between, they move apart more slowly than they came together.

## The definition

::: definition def:coefficient-of-restitution (Coefficient of restitution)
Two bodies collide on a line. The **coefficient of restitution** $e$ of the collision is the ratio of their relative speed after the collision to their relative speed before it:
$$ e = -\frac{v_{2\mathrm{f}} - v_{1\mathrm{f}}}{v_{2\mathrm{i}} - v_{1\mathrm{i}}} . $$ {#eq:restitution}
It is a pure number, with $0 \le e \le 1$ in a collision without stored energy. An elastic collision has $e = 1$, and a perfectly inelastic collision has $e = 0$.
:::

The minus sign makes $e$ positive: before the collision the bodies come together, and after it they move apart, so the relative velocity changes its sign. @fig:restitution-definition shows the definition. The number $e$ depends on the two bodies together, not on one of them. A [tennis ball]{.idx} has one value of $e$ on concrete and another on grass.

::: figure fig:restitution-definition {fig=m1-07-restitution-definition width=1}
The coefficient of restitution. Top: before the collision body 1 moves toward body 2, and the gap between them closes at the speed $|v_{2\mathrm{i}} - v_{1\mathrm{i}}|$. Bottom: after the collision the gap opens at the speed $|v_{2\mathrm{f}} - v_{1\mathrm{f}}|$. The ratio of the two speeds is $e$.
:::

The momentum law @eq:momentum-1d and @eq:restitution are two linear equations for the two final velocities. Their solution is
$$ v_{1\mathrm{f}} = \frac{m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}} - e\,m_2 (v_{1\mathrm{i}} - v_{2\mathrm{i}})}{m_1 + m_2} , \qquad v_{2\mathrm{f}} = \frac{m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}} + e\,m_1 (v_{1\mathrm{i}} - v_{2\mathrm{i}})}{m_1 + m_2} . $$ {#eq:collision-e}
For $e = 1$ these are the velocities of @eq:elastic-1d, and for $e = 0$ both are the velocity of @eq:sticky. Put in the carts of @fig:collision-1d-cases, of \qty{1.0}{kg} each, with A at \qty{2.0}{m/s} and B at rest, and $e = 0.5$. Then $v_{1\mathrm{f}} = (2.0 - 0.5 \times 2.0)/2\,\mathrm{m/s} = \qty{0.5}{m/s}$ and $v_{2\mathrm{f}} = (2.0 + 0.5 \times 2.0)/2\,\mathrm{m/s} = \qty{1.5}{m/s}$. The kinetic energy falls from \qty{2.0}{J} to $0.125 + 1.125 = \qty{1.25}{J}$. @fig:collision-e-family shows the final velocities for all values of $e$.

::: figure fig:collision-e-family {fig=m1-07-collision-e-family width=1 interactive=collision-e-family}
The velocities after the collision of the two carts of @fig:collision-1d-cases, against the coefficient of restitution $e$. Cart A is at \qty{2.0}{m/s} and cart B is at rest before the collision. At $e = 0$ both carts move at \qty{1.0}{m/s}. As $e$ grows, cart A slows down and cart B speeds up, until at $e = 1$ they have exchanged their velocities. The two lines are always at the same distance from \qty{1.0}{m/s}, the velocity of the centre of mass.
:::

## A ball on the floor

When a ball hits the floor, body 2 is the Earth. Its mass is so large that its velocity stays zero, and @eq:restitution becomes $v_\mathrm{f} = -e\,v_\mathrm{i}$. The ball leaves the floor with $e$ times the speed with which it arrived. It keeps the fraction $e^2$ of its kinetic energy, and the rest goes into internal energy of the ball and the floor, and into sound.

A ball that falls from rest through the height $h_0$ hits the floor at the speed $\sqrt{2gh_0}$ (@ex:fall-speed). It leaves at $e\sqrt{2gh_0}$ and rises to the height $h_1$ with $2gh_1 = e^2 \cdot 2gh_0$. So
$$ h_1 = e^2 h_0 , \qquad e = \sqrt{\frac{h_1}{h_0}} . $$ {#eq:e-from-heights}
This is the easiest way to measure $e$: drop the ball and measure how high it bounces. @fig:bounce-heights shows the path of a ball that bounces many times. Each height is the fraction $e^2$ of the height before.

::: figure fig:bounce-heights {fig=m1-07-bounce-heights width=1}
The height of a ball against time, from a drop of \qty{1.00}{m} with $e = 0.80$ and no air drag. Each arc is a parabola. Each bounce height is $0.64$ times the one before, and each time between two bounces is $0.80$ times the one before. The ball comes to rest at $T = \qty{4.06}{s}$, after an infinite number of bounces.
:::

::: example ex:tennis-ball-e (The bounce test of a tennis ball)
The rules of tennis set the bounce of the ball [@itf2024]. A ball is dropped from a height of \qty{254}{cm} onto a hard, flat floor, such as concrete, at \qty{20}{°C}. It must bounce to a height of more than \qty{134.62}{cm} and less than \qty{147.32}{cm}. The heights are those of the bottom of the ball. What values of $e$ do the rules allow?

*Estimate.* The ball bounces to a little more than half of the height, so $e^2 \approx 0.56$ and $e \approx 0.75$.

*Solution.* By @eq:e-from-heights the limits are
$$ e_\text{min} = \sqrt{\frac{134.62}{254}} = 0.728 , \qquad e_\text{max} = \sqrt{\frac{147.32}{254}} = 0.762 . $$
@fig:tennis-ball-test shows the test.

*Check.* The air slows the ball while it falls and while it rises, so the true $e$ is a little larger than $\sqrt{h_1/h_0}$. A tennis ball has a terminal speed of about \qty{22}{m/s}. Take a drag force that grows as the square of the speed. Then the ball hits the floor at \qty{6.88}{m/s} in place of \qty{7.06}{m/s}. To reach the same height, it must leave the floor about 1.5 percent faster than without air. So the true range of $e$ is about 0.76 to 0.79, some 4 percent above the values without air. The rules of the ITF avoid this question: they set the heights, not $e$.
:::

::: figure fig:tennis-ball-test {fig=m1-07-tennis-ball-test width=1}
The bounce test of a tennis ball [@itf2024]. The ball is dropped from \qty{254}{cm} onto concrete. The shaded band from \qty{134.62}{cm} to \qty{147.32}{cm} is the range of bounce heights that the rules allow. By @eq:e-from-heights this is the range $0.728 \le e \le 0.762$, if we neglect the air.
:::

## The rhythm of the bounces

The times between the bounces give $e$ more exactly than the heights. A ball that leaves the floor at the speed $v$ comes back after the time $2v/g$ of its flight. This is the reason for the rule of @fig:opening-bounce-sound.

::: derivation der:bounce-times (The times between the bounces)
A ball falls from rest through $h_0$. It hits the floor for the first time at $t_0 = \sqrt{2h_0/g}$, with the speed $v_0 = g t_0$. At each bounce its speed is multiplied by $e$. So after the bounce number $n$, with $n = 1, 2, 3, \dots$, it leaves the floor at the speed $e^n v_0$. It flies for the time
$$ \tau_n = \frac{2e^n v_0}{g} = 2e^n t_0 $$ {#eq:bounce-intervals}
and hits the floor again. Each time between two bounces is the fraction $e$ of the time before.
:::

The times make a [geometric series]{.idx}, and their logarithms lie on a straight line against $n$, with slope $\ln e$. @fig:restitution-geometric shows this. You can find $e$ from any two neighbouring times. A phone can time a click to about \qty{1}{ms}. The times between clicks are a few tenths of a second, so each ratio has an uncertainty of about 0.5 percent. The air changes each time of flight by a small fraction. In the ratio of two neighbouring times these fractions partly cancel, so the times give $e$ better than the heights. The home lab of this chapter uses this method.

::: figure fig:restitution-geometric {fig=m1-07-restitution-geometric width=1}
The times $\tau_n$ between the bounces of @fig:bounce-heights against the number $n$ of the bounce, on a log scale. The points lie on a straight line with slope $\ln e$ per bounce. A ball with a smaller $e$ gives a steeper line; the line for $e = 0.60$ is shown for comparison.
:::

In this model the ball never makes a last bounce, and yet it comes to rest after a finite time. To see how, add the times.

::: derivation der:total-bounce-time (The total time of the bounces)
The ball falls for $t_0$ and then flies for $\tau_1, \tau_2, \dots$ The total time is
$$ T = t_0 + \sum_{n=1}^{\infty} 2e^n t_0 = t_0 \left( 1 + \frac{2e}{1 - e} \right) = t_0\,\frac{1 + e}{1 - e} , $$ {#eq:total-bounce-time}
where the sum of the geometric series is $e/(1 - e)$ for $0 \le e < 1$ (math3:N1, Chapter 4). The infinite number of bounces takes a finite time.
:::

::: example ex:bounce-total-time (How long does a ball bounce?)
A ball with $e = 0.80$ is dropped from $h_0 = \qty{1.00}{m}$. How long does it bounce, and how far does it travel up and down in total?

*Estimate.* The first fall takes about half a second. The factor $(1 + e)/(1 - e) = 9$, so the ball bounces for about \qty{4}{s}.

*Solution.* With $g = \const{g}$, the first fall takes $t_0 = \sqrt{2h_0/g} = \qty{0.4515}{s}$, and by @eq:total-bounce-time
$$ T = 0.4515\,\mathrm{s} \times \frac{1.80}{0.20} = \qty{4.06}{s} . $$
The heights are $h_0, e^2 h_0, e^4 h_0, \dots$, and the ball travels each bounce height twice, up and down. The total path is
$$ h_0 + 2h_0\,\frac{e^2}{1 - e^2} = h_0\,\frac{1 + e^2}{1 - e^2} = 1.00\,\mathrm{m} \times \frac{1.64}{0.36} = \qty{4.56}{m} . $$

*Check.* The first bounce takes $2 \times 0.80 \times 0.4515\,\mathrm{s} = \qty{0.72}{s}$, and the time is mostly in the first few bounces. After 16 bounces the bounce height is $0.64^{16} \times 1.00\,\mathrm{m} = \qty{0.8}{mm}$, and the remaining time is only $\sum_{n \ge 16} \tau_n = 2 \times 0.80^{16} \times 0.4515\,\mathrm{s}/0.20 = \qty{0.13}{s}$.
:::

The model breaks down for the last bounces, before the infinite number is reached. A real ball is in contact with the floor for a few milliseconds at each bounce. When the time of flight becomes as short as this, the ball no longer flies between bounces: it rattles on the floor and then lies still. The model gives the total time well all the same, because the last bounces take so little of it.

## What sets the value of e

The same ball jumps back from tiles and hardly bounces on a carpet. So the coefficient of restitution belongs to the collision, not to the ball. It depends on several things.

- *The materials of both bodies.* On a carpet or on a thin board that bends, much of the energy goes into the floor. A value of $e$ that is measured on stone holds only for floors that are as hard and as heavy.
- *The speed of the collision.* At higher speeds the bodies bend more, and more of the work goes into internal energy. For most balls $e$ falls slowly as the speed of the collision grows. @fig:restitution-vs-speed shows the shape of this fall for a simple model of a ball.
- *The temperature.* A cold [squash ball]{.idx} hardly bounces. Players warm it up by hitting it for a few minutes before a game, and its $e$ goes up.
- *The air pressure in a ball.* Most tennis balls hold air at a pressure above that of the air outside. Where the air is thin, at high altitude, the difference is larger and the ball bounces higher. So the rules of tennis allow a second kind of ball for play at high altitude [@itf2024]. Its bounce height in the test must be from \qty{121.92}{cm} to \qty{134.62}{cm}.

::: figure fig:restitution-vs-speed {fig=m1-07-restitution-vs-speed width=1}
The coefficient of restitution of a ball against the speed of the collision, in a model of a soft ball whose material resists fast changes of shape [@brilliantov1996]. At small speeds $1 - e$ grows as the fifth root of the speed. The curve is drawn for a ball with $e = 0.80$ at \qty{1}{m/s}; the shape, not the values, is the result of the model. A real ball needs its own measurements.
:::

The constant $e$ is a model with a known limit. Over a small range of speeds, such as the bounces of one drop, it describes a ball well. Over a large range of speeds, as from a gentle drop to a serve at \qty{50}{m/s}, you need a measured $e$ for each speed.

::: check chk:restitution
1. A ball hits the floor at \qty{5.0}{m/s} and leaves it at \qty{4.0}{m/s}. What is $e$? What fraction of its kinetic energy does the ball keep?
2. A ball with $e = 0.70$ is dropped from \qty{2.0}{m}. How high does it bounce?
3. A phone records the clicks of a bouncing ball. Two neighbouring times between clicks are \qty{0.400}{s} and \qty{0.340}{s}. What is $e$?
4. Two carts collide with $e = 0$. What kind of collision is it?
:::

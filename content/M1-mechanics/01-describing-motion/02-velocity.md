---
title: Velocity
---

Bolt took \qty{1.88}{s} for the first \qty{10}{m} of his race, and \qty{0.81}{s} for the \qty{10}{m} from \qty{60}{m} to \qty{70}{m}. In the second interval he moved faster. "How fast" compares a displacement with the time that it takes, and this section makes the comparison exact. It does it twice: first over an interval of time, and then at one instant.

## Average velocity {#sec:average-velocity}

::: definition def:average-velocity (Average velocity)
A particle has the position $x_1$ at the time $t_1$ and the position $x_2$ at a later time $t_2$. Its average velocity over the interval is
$$ \bar v = \frac{\Delta x}{\Delta t} = \frac{x_2 - x_1}{t_2 - t_1}. $$ {#eq:average-velocity}
The SI unit is the metre per second (m/s).
:::

The bar over $v$ means an average over an interval. The [average velocity]{.idx} has a sign, the sign of $\Delta x$. A particle that moves toward negative $x$ has a negative average velocity.

The average velocity has a picture. Mark the two points $(t_1, x_1)$ and $(t_2, x_2)$ on the graph of $x$ against $t$, and draw the straight line through them. This line is a [secant]{.idx}. It rises by $\Delta x$ over the run $\Delta t$, so its slope is $\Delta x / \Delta t$. The average velocity is the slope of the secant, as in @fig:secant-slope.

::: figure fig:secant-slope {fig=m1-01-secant-slope width=0.8}
The distance fallen by the ball of @fig:opening-strobe against the time. The secant from $P$ at \qty{0.10}{s} to $Q$ at \qty{0.40}{s} rises by $\Delta d = \qty{0.736}{m}$ over $\Delta t = \qty{0.30}{s}$. Its slope, \qty{2.45}{m/s}, is the average velocity of the ball over this interval.
:::

For the falling ball we use the distance fallen $d$, measured downward from the point of release, as the position. The ruler of @fig:opening-strobe gives $d = \qty{4.9}{cm}$ at \qty{0.10}{s} and $d = \qty{78.5}{cm}$ at \qty{0.40}{s}. The average velocity over this interval is $\qty{0.736}{m} / \qty{0.30}{s} = \qty{2.45}{m/s}$.

::: example ex:bolt-intervals (Bolt's velocity over 10 m)
Find Bolt's average velocity over the first \qty{10}{m} and over the \qty{10}{m} from \qty{60}{m} to \qty{70}{m}. Use the times of @sec:position-and-time and their uncertainty of \qty{0.02}{s}.

For the first \qty{10}{m}, the motion starts at the reaction time, \qty{0.146}{s} after the gun, and ends at \qty{1.88}{s}. So $\Delta t = \qty{1.88}{s} - \qty{0.146}{s} = \qty{1.734}{s}$ and $\bar v = \qty{10}{m} / \qty{1.734}{s} = \qty{5.77}{m/s}$.

From \qty{60}{m} to \qty{70}{m}, $\Delta t = \qty{7.10}{s} - \qty{6.29}{s} = \qty{0.81}{s}$ and $\bar v = \qty{10}{m} / \qty{0.81}{s} = \qty{12.35}{m/s}$.

Each time is uncertain by \qty{0.02}{s}. In the difference of two times the two errors add as independent errors, to $\sqrt{0.02^2 + 0.02^2}\ \mathrm{s} = \qty{0.028}{s}$. That is 3.5 percent of \qty{0.81}{s}, so $\bar v$ is uncertain by 3.5 percent too: $\bar v = 12.3 \pm 0.4\ \mathrm{m/s}$. The reaction time is known to the millisecond, so the first interval has only the error of one time: $\bar v = 5.77 \pm 0.07\ \mathrm{m/s}$.
:::

@fig:bolt-velocity shows the average velocity over each \qty{10}{m} of the race. Over the whole race from the gun, Bolt's average velocity was $\qty{100}{m} / \qty{9.58}{s} = \qty{10.4}{m/s}$. No \qty{10}{m} interval had this velocity: the average hides a slow start and a fast middle. In the last \qty{40}{m} the values do not change within their error bars.

::: figure fig:bolt-velocity {fig=m1-01-bolt-velocity width=0.85}
Bolt's average velocity over each \qty{10}{m} of the race, from the data of @fig:bolt-positions. Each bar spans the time of one interval, counted from the start of his motion. The error bars come from the uncertainty of \qty{0.02}{s} on each time. The fastest interval is from \qty{60}{m} to \qty{70}{m}, at \qty{12.3}{m/s}.
:::

## Velocity at an instant {#sec:velocity-at-an-instant}

A speedometer shows one number at each instant, not an average over \qty{10}{m}. To get a velocity at one instant, take the average over a shorter and shorter interval. A data list stops you at its time step, so use a model. The positions of the falling ball in @fig:opening-strobe follow the rule
$$ d(t) = \tfrac12 g t^2, $$ {#eq:fall-distance}
with $g = \qty{9.81}{m/s^2}$. You can test the rule on the ruler: at $t = \qty{0.45}{s}$ it gives $\tfrac12 \times \const{g} \times (\qty{0.45}{s})^2 = \qty{0.993}{m}$, the last image. @sec:constant-acceleration shows where the rule comes from.

Fix the instant $t = \qty{0.30}{s}$, the point $P$. Take the average velocity from $t$ to $t + \Delta t$ for smaller and smaller $\Delta t$:

| $\Delta t$ (s) | $d(t + \Delta t) - d(t)$ (m) | $\bar v$ (m/s) |
| --- | --- | --- |
| 0.1 | 0.34335 | 3.4335 |
| 0.01 | 0.0299205 | 2.99205 |
| 0.001 | 0.0029479 | 2.9479 |
| 0.0001 | 0.00029435 | 2.9435 |

The averages fall toward \qty{2.943}{m/s}. The algebra says why. With @eq:fall-distance,
$$ d(t + \Delta t) - d(t) = \tfrac12 g \left( t^2 + 2t\,\Delta t + \Delta t^2 \right) - \tfrac12 g t^2 = g t\,\Delta t + \tfrac12 g\,\Delta t^2, $$
so the average velocity over the interval is
$$ \bar v = g t + \tfrac12 g\,\Delta t. $$
The second term is $\qty{4.905}{m/s^2} \times \Delta t$, and it goes to zero with $\Delta t$. What stays is $g t = \const{g} \times \qty{0.30}{s} = \qty{2.943}{m/s}$. This number is the velocity of the ball at the instant \qty{0.30}{s}.

::: definition def:velocity (Velocity)
The **velocity** of a particle at the time $t$ is the limit of its average velocity over the interval from $t$ to $t + \Delta t$ as $\Delta t$ goes to zero:
$$ v(t) = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t} = \frac{\mathrm{d}x}{\mathrm{d}t}. $$ {#eq:velocity}
The velocity is the derivative of the position with respect to the time. Its SI unit is the metre per second.
:::

This is the derivative of math3:N1, Chapter 7, with $t$ in place of the variable and $x$ in place of the function. Each rule of differentiation is now a rule of motion. The derivative of $\tfrac12 g t^2$ is $g t$, so the falling ball has the velocity $v = g t$ at each instant.

The limit has a picture too. As $\Delta t$ shrinks, the second point of the secant slides along the curve toward $P$. The secant turns, and its slope settles at one value. The line that it settles on is the [tangent]{.idx} at $P$. The velocity at an instant is the slope of the tangent to the $x$-$t$ graph at that instant. @fig:secant-to-tangent shows three secants on their way to the tangent.

::: figure fig:secant-to-tangent {fig=m1-01-secant-to-tangent width=0.8 interactive=secant-to-tangent}
Secants from $P$, at $t = \qty{0.30}{s}$, to points \qty{0.15}{s}, \qty{0.10}{s} and \qty{0.05}{s} later. Their slopes are \qty{3.68}{m/s}, \qty{3.43}{m/s} and \qty{3.19}{m/s}. As $\Delta t$ goes to zero they close in on the tangent at $P$, with the slope \qty{2.94}{m/s}. On the web page you drag $\Delta t$ to zero and read the slope.
:::

With a list of data you cannot let $\Delta t$ go to zero. The smallest interval is the time step of the record, and a short interval makes the errors large. In @ex:bolt-intervals an error of \qty{0.028}{s} on an interval of \qty{0.81}{s} gave 3.5 percent. On an interval of \qty{1}{m}, about \qty{0.08}{s} for Bolt, the same error would give about 35 percent. Two ideas help. The first is the [central difference]{.idx}, the average over the interval from $t - \Delta t$ to $t + \Delta t$:
$$ v(t) \approx \frac{x(t + \Delta t) - x(t - \Delta t)}{2\,\Delta t}. $$ {#eq:central-difference}
For the falling ball it gives $g t$ for each $\Delta t$, with no error at all, because the terms in $\Delta t^2$ cancel. For other motions its error shrinks as $\Delta t^2$, much faster than the error of the forward secant, which shrinks only as $\Delta t$ (the term $\tfrac12 g\,\Delta t$ above). The second idea is a smooth model fitted to many points, and @sec:measuring-g uses it.

## Speed {#sec:speed}

The velocity has a sign, which gives the direction of motion along the axis. Its size is the **speed**, $\lvert v \rvert$. A speedometer shows the speed, and it shows the same number when the car moves forward at \qty{5}{km/h} and when it moves backward at \qty{5}{km/h}. The speed is never negative.

The [average speed]{.idx} over an interval is the distance travelled divided by the time, $s / \Delta t$. It is not the size of the average velocity. The walker of @fig:displacement-vs-distance takes \qty{9}{s} for the walk. The average velocity is $\qty{3}{m} / \qty{9}{s} = \qty{0.33}{m/s}$ and the average speed is $\qty{9}{m} / \qty{9}{s} = \qty{1}{m/s}$.

## Reading an x-t graph {#sec:reading-an-xt-graph}

You can read the velocity off an $x$-$t$ graph without a formula. At each instant, look at the tangent.

- A tangent that rises to the right means $v > 0$: the particle moves toward positive $x$.
- A tangent that falls to the right means $v < 0$.
- A steeper tangent means a larger speed.
- A horizontal tangent means $v = 0$: the particle is at rest for that instant. It is often a turning point.
- A straight graph means a constant velocity.

::: example ex:cart (A cart on a test track)
<!-- phb:allow U003 the numbers of the model carry the units that the text gives: x in metres and t in seconds -->
A cart moves along a straight track with the position $x(t) = 0.25\,t^3 - 3\,t^2 + 9\,t$ for $0 \le t \le \qty{8}{s}$. Here $x$ is in metres and $t$ in seconds; the three numbers have the units $\mathrm{m/s^3}$, $\mathrm{m/s^2}$ and $\mathrm{m/s}$. Find the velocity, the times when the cart is at rest, and the displacement, the distance travelled, the average velocity and the average speed over the \qty{8}{s}.

The velocity is the derivative:
<!-- phb:allow U003 the numbers of the model carry the units that the text gives: x in metres and t in seconds -->
$$ v(t) = \tfrac34\,t^2 - 6\,t + 9 = \tfrac34\,(t - 2)(t - 6). $$
<!-- phb:allow N001 x(t) is the function of the example, not an input -->
It is zero at $t = \qty{2}{s}$ and at $t = \qty{6}{s}$. It is positive before \qty{2}{s}, negative between \qty{2}{s} and \qty{6}{s}, and positive after \qty{6}{s}. The positions are $x(0) = 0$, $x(\qty{2}{s}) = \qty{8}{m}$, $x(\qty{6}{s}) = 0$ and $x(\qty{8}{s}) = \qty{8}{m}$. So the cart goes forward \qty{8}{m}, back \qty{8}{m} and forward \qty{8}{m} again.

<!-- phb:allow N001 x(t) is the function of the example, not an input -->
The displacement is $x(\qty{8}{s}) - x(0) = \qty{8}{m}$ and the distance travelled is $(8 + 8 + 8)\ \mathrm{m} = \qty{24}{m}$. The average velocity is $\qty{8}{m} / \qty{8}{s} = \qty{1}{m/s}$, and the average speed is $\qty{24}{m} / \qty{8}{s} = \qty{3}{m/s}$. @fig:reading-xt draws the position.
:::

::: figure fig:reading-xt {fig=m1-01-reading-xt width=0.85}
The position of the cart of @ex:cart, with short tangents at five instants. Their slopes are the velocities: \qty{3.75}{m/s} at $A$, zero at $B$, $-\qty{3}{m/s}$ at $C$, zero at $D$ and \qty{6.19}{m/s} at $E$.
:::

In the figure the tangents give the velocity at a glance. At $B$ and $D$ the tangent is horizontal and the cart turns. Between them the graph falls, so the cart moves backward. At $C$, at \qty{4}{s}, it falls most steeply: the cart moves backward fastest, at \qty{3}{m/s}. @fig:speed-vs-velocity draws the velocity and the speed of the same cart. The speed is the velocity with the negative part folded up.

::: figure fig:speed-vs-velocity {fig=m1-01-speed-vs-velocity width=0.85}
The cart of @ex:cart. (a) The velocity $v(t)$ is negative between \qty{2}{s} and \qty{6}{s}, while the cart moves backward. (b) The speed $\lvert v(t) \rvert$ is never negative; it is zero at the two turning points.
:::

::: check chk:velocity
1. A car drives \qty{30}{km} north in \qty{20}{min} and then \qty{10}{km} south in \qty{10}{min}. Take north as positive. Find its average velocity and its average speed over the \qty{30}{min}, in km/h.
2. A particle has the position $x(t) = 4t - t^2$, with $x$ in metres and $t$ in seconds. Find its velocity at \qty{1}{s} and at \qty{3}{s}. When is it at rest?
3. From the table of @sec:position-and-time, find Bolt's average velocity from \qty{50}{m} to \qty{100}{m}.
4. Use the central difference with $\Delta t = \qty{0.1}{s}$ to find the velocity of the falling ball at \qty{0.30}{s}. Compare it with the forward average in the table.
:::

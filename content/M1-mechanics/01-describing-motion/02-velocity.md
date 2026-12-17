---
title: Velocity
---

Bolt took 1.89 s for the first 10 m of his race, and 0.81 s for the 10 m from 60 m to 70 m. In the second interval he moved faster. "How fast" compares a displacement with the time that it takes, and this section makes the comparison exact. It does it twice: first over an interval of time, and then at one instant.

## Average velocity {#sec:average-velocity}

::: definition def:average-velocity (Average velocity)
A particle has the position $x_1$ at the time $t_1$ and the position $x_2$ at a later time $t_2$. Its average velocity over the interval is
$$ \bar v = \frac{\Delta x}{\Delta t} = \frac{x_2 - x_1}{t_2 - t_1}. $$ {#eq:average-velocity}
The SI unit is the metre per second (m/s).
:::

The bar over $v$ means an average over an interval. The [average velocity]{.idx} has a sign, the sign of $\Delta x$. A particle that moves toward negative $x$ has a negative average velocity.

The average velocity has a picture. Mark the two points $(t_1, x_1)$ and $(t_2, x_2)$ on the graph of $x$ against $t$, and draw the straight line through them. This line is a [secant]{.idx}. It rises by $\Delta x$ over the run $\Delta t$, so its slope is $\Delta x / \Delta t$. The average velocity is the slope of the secant, as in @fig:secant-slope.

::: figure fig:secant-slope {fig=m1-01-secant-slope width=0.8}
The distance fallen by the ball of @fig:opening-strobe against the time. The secant from $P$ at 0.10 s to $Q$ at 0.40 s rises by $\Delta d = 0.736\ \mathrm{m}$ over $\Delta t = 0.30\ \mathrm{s}$. Its slope, 2.45 m/s, is the average velocity of the ball over this interval.
:::

For the falling ball we use the distance fallen $d$, measured downward from the point of release, as the position. The ruler of @fig:opening-strobe gives $d = 4.9\ \mathrm{cm}$ at 0.10 s and $d = 78.5\ \mathrm{cm}$ at 0.40 s. The average velocity over this interval is $0.736\ \mathrm{m} / 0.30\ \mathrm{s} = 2.45\ \mathrm{m/s}$.

::: example ex:bolt-intervals (Bolt's velocity over 10 m)
Find Bolt's average velocity over the first 10 m and over the 10 m from 60 m to 70 m. Use the times of @sec:position-and-time and their uncertainty of 0.02 s.

For the first 10 m, the motion starts at the reaction time, 0.146 s after the gun, and ends at 1.89 s. So $\Delta t = 1.89\ \mathrm{s} - 0.146\ \mathrm{s} = 1.744\ \mathrm{s}$ and $\bar v = 10\ \mathrm{m} / 1.744\ \mathrm{s} = 5.73\ \mathrm{m/s}$.

From 60 m to 70 m, $\Delta t = 7.10\ \mathrm{s} - 6.29\ \mathrm{s} = 0.81\ \mathrm{s}$ and $\bar v = 10\ \mathrm{m} / 0.81\ \mathrm{s} = 12.35\ \mathrm{m/s}$.

Each time is uncertain by 0.02 s. In the difference of two times the two errors add as independent errors, to $\sqrt{0.02^2 + 0.02^2}\ \mathrm{s} = 0.028\ \mathrm{s}$. That is 3.5 percent of 0.81 s, so $\bar v$ is uncertain by 3.5 percent too: $\bar v = 12.3 \pm 0.4\ \mathrm{m/s}$. The reaction time is known to the millisecond, so the first interval has only the error of one time: $\bar v = 5.73 \pm 0.07\ \mathrm{m/s}$.
:::

@fig:bolt-velocity shows the average velocity over each 10 m of the race. Over the whole race from the gun, Bolt's average velocity was $100\ \mathrm{m} / 9.58\ \mathrm{s} = 10.4\ \mathrm{m/s}$. No 10 m interval had this velocity: the average hides a slow start and a fast middle. In the last 40 m the values do not change within their error bars.

::: figure fig:bolt-velocity {fig=m1-01-bolt-velocity width=0.85}
Bolt's average velocity over each 10 m of the race, from the data of @fig:bolt-positions. Each bar spans the time of one interval, counted from the start of his motion. The error bars come from the uncertainty of 0.02 s on each time. The fastest interval is from 60 m to 70 m, at 12.3 m/s.
:::

## Velocity at an instant {#sec:velocity-at-an-instant}

A speedometer shows one number at each instant, not an average over 10 m. To get a velocity at one instant, take the average over a shorter and shorter interval. A data list stops you at its time step, so use a model. The positions of the falling ball in @fig:opening-strobe follow the rule
$$ d(t) = \tfrac12 g t^2, $$ {#eq:fall-distance}
with $g = 9.81\ \mathrm{m/s^2}$. You can test the rule on the ruler: at $t = 0.45\ \mathrm{s}$ it gives $\tfrac12 \times 9.81 \times 0.45^2\ \mathrm{m} = 0.993\ \mathrm{m}$, the last image. @sec:constant-acceleration shows where the rule comes from.

Fix the instant $t = 0.30\ \mathrm{s}$, the point $P$. Take the average velocity from $t$ to $t + \Delta t$ for smaller and smaller $\Delta t$:

| $\Delta t$ (s) | $d(t + \Delta t) - d(t)$ (m) | $\bar v$ (m/s) |
| --- | --- | --- |
| 0.1 | 0.34335 | 3.4335 |
| 0.01 | 0.0299205 | 2.99205 |
| 0.001 | 0.0029479 | 2.9479 |
| 0.0001 | 0.00029435 | 2.9435 |

The averages fall toward 2.943 m/s. The algebra says why. With @eq:fall-distance,
$$ d(t + \Delta t) - d(t) = \tfrac12 g \left( t^2 + 2t\,\Delta t + \Delta t^2 \right) - \tfrac12 g t^2 = g t\,\Delta t + \tfrac12 g\,\Delta t^2, $$
so the average velocity over the interval is
$$ \bar v = g t + \tfrac12 g\,\Delta t. $$
The second term is $4.905\ \mathrm{m/s^2} \times \Delta t$, and it goes to zero with $\Delta t$. What stays is $g t = 9.81\ \mathrm{m/s^2} \times 0.30\ \mathrm{s} = 2.943\ \mathrm{m/s}$. This number is the velocity of the ball at the instant 0.30 s.

::: definition def:velocity (Velocity)
The **velocity** of a particle at the time $t$ is the limit of its average velocity over the interval from $t$ to $t + \Delta t$ as $\Delta t$ goes to zero:
$$ v(t) = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t} = \frac{\mathrm{d}x}{\mathrm{d}t}. $$ {#eq:velocity}
The velocity is the derivative of the position with respect to the time. Its SI unit is the metre per second.
:::

This is the derivative of math3:N1, Chapter 7, with $t$ in place of the variable and $x$ in place of the function. Each rule of differentiation is now a rule of motion. The derivative of $\tfrac12 g t^2$ is $g t$, so the falling ball has the velocity $v = g t$ at each instant.

The limit has a picture too. As $\Delta t$ shrinks, the second point of the secant slides along the curve toward $P$. The secant turns, and its slope settles at one value. The line that it settles on is the [tangent]{.idx} at $P$. The velocity at an instant is the slope of the tangent to the $x$-$t$ graph at that instant. @fig:secant-to-tangent shows three secants on their way to the tangent.

::: figure fig:secant-to-tangent {fig=m1-01-secant-to-tangent width=0.8 interactive=secant-to-tangent}
Secants from $P$, at $t = 0.30\ \mathrm{s}$, to points 0.15 s, 0.10 s and 0.05 s later. Their slopes are 3.68 m/s, 3.43 m/s and 3.19 m/s. As $\Delta t$ goes to zero they close in on the tangent at $P$, with the slope 2.94 m/s. On the web page you drag $\Delta t$ to zero and read the slope.
:::

With a list of data you cannot let $\Delta t$ go to zero. The smallest interval is the time step of the record, and a short interval makes the errors large. In @ex:bolt-intervals an error of 0.028 s on an interval of 0.81 s gave 3.5 percent. On an interval of 1 m, about 0.08 s for Bolt, the same error would give about 35 percent. Two ideas help. The first is the [central difference]{.idx}, the average over the interval from $t - \Delta t$ to $t + \Delta t$:
$$ v(t) \approx \frac{x(t + \Delta t) - x(t - \Delta t)}{2\,\Delta t}. $$ {#eq:central-difference}
For the falling ball it gives $g t$ for each $\Delta t$, with no error at all, because the terms in $\Delta t^2$ cancel. For other motions its error shrinks as $\Delta t^2$, much faster than the error of the forward secant. The second idea is a smooth model fitted to many points, and @sec:measuring-g uses it.

## Speed {#sec:speed}

The velocity has a sign, which gives the direction of motion along the axis. Its size is the **speed**, $\lvert v \rvert$. A speedometer shows the speed, and it shows the same number when the car moves forward at 5 km/h and when it moves backward at 5 km/h. The speed is never negative.

The [average speed]{.idx} over an interval is the distance travelled divided by the time, $s / \Delta t$. It is not the size of the average velocity. The walker of @fig:displacement-vs-distance takes 9 s for the walk. The average velocity is $3\ \mathrm{m} / 9\ \mathrm{s} = 0.33\ \mathrm{m/s}$ and the average speed is $9\ \mathrm{m} / 9\ \mathrm{s} = 1\ \mathrm{m/s}$.

## Reading an x-t graph {#sec:reading-an-xt-graph}

You can read the velocity off an $x$-$t$ graph without a formula. At each instant, look at the tangent.

- A tangent that rises to the right means $v > 0$: the particle moves toward positive $x$.
- A tangent that falls to the right means $v < 0$.
- A steeper tangent means a larger speed.
- A horizontal tangent means $v = 0$: the particle is at rest for that instant. It is often a turning point.
- A straight graph means a constant velocity.

::: example ex:cart (A cart on a test track)
A cart moves along a straight track with the position $x(t) = 0.25\,t^3 - 3\,t^2 + 9\,t$ for $0 \le t \le 8\ \mathrm{s}$. Here $x$ is in metres and $t$ in seconds; the three numbers have the units $\mathrm{m/s^3}$, $\mathrm{m/s^2}$ and $\mathrm{m/s}$. Find the velocity, the times when the cart is at rest, and the displacement, the distance travelled, the average velocity and the average speed over the 8 s.

The velocity is the derivative:
$$ v(t) = \tfrac34\,t^2 - 6\,t + 9 = \tfrac34\,(t - 2)(t - 6). $$
It is zero at $t = 2\ \mathrm{s}$ and at $t = 6\ \mathrm{s}$. It is positive before 2 s, negative between 2 s and 6 s, and positive after 6 s. The positions are $x(0) = 0$, $x(2\ \mathrm{s}) = 8\ \mathrm{m}$, $x(6\ \mathrm{s}) = 0$ and $x(8\ \mathrm{s}) = 8\ \mathrm{m}$. So the cart goes forward 8 m, back 8 m and forward 8 m again.

The displacement is $x(8\ \mathrm{s}) - x(0) = 8\ \mathrm{m}$ and the distance travelled is $8 + 8 + 8 = 24\ \mathrm{m}$. The average velocity is $8\ \mathrm{m} / 8\ \mathrm{s} = 1\ \mathrm{m/s}$, and the average speed is $24\ \mathrm{m} / 8\ \mathrm{s} = 3\ \mathrm{m/s}$. @fig:reading-xt draws the position.
:::

::: figure fig:reading-xt {fig=m1-01-reading-xt width=0.85}
The position of the cart of @ex:cart, with short tangents at five instants. Their slopes are the velocities: 3.75 m/s at $A$, zero at $B$, $-3\ \mathrm{m/s}$ at $C$, zero at $D$ and 6.19 m/s at $E$.
:::

In the figure the tangents give the velocity at a glance. At $B$ and $D$ the tangent is horizontal and the cart turns. Between them the graph falls, so the cart moves backward. At $C$, at 4 s, it falls most steeply: the cart moves backward fastest, at 3 m/s. @fig:speed-vs-velocity draws the velocity and the speed of the same cart. The speed is the velocity with the negative part folded up.

::: figure fig:speed-vs-velocity {fig=m1-01-speed-vs-velocity width=0.85}
The cart of @ex:cart. (a) The velocity $v(t)$ is negative between 2 s and 6 s, while the cart moves backward. (b) The speed $\lvert v(t) \rvert$ is never negative; it is zero at the two turning points.
:::

::: check chk:velocity
1. A car drives 30 km north in 20 min and then 10 km south in 10 min. Take north as positive. Find its average velocity and its average speed over the 30 min, in km/h.
2. A particle has the position $x(t) = 4t - t^2$, with $x$ in metres and $t$ in seconds. Find its velocity at 1 s and at 3 s. When is it at rest?
3. From the table of @sec:position-and-time, find Bolt's average velocity from 50 m to 100 m.
4. Use the central difference with $\Delta t = 0.1\ \mathrm{s}$ to find the velocity of the falling ball at 0.30 s. Compare it with the forward average in the table.
:::

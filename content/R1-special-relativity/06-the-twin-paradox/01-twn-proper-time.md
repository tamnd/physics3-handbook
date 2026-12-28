---
title: Proper time along a world line
---

Chapter 3 timed a clock that moves at one speed: it reads $\Delta t\sqrt{1 - v^2/c^2}$ while the clocks of the frame advance by $\Delta t$. Chapter 5 put the same result in terms of the interval. A clock that goes from one event to another at a constant speed reads $s/c$ (@eq:std-interval-time). The clock of the traveller does not keep one speed, since it turns round at the star. This section times a clock on any world line.

## The time on a clock that moves

Take a clock that moves along the $x$ axis of a frame $S$, with a velocity $v$ that may change. Cut its trip into short pieces. In a short time $dt$ of $S$ the clock moves $dx = v\,dt$. Over so short a piece its speed hardly changes. By the clock hypothesis of @sec:tdl-storage-ring its rate depends only on that speed, so over the piece it runs slow by the $\gamma$ of that speed. Its reading grows by

$$
d\tau = \frac{dt}{\gamma} = \sqrt{1 - \frac{v^2}{c^2}}\,dt .
$$

Multiply by $c$ and square. Since $v\,dt = dx$,

$$
c^2\,d\tau^2 = c^2\,dt^2 - v^2\,dt^2 = c^2\,dt^2 - dx^2 .
$$

The right side is the interval of @eq:std-interval between the two ends of the piece. For a clock that also moves along $y$ and $z$, $v^2 dt^2$ is $dx^2 + dy^2 + dz^2$, and the right side is the whole interval. So each piece adds $ds/c$ to the reading of the clock, and every inertial frame agrees on $ds$. The reading of the clock is the same in every frame, as it must be, since it is one number on one dial.

::: definition def:twn-proper-time (Proper time)
The **proper time** along a world line between two events on it is the time read by a clock that follows the world line from the first event to the second:

$$
\tau = \int_{t_1}^{t_2} \sqrt{1 - \frac{v^2}{c^2}}\,dt .
$$ {#eq:twn-proper-time}
:::

Here $t_1$ and $t_2$ are the times of the two events in $S$, and $v$ is the speed of the clock in $S$ at each time. Any inertial frame gives the same $\tau$, since each piece of the integral is $ds/c$. For a straight world line $v$ is constant, and @eq:twn-proper-time gives $\tau = \Delta t\sqrt{1 - v^2/c^2} = s/c$, the time of @eq:std-interval-time. For a bent world line made of straight pieces, $\tau$ is the sum of $s/c$ over the pieces. For a ray of light $ds = 0$ on every piece, so the proper time along it is zero.

## A clock that speeds up

When the speed changes all the time, the integral does the adding.

::: example ex:twn-probe (A probe that speeds up)
*Problem.* A probe carries a clock. It starts from rest, and its speed in the frame $S$ of the Earth rises at a steady rate, from zero to $0.8c$ in 5.00 years of $S$. What does its clock read at the end?

*Solution.* The speed is $v = 0.8c\,t/T$ with $T = 5.00$ years. Write $\beta = v/c = 0.8\,t/T$. Then $dt = T\,d\beta/0.8$, and $\beta$ runs from 0 to 0.8 while $t$ runs from 0 to $T$. By @eq:twn-proper-time,

$$
\tau = \frac{T}{0.8}\int_0^{0.8} \sqrt{1 - \beta^2}\,d\beta .
$$

The integral of $\sqrt{1 - \beta^2}$ is $\tfrac{1}{2}\left(\beta\sqrt{1 - \beta^2} + \arcsin\beta\right)$, as a derivative checks. At $\beta = 0.8$ it is $\tfrac{1}{2}(0.8 \times 0.6 + 0.92730) = 0.70365$, and at zero it is zero. So $\tau = 0.70365 \times 5.00/0.8 = 4.40$ years.

*Check.* Cut the 5 years into four pieces of 1.25 years. In the middle of each piece $\beta$ is 0.1, 0.3, 0.5 and 0.7, so the clock runs at the rates 0.995, 0.954, 0.866 and 0.714. The sum is $1.25 \times (0.995 + 0.954 + 0.866 + 0.714) = 4.41$ years, close to the integral. The answer lies between 5 years, for a clock at rest, and $5 \times 0.6 = 3$ years, for a clock at $0.8c$ all the way.
:::

The rate $d\tau/dt = \sqrt{1 - v^2/c^2}$ falls from 1 to 0.6 during the 5 years, and the proper time is the area under it (@fig:twn-proper-area).

::: figure fig:twn-proper-area {fig=r1-06-proper-area width=0.8}
The rate $d\tau/dt$ of the clock of the probe of @ex:twn-probe against the time $t$ of the Earth. The speed rises at a steady rate from zero to $0.8c$ in 5 years, and the rate of the clock falls from 1 to 0.6. The shaded area under the curve is the proper time, 4.40 years. The four dashed steps are the rates in the middle of each quarter, whose area is 4.41 years.
:::

## The straight line takes longest

Of all the world lines between two events, which has the most proper time? In the geometry of a plane, the straight line is the shortest path between two points. The sign in the interval reverses this.

::: derivation der:twn-longest (The straight world line has the longest proper time)
Let $A$ and $B$ be two events of a timelike pair, so that a clock can travel from one to the other. By @sec:std-interval there is an inertial frame in which both happen at one place. Use that frame, and let $\Delta t$ be the time between $A$ and $B$ in it.

The straight world line from $A$ to $B$ stays at that place. Its clock is at rest, so $v = 0$ all the way, and @eq:twn-proper-time gives $\tau = \Delta t$.

Any other world line from $A$ to $B$ leaves that place and comes back. It moves for part of the time, and there $\sqrt{1 - v^2/c^2} < 1$. Elsewhere the integrand is at most 1. So

$$
\tau = \int \sqrt{1 - \frac{v^2}{c^2}}\,dt < \int dt = \Delta t .
$$

The proper time of each world line is the same in every frame. So in every frame the straight world line from $A$ to $B$ has the longest proper time.
:::

A world line that runs close to rays of light has little proper time. Go out at $0.99c$ for 5 years of the Earth, to 4.95 light years, and come back at $0.99c$. The clock reads $10\sqrt{1 - 0.99^2} = 10 \times 0.141 = 1.41$ years. On paper this world line is the longest of the three in @fig:twn-length. Its two legs are each $\sqrt{5^2 + 4.95^2} = 7.04$ years long on the paper, 14.1 in all, against 10 for the straight line. The lengths on the paper go one way and the proper times go the other.

::: figure fig:twn-length {fig=r1-06-length width=0.7}
Three world lines from the departure at the origin to the meeting at 10 years, on the diagram of the Earth in years and light years. The straight line has the proper time 10 years. The line that turns at 4 light years, at $0.8c$, has 6 years. The line that turns at 4.95 light years, at $0.99c$, has 1.41 years. The longer a line is on the paper, the less time its clock reads.
:::

::: check chk:twn-proper-time
1. A clock moves at $0.6c$ for 5 years by the clocks of $S$, and then rests for 5 years. What does it read?
2. A world line goes from $(x, ct) = (0, 0)$ to $(3, 5)$ and on to $(0, 10)$, in light years and years. Find its proper time, and compare it with the straight line from $(0, 0)$ to $(0, 10)$.
3. After the 5 years of @ex:twn-probe, the probe slows down at the same steady rate and comes to rest 5 years later. What does its clock read in all?
4. What is the proper time along a ray of light?
:::

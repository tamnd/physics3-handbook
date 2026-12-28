---
title: Dilation, contraction and the lag from one formula
---

Chapter 3 needed a light clock for time dilation and a passing clock for length contraction, and Chapter 2 needed a train for the lag. The Lorentz transformation holds all three. Each effect is a question about two events, and each fixes one of the differences of their coordinates to zero in one frame. This section reads the three effects off @eq:lrt-boost.

## The transformation of differences

Take two events, with coordinates $(x_1, t_1)$ and $(x_2, t_2)$ in $S$. Write $\Delta x = x_2 - x_1$ and $\Delta t = t_2 - t_1$, and the same with primes in $S'$. The transformation is linear, so the differences obey the same rule:

$$
\Delta x' = \gamma\,(\Delta x - v\,\Delta t), \qquad \Delta t' = \gamma\left(\Delta t - \frac{v\,\Delta x}{c^2}\right) .
$$ {#eq:lrt-differences}

The inverse has the same form with $v$ replaced by $-v$, by @eq:lrt-inverse. The two events need not involve the origins. Only their separations enter.

## Time dilation

Let a clock sit at rest in $S'$, and take two of its ticks as the events (@fig:lrt-three a). The clock is present at both, so $\Delta x' = 0$, and it reads $\Delta t' = \Delta t_0$. The condition is set in $S'$, so use the inverse:

$$
\Delta t = \gamma\left(\Delta t' + \frac{v\,\Delta x'}{c^2}\right) = \gamma\,\Delta t_0 .
$$

This is @eq:tdl-dilation. The other inverse line gives $\Delta x = \gamma v\,\Delta t_0 = v\,\Delta t$: the clock moves at $v$ in $S$, as it should.

The direct line @eq:lrt-differences gives the same result by another road. In $S$ the clock moves, so $\Delta x = v\,\Delta t$. Then $\Delta t' = \gamma\,\Delta t\,(1 - v^2/c^2) = \Delta t/\gamma$. Either way, the clock present at both events reads the shorter time.

## Length contraction

Let a rod lie at rest in $S'$, from $x' = 0$ to $x' = L_0$ (@fig:lrt-three b). To measure it in $S$, mark its two ends at one time of $S$. The two marks are the events, so $\Delta t = 0$, and their distance is the length $L$ in $S$, so $\Delta x = L$. The condition is set in $S$, so use the direct line:

$$
\Delta x' = \gamma\,(L - v \times 0) = \gamma L .
$$

The ends of the rod are at rest in $S'$, so the marks lie at its ends there too, and $\Delta x' = L_0$. Then $L = L_0/\gamma$, which is @eq:tdl-contraction.

The time line shows why the frame of the rod objects. The two marks have $\Delta t' = \gamma(0 - vL/c^2) = -\gamma vL/c^2$. For $S'$ the mark at the front end was made first. The two frames agree on the events and on all their coordinates. They disagree on whether the marking was fair.

## The lag of moving clocks

Let two clocks sit at rest in $S'$ at $x' = 0$ and $x' = L_0$ (@fig:lrt-three c). They are set to one time by Einstein's rule in $S'$. Read both at one moment of $S$, so $\Delta t = 0$. In $S$ the clocks are $\Delta x = L_0/\gamma$ apart, by the contraction found above. The time line of @eq:lrt-differences gives the difference of their readings:

$$
\Delta t' = \gamma\left(0 - \frac{v L_0}{\gamma c^2}\right) = -\frac{L_0 v}{c^2} .
$$

The front clock, at $x' = L_0$, reads less than the rear clock by $L_0v/c^2$. That is @eq:pst-lag, and it is exact when $L_0$ is the distance of the clocks in their own frame. Chapter 2 found it to first order in $v/c$, and @sec:tdl-length-contraction made it exact with two corrections. Here it falls out of one line.

::: figure fig:lrt-three {fig=r1-04-three width=1}
Three effects from one transformation, for a train that moves at $0.6c$ along a platform, so $\gamma = 1.25$. (a) A clock of the train passes two clocks of the platform \qty{1.80}{km} apart. They read \qty{10.0}{\micro s} apart, and the train clock \qty{8.0}{\micro s}. (b) A train \qty{1.80}{km} long at rest has its ends marked at once on the platform, \qty{1.44}{km} apart. (c) Two clocks at the ends of that train, set by Einstein's rule on the train, are read at once on the platform. The rear clock is ahead by \qty{3.6}{\micro s}.
:::

The three effects differ in which difference is zero, and in which frame:

| Effect | The events | The condition | The result |
| --- | --- | --- | --- |
| time dilation | two ticks of a clock at rest in $S'$ | $\Delta x' = 0$ | $\Delta t = \gamma\,\Delta t'$ |
| length contraction | the ends of a rod at rest in $S'$, marked at once in $S$ | $\Delta t = 0$ | $\Delta x = \Delta x'/\gamma$ |
| the lag | two clocks at rest in $S'$, read at once in $S$ | $\Delta t = 0$ | $\Delta t' = -v\,\Delta x'/c^2$ |

A table like this guards against a common slip. The formula $\Delta t' = \gamma\,\Delta t$ is not a law about every pair of events. It holds only when $\Delta x = 0$, and $\Delta t = \gamma\,\Delta t'$ only when $\Delta x' = 0$. In general @eq:lrt-differences is needed, with both terms.

## The train once more

The numbers of @ex:tdl-train come out of the transformation in a few lines.

::: example ex:lrt-train (The train of Chapter 3 by the transformation)
*Problem.* A train moves at $0.6c$ along a platform. Platform clocks A and B are \qty{1.80}{km} apart and set by Einstein's rule. A train clock passes A when A and the train clock both read zero. Use @eq:lrt-boost to find the reading of the train clock as it passes B. Then find the reading of B at the moment when the train clock passes A, in the frame of the train.

*Solution.* Let the platform be $S$ and the train $S'$, with the train clock at $x' = 0$ and A at $x = 0$. The meeting of the train clock with B is the event $x = \qty{1800}{m}$, $t = 1800/(0.6 \times 299.79) = \qty{10.0}{\micro s}$. Its time in $S'$ is

$$
t' = 1.25\left(10.0 - \frac{0.6 \times 1800}{299.79}\right) = 1.25\,(10.0 - 3.60) = \qty{8.0}{\micro s} ,
$$

and its place is $x' = \gamma(x - vt) = 0$, since $x = vt$ for the train clock. The event happens at the train clock, as it must. For the second question, clock B stays at $x = \qty{1800}{m}$. Find the event on B at which $t' = 0$, the moment of the passing at A in the frame of the train. The time line gives $0 = t - vx/c^2$, so $t = 0.6 \times 1800/299.79 = \qty{3.6}{\micro s}$.

*Check.* These are the three numbers of @fig:tdl-reciprocal. The train clock reads \qty{8.0}{\micro s} and B reads \qty{10.0}{\micro s}, and in the frame of the train B starts \qty{3.6}{\micro s} ahead.
:::

::: check chk:lrt-consequences
1. A clock at rest in $S'$ ticks once a second. Two ticks have $\Delta x' = 0$ and $\Delta t' = \qty{1}{s}$. Find $\Delta x$ and $\Delta t$ for $v = 0.8c$.
2. Two events in $S$ have $\Delta t = 0$ and $\Delta x = \qty{3.0}{m}$. Find $\Delta x'$ and $\Delta t'$ for $v = 0.6c$.
3. In question 2, which event comes first in $S'$, the one with the larger $x$ or the smaller?
4. Why is $\Delta x'$ in question 2 larger than \qty{3.0}{m}, when moving rods are short?
:::

---
title: Moving clocks run slow
---

Chapter 2 found that a light clock in a moving coach ticks slow for the platform. The first postulate carried the result to every clock. Yet the passenger may say the same of the clocks on the platform, since for her the platform moves. Both cannot be slow in the same sense. To see why there is no contradiction, the rule needs a careful form, in terms of events and of the clocks that time them.

## One clock at both events

Take two events: a clock passes one place, and later it passes another. One clock in the coach is present at both events. It reads the time between them directly. The platform has no single clock at both places. It must use two of its clocks, one at each event, set to one time by Einstein's rule of @sec:pst-synchronising. The two frames then measure the same pair of events with different equipment.

::: definition def:tdl-dilation (Time dilation)
Let a clock be present at two events, and let it read the time $\Delta t_0$ between them. In a frame in which that clock moves at the speed $v$, the time between the same events, read on two clocks of that frame, is

$$
\Delta t = \gamma\,\Delta t_0 = \frac{\Delta t_0}{\sqrt{1 - v^2/c^2}} .
$$ {#eq:tdl-dilation}

Since $\gamma > 1$, the clock present at both events reads the shortest time between them. This is **time dilation**.
:::

The light clock gives the rule at once.

::: derivation der:tdl-dilation (Time dilation from the light clock)
Let the moving clock be a light clock with its mirrors across the motion. One tick is a pair of events: the light leaves the lower mirror, and it comes back to the lower mirror. Both happen at the clock, so the clock reads the tick $T_0 = 2L/c$. On the platform the same two events are a distance $vT$ apart, and the clocks of the platform give the time $T = \gamma T_0$ (@eq:pst-tick-moving). A longer interval $\Delta t_0$ is $\Delta t_0/T_0$ ticks, and each takes $\gamma T_0$ on the platform. So the interval takes $\gamma\,\Delta t_0$. Any other clock in the coach keeps step with the light clock, by the first postulate, so the result holds for every clock.
:::

Chapter 6 calls the time on the clock present at both events the proper time between them. The word "proper" there means "own", as in the clock's own time.

::: example ex:tdl-train (A clock on a fast train passes two clocks of the platform)
*Problem.* A train moves at $0.6c$ along a platform. Two clocks on the platform, A and B, are \qty{1.80}{km} apart and set to one time by Einstein's rule. A clock on the train reads zero as it passes A, and A reads zero then too. What do the train clock and clock B read as the train clock passes B?

*Solution.* In the frame of the platform the train clock covers \qty{1.80}{km} at $0.6c$. Clock B reads

$$
\Delta t = \frac{1800}{0.6 \times 2.998 \times 10^8} = \qty{10.0}{\micro s} .
$$

The train clock is present at both events, so it reads $\Delta t_0$. At $0.6c$, $\gamma = 1.25$, and @eq:tdl-dilation gives $\Delta t_0 = \Delta t/\gamma = 10.0/1.25 = \qty{8.0}{\micro s}$. As the train clock passes B, it reads \qty{8.0}{\micro s} and B reads \qty{10.0}{\micro s}.

*Check.* The two readings are side by side at one place, so every frame agrees on them. A photograph taken at B would show both.
:::

## Each frame finds the other's clocks slow

Now take the frame of the train. For the passenger the platform moves backward at $0.6c$, so its clocks run slow by $\gamma = 1.25$. During the \qty{8.0}{\micro s} of the trip, by her clocks, clock A advances only $8.0/1.25 = \qty{6.4}{\micro s}$. Yet clock B reads \qty{10.0}{\micro s} when it arrives at the train clock. How can that be, if B also runs slow?

The answer is the lag of @sec:pst-simultaneity. Clocks A and B are set by Einstein's rule in the frame of the platform. For the passenger they are not set to one time. The clock at the rear of the moving platform is ahead by $Lv/c^2$ (@eq:pst-lag), where $L = \qty{1.80}{km}$ is their distance in their own frame. The platform moves backward, so its rear is clock B. It is ahead of A by

$$
\frac{Lv}{c^2} = \frac{1800 \times 0.6}{2.998 \times 10^8} = \qty{3.6}{\micro s} .
$$

So in the frame of the train B starts at \qty{3.6}{\micro s} while A reads zero. In the \qty{8.0}{\micro s} of the trip B advances \qty{6.4}{\micro s}, and it reads $3.6 + 6.4 = \qty{10.0}{\micro s}$ on arrival (@fig:tdl-reciprocal). The two frames agree on every reading at one place. They differ on which readings happen at once at two places.

::: figure fig:tdl-reciprocal {fig=r1-03-reciprocal width=1}
The trip of @ex:tdl-train in two frames. (a) The frame of the platform. Clocks A and B are \qty{1.80}{km} apart and agree. The train clock moves to the right at $0.6c$ and takes \qty{10.0}{\micro s} by A and B, but reads only \qty{8.0}{\micro s}. (b) The frame of the train. The platform moves to the left at $0.6c$, and its clocks run slow. B starts \qty{3.6}{\micro s} ahead of A, advances \qty{6.4}{\micro s} during the trip and reads \qty{10.0}{\micro s} on arrival, the same as in (a).
:::

The frame of the train gives one more number. In it the platform moves at $0.6c$ for \qty{8.0}{\micro s}, so clock B comes from $0.6 \times 2.998 \times 10^8 \times 8.0 \times 10^{-6} = \qty{1.44}{km}$ away. That is $1.80/1.25$. The distance between A and B, at rest on the platform, is shorter in the frame in which they move. @sec:tdl-length-contraction takes this up.

## What the rule does not say

Time dilation is not an effect of the time that light takes to reach an eye. In @ex:tdl-train each reading is taken by a clock beside the event, so no signal has to travel. A clock seen from far away also shows a Doppler shift. It makes the clock look fast as it comes nearer and slow as it goes away. That is a separate effect, and Chapter 10 treats it.

Nor is the moving clock damaged. In its own frame it is at rest and ticks at its usual rate, and every process in its frame keeps step with it. A passenger on the train feels nothing, and her heart beats at its usual rate by her watch. Only the comparison with two clocks of another frame shows the factor $\gamma$.

::: check chk:tdl-dilation
1. A clock moves at $0.8c$ past two clocks of a laboratory \qty{240}{m} apart. How long does the trip take by the clocks of the laboratory, and by the moving clock?
2. In question 1, which of the clocks is present at both events?
3. The train of @ex:tdl-train comes back at the same speed, so that its clock passes B and then A. It reads zero at B. What does it read at A?
4. Why do the passenger and the platform agree on the readings of the train clock and clock B at their meeting?
:::

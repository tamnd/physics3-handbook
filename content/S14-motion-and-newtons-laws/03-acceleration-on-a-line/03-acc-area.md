---
title: The area under a velocity-time graph
---

The slope of a velocity-time graph gives the acceleration. What does the area under it give? This section shows that it gives the displacement, and uses it to find how far an accelerating object moves.

## A constant velocity: a rectangle

A car drives at a steady \qty{12}{m/s} for \qty{10}{s}. Its velocity-time graph in @fig:acc-rectangle is a horizontal line, and the region between the line and the time axis is a rectangle. The height of the rectangle is the velocity and its width is the time interval. So its area is $v\,\Delta t = \qty{12}{m/s} \times \qty{10}{s} = \qty{120}{m}$, the displacement of the car from @sec:vel-average.

::: figure fig:acc-rectangle {fig=s14-03-rectangle width=0.9}
The velocity-time graph of a car at a steady \qty{12}{m/s}. The shaded rectangle has the height \qty{12}{m/s} and the width \qty{10}{s}, so its area is the displacement, \qty{120}{m}.
:::

The units agree, because on these axes one unit of area is one metre per second times one second, which is one metre. An area under a velocity-time graph is a length.

## A changing velocity: thin strips

When the velocity changes, cut the time into short intervals, as in @fig:acc-strips. In each short interval the velocity changes only a little, so the motion is almost steady. The displacement in that interval is almost $v\,\Delta t$, the area of a thin strip. The displacement over the whole time is the sum of the strips.

::: figure fig:acc-strips {fig=s14-03-strips width=0.9}
A curved velocity-time graph cut into strips of \qty{1}{s}. Each strip has the area $v\,\Delta t$, almost the displacement in its second. The dark strip is the second from \qty{7}{s} to \qty{8}{s}.
:::

The strips do not fit the curve exactly. Some corners stick out above the curve, and some gaps stay below it. With thinner strips the corners and the gaps get smaller. The sum of the strips then comes closer to the area under the curve. This gives a rule for any motion on a line, with a constant acceleration or not. The displacement in a time interval is the area between the velocity-time graph and the time axis over that interval.

## A constant acceleration: a rectangle and a triangle

From now on, start the clock when the motion starts. Then $t$ is the time since the start, $v_0$ is the velocity at $t = 0$, and $v$ is the velocity at the time $t$. A cart moves at $v_0 = \qty{4}{m/s}$ and then speeds up at a constant $a = \qty{2}{m/s^2}$ for \qty{6}{s}. In the \qty{6}{s} its velocity grows by $\qty{2}{m/s^2} \times \qty{6}{s} = \qty{12}{m/s}$, so at the end $v = \qty{16}{m/s}$, and @fig:acc-trapezoid shows its two graphs.

::: figure fig:acc-trapezoid {fig=s14-03-trapezoid width=1 interactive=acc-area}
(a) The velocity-time graph of the cart, with the area under it cut into a rectangle of \qty{24}{m} and a triangle of \qty{36}{m}. (b) The position-time graph of the same cart, with $x = 0$ at the start. It reaches \qty{60}{m} at \qty{6}{s}.
:::

Panel (a) of @fig:acc-trapezoid cuts the area under the straight line in two. The rectangle under the height $v_0$ has the area $\qty{4}{m/s} \times \qty{6}{s} = \qty{24}{m}$. The cart would have this displacement with no acceleration. The triangle above it has the base \qty{6}{s} and the height \qty{12}{m/s}, so its area is $\frac{1}{2} \times \qty{6}{s} \times \qty{12}{m/s} = \qty{36}{m}$. This is the extra displacement that the acceleration gives. The displacement of the cart is $\qty{24}{m} + \qty{36}{m} = \qty{60}{m}$.

Panel (b) shows the same motion as a position-time graph. Its slope is the velocity, as in @sec:vel-instantaneous. The velocity grows, so the graph gets steeper and bends upward. A straight velocity-time graph goes with a curved position-time graph, and @sec:acc-equations gives the curve as an equation.

The shape under the line in panel (a) is a trapezoid. Its area is also its mean height times its width. The mean height is $\frac{1}{2}(v_0 + v) = \qty{10}{m/s}$, and $\qty{10}{m/s} \times \qty{6}{s} = \qty{60}{m}$ again. So for a constant acceleration the average velocity is halfway between the first and the last velocity:
$$ \bar v = \frac{v_0 + v}{2}. $$
This is why @ex:acc-car could use the average \qty{10}{m/s}. The rule holds only when the graph is straight. For the curve of @fig:acc-strips the average velocity is not halfway between the ends.

## Area below the time axis

A toy car rolls up a ramp at \qty{3}{m/s}, slows down, stops after \qty{3}{s} and rolls back down. With up the ramp as the positive direction, @fig:acc-area-below shows its velocity for \qty{5}{s}. After \qty{3}{s} the velocity is negative and the graph goes below the time axis.

::: figure fig:acc-area-below {fig=s14-03-area-below width=0.9}
A toy car that rolls up a ramp, stops at \qty{3}{s} and rolls back down. The area above the time axis counts as positive displacement, and the area below it counts as negative displacement.
:::

How does an area below the time axis count? It counts as negative, because there each strip has a negative $v$ and $v\,\Delta t < 0$. The triangle above the axis has the area $\frac{1}{2} \times \qty{3}{s} \times \qty{3}{m/s} = \qty{4.5}{m}$. The triangle below has $\frac{1}{2} \times \qty{2}{s} \times \qty{2}{m/s} = \qty{2}{m}$, so it counts as $\qty{-2}{m}$. The displacement after \qty{5}{s} is $\qty{4.5}{m} - \qty{2}{m} = \qty{2.5}{m}$ up the ramp. The distance is the sum of the sizes, $\qty{4.5}{m} + \qty{2}{m} = \qty{6.5}{m}$, as in @sec:vel-displacement.

::: example ex:acc-trip-areas (How far the trip goes)
Find the displacement of the car in the trip of @fig:acc-trip-slopes, from \qty{0}{s} to \qty{20}{s}.

Cut the area under the graph into its three parts, as in @fig:acc-trip-areas. The first part is a triangle with the base \qty{6}{s} and the height \qty{12}{m/s}. The middle part is a rectangle \qty{10}{s} wide, and the last part is a triangle with the base \qty{4}{s}:
$$ \frac{1}{2} \times \qty{6}{s} \times \qty{12}{m/s} = \qty{36}{m}, \qquad \qty{12}{m/s} \times \qty{10}{s} = \qty{120}{m}, \qquad \frac{1}{2} \times \qty{4}{s} \times \qty{12}{m/s} = \qty{24}{m}. $$
The displacement is the sum, $\Delta x = \qty{36}{m} + \qty{120}{m} + \qty{24}{m} = \qty{180}{m}$. The graph never goes below the axis, so the distance is also \qty{180}{m}.

Check: the average velocity is $\qty{180}{m} / \qty{20}{s} = \qty{9}{m/s}$. This is less than the top speed \qty{12}{m/s} and more than half of it. That fits a car that spends half the trip at the top speed.
:::

::: figure fig:acc-trip-areas {fig=s14-03-trip-areas width=0.9}
The area under the graph of the trip, cut into a triangle, a rectangle and a triangle. Each part has its displacement written on it.
:::

::: check chk:acc-area
1. A runner keeps a steady \qty{5}{m/s} for \qty{6}{s}. What area under the velocity-time graph gives the displacement, and how large is it?
2. A scooter speeds up from rest to \qty{10}{m/s} in \qty{4}{s} at a constant acceleration. How far does it go in the \qty{4}{s}?
3. Part of a velocity-time graph lies below the time axis, and the area between it and the axis is \qty{6}{m}. What does this part add to the displacement?
:::

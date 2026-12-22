---
title: Velocity-time graphs
---

A list of speedometer readings with their times becomes a graph when you plot each reading against its time. This section reads the acceleration from such a graph, and shows what the graph tells you that one reading does not.

## The slope is the acceleration

The **velocity-time graph** of a motion on a line has the time $t$ on the horizontal axis and the velocity $v$, with its sign, on the vertical axis. Panel (a) of @fig:acc-constant-changing is the graph of the car of @ex:acc-car. Between \qty{2}{s} and \qty{6}{s} the velocity grows from \qty{5}{m/s} to \qty{15}{m/s}. The rise of the line is $\Delta v = \qty{10}{m/s}$ and its run is $\Delta t = \qty{4}{s}$. So the slope of the line is $\Delta v / \Delta t = \qty{2.5}{m/s^2}$, the acceleration of @eq:acc-definition.

::: figure fig:acc-constant-changing {fig=s14-03-constant-changing width=1}
(a) A constant acceleration: a straight velocity-time graph, with one slope triangle. (b) A changing acceleration: a curved graph, with the tangent at the point P. In each panel, the steeper the graph, the larger the acceleration.
:::

The slope of a velocity-time graph is the acceleration. It is the idea of @sec:vel-instantaneous, one step on: the slope of a position-time graph is the velocity, and the slope of a velocity-time graph is the acceleration. A part that slopes up has $a > 0$, a part that slopes down has $a < 0$, and a horizontal part has $a = 0$.

## Constant and changing acceleration

A motion has a **constant acceleration** when its velocity changes by equal amounts in equal times. Its velocity-time graph is then a straight line, with the same slope at each point, as in panel (a). The reverse also holds: a straight velocity-time graph means a constant acceleration. A horizontal line is the special case of a constant velocity, with $a = 0$.

When the acceleration changes, the graph is curved. The car of panel (b) speeds up hard at first and then less and less, as a car does when its driver keeps the pedal down. Its acceleration at an instant is the slope of the tangent to the graph at that instant, as the velocity was the slope of a tangent in @sec:vel-instantaneous. The dashed tangent at P, at \qty{6}{s}, passes close to \qty{9}{m/s} at \qty{2}{s} and \qty{24}{m/s} at \qty{12}{s}. Its slope is $(\qty{24}{m/s} - \qty{9}{m/s}) / \qty{10}{s} = \qty{1.5}{m/s^2}$. Near $t = 0$ the curve is steeper, so the acceleration there is larger.

## A trip in three parts

A car drives along a straight road. It speeds up from rest, keeps a steady speed for a while, and then brakes to a stop at a junction. @fig:acc-trip-slopes is its velocity-time graph, with the direction of the motion as positive. Each part of the graph is a straight line, so each part has a constant acceleration, the slope of that part.

::: figure fig:acc-trip-slopes {fig=s14-03-trip-slopes width=0.9}
The velocity-time graph of a trip with three parts: speeding up, a steady speed, and braking. The acceleration of each part is its slope, marked beside it.
:::

In the first part the velocity grows from 0 to \qty{12}{m/s} in \qty{6}{s}, so $a = \qty{12}{m/s} / \qty{6}{s} = \qty{2}{m/s^2}$. In the middle part the line is flat, so the velocity stays at \qty{12}{m/s} and $a = 0$. The last part is worked out in the example. The graph does not show where the car is: its height is the velocity, not the position. @sec:acc-area finds the position from the graph.

::: example ex:acc-trip-braking (The braking part of the trip)
Find the acceleration of the car in the last part of the trip, from \qty{16}{s} to \qty{20}{s} in @fig:acc-trip-slopes.

The part is straight, so its slope is the acceleration at each instant of it. Read the two ends: \qty{12}{m/s} at \qty{16}{s} and \qty{0}{m/s} at \qty{20}{s}. The change of velocity is $\Delta v = \qty{0}{m/s} - \qty{12}{m/s} = \qty{-12}{m/s}$ and the interval is $\Delta t = \qty{20}{s} - \qty{16}{s} = \qty{4}{s}$, so
$$ a = \frac{\Delta v}{\Delta t} = \qty{-3}{m/s^2}. $$

Check: the line slopes down, so the slope is negative. The velocity is positive, so $v$ and $a$ have opposite signs and the car slows down, as the rule of @sec:acc-changing-velocity says. The car loses \qty{3}{m/s} in each second, and in \qty{4}{s} it loses the whole \qty{12}{m/s}.
:::

The corners of @fig:acc-trip-slopes are sharp, so the acceleration jumps at \qty{6}{s} and at \qty{16}{s}. A real car needs a short time to change its acceleration, and its graph is rounded at each corner. The straight parts are a model. It is good when these short times are small compared with the parts.

## The graph and the speedometer

@fig:acc-speedometer-graph puts a speedometer above three points of the same trip. At P, at \qty{3}{s}, and at R, at \qty{18}{s}, the velocity is \qty{6}{m/s}, so both dials read \qty{21.6}{km/h}, because \qty{1}{m/s} is \qty{3.6}{km/h}. The two dials are the same, but the motions are not. At P the car speeds up, and its velocity grows by \qty{2}{m/s} in each second. At R it slows down, and its velocity falls by \qty{3}{m/s} in each second. At Q the pointer of the dial stands still.

::: figure fig:acc-speedometer-graph {fig=s14-03-speedometer-graph width=1}
The trip of @fig:acc-trip-slopes with the speedometer at three instants P, Q and R. Compare the dials of P and R, and then the slopes of the graph at P and at R.
:::

One reading of a dial cannot tell P from R. The graph shows the difference at once, in its slope. This answers the question of the chapter. A velocity-time graph shows the acceleration at each instant as a slope, and the direction of the motion as the sign of $v$, which a speedometer never shows. @sec:acc-area shows that it also holds the displacement.

::: check chk:acc-velocity-graphs
1. A velocity-time graph is a horizontal line at \qty{-4}{m/s}. What is the acceleration, and how does the object move?
2. A straight velocity-time graph runs from \qty{-6}{m/s} at \qty{0}{s} to \qty{2}{m/s} at \qty{4}{s}. Find the acceleration, and the time at which the object is at rest.
3. How can you see on a velocity-time graph that an object stands still for a while?
:::

---
title: Stopping distances
---

A child runs into the road, and the driver of a car stops. The car does not stop at once. First the driver sees the danger and moves a foot to the brake, and in that time the car keeps its speed. Then the brakes slow the car down to rest. This section gives each part a formula from @sec:acc-equations. Then it tests the formula against the table of the Highway Code, the rules of the road in Great Britain [@dft-highway-code].

## Thinking and braking

The **thinking distance** is the distance that a car travels while the driver reacts, before the brakes work. The time that this takes is the thinking time $t_r$. During it the car keeps its speed $v$, so the thinking distance is $v t_r$.

The **braking distance** is the distance that the car travels from the moment the brakes work until it stops. In this section $a$ is the size of the deceleration, a positive number. On an axis in the direction of the motion, the acceleration is $-a$. The equation $v^2 = v_0^2 + 2a\,\Delta x$ of @sec:acc-equations, with the start velocity $v$, the final velocity zero and the acceleration $-a$, gives $0 = v^2 - 2a\,\Delta x$. So the braking distance is $v^2/(2a)$.

The **stopping distance** $d$ is the sum of the two parts:
$$ d = v t_r + \frac{v^2}{2a}. $$
The formula holds for a car on a straight road, with one thinking time and a deceleration that stays constant while the car brakes. @fig:acc-stopping-vt shows the two parts on a velocity-time graph. As in @sec:acc-area, the thinking distance is the area of the rectangle and the braking distance is the area of the triangle.

::: figure fig:acc-stopping-vt {fig=s14-03-stopping-vt width=0.9}
The velocity of a car that stops from 30 mph (\qty{13.4}{m/s}), with the distances of the Highway Code. For \qty{0.67}{s} the driver reacts and the car keeps its speed: the grey rectangle is the thinking distance, \qty{9}{m}. Then the car slows down, drawn here at a steady rate, and stops at \qty{2.76}{s}: the shaded triangle is the braking distance, \qty{14}{m}.
:::

## The table of the Highway Code

Rule 126 of the Highway Code gives the typical stopping distances of a car at six speeds, in metres and in feet [@dft-highway-code]. The speeds are in miles per hour (mph); one mile per hour is exactly \qty{0.44704}{m/s}. The table gives the distances in metres, with the speeds also in m/s, and @fig:acc-stopping-bars draws them as bars. The code calls the distances a general guide. They depend on the attention of the driver, the road surface, the weather and the condition of the car.

| Speed (mph) | 20 | 30 | 40 | 50 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Speed $v$ (m/s) | 8.94 | 13.41 | 17.88 | 22.35 | 26.82 | 31.29 |
| Thinking distance (m) | 6 | 9 | 12 | 15 | 18 | 21 |
| Braking distance (m) | 6 | 14 | 24 | 38 | 55 | 75 |
| Stopping distance $d$ (m) | 12 | 23 | 36 | 53 | 73 | 96 |
| $d/v$ (s) | 1.34 | 1.71 | 2.01 | 2.37 | 2.72 | 3.07 |

::: figure fig:acc-stopping-bars {fig=s14-03-stopping-bars width=1 interactive=acc-stopping}
The typical stopping distances of the Highway Code at six speeds. Each bar is the thinking distance (grey) and the braking distance (shaded), with the stopping distance at its end [@dft-highway-code].
:::

How does each part grow with the speed? The thinking distance grows in step with the speed: each thinking distance divided by its speed gives the same time, \qty{0.67}{s}. The braking distance grows faster. From 30 mph to 60 mph the speed doubles, and the braking distance grows from \qty{14}{m} to \qty{55}{m}, about four times. This is what the formula $v^2/(2a)$ says for a constant $a$.

## A fit to the table

Can one thinking time and one deceleration give the whole table? Divide the formula for $d$ by $v$:
$$ \frac{d}{v} = t_r + \frac{1}{2a}\,v. $$
This has the form $y = mx + b$. So a graph of $d/v$ against $v$ is a straight line, with the intercept $t_r$ and the slope $1/(2a)$. @fig:acc-stopping-fit (b) plots the last row of the table against the second row. The six points lie close to a straight line. A trend line (@sec:msr-graphs) gives the intercept \qty{0.66}{s} and the slope \qty{0.0767}{s^2/m}. So the thinking time is $t_r = \qty{0.66}{s}$, and the deceleration is
$$ a = \frac{1}{2 \times \qty{0.0767}{s^2/m}} = \qty{6.52}{m/s^2}. $$
With these two numbers, the formula gives each stopping distance of the table to within \qty{0.4}{m}, as @fig:acc-stopping-fit (a) shows.

::: figure fig:acc-stopping-fit {fig=s14-03-stopping-fit width=1}
A fit of $d = v t_r + v^2/(2a)$ to the stopping distances of the Highway Code. (a) The stopping distance against the speed, with the fitted curve, and the thinking part $v t_r$ by itself, dashed. (b) The stopping distance divided by the speed, against the speed. The trend line meets the vertical axis at $t_r = \qty{0.66}{s}$, and its slope $1/(2a)$ is \qty{0.0767}{s^2/m}.
:::

The fitted thinking time, \qty{0.66}{s}, is close to the \qty{0.67}{s} of the thinking column. The small difference comes from the braking distances, which the table rounds to whole metres. Two rows of the table are enough to find the two unknowns, as the example shows.

::: example ex:acc-two-rows (The thinking time and the deceleration from two rows)
Use the rows for 30 mph and 70 mph of the table to find $t_r$ and $a$.

At 30 mph, $v = \qty{13.41}{m/s}$ and $d = \qty{23}{m}$, so $d/v = \qty{1.715}{s}$. At 70 mph, $v = \qty{31.29}{m/s}$ and $d = \qty{96}{m}$, so $d/v = \qty{3.068}{s}$. Each row gives one equation for the two unknowns:
$$ \qty{1.715}{s} = t_r + \frac{1}{2a} \times \qty{13.41}{m/s}, $$
$$ \qty{3.068}{s} = t_r + \frac{1}{2a} \times \qty{31.29}{m/s}. $$
Subtract the first equation from the second, so that $t_r$ drops out:
$$ \qty{1.353}{s} = \frac{1}{2a} \times \qty{17.88}{m/s}, $$
so $1/(2a) = \qty{1.353}{s} / \qty{17.88}{m/s} = \qty{0.0757}{s^2/m}$ and $a = 1/(2 \times \qty{0.0757}{s^2/m}) = \qty{6.61}{m/s^2}$. Then the first equation gives $t_r = \qty{1.715}{s} - \qty{0.0757}{s^2/m} \times \qty{13.41}{m/s} = \qty{0.70}{s}$.

Check: the second equation gives the same $t_r$, $\qty{3.068}{s} - \qty{0.0757}{s^2/m} \times \qty{31.29}{m/s} = \qty{0.70}{s}$. The results are close to the fit of all six rows, \qty{0.66}{s} and \qty{6.52}{m/s^2}. Two rows give a less sure result, because the rounding of each row to whole metres goes fully into the answer.
:::

## Speed and safety

Why does a small rise in speed matter so much? The braking distance grows as the square of the speed, so it costs a large rise in distance. At 30 mph a car needs \qty{23}{m} to stop; at 40 mph it needs \qty{36}{m}. If a child runs out \qty{25}{m} ahead, the first car stops in time and the second does not. Rule 126 tells drivers to leave enough space to stop in. On fast roads and in tunnels, they should keep a gap of at least two seconds behind the vehicle in front [@dft-highway-code]. The code asks for at least twice that gap on wet roads, and up to ten times on icy roads. A wet or icy road gives a smaller deceleration, so a longer braking distance. A tired driver, or a driver who looks at a phone, has a longer thinking time, so a longer thinking distance. Chapter 10 finds the deceleration from the friction between the tyres and the road.

::: check chk:acc-stopping
1. Use a thinking time of \qty{0.67}{s} to find the thinking distance at 60 mph (\qty{26.82}{m/s}). Compare it with the table.
2. A car brakes at a constant \qty{5.0}{m/s^2} from \qty{20}{m/s}. Find the braking distance. What is it from \qty{10}{m/s}?
3. The speed of a car doubles. Explain why its stopping distance more than doubles, but becomes less than four times as large.
:::

---
title: Velocity at an instant
---

The speedometer of a car shows one number at each moment, but an average velocity needs two moments and the interval between them. This section finds the velocity at one instant from a position-time graph, by making the interval shorter and shorter.

## Shorter and shorter intervals

A cart rolls from rest down a long gentle slope. Its position, measured along the slope from the start, is $x = 0.5\,t^2$, with $x$ in metres and $t$ in seconds. The graph of @fig:vel-chords-tangent is curved: the cart moves further in each second than in the one before.

Take the point P at \qty{2}{s}, where the cart is at \qty{2}{m}. The average velocity from \qty{2}{s} to \qty{4}{s} is the slope of the chord from P to the point at \qty{4}{s}, as in @sec:vel-average. The cart is at \qty{8}{m} at \qty{4}{s}, so the slope is $\qty{6}{m} / \qty{2}{s} = \qty{3.0}{m/s}$. The table gives the slopes of chords that end closer and closer to P.

| Interval | $\Delta x$ | $\Delta t$ | Slope of the chord |
| --- | --- | --- | --- |
| 2 s to 4 s | \qty{6}{m} | \qty{2}{s} | \qty{3.0}{m/s} |
| 2 s to 3 s | \qty{2.5}{m} | \qty{1}{s} | \qty{2.5}{m/s} |
| 2 s to 2.5 s | \qty{1.125}{m} | \qty{0.5}{s} | \qty{2.25}{m/s} |
| 2 s to 2.1 s | \qty{0.205}{m} | \qty{0.1}{s} | \qty{2.05}{m/s} |

::: figure fig:vel-chords-tangent {fig=s14-02-chords-tangent width=0.9 interactive=vel-chord-tangent}
The position of a cart that rolls from rest down a slope, $x = 0.5\,t^2$. Three chords start at the point P at \qty{2}{s} and end at \qty{4}{s}, \qty{3}{s} and \qty{2.5}{s}. As the interval shrinks, the chord turns toward the tangent at P, the dashed line, whose slope is \qty{2.0}{m/s}.
:::

The slopes get closer and closer to \qty{2.0}{m/s} as the interval shrinks. A chord whose two ends are close together runs along the curve near P. In the end it becomes the straight line that touches the curve at P and has the same direction as the curve there: the *tangent* at P.

The **velocity** of an object at an instant is the slope of the tangent to its position-time graph at that instant. It is also called the **instantaneous velocity**, to tell it from the average velocity. It has the unit m/s and a sign, as $\bar v$ has. Its symbol is $v$. The cart of @fig:vel-chords-tangent has $v = \qty{2.0}{m/s}$ at \qty{2}{s}. Over a short interval, the average velocity is close to the velocity at each instant inside it, and it gets closer as the interval gets shorter.

The **speed** of an object at an instant is the size of its velocity, with no sign. A velocity of \qty{-3}{m/s} and a velocity of \qty{3}{m/s} have the same speed, \qty{3}{m/s}, in opposite directions. A speedometer shows the speed. It does not show the direction, and it reads the same whether the car goes north or south.

## Drawing a tangent

To find the velocity at an instant from a curved graph, draw the tangent with a ruler. Put the ruler on the curve at the point, and turn it until the curve touches it there and lies on one side of it near the point. Draw the line long, across most of the graph. Then take two points on the tangent that are far apart and find its slope, as in @ex:msr-slope.

A tangent drawn by eye is uncertain: the ruler can turn a little either way and still look right. Two people often find slopes that differ by about one tenth. The velocity from a hand-drawn tangent has two significant figures at most.

## Steep, flat and sloping down

On a straight part of a position-time graph, the tangent at each point is the line itself. So the velocity is the same at each instant of that part, and it equals the average velocity over any interval inside the part. This holds only while the graph stays straight. Where the graph bends, the velocity changes.

A graph that is steep shows a large speed, and a graph that is shallow shows a small one. A horizontal part shows an object at rest: its position does not change, and its velocity is zero. A part that slopes down shows a negative velocity: the object moves in the negative direction. The height of the graph gives the position, not the velocity. A point high on the graph is far from the origin, and it can belong to an object at rest.

## Graphs from stories

A story about a motion gives a graph, and a graph tells a story. Mai walks along a straight path from a gate, which is the origin, with the positive direction away from it. She walks away at a steady pace for \qty{20}{s} and reaches \qty{30}{m}. She stops for \qty{10}{s} to talk to a friend. Then she walks back to the gate in \qty{15}{s}. @fig:vel-story-graph shows her position against the time.

::: figure fig:vel-story-graph {fig=s14-02-story-graph width=0.9 interactive=vel-walk-graph}
The position of Mai on a straight path from a gate. She walks away for \qty{20}{s}, stops for \qty{10}{s} and walks back to the gate in \qty{15}{s}. The velocity of each straight part is its slope, marked beside it.
:::

Each part of the walk is a straight line, so each part has one velocity. From 0 to \qty{20}{s} the slope is $\qty{30}{m} / \qty{20}{s} = \qty{1.5}{m/s}$. From \qty{20}{s} to \qty{30}{s} the line is flat and the velocity is zero. The last part is worked out in the example. The walk has the shape of panel (c) of @fig:vel-predict-graphs, the answer to the Predict box at the start of the chapter. Panel (a) never comes back to the wall, panel (b) has no stop, and panel (d) goes back in no time, which no walker can do.

::: example ex:vel-straight-slope (The velocity from a straight part)
Find Mai's velocity on her way back, from \qty{30}{s} to \qty{45}{s} in @fig:vel-story-graph.

The part is straight, so its slope is the velocity at each instant of it. Read two points at its ends: \qty{30}{m} at \qty{30}{s}, and \qty{0}{m} at \qty{45}{s}. The change of position is $\Delta x = \qty{0}{m} - \qty{30}{m} = \qty{-30}{m}$, and the interval is $\Delta t = \qty{45}{s} - \qty{30}{s} = \qty{15}{s}$. So the velocity is
$$ v = \frac{\Delta x}{\Delta t} = \qty{-2.0}{m/s}. $$
Mai walks back at a speed of \qty{2.0}{m/s}, faster than on her way out.

Check: the sign is negative because she moves toward the gate, in the negative direction, and the line slopes down. At \qty{2.0}{m/s} she covers the \qty{30}{m} in \qty{15}{s}, as the graph shows.
:::

The corners of @fig:vel-story-graph are sharp, so the velocity jumps at \qty{20}{s} and at \qty{30}{s}. A real walker needs a moment to stop and to start, and the real graph is rounded at each corner. The straight parts are a model that is good when these moments are short compared with the parts.

::: check chk:vel-instantaneous
1. A part of a position-time graph is horizontal. What does it tell you about the motion?
2. A straight part of a graph runs from \qty{4}{m} at \qty{1}{s} to \qty{10}{m} at \qty{4}{s}. Find the velocity.
3. An object has a velocity of \qty{-15}{m/s}. What is its speed?
:::

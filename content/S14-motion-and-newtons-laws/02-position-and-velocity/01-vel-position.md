---
title: Position on a line
---

A car on a straight road, a lift in its shaft and a runner on the straight of a track all move along a line. This chapter studies motion of this kind. To describe it, you first need a way to say where the object is.

## Origin and positive direction

Choose one point of the line and call it the *origin*. Then choose one direction along the line and call it positive; the other direction is negative. The **position** $x$ of an object is its distance from the origin, with a plus sign if the object is on the positive side and a minus sign if it is on the negative side. The unit of position is the metre. @fig:vel-number-line shows a line with an origin and a positive direction.

::: figure fig:vel-number-line {fig=s14-02-number-line width=0.9}
A line with its origin and its positive direction, to the right. Three people stand on the line at A, B and C. A and C are \qty{3}{m} from the origin, on opposite sides.
:::

In @fig:vel-number-line the person at A is at $x = \qty{-3}{m}$, the person at B at $x = +\qty{1}{m}$, and the person at C at $x = +\qty{3}{m}$. A and C are at the same distance from the origin, but their positions are not the same. The sign tells you the side. A position with no sign, as \qty{3}{m}, means a positive position.

## A frame of reference

The numbers depend on your choices. If you put the origin at C, then C is at $x = 0$, B at \qty{-2}{m} and A at \qty{-6}{m}. If you choose the positive direction to the left, every sign changes. Each choice is correct, but you must state it, and you must keep it for the whole problem.

To measure a motion you also need a clock, and the instant at which it reads zero. The origin, the positive direction and the unit of length, together with the clock and its zero, make a **frame of reference**. Every position and every time in this book is given in a frame of reference. If a problem does not state one, choose it yourself, draw it, and write it down.

A frame of reference can also move, as a frame fixed to a train. @sec:vel-relative compares the same motion in two frames on one line. Until then, every frame stays at rest on the ground.

## A table and a graph

A student walks along a corridor at a steady pace. A friend puts the origin at the door, chooses the positive direction toward the window, and starts a stopwatch. Every \qty{2}{s} the friend marks the position of the student on the floor with tape (made-up readings for this example).

| $t$ (s) | 0 | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- |
| $x$ (m) | $-3.0$ | $-1.4$ | $0.2$ | $1.8$ | $3.4$ |

The first two positions are negative, because the student starts on the far side of the door from the window. Now plot the table. Put the time $t$ on the horizontal axis and the position $x$ on the vertical axis, each with its unit, as in @sec:msr-graphs. The result is the **position-time graph** of the motion, @fig:vel-table-graph.

::: figure fig:vel-table-graph {fig=s14-02-table-graph width=1}
The table of positions of the student in the corridor and its position-time graph (made-up readings). The origin is at the door, so the positions before the door are negative. The time axis is drawn at $x = 0$, and the five points lie on a straight line.
:::

A position-time graph is not a picture of the path. The student walks along a straight line on the floor, but the graph is drawn in the plane of $t$ and $x$. The height of the graph at a time is the position at that time. A point below the time axis is a position on the negative side of the origin.

::: example ex:vel-read-graph (Reading the graph)
Use @fig:vel-table-graph. Where is the student at $t = \qty{5.0}{s}$, and when does the student pass the door?

The points lie on a straight line, so in each second the position changes by the same amount. From \qty{4}{s} to \qty{6}{s} the position changes from \qty{0.2}{m} to \qty{1.8}{m}, which is \qty{1.6}{m} in \qty{2}{s}, or \qty{0.8}{m} in each second. At \qty{5.0}{s}, one second after \qty{4}{s}, the student is at
$$ x = \qty{0.2}{m} + \qty{0.8}{m} = \qty{1.0}{m}. $$

The student passes the door when $x = 0$. At \qty{2}{s} the student is at \qty{-1.4}{m}, so \qty{1.4}{m} remain to the door. At \qty{0.8}{m} in each second this takes
$$ \frac{\qty{1.4}{m}}{\qty{0.8}{m/s}} = \qty{1.75}{s}, $$
so the student passes the door at $\qty{2}{s} + \qty{1.75}{s} = \qty{3.75}{s}$, about \qty{3.8}{s}.

Check: the graph crosses the time axis between \qty{2}{s} and \qty{4}{s}, closer to \qty{4}{s}, because \qty{0.2}{m} is closer to zero than \qty{-1.4}{m}.
:::

::: check chk:vel-position
1. A frame has its origin at a tree and its positive direction to the east. A cat sits \qty{5}{m} west of the tree. What is its position?
2. In the frame of @fig:vel-table-graph, where is the student at $t = 0$? Is the student on the side of the window or on the other side of the door?
3. Two students give the position of the same point. One says $x = +\qty{2}{m}$, the other $x = \qty{-2}{m}$. Can both be right? Explain.
:::

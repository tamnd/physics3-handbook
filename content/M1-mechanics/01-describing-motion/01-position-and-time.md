---
title: Position and time
---

Ask a friend on the phone where she is. "Thirty metres past the lamp post" is a good answer. It names a place to count from and a distance, and your clock adds the time. This section turns such answers into numbers, for motion along a straight line. Think of a car on a straight road, a sprinter on a \qty{100}{m} track, a ball that falls straight down. But which part of the sprinter do we follow? He swings his arms as he runs, and a ball turns as it falls. When the body is small compared with the distances it moves, this does not matter. So we follow one point of it, and this model of a body as a point is a [particle]{.idx}. A sprinter is a particle on the scale of the track, but not on the scale of his own stride. For bodies that turn, the model is not enough, and Chapter 8 treats them.

## Axis and origin {#sec:axis-and-origin}

What does "thirty metres past the lamp post" need to become a number? First, a place to count from. So we put a straight line along the motion and choose a point $O$ on it, the [origin]{.idx}. Second, we choose which direction along the line is positive, and third, a unit of length, the metre. Now each point of the line has a number: its distance from $O$ in metres, with a minus sign on the negative side of $O$. This line with its origin, its direction and its unit is a [coordinate axis]{.idx}, and we call it the $x$ axis. @fig:axis-and-origin puts one along a road.

::: figure fig:axis-and-origin {fig=m1-01-axis-and-origin width=0.75}
One car on one road, with two choices of origin. (a) With the origin at the lamp post, the car is at $x = \qty{30}{m}$. (b) With the origin at the bus stop, \qty{50}{m} to the right of the post, the same car is at $x = -\qty{20}{m}$. The axis points to the right in both panels.
:::

::: definition def:position (Position)
Take an $x$ axis with origin $O$. The **position** $x$ of a particle is its signed distance from $O$ along the axis: positive on the positive side of $O$, negative on the other side. Its SI unit is the metre (m). The position at the time $t$ is $x(t)$.
:::

Is the car of @fig:axis-and-origin at \qty{30}{m}, as in panel (a), or at $-\qty{20}{m}$, as in panel (b)? Both are correct, because the number $x$ depends on your choice of axis. Nothing about the car is different, only the description. So no choice of origin is wrong, but some are better than others: a good one makes the numbers simple. You must always say which one you chose.

The axis also needs something to stand on. We take a body that we can treat as at rest, such as the road or the floor of the room. To it we fix the axis and a clock. The body, the axes fixed to it and the clock together form a **frame of reference**. A position has a meaning only in a stated frame. In most of this chapter the frame is the ground, and we do not say so each time.

## Position as a list of samples {#sec:position-samples}

With a formula $x(t)$ you can find the position at any time you like. A model gives you such a formula, but a measurement never does. A camera records the position at each frame, and a timing gate records the time at each mark. So a measurement gives a list. Each row has a time and a position, $(t_i, x_i)$, and there is nothing between the rows.

Here is such a list, from the \qty{100}{m} final of the World Championships in Berlin in 2009. [Usain Bolt]{.idx key="Bolt, Usain"} won it in \qty{9.58}{s}. A team of biomechanists of the athletics federation measured the race with video and laser systems. The table gives the time at which Bolt passed each \qty{10}{m} mark, counted from the gun [@graubner2011].

| $x$ (m) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t$ (s) | 0 | 1.88 | 2.88 | 3.78 | 4.64 | 5.47 | 6.29 | 7.10 | 7.92 | 8.74 | 9.58 |

The source gives an uncertainty of \qty{0.02}{s} for each time. Note that Bolt did not start at the gun: he reacted after \qty{0.146}{s}, a time that sensors in the starting blocks measure. @fig:bolt-positions plots the table.

::: figure fig:bolt-positions {fig=m1-01-bolt-positions width=0.85}
The position of Usain Bolt at each \qty{10}{m} mark of the \qty{100}{m} final in Berlin, 2009, against the time from the gun [@graubner2011]. The bars show the uncertainty of \qty{0.02}{s} on each time. The arrow marks the start of his motion, \qty{0.146}{s} after the gun.
:::

Read the graph before you compute anything. Near the start the points climb slowly, then they climb faster, and after about \qty{5}{s} they lie close to a straight line. The table says the same in numbers: Bolt covers the first \qty{10}{m} in \qty{1.88}{s}, and each later \qty{10}{m} in less than \qty{1}{s}. So he speeds up and then runs at a steady rate. How fast is that? @sec:velocity answers with numbers.

You may want to join the points with a smooth curve and read the position between them. But the table says where Bolt was at eleven instants and no more, so between them a curve is a guess. The guess is good here, because a runner cannot change his rate all at once.

## Displacement and distance travelled {#sec:displacement}

A position says where a body is. How far did it move, and which way? For that we need the change of its position. We write $\Delta$ for a change, and a change is always the final value minus the initial value.

::: definition def:displacement (Displacement)
A particle moves from the position $x_1$ at the time $t_1$ to the position $x_2$ at the time $t_2$. Its **displacement** in this interval is $\Delta x = x_2 - x_1$. Its SI unit is the metre.
:::

The sign of $\Delta x$ gives the direction: positive for a change toward the positive side, negative for the other way. We saw that a position depends on the origin. Does the displacement depend on it too? Move the origin by a distance $c$, and every position changes by $c$: $x_1' = x_1 - c$ and $x_2' = x_2 - c$. In the difference the $c$ cancels, $x_2' - x_1' = x_2 - x_1$, so the displacement does not depend on the origin. In @fig:axis-and-origin a car that drives to the bus stop has $\Delta x = \qty{20}{m}$ in both panels.

The displacement compares only the two ends of the interval, so it does not notice when the particle turns back on the way. The [distance travelled]{.idx} $s$ does. It is the total length of the path, counted without signs. So it is never negative, and it is never less than the size of the displacement: $s \ge \lvert \Delta x \rvert$. The two are equal when the particle does not turn back. @fig:displacement-vs-distance shows a walk with a turn.

::: figure fig:displacement-vs-distance {fig=m1-01-displacement-vs-distance width=0.85}
A walk there and back. The walker goes from $x = \qty{2}{m}$ to $x = \qty{8}{m}$, turns and walks back to $x = \qty{5}{m}$. The displacement is $\Delta x = \qty{5}{m} - \qty{2}{m} = \qty{3}{m}$. The distance travelled is $\qty{6}{m} + \qty{3}{m} = \qty{9}{m}$.
:::

The walker of @fig:displacement-vs-distance turned back, so a walk of \qty{9}{m} gave a displacement of only \qty{3}{m}. A runner who runs one lap of a \qty{400}{m} track is a stronger case: the distance travelled is \qty{400}{m}, and the displacement is zero.

::: example ex:pool (Displacement and distance in a pool)
A swimmer starts at the wall $x = 0$ of a \qty{25}{m} pool, swims to the far wall, turns, and stops at $x = \qty{10}{m}$. Find the displacement and the distance travelled. Then put the origin at the far wall, with the positive direction toward the start, and find them again.

With the first axis, $x_1 = 0$ and $x_2 = \qty{10}{m}$, so $\Delta x = \qty{10}{m} - 0 = \qty{10}{m}$. The path is \qty{25}{m} out and \qty{15}{m} back, so $s = \qty{25}{m} + \qty{15}{m} = \qty{40}{m}$. With the second axis, $x_1' = \qty{25}{m}$ and $x_2' = \qty{15}{m}$, so $\Delta x' = -\qty{10}{m}$. The size of the displacement stays the same, and its sign changes because the positive direction changed. The distance travelled is \qty{40}{m} again, because it does not depend on the axis. Check: $s = \qty{40}{m}$ is not less than $\lvert \Delta x \rvert = \qty{10}{m}$.
:::

Which places did the particle visit? The set of points that it passes through is its **trajectory**. On a line the trajectory is a piece of the axis. For the walker of @fig:displacement-vs-distance it is the piece from \qty{2}{m} to \qty{8}{m}, and he walks part of it twice. A trajectory says where the particle was, but not when. The flash picture of @fig:opening-strobe (a) marks the trajectory at each flash, and the marks add a little of the time to it. The graph of $x$ against $t$ adds all of it. In Chapter 2 the trajectories become curves in a plane or in space.

## Frames that move {#sec:frames-that-move}

How far does a passenger move when she walks toward the front of a train? The floor of the train and the ground outside give two different answers. Let her walk at \qty{1.5}{m/s}, while the train moves along the track at \qty{20}{m/s}. First fix an axis to the floor of the train, with the passenger at the origin at $t = 0$. In this frame she is at $x' = \qty{1.5}{m}$ after \qty{1}{s} and at $x' = \qty{6}{m}$ after \qty{4}{s}. A prime marks a quantity in the moving frame. Now fix an axis to the ground, with the same origin at $t = 0$. In \qty{4}{s} the train moves \qty{80}{m}, and the passenger moves \qty{6}{m} along the train, so $x = \qty{86}{m}$. @fig:two-frames draws both positions against the time.

::: figure fig:two-frames {fig=m1-01-two-frames width=0.8}
The position of a passenger who walks forward at \qty{1.5}{m/s} in a train that moves at \qty{20}{m/s}, in two frames. In the frame of the train (dashed) the position grows by \qty{1.5}{m} in each second. In the frame of the ground (solid) it grows by \qty{21.5}{m} in each second.
:::

Which description is correct? Both are, because they describe one motion from two frames. So give the frame with each position. Chapter 2 gives the rule that connects the two descriptions, and Chapter 13 treats frames that speed up or turn.

## Units and the clock {#sec:units-and-clock}

The SI unit of length is the metre and the SI unit of time is the second. But what a record can show depends on one more time, the time between two samples. We call it the time step. The lamp of @fig:opening-strobe has a step of \qty{0.05}{s}, and a video with 30 frames per second has a step of $1/30\ \mathrm{s} \approx \qty{0.033}{s}$. The acceleration sensor of a phone is faster: it gives from about 100 to 500 samples per second, which depends on the phone. The step sets the finest detail that you can see. A fall of \qty{1}{m} lasts about \qty{0.45}{s}, so a video with 30 frames per second sees it in about 14 frames.

Could you time such a fall with a stopwatch? Your hand is too slow for it. Your reaction to a signal takes about \qty{0.2}{s}, so you start the watch late at the drop and stop it late at the landing. The two delays do not cancel exactly, and each changes from one try to the next by a few hundredths of a second. For a fall of \qty{0.45}{s}, a change of \qty{0.05}{s} is an error of more than 10 percent. So the lab of this chapter uses no hand: the sound of the drop and of the landing start and stop a phone clock.

::: check chk:position-and-time
1. In @fig:axis-and-origin the car drives forward and stops at the bus stop. Give its final position and its displacement in each panel.
2. A swimmer swims four lengths of a \qty{50}{m} pool and stops at the wall where she started. Find her displacement and her distance travelled.
3. From the table of Bolt's times, how long did he take to run the first \qty{50}{m} and the second \qty{50}{m}?
4. A video has 60 frames per second. What is the time between two frames?
:::

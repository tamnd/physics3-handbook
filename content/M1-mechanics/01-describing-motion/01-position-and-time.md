---
title: Position and time
---

To describe a motion you need three things: the body that moves, a ruler and a clock. This chapter starts with motion along a straight line: a car on a straight road, a sprinter on a 100 m track, a ball that falls straight down. Each of these bodies has a size, and parts of it move in different ways. A sprinter swings his arms, and a ball turns as it falls. When the size of the body is small compared with the distances it moves, we follow one point of it and forget the rest. This model of a body as a point is a [particle]{.idx}. A sprinter is a particle on the scale of the track, but not on the scale of his own stride. Chapter 8 treats bodies that turn, where the model of a particle is not enough.

## Axis and origin {#sec:axis-and-origin}

Put a straight line along the motion and choose a point $O$ on it, the [origin]{.idx}. Choose one direction along the line as positive, and choose a unit of length, the metre. Now each point of the line has a number: its distance from $O$ in metres, with a minus sign on the negative side of $O$. This line with its origin, its direction and its unit is a [coordinate axis]{.idx}. We call it the $x$ axis. @fig:axis-and-origin puts one along a road.

::: figure fig:axis-and-origin {fig=m1-01-axis-and-origin width=0.75}
One car on one road, with two choices of origin. (a) With the origin at the lamp post, the car is at $x = 30\ \mathrm{m}$. (b) With the origin at the bus stop, 50 m to the right of the post, the same car is at $x = -20\ \mathrm{m}$. The axis points to the right in both panels.
:::

::: definition def:position (Position)
Take an $x$ axis with origin $O$. The **position** $x$ of a particle is its signed distance from $O$ along the axis: positive on the positive side of $O$, negative on the other side. Its SI unit is the metre (m). The position at the time $t$ is $x(t)$.
:::

The number $x$ depends on your choice of axis. In @fig:axis-and-origin the same car has the position 30 m in panel (a) and $-20\ \mathrm{m}$ in panel (b). Nothing about the car is different. Only the description is different. A choice of origin is neither right nor wrong. It is good when it makes the numbers simple, and you must say what it is.

The axis needs something to stand on. The road, the track or the floor of the room is a body that we take to be at rest. We fix the axis and a clock to it. The body, the axes fixed to it and the clock together form a **frame of reference**. A position has a meaning only in a stated frame. In most of this chapter the frame is the ground, and we do not say so each time.

## Position as a list of samples {#sec:position-samples}

A model gives the position as a function, as a formula $x(t)$ that you can evaluate at any time. A measurement gives a list. A camera records the position at each frame. A timing gate records the time at each mark. A phone records its sensor at each tick of its clock. The list has a time and a position in each row, $(t_i, x_i)$, and nothing between the rows.

The 100 m final of the World Championships in Berlin in 2009 is a well-measured motion. Usain Bolt won it in 9.58 s. A team of biomechanists of the athletics federation filmed the race and found the time at which Bolt passed each 10 m mark. The table gives these times, counted from the gun [@helene2010].

| $x$ (m) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t$ (s) | 0 | 1.89 | 2.88 | 3.78 | 4.64 | 5.47 | 6.29 | 7.10 | 7.92 | 8.75 | 9.58 |

The source gives an uncertainty of 0.02 s for each time. Bolt did not start at the gun. He reacted after 0.146 s, a time that sensors in the starting blocks measure. @fig:bolt-positions plots the table.

::: figure fig:bolt-positions {fig=m1-01-bolt-positions width=0.85}
The position of Usain Bolt at each 10 m mark of the 100 m final in Berlin, 2009, against the time from the gun [@helene2010]. The bars show the uncertainty of 0.02 s on each time. The arrow marks the start of his motion, 0.146 s after the gun.
:::

Read the graph before you compute anything. Near the start the points climb slowly, and then they climb faster. After about 5 s the points lie close to a straight line. Bolt covers the first 10 m in 1.89 s, and each later 10 m in less than 1 s. The graph shows a body that speeds up and then runs at a steady rate. @sec:velocity puts numbers on this.

Do not join the points with a smooth curve and then trust the curve. The table says where Bolt was at eleven instants. Between them, a curve is a guess. The guess is good here because a runner cannot change his rate in a jerk, but you must know that it is a guess.

## Displacement and distance travelled {#sec:displacement}

A change of position is the second quantity of this section. We write $\Delta$ for a change, and a change is always the final value minus the initial value.

::: definition def:displacement (Displacement)
A particle moves from the position $x_1$ at the time $t_1$ to the position $x_2$ at the time $t_2$. Its **displacement** in this interval is $\Delta x = x_2 - x_1$. Its SI unit is the metre.
:::

The sign of $\Delta x$ gives the direction: positive for a change toward the positive side, negative for the other way. The displacement does not depend on the origin. Move the origin by a distance $c$, and every position changes by $c$: $x_1' = x_1 - c$ and $x_2' = x_2 - c$. The difference $x_2' - x_1' = x_2 - x_1$ is the same. In @fig:axis-and-origin a car that drives to the bus stop has $\Delta x = 20\ \mathrm{m}$ in both panels.

The displacement knows only the two ends of the interval. The [distance travelled]{.idx} $s$ is the total length of the path, counted without signs. It is never negative, and it is never less than the size of the displacement: $s \ge \lvert \Delta x \rvert$. The two are equal when the particle does not turn back. @fig:displacement-vs-distance shows a walk with a turn.

::: figure fig:displacement-vs-distance {fig=m1-01-displacement-vs-distance width=0.85}
A walk there and back. The walker goes from $x = 2\ \mathrm{m}$ to $x = 8\ \mathrm{m}$, turns and walks back to $x = 5\ \mathrm{m}$. The displacement is $\Delta x = 5\ \mathrm{m} - 2\ \mathrm{m} = 3\ \mathrm{m}$. The distance travelled is $6\ \mathrm{m} + 3\ \mathrm{m} = 9\ \mathrm{m}$.
:::

In @fig:displacement-vs-distance the walker turns at $x = 8\ \mathrm{m}$. The displacement is 3 m and the distance travelled is 9 m. A runner who runs one lap of a 400 m track has a displacement of zero and a distance travelled of 400 m.

::: example ex:pool (Displacement and distance in a pool)
A swimmer starts at the wall $x = 0$ of a 25 m pool, swims to the far wall, turns, and stops at $x = 10\ \mathrm{m}$. Find the displacement and the distance travelled. Then put the origin at the far wall, with the positive direction toward the start, and find them again.

With the first axis, $x_1 = 0$ and $x_2 = 10\ \mathrm{m}$, so $\Delta x = 10\ \mathrm{m} - 0 = 10\ \mathrm{m}$. The path is 25 m out and 15 m back, so $s = 25\ \mathrm{m} + 15\ \mathrm{m} = 40\ \mathrm{m}$. With the second axis, $x_1' = 25\ \mathrm{m}$ and $x_2' = 15\ \mathrm{m}$, so $\Delta x' = -10\ \mathrm{m}$. The size of the displacement stays the same, and its sign changes because the positive direction changed. The distance travelled is 40 m again, because it does not depend on the axis. Check: $s = 40\ \mathrm{m}$ is not less than $\lvert \Delta x \rvert = 10\ \mathrm{m}$.
:::

The set of points that a particle passes through is its **trajectory**. On a line the trajectory is a piece of the axis. The walker of @fig:displacement-vs-distance has the trajectory from 2 m to 8 m, and part of it twice. The trajectory has no time in it. The flash picture of @fig:opening-strobe (a) is a trajectory with a mark at each flash, and the marks add a little time to it. The graph of $x$ against $t$ adds all of it. Chapter 2 treats trajectories that are curves in a plane or in space.

## Frames that move {#sec:frames-that-move}

A frame of reference need not be the ground. A passenger walks toward the front of a train at 1.5 m/s, and the train moves along the track at 20 m/s. Fix an axis to the floor of the train, with the passenger at the origin at $t = 0$. In this frame the passenger is at $x' = 1.5\ \mathrm{m}$ after 1 s and at $x' = 6\ \mathrm{m}$ after 4 s. A prime marks a quantity in the moving frame. Now fix an axis to the ground, with the same origin at $t = 0$. In 4 s the train moves 80 m, and the passenger moves 6 m along the train, so $x = 86\ \mathrm{m}$. @fig:two-frames draws both positions against the time.

::: figure fig:two-frames {fig=m1-01-two-frames width=0.8}
The position of a passenger who walks forward at 1.5 m/s in a train that moves at 20 m/s, in two frames. In the frame of the train (dashed) the position grows by 1.5 m in each second. In the frame of the ground (solid) it grows by 21.5 m in each second.
:::

Both descriptions are correct. They describe one motion from two frames. When you give a position, give its frame too. Chapter 2 gives the rule that connects the two descriptions, and Chapter 13 treats frames that speed up or turn.

## Units and the clock {#sec:units-and-clock}

The SI unit of length is the metre and the SI unit of time is the second. Each record of a motion also has a time step, the time between two samples. The lamp of @fig:opening-strobe has a step of 0.05 s. A video with 30 frames per second has a step of $1/30\ \mathrm{s} \approx 0.033\ \mathrm{s}$. The acceleration sensor of a phone gives from about 100 to 500 samples per second, which depends on the phone. The step sets the finest detail that a record can show. A fall of 1 m lasts about 0.45 s, so a video with 30 frames per second sees it in about 14 frames.

A hand on a stopwatch is a poor clock for short times. Your reaction to a signal takes about 0.2 s. You start the watch late when you see the drop, and you stop it late when you hear the landing. The two delays do not cancel exactly, and each changes from one try to the next by a few hundredths of a second. For a fall of 0.45 s, a change of 0.05 s is an error of more than 10 percent. The lab of this chapter uses the sound of the drop and of the landing to start and stop a phone clock, and no hand.

::: check chk:position-and-time
1. In @fig:axis-and-origin the car drives forward and stops at the bus stop. Give its final position and its displacement in each panel.
2. A swimmer swims four lengths of a 50 m pool and stops at the wall where she started. Find her displacement and her distance travelled.
3. From the table of Bolt's times, how long did he take to run the first 50 m and the second 50 m?
4. A video has 60 frames per second. What is the time between two frames?
:::

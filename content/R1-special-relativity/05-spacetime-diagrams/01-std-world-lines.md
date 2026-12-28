---
title: World lines and light
---

Chapters 2 to 4 gave each event four numbers, its place $x$, $y$, $z$ and its time $t$. A train timetable does the same for the trains, and a railway engineer often draws it as a graph, with the stations along one side and the hours along the other. Each train is then a line, and its slope tells its speed. This section draws events and bodies in the same way, with one change of units that makes light simple.

## Events as points

Take one direction of space, the $x$ axis of a frame $S$, and leave out $y$ and $z$. Draw $x$ across the paper and the time up the paper. Measure the time by the distance that light covers in it, $ct$, as in @sec:lrt-matrix, so both axes are in metres. A metre up the paper is the time that light takes to cover a metre, \qty{3.34}{ns}. For a ship between the stars the units are the year and the light year, the distance that light covers in a year.

A drawing of this kind is a **spacetime diagram** of the frame $S$. Each point on it is an event, a place at a moment. A flash of a lamp is a point. So is the tick of a clock, or the meeting of two trains. The origin is the event $x = 0$, $ct = 0$. A horizontal line holds the events that happen at one time in $S$, and a vertical line the events that happen at one place.

## World lines

A body is not a point on the diagram. It exists at each moment, so it is present at a whole line of events, one at each time. The line is its world line.

::: definition def:std-world-line (World line)
The **world line** of a body is the line on a spacetime diagram that holds all the events at which the body is present.
:::

A clock at rest in $S$ at $x = \qty{2}{m}$ has a vertical world line, $x = \qty{2}{m}$ for every $ct$ (@fig:std-world-lines). Each of its ticks is an event on that line. A body that moves at the constant speed $v$ from the origin has $x = vt$. Write it as $x = \beta\,ct$ with $\beta = v/c$. It is a straight line through the origin. Each metre up the paper it moves $\beta$ metres across, so the line leans away from the vertical by the angle $\theta$ with

$$
\tan\theta = \beta = \frac{v}{c} .
$$ {#eq:std-tilt}

A faster body leans further. A body that moves to $-x$ leans the other way. The world line of a car at \qty{30}{m/s} leans by $30/(2.998 \times 10^8) = 1.0 \times 10^{-7}$ radian. On a diagram in metres the car crosses \qty{30}{m} of road while its world line climbs \qty{3.0e8}{m}, so it looks exactly upright. The diagrams of relativity show only bodies that move at a fair part of $c$.

## Light at 45 degrees

Light has $\beta = 1$, so its world line leans by $45^\circ$. A flash at the origin sends light along $x = ct$ to the right and along $x = -ct$ to the left. The two rays make a V that opens upward from the flash. By the second postulate light has the speed $c$ in every frame, so these lines are the same for every observer, as @sec:lrt-matrix found with the matrix.

No body is faster than light. Chapter 4 showed that two speeds below $c$ add up to a speed below $c$, so no number of boosts takes a body to $c$. On the diagram, the world line of every body is steeper than $45^\circ$. A body that speeds up has a curved world line, which leans more as it goes faster. At each event its direction gives its speed at that moment, and that direction never leans by $45^\circ$ or more. The rocket of @sec:lrt-rapidity, with a constant acceleration in its own frame, is an example. Its world line in @fig:lrt-rocket bends toward a ray of light and never reaches it.

::: figure fig:std-world-lines {fig=r1-05-world-lines width=1}
World lines on the spacetime diagram of a frame $S$, with $x$ and $ct$ in metres. A clock at rest at $x = \qty{2}{m}$ has an upright world line. A body that moves at $0.5c$ from the origin leans by $26.6^\circ$, and a body that moves at $0.3c$ to the left leans the other way. A body that starts at rest at $x = \qty{-3}{m}$ and speeds up has a curved world line. The dashed rays of light from the origin lean by $45^\circ$. Every world line is steeper than they are.
:::

## A signal that chases a ship

A diagram turns a question about signals into a question about lines that cross. A worked example shows how.

::: example ex:std-chase (A signal after a ship)
*Problem.* A ship leaves the Earth at $0.8c$ when the clocks of the Earth and of the ship read zero. One year later by the clocks of the Earth, the Earth sends a radio signal after it. (a) Where and when does the signal reach the ship, in the frame of the Earth? (b) What does the clock of the ship read then? (c) The ship answers at once. When does the answer reach the Earth?

*Solution.* Use years and light years, so that light covers one light year in one year. The world line of the ship is $x = 0.8\,ct$. The signal leaves $x = 0$ at $ct = 1$ light year and moves at $c$, so its world line is $x = ct - 1$. The two lines cross where $0.8\,ct = ct - 1$. Then $ct = 1/0.2 = 5$ light years and $x = 0.8 \times 5 = 4$ light years. The signal reaches the ship 5 years after the departure, 4 light years from the Earth (@fig:std-chase).

The clock of the ship moves at $0.8c$, so it runs slow by $\gamma = 1/\sqrt{1 - 0.64} = 5/3$. It reads $5/\gamma = 5 \times 0.6 = 3$ years.

The answer leaves the ship at $x = 4$ light years and $ct = 5$ light years, and runs back at $c$. Its world line is $x = 4 - (ct - 5)$, which reaches $x = 0$ at $ct = 9$ light years. The answer reaches the Earth 9 years after the departure.

*Check.* The Earth sent at 1 year and the ship received at 3 years of its own clock, a factor of 3. The ship sent at 3 years of its clock, and the Earth received at 9 years, the same factor of 3. That must be so, since the Earth moves away from the ship at $0.8c$ in the same way as the ship moves away from the Earth. Chapter 10 finds this factor as the Doppler factor of light, $\sqrt{(1 + \beta)/(1 - \beta)} = \sqrt{1.8/0.2} = 3$.
:::

::: figure fig:std-chase {fig=r1-05-chase width=0.7}
The signal of @ex:std-chase in the frame of the Earth, in years and light years. The ship leaves the Earth at $0.8c$, and its marks show each year of its own clock. A signal sent at 1 year meets the ship at 4 light years and 5 years, when the clock of the ship reads 3 years. The answer reaches the Earth at 9 years. The years of the ship are 2.13 times as far apart on the paper as the years of the Earth, although each of them lasts only $5/3$ years of the Earth.
:::

The marks on the world line of the ship in @fig:std-chase hold a puzzle. One year of the ship is $5/3$ years of the Earth up the paper and $4/3$ light years across. On the paper it is $\sqrt{(5/3)^2 + (4/3)^2} = 2.13$ times as long as a year of the Earth. Yet the clock of the ship runs slow. The lengths on a spacetime diagram are not the times of clocks, and the rule of Pythagoras does not give them. @sec:std-moving-axes finds the rule that does.

::: check chk:std-world-lines
1. A body moves at $0.6c$ to the left from the origin. Write its world line, and find the angle by which it leans.
2. A world line passes the events $(x, ct) = (0, 0)$ and $(\qty{3}{m}, \qty{4}{m})$. How fast does the body move?
3. A line on a diagram passes $(0, 0)$ and $(\qty{4}{m}, \qty{3}{m})$. Why can it not be the world line of a body?
4. In @ex:std-chase the Earth sends a second signal at 2 years. When does it reach the ship, by the clocks of the Earth and of the ship?
:::

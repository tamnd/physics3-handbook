---
title: The trip and its numbers
---

With the proper time in hand, the ages of the twins are two integrals along two world lines. This section works them out in the frame of the Earth, where the numbers are simplest. It then checks them in the frame of the traveller on one leg, and asks how much the turn itself adds.

## The two world lines

Use the frame $S$ of the Earth, with years and light years. Take the star as at rest in $S$, 4 light years away, and leave out the motion of the Earth round the Sun. The traveller leaves at the event $(x, ct) = (0, 0)$, when both clocks read zero. The twin at home stays at $x = 0$. Its world line is the straight line from $(0, 0)$ to the meeting at $(0, 10)$, and its proper time is 10 years.

The traveller moves at $0.8c$ and reaches the star at the event $(4, 5)$. Treat the turn as quick, so that the velocity changes from $+0.8c$ to $-0.8c$ there at once. The traveller then reaches the Earth at $(0, 10)$. Each leg is straight, with $c\,\Delta t = 5$ and $|\Delta x| = 4$. By @eq:std-interval-time each has the proper time $\sqrt{5^2 - 4^2} = 3$ years, so the trip takes 6 years by the clock of the traveller. A year of the traveller is the step $(4/3, 5/3)$ on the paper (@fig:twn-trip).

::: example ex:twn-ages (The ages at the meeting)
*Problem.* The twins are 20 years old at the departure. (a) How old is each at the meeting? (b) Check the time of the outbound leg in the frame of the traveller on that leg.

*Solution.* (a) The twin at home ages 10 years and is 30. The traveller ages 6 years and is 26.

(b) On the outbound leg the traveller is at rest in a frame $S'$ that moves at $0.8c$. In $S'$ the Earth and the star move at $0.8c$ in the direction of $-x$. The distance between them is a length at rest in $S$, so in $S'$ it is contracted by $\gamma = 5/3$, to $4 \times 0.6 = 2.4$ light years. The star comes up to the traveller at $0.8c$, and it takes $2.4/0.8 = 3$ years of $S'$ to arrive. This is the 3 years found in (a).

*Check.* The same holds on the way back, in the frame of the inbound leg, so the traveller ages $3 + 3 = 6$ years. In $S$ the clock of the traveller moves at $0.8c$ all the time, and $10 \times 0.6 = 6$.
:::

::: figure fig:twn-trip {fig=r1-06-trip width=0.7 interactive=twn-trip}
The trip on the diagram of the Earth, in years and light years. The traveller flies at $0.8c$ to the star 4 light years away and back. The marks on the world line of the twin at home show its years, and the marks on the bent world line of the traveller show the years of the traveller. The twin at home counts 10 years, and the traveller 6.
:::

## The speed of the trip

For a star at the distance $D$ and a trip at the speed $v$ both ways, the clocks of the Earth give $2D/v$. The traveller moves at $v$ all the time, so

$$
t_{\text{home}} = \frac{2D}{v} , \qquad \tau = \frac{2D}{v}\sqrt{1 - \frac{v^2}{c^2}} .
$$ {#eq:twn-trip}

For the star 4 light years away, the twin at home waits 13.33 years at $0.6c$, and the traveller ages 10.67 years. At $0.9c$ they age 8.89 and 3.87 years. At $0.99c$ they age 8.08 and 1.14 years (@fig:twn-ages). A faster trip makes the wait at home shorter, but never shorter than the 8 years that light takes to go and come back. The age of the traveller falls toward zero.

::: figure fig:twn-ages {fig=r1-06-ages width=0.8}
The ages that each twin gains on a trip to a star 4 light years away and back, against the speed of the trip as a fraction of $c$. The upper curve is the time at home, $2D/v$, which falls toward the 8 years of a ray of light. The lower curve is the time of the traveller, which falls toward zero. The points mark the trips at $0.6c$, $0.8c$, $0.9c$ and $0.99c$.
:::

## What the turn adds

A real ship cannot turn round at once. Suppose that it slows from $0.8c$ to rest at the star in a few days, and speeds up again in a few days. By the result of @ex:twn-probe each of these parts adds a little less proper time than it adds time at home. The difference grows with the length of the turn, and it shrinks to zero for a short turn. The 4 years by which the twins differ come from the 10 years of the cruise, when the traveller moves at $0.8c$. They do not come from the turn.

A version of the trip with three clocks shows this in another way. An outbound ship passes the Earth at $0.8c$ with its clock set to zero, and never stops. At the star it meets an inbound ship that moves at $0.8c$ toward the Earth. As they pass, the inbound ship sets its clock to the reading of the outbound clock, 3 years. The inbound clock reaches the Earth with the reading 6 years, while the clock at home reads 10. No clock in this version speeds up, slows down or turns. Yet the readings are those of the twins. What matters is the shape of the path, two straight pieces with a bend between them, and not what a clock feels at the bend.

::: check chk:twn-twins
1. A twin flies at $0.6c$ to a star 3 light years away and back. Find the time at home and the time of the traveller.
2. In the frame of the traveller on the outbound leg of question 1, how far away is the star at the departure, and how long does it take to arrive?
3. In the version with three clocks, the star is 6 light years away and the ships move at $0.6c$. What does the inbound clock read at the Earth?
4. Why can no trip to the star of @fig:twn-trip and back take less than 8 years by the clocks of the Earth?
:::

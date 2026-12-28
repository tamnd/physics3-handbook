---
title: "Why the twins differ: the turn and the lines of simultaneity"
---

The traveller's side of the story still has to be told. On the outbound leg the traveller is at rest in the frame $S'$ and finds the clock at home slow by 0.6. On the inbound leg the traveller is at rest in another frame $S''$ and again finds the clock at home slow by 0.6. Over 6 years of the traveller that makes $0.6 \times 6 = 3.6$ years at home, not 10. This section finds the missing 6.4 years.

## The twins are not in the same position

The twin at home stays in one inertial frame all the time. The traveller does not. The traveller uses the frame $S'$ for 3 years and the frame $S''$ for 3 years, and changes from one to the other at the star. The change can be felt. During the turn the traveller is pushed into the seat, and a ball on the floor of the ship rolls away, while nothing of the kind happens at home. On the diagram the world line at home is straight and that of the traveller is bent. No choice of frame makes a bent world line straight. The proper time along each world line is the same in every frame, so every frame must find the traveller younger at the meeting.

The argument of the traveller is right on each leg. What it leaves out is the turn, where the traveller's idea of "now at home" changes.

## Lines of simultaneity

Each frame has its own lines of one time. For $S'$, which moves at $0.8c$, they are parallel to its $x'$ axis, $ct = 0.8x$ (@eq:std-axes). The traveller's year $k$ on the outbound leg is the event $(4k/3, 5k/3)$, for $k$ up to 3. The line of one time of $S'$ through it is

$$
ct - \frac{5k}{3} = 0.8\left(x - \frac{4k}{3}\right) .
$$

At $x = 0$ this gives $ct = 5k/3 - 3.2k/3 = 0.6k$. For the traveller, the clock at home reads 0.6, 1.2 and 1.8 years at the ends of the first three years. This is the slow clock that the traveller expects.

On the inbound leg the traveller moves at $-0.8c$, and the lines of one time of $S''$ are parallel to $ct = -0.8x$. The traveller's year $k$, for $k$ from 3 to 6, is the event $x = 4 - \tfrac{4}{3}(k - 3)$, $ct = 5 + \tfrac{5}{3}(k - 3)$. The line through it reaches $x = 0$ at

$$
ct = 5 + \tfrac{5}{3}(k - 3) + 0.8\left(4 - \tfrac{4}{3}(k - 3)\right) = 8.2 + 0.6\,(k - 3) .
$$

The clock at home reads 8.2 years at the turn, and 8.8, 9.4 and 10 years at the ends of the next three years. Again it runs slow by 0.6.

At the turn the two lines meet at the event $(4, 5)$ and reach the Earth at different times (@fig:twn-jump). Up to the turn the traveller calls the reading 1.8 years "now at home". From the turn on, the traveller calls the reading 8.2 years "now at home". The 6.4 missing years lie between them.

::: figure fig:twn-jump {fig=r1-06-jump width=0.7}
The lines of simultaneity of the traveller on the diagram of the Earth, in years and light years. The dashed lines join each year of the traveller to the event at home that happens at the same moment in the frame of that leg. On the way out they reach the Earth at 0.6, 1.2 and 1.8 years, and on the way back at 8.2, 8.8 and 9.4 years. At the turn the line swings from 1.8 to 8.2 years, and the 6.4 years between them belong to neither leg.
:::

::: derivation der:twn-jump (The years at home, counted by the traveller)
Let the star be at the distance $D$, in light years, and let the trip go at $\beta c$ both ways. The turn is the event $(D, D/\beta)$. The line of one time of the outbound frame through it has the slope $\beta$. It reaches $x = 0$ at

$$
ct = \frac{D}{\beta} - \beta D = \frac{D}{\beta}\left(1 - \beta^2\right) .
$$

This is the reading at home that the traveller calls "now" at the end of the outbound leg. The line of the inbound frame has the slope $-\beta$, so it reaches $x = 0$ at $ct = D/\beta + \beta D$. The jump at the turn is the difference,

$$
\Delta t_{\text{jump}} = \left(\frac{D}{\beta} + \beta D\right) - \left(\frac{D}{\beta} - \beta D\right) = 2\beta D .
$$ {#eq:twn-jump}

On each leg the traveller finds the clock at home slow, so the slow readings on the two legs add up to $2D(1 - \beta^2)/\beta$. With the jump,

$$
\frac{2D}{\beta}\left(1 - \beta^2\right) + 2\beta D = \frac{2D}{\beta} - 2\beta D + 2\beta D = \frac{2D}{\beta} ,
$$

which is the time at home of @eq:twn-trip. For $D = 4$ and $\beta = 0.8$ the slow readings give 3.6 years and the jump gives 6.4 years, 10 years in all.
:::

Nothing happens to the clock at home during the turn. It ticks at its steady rate, as the twin at home sees. What jumps is the set of events at home that the traveller calls "now". A line of simultaneity is a choice of which distant events to pair with the traveller's present, and that choice changes when the traveller changes frame. A diagram shows the jump, but no instrument on the ship does. A clock at home that sends its reading by radio shows no jump at all, as the signals later in this chapter show.

## The whole trip in one frame

Any inertial frame gives the same ages, and the frame of the outbound leg is as good as the frame of the Earth. It only makes the arithmetic longer. @fig:twn-outbound draws the trip in that frame.

::: example ex:twn-outbound (The trip in the frame of the outbound leg)
*Problem.* Work out the trip in the frame $S'$ of the outbound leg, in years and light years. Find the event of the meeting and the readings of both clocks there.

*Solution.* In $S'$ the Earth moves at $-0.8c$ along $x' = -0.8\,ct'$, and the traveller rests at $x' = 0$. By @eq:lrt-boost, with $\gamma = 5/3$, the turn $(x, ct) = (4, 5)$ is at $ct' = \tfrac{5}{3}(5 - 0.8 \times 4) = 3$ and $x' = \tfrac{5}{3}(4 - 0.8 \times 5) = 0$. The traveller rests for 3 years, as in @ex:twn-ages.

After the turn the traveller moves at $-0.8c$ in $S$. By @eq:lrt-add its velocity in $S'$ is

$$
\frac{-0.8 - 0.8}{1 + 0.64}\,c = -0.97561\,c , \qquad \gamma = \frac{1}{\sqrt{1 - 0.97561^2}} = 4.556 .
$$

It leaves $x' = 0$ at $ct' = 3$ along $x' = -0.97561\,(ct' - 3)$. It meets the Earth where $-0.8\,ct' = -0.97561\,(ct' - 3)$. This gives $0.17561\,ct' = 2.9268$, so $ct' = 16.67$ and $x' = -0.8\,ct' = -13.33$. By @eq:lrt-boost the meeting $(0, 10)$ is at $ct' = \tfrac{5}{3} \times 10 = 16.67$ and $x' = \tfrac{5}{3}(0 - 0.8 \times 10) = -13.33$, the same event.

The clock at home moves at $0.8c$ in $S'$ for 16.67 years, so it reads $16.67 \times 0.6 = 10.00$ years. The traveller reads 3 years at the turn, and then moves at $0.97561c$ for $16.67 - 3 = 13.67$ years. That adds $13.67/4.556 = 3.000$ years, so the traveller reads 6 years.

*Check.* In $S'$ the clock at home runs slow all the time, as the traveller said. Yet the clock of the traveller runs slower still on the way back, by the factor 4.556, because it moves at $0.976c$ to catch up with the Earth. The ages are 10 and 6 years, as in $S$.
:::

::: figure fig:twn-outbound {fig=r1-06-outbound width=0.7}
The trip of @ex:twn-outbound on the diagram of the outbound frame $S'$, in years and light years. The traveller rests at $x' = 0$ for 3 years, until the star arrives. The traveller then chases the Earth at $0.976c$ and meets it at $x' = -13.33$ light years, $ct' = 16.67$ years. The world line of the Earth is straight, and that of the traveller is bent, as on the diagram of the Earth.
:::

::: check chk:twn-not-symmetric
1. A twin flies at $0.6c$ to a star 3 light years away and back. How large is the jump at the turn? Check that the slow readings and the jump add up to the time at home.
2. Which of the two twins can tell, without looking outside, that their own frame has changed?
3. In @ex:twn-outbound, which clock runs slower on the inbound leg, the clock at home or the clock of the traveller? By how much?
4. The traveller of @fig:twn-jump stops at the star and stays there. What does the clock at home read "now" for the traveller once the traveller has stopped?
:::

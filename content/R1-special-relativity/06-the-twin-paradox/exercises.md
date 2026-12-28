---
title: Exercises
---

## Proper time

::: exercise exr:twn-taxi {level=1 kind=estimation}
A taxi driver drives 8 hours a day, 250 days a year, for 40 years, at \qty{15}{m/s} on average. Leave out gravity and the turning of the Earth, which act on the driver and on a clock at home alike. (a) Use $\sqrt{1 - v^2/c^2} \approx 1 - v^2/2c^2$ to find how much less the driver's clock reads after the 40 years than a clock that stayed at home. (b) Is the driver younger by an amount that anyone could notice?
:::

::: exercise exr:twn-pieces {level=1 kind=computation}
A world line in the frame $S$ goes from the event $(x, ct) = (0, 0)$ to $(2, 4)$, then to $(2, 6)$, then to $(0, 9)$, in light years and years (@fig:twn-exr-pieces). (a) Find the speed on each piece as a fraction of $c$. (b) Find the proper time of each piece and of the whole world line. (c) Compare it with the proper time of the straight world line from $(0, 0)$ to $(0, 9)$.
:::

::: figure fig:twn-exr-pieces {fig=r1-06-exr-pieces width=0.6}
The world line of @exr:twn-pieces on the diagram of $S$, in years and light years. It has three straight pieces, with corners at $(2, 4)$ and $(2, 6)$. The straight world line from $(0, 0)$ to $(0, 9)$ runs up the time axis.
:::

::: exercise exr:twn-probe-sum {level=2 kind=computation}
Take the probe of @ex:twn-probe. (a) Cut its 5 years into eight pieces of 0.625 year, and add up the proper time with the rate in the middle of each piece. (b) Compare the sums with four and with eight pieces with the integral, 4.398 years. By what factor does the error fall when the number of pieces doubles? (c) Both sums are above the integral. Use the shape of the curve in @fig:twn-proper-area to explain why.
:::

::: exercise exr:twn-two-legs {level=3 kind=derivation}
Two events $A$ and $B$ form a timelike pair. Use the frame in which $A$ is $(0, 0)$ and $B$ is $(0, T)$, with $x$ and $ct$ in one unit. A world line goes straight from $A$ to an event $P = (x, u)$ and straight on to $B$, with $|x| < u$ and $|x| < T - u$. (a) Show that its proper time is $\sqrt{u^2 - x^2} + \sqrt{(T - u)^2 - x^2}$, and that this is less than $T$ unless $x = 0$. (b) Show that a choice of $P$ makes the proper time as small as you like. (c) Why does no world line from $A$ to $B$ have a least proper time above zero?
:::

## The trip

::: exercise exr:twn-proxima {level=1 kind=context}
Proxima Centauri, the star nearest to the Sun, is 4.24 light years away. A twin flies there at $0.6c$ and back, and turns round at once. Take the star as at rest in the frame of the Earth. (a) How long does the trip take by the clocks of the Earth? (b) By the clock of the traveller? (c) By how much are the twins apart in age at the meeting?
:::

::: exercise exr:twn-one-year {level=2 kind=estimation}
A twin wants to fly to a star 4 light years away and back in one year of the twin's own clock. (a) At what speed must the trip go? (b) How long does the twin at home wait? (c) By how much does the speed fall short of $c$?
:::

::: exercise exr:twn-real-trip {level=2 kind=computation}
A ship flies to a star 4 light years away and back with four parts in which its speed changes at a steady rate in the frame of the Earth. Each part lasts 1.00 year of the Earth. The ship speeds up from rest to $0.8c$, cruises at $0.8c$, and slows to rest at the star. It then speeds up to $0.8c$ toward the Earth, cruises, and slows to rest at the Earth. (a) How far does the ship go in each part of changing speed, and how long does each cruise last? (b) Find the time of the whole trip at home. (c) Use @ex:twn-probe to find the time on the clock of the ship. (d) How much of the difference between the two clocks comes from the four parts of changing speed?
:::

## Why the twins differ

::: exercise exr:twn-jump-speeds {level=1 kind=computation}
A twin flies to a star 4 light years away and back. For trips at $0.6c$, $0.9c$ and $0.99c$, find (a) the slow readings of the clock at home that the traveller counts on the two legs, and (b) the jump at the turn. (c) Check that the two add up to the time at home in each case.
:::

::: exercise exr:twn-inbound-frame {level=2 kind=computation}
Work out the trip of @fig:twn-trip in the frame $S''$ of the inbound leg, which moves at $-0.8c$ in the frame of the Earth. (a) Find the events of the departure, the turn and the meeting in $S''$. (b) Find the velocity of the traveller in $S''$ on the outbound leg. (c) Find the readings of both clocks at the meeting.
:::

::: exercise exr:twn-circle {level=3 kind=derivation}
A traveller flies round a circle of radius $R$ at the constant speed $v$ in an inertial frame $S$, and comes back to a twin who rests at the start. (a) Show that one lap takes $2\pi R/v$ at home and $(2\pi R/v)\sqrt{1 - v^2/c^2}$ on the clock of the traveller. (b) Find both times for $R = 1$ light year and $v = 0.6c$. (c) At each moment the traveller finds the twin at home moving at $0.6c$, so the traveller expects the clock at home to run slow. Yet it reads more at the meeting. Which step in the traveller's argument fails?
:::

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

## The signals

::: exercise exr:twn-signals-slow {level=1 kind=computation}
The twins send each other a signal once a year by their own clocks. One flies at $0.6c$ to a star 3 light years away and back, and turns at once. (a) Find $\kappa$ of @eq:twn-signal-rate. (b) How many signals does each twin receive on each leg of the trip, and in all? (c) Check that the totals are the ages of the twins at the meeting.
:::

::: exercise exr:twn-signals-stop {level=3 kind=derivation}
The traveller of @ex:twn-signals flies at $0.8c$ to the star 4 light years away, rests there for 2 years and flies back at $0.8c$. Both twins send a signal at each birthday of their own clocks. (a) Find the ages of the twins at the meeting. (b) Count the signals that the traveller receives on the way out, during the rest and on the way back. (c) Count the signals that the twin at home receives, and say when the rate changes. (d) Explain why the rest adds 2 to the count of each twin.
:::

## Real clocks

::: exercise exr:twn-hk-data {level=2 kind=data}
*Data.* The data set `hafele-keating-1972` holds the times gained by the four flown clocks of 1971 [@hafele1972b]. To the east they are $-57$, $-74$, $-55$ and $-51$ ns, and to the west 277, 284, 266 and 266 ns. (a) Find the mean of each trip. (b) Subtract the predicted effect of gravity, 144 ns to the east and 179 ns to the west, to find the observed effect of speed. Compare it with the predicted $-184 \pm 18$ and $96 \pm 10$ ns. (c) Which clock lies farthest from the mean of its trip, and by how much?
:::

::: exercise exr:twn-sky-west {level=1 kind=computation}
A plane flies west along the equator at \qty{465.1}{m/s} over the ground, the speed at which the ground moves east in the frame of the centre of the Earth. Leave out gravity. (a) What is the speed of the plane in the frame of the centre? (b) One lap takes $2\pi R/v$, with $R = \qty{6378}{km}$. How much does the flown clock gain on the clock on the ground in one lap?
:::

::: exercise exr:twn-station {level=2 kind=estimation}
The International Space Station circles the Earth at about \qty{7.66}{km/s}, \qty{400}{km} up. Gravity makes its clocks gain $4.1 \times 10^{-11}$ of each second on the clocks on the ground (Chapter 12). Leave out the motion of the ground. (a) Find the loss of each second by the speed. (b) An astronaut stays on the station for six months, \qty{1.58e7}{s}. By how much is the astronaut younger than a twin on the ground at the return?
:::

::: exercise exr:twn-pilot {level=1 kind=context}
A pilot flies 900 hours a year for 30 years, at \qty{250}{m/s} and \qty{11}{km} up. The flights go east and west alike, so the terms that come from the turning of the Earth cancel on average. (a) Find the rate at which the pilot's clock falls behind by the speed, and the rate at which it runs ahead by the height. (b) After the 30 years, is the pilot older or younger than a twin who stayed on the ground, and by how much?
:::

## The lab

::: exercise exr:twn-lab-floor {level=1 kind=estimation}
You ride a bicycle round a flat loop at \qty{5.0}{m/s} for an hour and come home. Your twin spends the hour in a flat \qty{6.0}{m} above the street. (a) How much does your clock lose by your speed? (b) How much does the clock of your twin gain by its height, against a clock in the street? (c) Whose clock is ahead at the end, and by how much?
:::

::: exercise exr:twn-lab-noise {level=2 kind=estimation}
The speeds in the log of @lab:twn-trip scatter about the true speed $v_0$ by errors $e$ that are random from row to row, with a mean of zero and a spread $\sigma = \qty{0.3}{m/s}$. (a) Show that the mean of $v^2$ over many rows is $v_0^2 + \sigma^2$. (b) For a walk at \qty{1.4}{m/s}, by what fraction does the scatter raise the lag from the speed? (c) The heights scatter by \qty{5}{m} at random from row to row. Why does this matter less for the gain from the height than an error of \qty{5}{m} in the height of the door?
:::

---
title: "Clocks in orbit: the 38 µs a day"
---

The clocks of GPS fly \qty{20200}{km} above the ground. At that height gravity is $\qty{0.56}{m/s^2}$, a seventeenth of its value on the ground, so the rule $gh/c^2$ of @sec:eqv-clocks, with one value of $g$, does not hold. The clocks also move at \qty{3.9}{km/s}. This section extends the rule to large heights, adds the effect of speed, and finds the rate of a clock in any circular orbit. M1 gave the two rates without proof (M1, @sec:gps-clocks), and Chapter 6 used the net rate (@ex:twn-gps). Here both rates come from the earlier chapters.

## From a height to a potential

Over a large height, split the climb into thin layers. Over each layer $g$ is nearly constant, and @eq:eqv-clock-rate holds for it.

::: derivation der:eqv-potential (The rates of clocks at two distances from the Earth)
Let a clock be at the distance $r$ from the centre of the Earth, and another at $r + dr$. Gravity there is $g(r) = GM_E/r^2$, by Newton's law of gravitation. By @eq:eqv-clock-rate the upper clock runs fast by the fraction $g(r)\,dr/c^2$.

Now take a clock on the ground at $R$ and a clock at $r$. Put a chain of clocks between them, each a thin layer above the last. The rate of each clock is the rate of the clock below times $1 + g\,dr/c^2$. Each fraction is tiny, so to the first order the fractions add. The clock at $r$ runs fast against the clock at $R$ by

$$
\frac{1}{c^2}\int_R^r \frac{GM_E}{r'^2}\,dr' = \frac{GM_E}{c^2}\left( \frac{1}{R} - \frac{1}{r} \right) .
$$ {#eq:eqv-potential}
:::

The right side is the difference of the gravitational potential $-GM_E/r$ of M1 between the two places, divided by $c^2$. For a small height $h = r - R$ it is $GM_E h/(R^2c^2) = gh/c^2$, the rule of @sec:eqv-clocks. For a large height it is smaller, because gravity weakens as the clock climbs. Far from the Earth the gain stops growing. A clock at rest at a great distance runs fast against the ground by $GM_E/(Rc^2) = 7.0 \times 10^{-10}$, which is \qty{60}{\micro s} a day.

## Speed and height together

A satellite on a circle of radius $r$ moves at the speed $v$ with $v^2 = GM_E/r$, by M1. Take the frame of the centre of the Earth, with axes that do not turn with it, as in @sec:twn-clocks-flown. In it the clock of the satellite runs slow by $v^2/2c^2 = GM_E/(2rc^2)$, by @eq:pst-gamma-small. Leave out for now the turning of the Earth, so that the clock on the ground is at rest in this frame. The two effects then add, and the clock of the satellite runs fast against the ground by the fraction

$$
\frac{GM_E}{c^2}\left( \frac{1}{R} - \frac{1}{r} \right) - \frac{GM_E}{2rc^2} = \frac{GM_E}{c^2}\left( \frac{1}{R} - \frac{3}{2r} \right) .
$$ {#eq:eqv-orbit}

The two terms work against each other. In a low orbit the speed wins, and the clock of the satellite loses. In a high orbit the height wins, and it gains. They cancel at $r = 3R/2$, about \qty{3200}{km} above the ground. @fig:eqv-orbit shows the two effects and their sum against the height of the orbit.

::: figure fig:eqv-orbit {fig=r1-12-orbit width=1 interactive=eqv-orbit}
The daily gain of a clock in a circular orbit over a clock on the ground, in microseconds a day, against the height of the orbit above the ground in thousands of kilometres. The Earth is a sphere of radius \qty{6371}{km} that does not turn. The upper curve is the gain from the height, which rises toward \qty{60}{\micro s} a day far away. The lower curve is the loss from the speed. The accent curve is their sum. It crosses zero at the height \qty{3186}{km}, with the space station below and the satellites of GPS and the geostationary satellites above.
:::

::: example ex:eqv-gps-sum (The 38 µs a day of GPS)
*Problem.* A satellite of GPS circles at $r = \qty{26562}{km}$ from the centre of the Earth. Take $GM_E = \qty{3.986e14}{m^3/s^2}$, $R = \qty{6371}{km}$, and a day of \qty{86400}{s}, and leave out the turning of the Earth. (a) How much does its clock gain in a day by its height? (b) How much does it lose by its speed? (c) Find the net gain, and the distance that light covers in that time. (d) What gain from the height would the rule $gh/c^2$ give, with $g$ of the ground?

*Solution.* The length $GM_E/c^2 = 3.986 \times 10^{14}/(8.988 \times 10^{16}) = \qty{4.435e-3}{m}$ appears in each term.

(a) By @eq:eqv-potential the fraction is

$$
4.435 \times 10^{-3} \left( \frac{1}{6.371 \times 10^6} - \frac{1}{2.6562 \times 10^7} \right) = 4.435 \times 10^{-3} \times 1.1931 \times 10^{-7} = 5.292 \times 10^{-10} .
$$

In a day that is $5.292 \times 10^{-10} \times 86\,400 = \qty{45.7}{\micro s}$, gained.

(b) The fraction is $GM_E/(2rc^2) = 4.435 \times 10^{-3}/(2 \times 2.6562 \times 10^7) = 8.35 \times 10^{-11}$. In a day that is \qty{7.2}{\micro s}, lost. The speed is $\sqrt{GM_E/r} = \qty{3874}{m/s}$, the speed of @ex:twn-gps.

(c) The net gain is $45.7 - 7.2 = \qty{38.5}{\micro s}$ a day. Light covers $3.85 \times 10^{-5} \times 2.998 \times 10^8 = \qty{11.5}{km}$ in that time.

(d) On the ground $g = GM_E/R^2 = \qty{9.82}{m/s^2}$, and the height is $r - R = \qty{20191}{km}$. The rule gives $9.82 \times 2.0191 \times 10^7/(8.988 \times 10^{16}) = 2.21 \times 10^{-9}$, which is \qty{191}{\micro s} a day, four times too much.

*Check.* By @eq:eqv-orbit the net fraction is $4.435 \times 10^{-3} \times (1/(6.371 \times 10^6) - 1.5/(2.6562 \times 10^7)) = 4.457 \times 10^{-10}$, which is \qty{38.5}{\micro s} a day, as in (c).
:::

The number \qty{38.5}{\micro s} matches M1 (@ex:gps-clocks), which took the two rates as given. A receiver that used clocks off by this much would place itself kilometres away from the truth within a day.

## The ground and the orbit in detail

Two effects were left out. First, the Earth turns, and a clock on the ground at the equator moves at \qty{465}{m/s} in the frame of the centre. The Earth also bulges at the equator, so a clock at sea level there is \qty{21}{km} farther from the centre than a clock at a pole. The speed slows the clock at the equator, and its greater height speeds it up. The two effects balance: all clocks at sea level keep the same rate, at every latitude [@ashby2003]. The surface of the sea is a surface of constant potential in the frame that turns with the Earth, where the potential includes the centrifugal term of M1.

So the rate of the ground must come from the potential of the sea. By it, the clocks at sea level run slow by $6.9693 \times 10^{-10}$ against a clock at rest far away [@ashby2003]. A sphere that does not turn gives $GM_E/(Rc^2) = 6.9613 \times 10^{-10}$. With it the net gain is $4.4647 \times 10^{-10}$, which is \qty{38.6}{\micro s} a day, the number of @ex:twn-gps. The clocks of GPS are set before the launch to run slow by this fraction, at \qty{10.22999999543}{MHz} in place of \qty{10.23}{MHz}.

Second, the orbits are not exact circles. An orbit with the eccentricity $e$ takes its satellite nearer to the Earth and farther away in turn, and the satellite moves faster when it is nearer. Both effects make its clock gain and lose in turn along the orbit. For $e = 0.01$ the clock runs ahead and behind by up to \qty{23}{ns}, which is \qty{6.9}{m} of distance [@ashby2003]. The system does not change the clocks for this. Each receiver computes the term from the orbit and corrects it.

::: check chk:eqv-gps
1. A clock is carried to the top of Mount Everest, \qty{8.8}{km} up. By how much does it gain on a clock at sea level in a day?
2. The satellites of Galileo circle at \qty{29600}{km} from the centre. Find the net gain of their clocks in a day, with the data of @ex:eqv-gps-sum.
3. Show from @eq:eqv-orbit that the clock of a satellite that grazes the ground, at $r = R$, loses \qty{30}{\micro s} a day.
4. Why does the rule $gh/c^2$ work for the tower of @sec:eqv-clocks and fail for GPS?
:::

---
title: Clocks in a rocket and on a tower
---

Put two equal clocks in a rocket with the proper acceleration $g$, one on the floor and one at the height $h$ above it. Each clock keeps its own time. Yet the clocks do not agree. This section finds by how much, first in the rocket with special relativity, and then on a tower by the equivalence principle. It ends with the tower on which Pound and Rebka measured the effect in 1960.

## Signals up and down a rocket {#sec:eqv-rocket-signals}

Let the floor clock send a flash at each tick, and let the top clock count the flashes. The rocket is far from all masses. Treat the rocket as a rigid box of height $h$, and keep only the first order in the small number $gh/c^2$.

::: derivation der:eqv-rocket-shift (The shift of frequency up and down a rocket)
Take the inertial frame $S$ in which the rocket is at rest at the moment a crest of light leaves the floor. In $S$ the crest has the frequency $f_0$ of the floor clock. It reaches the top after the time $h/c$, to the first order. The top moves by $\tfrac{1}{2}g(h/c)^2$ in that time, which changes the time only at the second order.

During the time $h/c$ the rocket gains the speed $v = gh/c$ in $S$. So the top receives the crest while it moves away from the place where the crest was sent. For a receiver that moves away at $v$, @eq:dop-series with $\beta = -v/c$ gives the factor $1 - v/c$ to the first order. The top clock measures

$$
f_\text{top} = f_0 \left( 1 - \frac{v}{c} \right) = f_0 \left( 1 - \frac{gh}{c^2} \right) .
$$

The next crest leaves a little later. Take the inertial frame in which the rocket is at rest at that moment. The rocket has the same proper acceleration, so the same steps give the same factor. Every crest arrives at the top with the frequency $f_0(1 - gh/c^2)$.

For a crest sent down from the top at $f_0$, the floor moves toward the place where the crest was sent, at $gh/c$ when the crest arrives. The factor is $1 + v/c$, and

$$
f_\text{floor} = f_0 \left( 1 + \frac{gh}{c^2} \right) .
$$ {#eq:eqv-rocket-shift}
:::

Light sent up the rocket arrives with a lower frequency, and light sent down arrives with a higher one. The shift does not come from a motion of the top clock in the rocket. In the frame of the rocket both clocks are at rest, and the distance between them does not change. It comes from the acceleration of the rocket during the flight of the light.

## The clocks disagree

Let the floor clock send a flash once a second of its own time. By @eq:eqv-rocket-shift the top clock counts $1 + gh/c^2$ of its seconds between two flashes. Nothing changes from one flash to the next, so no flashes pile up on the way. The time of flight is the same for each flash. So when the floor clock has sent \num{1000000} flashes, the top clock has counted $1\,000\,000\,(1 + gh/c^2)$ seconds between the first arrival and the last.

The two clocks can also compare by flashes sent down. Then the floor clock counts $1 - gh/c^2$ of its seconds between two flashes from the top, and draws the same conclusion. The clock at the top runs fast. In a time $\tau_0$ of the floor clock, the top clock counts

$$
\tau_h = \tau_0 \left( 1 + \frac{gh}{c^2} \right) .
$$ {#eq:eqv-clock-rate}

Both clocks agree on the result. That is unlike the time dilation of two clocks in uniform motion, where each clock finds that the other runs slow (@sec:tdl-time-dilation). The two ends of the rocket are not equal: the top is ahead in the direction of the acceleration, and the floor is behind. @fig:eqv-rocket-clocks shows the world lines of the two ends and the flashes between them.

::: figure fig:eqv-rocket-clocks {fig=r1-12-rocket-clocks width=1}
The world lines of the floor and the top of a rocket that keeps its length, in an inertial frame, with $x$ and $ct$ in units of $c^2/g$ for the floor. The rocket starts from rest at the time zero. The height is drawn as half of $c^2/g$, far larger than in any real rocket, so that the effect shows. Dots on each world line mark equal times of its own clock. The floor clock sends a flash (dashed) at each of its marks. The flashes reach the top at intervals of its clock longer than one mark of the floor clock.
:::

The figure draws a rocket whose height stays the same by the rulers of the rocket. Such a rocket cannot have the same proper acceleration at both ends. Each point at the distance $X$ from the event of @sec:eqv-acceleration has the proper acceleration $c^2/X$, so the top accelerates less than the floor. The rate of each clock is in proportion to $X$. With $g$ the proper acceleration of the floor, the top runs fast by the factor $1 + gh/c^2$, with no terms of higher order. @exr:eqv-long-rocket shows it.

## Gravity and clocks

Now stand the two clocks on the Earth, one on the floor and one at the height $h$ above it. Gravity is $g$, and $h$ is small enough for $g$ to be the same at both clocks. By the equivalence principle of @sec:eqv-principle, the room is a rocket with the proper acceleration $g$. So light that climbs the height $h$ arrives with the frequency lowered by the fraction

$$
\frac{\Delta f}{f} = -\frac{gh}{c^2} ,
$$ {#eq:eqv-shift}

and light that falls the height $h$ arrives with a higher frequency. The change of frequency of light that climbs in a field of gravity is the **gravitational redshift**. The same equation gives @eq:eqv-clock-rate for the clocks. A clock lower in a field of gravity runs slow against a clock higher up, by $gh/c^2$. This is **gravitational time dilation**. Unlike the time dilation of Chapter 3, it does not depend on a speed, and both clocks agree on it.

The words "runs slow" need care. Each clock keeps its own time correctly, and an atom at the floor ticks in the same way as an atom at the top. Only the comparison between clocks at different heights shows the difference. On the Earth it is $gh/c^2 = 1.09 \times 10^{-16}$ for each metre of height. In 2010 Chou and colleagues raised one of two clocks of aluminium ions by \qty{33}{cm}. The raised clock ran fast by $(4.1 \pm 1.6) \times 10^{-17}$, against the predicted $3.6 \times 10^{-17}$ [@chou2010].

The shift of light also follows from energy. Drop a body of mass $m$ from the height $h$. At the floor it has the energy $mc^2 + mgh$. Turn all of it into light, by @sec:emc-energy, and send the light up. If the light reached the top with all its energy, it could make a body of mass $m(1 + gh/c^2)$ there. Each round would gain the energy $mgh$ from nothing. So the light must lose the fraction $gh/c^2$ of its energy on the way up. The energy of a photon is Planck's constant times its frequency, so its frequency drops by the same fraction, as @eq:eqv-shift says. Light behaves as if it had the mass $E/c^2$ and climbed against its weight.

## The tower of Pound and Rebka

In 1960 Robert Pound and Glen Rebka sent gamma rays up and down a tower \qty{22.5}{m} tall, at Harvard (@fig:eqv-tower) [@pound1960]. The shift that they looked for is $gh/c^2 = 2.5 \times 10^{-15}$. No light of the time had so sharp a frequency. They used gamma rays of \qty{14.4}{keV} from nuclei of iron 57. In a crystal a part of these rays are sent and absorbed without recoil, by the effect that Rudolf Mössbauer found in 1958. The line of these rays has the width of only $3.2 \times 10^{-13}$ of their frequency.

::: figure fig:eqv-tower {fig=r1-12-tower width=1 interactive=eqv-tower}
The test of Pound and Rebka, drawn not to scale. (a) The tower, \qty{22.5}{m} tall. A source of gamma rays of \qty{14.4}{keV} at the bottom rides on the cone of a loudspeaker, which moves it slowly up and down. An absorber of iron 57 at the top lets through fewer rays when their frequency matches its own, and a counter above it counts the rays that pass. (b) The fraction of the rays that pass, against the speed of the source, near the bottom of the absorption line. Without gravity the dip would be centred at zero speed. Gravity lowers the frequency of the rays that climb, and the dip moves to the speed $gh/c$ toward the absorber, which is \qty{0.74}{\micro m/s} for this tower. The shift in (b) is drawn far too large: the true dip moves by only about $1/130$ of the width of the line.
:::

An absorber of the same iron at the other end of the tower absorbs the rays strongly only if their frequency matches its line. The shift of gravity moves the frequency by about $1/130$ of the width of the line. To measure it, Pound and Rebka moved the source with the cone of a loudspeaker. A speed $v$ toward the absorber raises the frequency by $v/c$, by @eq:dop-series. The speed that undoes the shift of gravity is the speed at which the absorber takes the most rays (@fig:eqv-tower). They also put the source at the top and the absorber at the bottom, and took the difference of the two runs, which is twice the shift.

::: example ex:eqv-tower (The shift over the 22.5 m of the tower)
*Problem.* Gamma rays of \qty{14.4}{keV} climb the \qty{22.5}{m} of the tower. (a) Find the fractional shift of their frequency. (b) By how much does the energy of each ray change? (c) At what speed must the source move, and in which direction, to undo the shift? (d) What difference do the runs up and down give?

*Solution.* (a) By @eq:eqv-shift,

$$
\frac{\Delta f}{f} = -\frac{gh}{c^2} = -\frac{9.81 \times 22.5}{8.988 \times 10^{16}} = -2.46 \times 10^{-15} .
$$

(b) The energy changes by the same fraction, $14.4 \times 10^3 \times 2.46 \times 10^{-15} = \qty{3.5e-11}{eV}$, lost on the way up.

(c) The source must raise the frequency by the fraction $2.46 \times 10^{-15}$. By @eq:dop-series it must move toward the absorber, up, at $v = 2.46 \times 10^{-15} \times 2.998 \times 10^8 = \qty{7.4e-7}{m/s}$, or \qty{0.74}{\micro m/s}.

(d) Rays that fall gain $2.46 \times 10^{-15}$, and rays that climb lose as much. The difference of the two runs is $4.9 \times 10^{-15}$.

*Check.* The speed of (c) is $gh/c = 9.81 \times 22.5/(2.998 \times 10^8) = \qty{7.4e-7}{m/s}$. It is the speed that a body gains by falling freely for the time $h/c = \qty{75}{ns}$ that the rays take to climb the tower. The light climbs while the falling frame of @sec:eqv-principle gains that speed on the tower.
:::

The result agreed with $2gh/c^2$ to about 10 per cent. Pound and Snider repeated the test in 1964 and brought the agreement to about 1 per cent [@pound1964]. Light does lose frequency as it climbs, by the amount that a rocket with the proper acceleration $g$ predicts.

::: check chk:eqv-clocks
1. In a rocket with the proper acceleration $g$, a laser at the top sends light of \qty{4.74e14}{Hz} down to the floor, \qty{30}{m} below. What frequency does the floor receive?
2. Your head is about \qty{1.7}{m} above your feet. By how much does a clock at your head gain on a clock at your feet in 80 years?
3. A clock at the floor of a room is taken to the top of a building \qty{300}{m} tall for 10 days and brought back. By how much does it gain on a clock that stayed?
4. In the test of Pound and Rebka, why did the source move toward the absorber, rather than away, when the rays climbed?
:::

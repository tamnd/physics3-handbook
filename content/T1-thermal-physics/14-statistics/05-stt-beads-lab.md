---
title: "Lab: beads on a shaken tray"
---

You cannot film the molecules of the air, but you can film beads. On a shaken tray they run about, hit one another and share out their energy by chance. A phone that looks down on them records where each one goes. How are their speeds spread? @fig:stt-lab-setup shows the kit.

::: figure fig:stt-lab-setup {fig=t1-14-lab-setup width=1}
The kit of @lab:stt-beads, not to scale. (a) Two strips of wood lie across two stacks of books. They carry a phone that looks down on a tray with beads. (b) Two frames of the film, laid on each other. Each arrow joins the two places of one bead, and its length gives the speed.
:::

Beads on a tray move in a plane, and this changes the law. A velocity now has two components, not three.

::: derivation der:stt-lab-plane (The spread of the speeds in a plane)
In the plane of $v_x$ and $v_y$ the points of the velocities have a density that falls off as $e^{-v^2/v_\mathrm{p}^2}$, as in @der:stt-maxwell-boltzmann. But the speeds between $v$ and $v + \mathrm{d}v$ now fill a thin ring, not a shell. Its area is $2\pi v\,\mathrm{d}v$, with one factor of $v$ in place of two. The areas add up to 1 for
$$ f(v) = \frac{2v}{v_\mathrm{p}^2}\,e^{-v^2/v_\mathrm{p}^2} . $$ {#eq:stt-lab-plane}
The fraction that is faster than $v$ is the integral from $v$ on, $e^{-v^2/v_\mathrm{p}^2}$. The mean of $v^2$ is $v_\mathrm{p}^2$, so $v_\mathrm{rms} = v_\mathrm{p}$. The mean speed is $\bar{v} = \tfrac12\sqrt\pi\,v_\mathrm{p}$. Together,
$$ \frac{v_\mathrm{rms}}{\bar{v}} = \frac{2}{\sqrt\pi} = 1.128 . $$ {#eq:stt-lab-ratio}
:::

::: lean der:stt-lab-plane
Lean checks the integrals of this derivation for $v_\mathrm{p} > 0$. The density @eq:stt-lab-plane adds up to 1. The fraction faster than $v$ is $e^{-v^2/v_\mathrm{p}^2}$, and the ratio of the two speeds is $2/\sqrt\pi$. That the beads follow this law is an assumption, which the lab tests.
:::

This ratio is a quick test. It does not depend on how hard you shake. If all beads had one speed, it would be 1. For a gas in space it is $1.225/1.128 = 1.085$.

::: simulation sim:stt-gasbox (From one speed to a spread, in a plane) {sim=gasbox}
Does a real run of hits lead to @eq:stt-lab-plane? The program `sims/T1/gasbox` of Chapter 2 (@sim:gas-gasbox) starts 400 hard discs with one speed and follows every hit. No hit is picked by lot, unlike in @fig:stt-hits. The ratio $\overline{v^4}/(\overline{v^2})^2$ shows how far the speeds have spread. It is 1 at the start, and the law of the plane gives 2. After 2.2 hits for each disc it is 1.46, and after about nine hits it reaches 2. From then on it wanders about this value, because 400 discs are few. The program also collects 20 000 speeds from 50 pictures of the box and sorts them into 20 bars. A test of the bars against the law gives $\chi^2 = 10.9$ (F2). Chance would give about 19, so the speeds agree with the law. The number of discs is the flag `-n`, and `-seed` picks other directions at the start.
:::

::: lab lab:stt-beads (The speeds of shaken beads) {kind=home kit=phone}
*Goal.* Measure the speeds of 240 beads on a shaken tray. Compare their spread with @eq:stt-lab-plane, and the ratio of their root-mean-square speed to their mean speed with 1.128.

*Kit.* Take a flat tray with a rim, about \qty{30}{cm} by \qty{20}{cm}, and 30 round plastic beads of one size, about \qty{6}{mm} across. Beads of two or three colours are best, for then you can tell neighbours apart. You also need a phone, two stacks of books, two strips of wood about \qty{60}{cm} long, a ruler and tape. The free program Tracker runs on a computer and reads places from a film.

*Steps.*

1. Lay the tray on a smooth table and tape the ruler to its rim. Lay the two strips side by side across the books, about \qty{40}{cm} above the tray, with a gap between them. Tape the phone on top, so that its camera looks straight down through the gap.
2. Put the beads in. Shake the tray by hand over a few centimetres, about three times in a second, and change the direction all the time. Go on until the beads run all over the tray.
3. Start the film at 30 frames in a second, with good light. Shake for ten seconds, then hold the tray still at once. Use only the frames of the first half second after that.
4. Repeat step 3 until you have eight good films.
5. Open each film in Tracker. Set the scale with the ruler. Pick two frames that are two steps apart, \qty{0.0667}{s}. Mark each bead in both frames.
6. For each bead, divide the distance between its two places by \qty{0.0667}{s}. Leave out a bead that hits another one or the rim between the two frames.
7. Sort the 240 speeds into steps of \qty{4}{cm/s}, and count them.

::: safety
Beads on the floor are as slippery as ice. Pick up every one that jumps off the tray. Keep them away from small children, who may swallow them. Shake on a table with nothing breakable near it.
:::
:::

## The analysis

*Simulated readings.* The counts of @tbl:stt-lab are simulated readings, not a measurement. A computer drew 240 velocities from @eq:stt-lab-plane with a root-mean-square speed of \qty{12}{cm/s}. Each place was then given a random error of \qty{0.05}{cm} along each axis, as from a reading by eye.

| speed (cm/s) | beads | law of the plane | law of a gas |
| --- | --- | --- | --- |
| 0 to 4 | 21 | 26 | 12 |
| 4 to 8 | 71 | 63 | 59 |
| 8 to 12 | 63 | 67 | 81 |
| 12 to 16 | 45 | 47 | 57 |
| 16 to 20 | 30 | 24 | 24 |
| 20 to 24 | 6 | 9 | 6 |
| 24 to 28 | 3 | 3 | 1 |
| 28 to 32 | 1 | 1 | 0 |

: The speeds of 240 beads. The last two columns are what @eq:stt-lab-plane and @eq:stt-maxwell-boltzmann predict for the same root-mean-square speed. Simulated readings. {#tbl:stt-lab}

*The ratio.* The mean of the 240 speeds is \qty{10.37}{cm/s}, and their root-mean-square speed is \qty{11.70}{cm/s}. The ratio is 1.128, as @eq:stt-lab-ratio says. The value 1.085 of a gas is far off.

*The bars.* Put $v_\mathrm{p} = \qty{11.7}{cm/s}$ into the law of the plane. Between $v_1$ and $v_2$ it expects $240\,(e^{-v_1^2/v_\mathrm{p}^2} - e^{-v_2^2/v_\mathrm{p}^2})$ beads. @fig:stt-lab-readings compares this with the counts. The bars follow the law of the plane. Below \qty{4}{cm/s} there are 21 beads, while the law of a gas has room for 12 only. A ring has more room for slow beads than a shell.

::: figure fig:stt-lab-readings {fig=t1-14-lab-readings width=0.9}
Simulated readings of @lab:stt-beads. The bars count the 240 beads in steps of \qty{4}{cm/s}. The solid curve is @eq:stt-lab-plane and the dashed one is the law of a gas, both with the root-mean-square speed of the readings.
:::

*The errors.* A bar with $n$ beads scatters by about $\sqrt n$. For the second bar this is 8, so 71 against 63 is no surprise. The ratio scatters by 0.011 from one set of 240 beads to the next. The gap between 1.128 and 1.085 is four times as large, so 240 beads are enough to tell a plane from space. The errors of the places make slow beads look faster, by up to \qty{1}{cm/s}, and they matter least for fast beads. A longer time between the frames would lower them, but more beads would then hit something.

*What the tray is not.* The beads are not a gas in equilibrium. They lose energy in each hit and by rolling, and only your hand gives it back. A bead near the rim gets more of it than one in the middle. So real beads may well miss the law of the plane, with too many slow ones and a longer tail of fast ones. If your ratio comes out above 1.15, that is a result and not a mistake.

::: check chk:stt-beads-lab
1. How many of the 240 beads does the law of the plane expect above \qty{20}{cm/s}? How many were counted?
2. A bead moves \qty{0.90}{cm} between the two frames. How fast is it?
3. You shake twice as hard, and all the speeds double. What happens to the ratio of @eq:stt-lab-ratio?
4. Why must the frames come from the first half second after the tray stops?
:::

---
title: "Lab: the budget of a phone pendulum"
---

This lab builds the first full budget of the book. Your phone swings on a thread and times itself, and you measure every input of @eq:bdg-pendulum-model and fill the table of @sec:bdg-evaluating with your own numbers. The result is $g$ with its combined standard uncertainty, and a list of what limits it (@fig:bdg-lab-setup).

::: figure fig:bdg-lab-setup {fig=f2-05-lab-setup width=1}
The set-up of the lab. (a) A heavy book holds the thread against the sharp edge of a shelf. The phone in its zip bag hangs below on the thread and swings in a plane, and a tape measures $\ell$ from the edge to the top of the bag. (b) The phone in its bag lies on a round pencil, with a strip of tape marking the line of balance, and a tape measures $d$ from the top of the bag to that line.
:::

::: lab lab:bdg-phone-pendulum (The budget of a phone pendulum) {kind=home kit=phone}
*Goal.* Measure $g$ with a phone pendulum, find the contribution of each input by changing one input at a time, and name the dominant input.

*Kit.* A phone with an app that records the gyroscope with timestamps, such as phyphox [@staacks2018]. A zip bag. Thin strong thread, about 1 m. A steel tape of class II. A round pencil and a strip of tape. A heavy book and a shelf or a table with a sharp edge. A computer with a spreadsheet or a short program.

*Steps.*

1. Put the phone in the bag and squeeze out the air. Tie or tape the thread to the middle of the top edge of the bag, so that the phone hangs with its long side vertical.
2. Lay the bag flat on the pencil, with the pencil across the long side of the phone, and roll it until the phone balances. Mark the line of balance with the strip of tape. Read $d$ from the top of the bag to the line, and judge how far the line could move with the phone still balanced.
3. Hold the thread under the book at the edge of the shelf, so that the phone hangs about 0.7 m below. With the phone hanging still, read $\ell$ from the edge to the top of the bag, at each end to the nearest millimetre.
4. Measure the long and the short side of the phone, $a$ and $b$.
5. Start the gyroscope recording. Pull the phone aside by about 10 cm, release it from rest, and let it swing in a plane for at least 25 periods. Stop the swing. Repeat to make five runs.
6. For each run, find the times of the peaks of the angular velocity about the axis of the swing, and the period from the first peak to the twenty-first, divided by 20. Read the peak angular velocity at the start and at the end of the twenty periods.
7. Find $\bar{T}$, $s$ and $s(\bar{T})$. Find $\theta_0$ from $\omega_\mathrm{max} = 2\pi\theta_0/T$ and $u(\theta_0)$ from the decay, as in @sec:bdg-evaluating.
8. Fill the budget table. Compute $g$ with all the estimates, then step each input by $+u(x_i)$ and by $-u(x_i)$, and find $u_\mathrm{c}(g)$ by @eq:bdg-rss and the share of each input.

::: safety
Hang the phone low over a bed or a cushion, and keep the swing small, so that a slipping knot does not throw the phone across the room. Keep the book well back on the shelf, so that it cannot fall.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for a phone of 160 mm by 75 mm with $r_\mathrm{g}^2 = \qty{0.00245}{m^2}$, which hangs with $\ell = \qty{704.0}{mm}$ and $d = \qty{96.0}{mm}$ in a place with $g = \qty{9.8100}{m/s^2}$. The simulation took the air to act with 1.4 times the buoyancy, the clock to run 30 ppm fast, and the swing to decay from 0.13 rad to 0.11 rad. Each period carries the error of finding its peaks at 100 Hz.

The five runs gave the periods 1.80000 s, 1.80042 s, 1.80007 s, 1.80008 s and 1.80056 s, and @fig:bdg-lab-results (b) plots them. Their mean is 1.800226 s, with $s = \qty{0.248}{ms}$ and $s(\bar{T}) = \qty{0.1109}{ms}$, $\nu = 4$. With the clock, $u(T) = \qty{0.1225}{ms}$ as in @sec:bdg-evaluating. The pencil gave $d = \qty{96.0}{mm}$ with $u(d) = \qty{1.258}{mm}$ (@sec:bdg-dominant). The other inputs are those of @sec:bdg-evaluating. The full budget:

| Input | Estimate $x_i$ | $u(x_i)$ | Type | $\nu$ | $u_i(g)$ (m/s²) | Share |
| --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | 704.0 mm | 0.500 mm | B | large | +0.006081 | 10.6 % |
| $d$ | 96.0 mm | 1.258 mm | B | large | +0.015303 | 67.3 % |
| $T$ | 1.800226 s | 0.1225 ms | A and B | 4 for the scatter | −0.001334 | 0.5 % |
| $\theta_0$ | 0.120 rad | 0.0058 rad | B | large | +0.001738 | 0.9 % |
| $r_\mathrm{g}^2$ | 0.002602 m² | 0.00052 m² | B | about 8 | +0.007943 | 18.1 % |
| $C_\mathrm{b}$ | 1.000606 | 0.000303 | B | about 8 | +0.002970 | 2.5 % |

With all six estimates, $g = \qty{9.8085}{m/s^2}$. The root sum of squares of the last column but one is $u_\mathrm{c}(g) = \qty{0.0187}{m/s^2}$, a relative standard uncertainty of $1.9 \times 10^{-3}$. The result is
$$ g = \qty{9.8085}{m/s^2} , \qquad u_\mathrm{c}(g) = \qty{0.0187}{m/s^2} , $$
or $g$ = 9.808(19) m/s². The steps down gave the same changes to within 5 percent, so the model is close to linear (@sec:bdg-combining).

::: figure fig:bdg-lab-results {fig=f2-05-lab-results width=1}
The simulated readings of the lab. (a) The first 6 s of the angular velocity of run 1, a sine wave of amplitude near 0.45 rad/s sampled at 100 Hz, with its peaks marked. (b) The periods of the five runs, each from twenty periods, with the mean 1.800226 s as a line and the band $\pm s(\bar{T})$ shaded. (c) The budget as bars of the contributions to $g$, with the share of each, and $u_\mathrm{c} = \qty{0.0187}{m/s^2}$.
:::

## What the budget says

The simulation knows the true value, 9.8100 m/s². The result lies 0.0015 m/s² from it, 0.08 of $u_\mathrm{c}$. A real phone gives no true value to compare, and Chapter 13 compares yours with a model of the gravity of the Earth. The corrections matter: without them, $4\pi^2 L/T^2$ gives 9.7453 m/s², which is 3.4 times $u_\mathrm{c}$ below the corrected value.

The result misses the target of 1 part in 1000 by a factor of two. The budget says why and what to do. The centre of mass still holds two thirds of the variance, and the radius of gyration most of the rest (@sec:bdg-dominant). A better timing would gain nothing: the period holds half a percent.

The budget assumed that all six inputs are independent. One assumption is open to doubt. $\ell$ and $d$ were read on the same tape, so they share any error of its class. If that error were fully shared, $u(L)$ would grow from 1.354 mm to 1.414 mm, and $u_\mathrm{c}(g)$ by about 3.5 percent. Chapter 7 checks this with a covariance. The judgements on $r_\mathrm{g}^2$ and $C_\mathrm{b}$ are the other weak points, and Chapter 12 returns to both.

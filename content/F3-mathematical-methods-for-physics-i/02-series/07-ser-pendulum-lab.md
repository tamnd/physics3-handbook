---
title: "Lab: the period of a large swing"
---

@sec:ser-pendulum predicts how the period of a pendulum grows with its amplitude: by 0.19 percent at $10^\circ$, 7.3 percent at $60^\circ$ and more beyond. This lab tests the prediction with a nut on a thread and the slow-motion video of a phone. It also tests the series against the exact period: at small amplitudes the first correction is enough, and at large amplitudes it is not. And it gives $g$, from the periods at the small amplitudes, corrected for the amplitude. @fig:ser-lab-setup shows the set-up.

::: figure fig:ser-lab-setup {fig=f3-02-lab-setup width=1}
The set-up. A thread hangs from a fixed point, held between two coins or in a clothes peg on the edge of a shelf, with a heavy nut at its end. A protractor fixed behind the pivot measures the release angle $\theta_0$. The length $L$ is measured from the pivot to the centre of the nut. A phone on a stand films the lowest point of the swing in slow motion.
:::

::: lab lab:ser-big-swing (A big swing) {kind=home kit=phone}
*Goal.* Measure the period of a pendulum at five amplitudes from $10^\circ$ to $80^\circ$, each to about 0.1 percent. Compare the periods with the series @eq:ser-period-series and with the exact period, and find $g$ from the small amplitudes.

*Kit.* A heavy nut or a fishing weight of 20 to \qty{50}{g}. Strong thread or fishing line that does not stretch, about \qty{1}{m}. Two coins and tape, or a clothes peg, to make a fixed pivot. A protractor, a tape measure, and a phone that films in slow motion at 240 frames per second, on a stand or leaned against a book. A phone without slow motion can use the acoustic stopwatch of phyphox [@staacks2018] instead. Tap a pencil on the table as the nut passes the lowest point, once to start and once to stop. Your reaction then limits the time to about \qty{0.05}{s}, so time ten periods instead of three.

*Steps.*

1. Fix the thread at the pivot, so that it bends at one point and does not slide (@fig:ser-lab-setup). Tie the nut at the end. Measure $L$ from the pivot to the centre of the nut, to \qty{2}{mm}. Aim for $L$ near \qty{0.9}{m}.
2. Fix the protractor behind the pivot, with its zero on the thread at rest.
3. Put the phone about \qty{1}{m} in front of the lowest point, so that the nut crosses the middle of the picture.
4. Start the slow-motion video. Hold the nut with the thread straight at $10^\circ$, and let it go without a push. Let it swing for at least four periods, then stop the video.
5. Repeat step 4 five times at each amplitude: $10^\circ$, $20^\circ$, $40^\circ$, $60^\circ$ and $80^\circ$.
6. In each video, step frame by frame. Note the frame at which the nut passes the lowest point, moving to the right, on the first swing. Then note the same frame three periods later. The time for three periods is the number of frames between them divided by 240.
7. For each amplitude, compute the mean of the five times, the period $T$ as the mean divided by 3, and the standard uncertainty of $T$ as the standard deviation of the times divided by $3\sqrt{5}$.

Only three periods are timed, because air drag makes the amplitude fall. The period belongs to an amplitude a little below the release angle, and the longer the run, the larger the fall. Time the passes through the lowest point, not the turning points: the nut moves fastest there, so the frame is sharp.

::: safety
At $80^\circ$ the nut passes the lowest point at almost \qty{4}{m/s}. Clear the space of the swing, and keep faces, windows, screens and glass out of its plane. Check the knot and the pivot before each large swing. Release the nut, do not throw it, and stand to the side of its path.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed from the exact period, @eq:ser-period-agm, for $L = \qty{0.900}{m}$ and $g = \const{g}$. Each time of three periods has a random error of \qty{0.010}{s} and is rounded to the frame of a video at 240 frames per second. Make your own runs and use your own numbers.

| $\theta_0$ | five times of three periods (s) | $T$ (s) |
| --- | --- | --- |
| $10^\circ$ | 5.721, 5.733, 5.733, 5.717, 5.717 | $1.9081 \pm 0.0012$ |
| $20^\circ$ | 5.746, 5.758, 5.754, 5.763, 5.733 | $1.9169 \pm 0.0017$ |
| $40^\circ$ | 5.904, 5.888, 5.896, 5.888, 5.883 | $1.9639 \pm 0.0012$ |
| $60^\circ$ | 6.133, 6.138, 6.125, 6.125, 6.133 | $2.0436 \pm 0.0008$ |
| $80^\circ$ | 6.487, 6.479, 6.500, 6.487, 6.475 | $2.1619 \pm 0.0014$ |

The uncertainties are 0.04 to 0.09 percent of the period, smaller than the effect at every amplitude. Even at $10^\circ$ the period is longer than $T_0$ by 0.19 percent, three times the standard uncertainty.

*The small-swing period.* The series says that at small amplitudes $T = T_0 + B\theta_0^2$, a straight line in $\theta_0^2$, with $B = T_0/16$. A weighted straight-line fit to the three smallest amplitudes, with $\theta_0$ in radians, gives
$$ T_0 = \qty{1.9036(11)}{s} , \qquad B = \qty{0.1233(36)}{s} , $$
with $\chi^2 = 1.3$ for one degree of freedom. The ratio $B/T_0 = 0.0648 \pm 0.0019$ agrees with $1/16 = 0.0625$ within its uncertainty. So the data confirm the first correction, and the fit removes the effect of the amplitude from $T_0$. Then $g = 4\pi^2 L/T_0^2 = \qty{9.805(25)}{m/s^2}$, where the uncertainty comes from the \qty{2}{mm} of $L$ and the uncertainty of $T_0$. If you take the period at $10^\circ$ for $T_0$ instead, you find $g = \qty{9.76}{m/s^2}$, which is 0.5 percent low, about twice its uncertainty.

*The large amplitudes.* With $T_0 = \qty{1.9036}{s}$, the table compares each period with the series and with the exact period (@fig:ser-lab-results).

| $\theta_0$ | measured $T$ (s) | $T_0(1 + \theta_0^2/16)$ | with $11\theta_0^4/3072$ | exact |
| --- | --- | --- | --- | --- |
| $10^\circ$ | $1.9081 \pm 0.0012$ | 1.9072 | 1.9072 | 1.9072 |
| $20^\circ$ | $1.9169 \pm 0.0017$ | 1.9181 | 1.9182 | 1.9182 |
| $40^\circ$ | $1.9639 \pm 0.0012$ | 1.9616 | 1.9632 | 1.9633 |
| $60^\circ$ | $2.0436 \pm 0.0008$ | 2.0341 | 2.0423 | 2.0429 |
| $80^\circ$ | $2.1619 \pm 0.0014$ | 2.1355 | 2.1615 | 2.1653 |

At $60^\circ$ the first correction is \qty{0.0095}{s} short, about twelve times the uncertainty of the timing. At $80^\circ$ it is \qty{0.026}{s} short. The exact period and the series to the second correction are both within 0.2 percent of the data. The timing is not the only uncertainty. The release angle is uncertain by about $2^\circ$ with a protractor held by eye. The slope of the exact curve turns that into an uncertainty of the period: \qty{0.0015}{s} at $10^\circ$, \qty{0.006}{s} at $40^\circ$ and \qty{0.015}{s} at $80^\circ$. At large amplitudes the angle, not the clock, limits the test. At $80^\circ$ the measured period is \qty{0.0034}{s} below the exact one, more than twice the timing uncertainty but well inside the band of the angle.

::: figure fig:ser-lab-results {fig=f3-02-lab-results width=1}
Simulated readings of @lab:ser-big-swing. (a) The period $T$ against the amplitude $\theta_0$, with error bars, the exact period (solid), and the series to $\theta_0^2$ (dashed), both with $T_0 = \qty{1.9036}{s}$ from the fit (accent line). (b) The measured period minus the exact period, with the timing error bars, and the grey band from an uncertainty of $\pm 2^\circ$ in the release angle.
:::

*What the lab shows.* A pendulum is not a perfect clock: its period grows with the amplitude, and a phone can see the growth at $10^\circ$. The first term of the series describes the data to $40^\circ$, and fails at $60^\circ$ and above, where the second term is needed, as @sec:ser-pendulum predicts. The series also improves the measurement of $g$: the fit in $\theta_0^2$ removes a bias of 0.4 percent that the small-angle rule leaves in. @exr:ser-lab-g asks you to do the fit, and to find $g$ from one large amplitude with the exact period.

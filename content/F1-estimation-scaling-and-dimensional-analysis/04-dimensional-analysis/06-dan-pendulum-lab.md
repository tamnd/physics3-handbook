---
title: "Lab: the exponent of the pendulum"
---

Dimensional analysis says that the period of a pendulum goes as $L^{1/2}$. This lab tests the exponent with a nut, a thread and the stopwatch of a phone. Write the power law as $T = T_1 (L/L_1)^{n}$, where $L_1 = \qty{1}{m}$ and $T_1$ is the period at 1 m. On log-log axes it is a line, $\log T = \log T_1 + n \log(L/L_1)$, so the slope of the line is the exponent $n$.

::: lab lab:dan-pendulum-exponent (The exponent of the pendulum) {kind=home kit=phone}
*Goal.* Measure the period of a pendulum at five lengths, find the exponent $n$ of $T = T_1 (L/L_1)^{n}$ from a log-log fit, and compare it with $\frac{1}{2}$. Find $g$ from the fit with $C = 2\pi$.

*Kit.* A phone with a stopwatch. A thread of 1.7 m that does not stretch, as sewing thread. A nut of about 10 g. Tape. A tape measure. A shelf, a door frame or a table edge high enough for a pendulum of 1.5 m.

*Steps.*

1. Tie the nut to the thread. Tape the thread to the edge of the shelf so that it hangs free (@fig:dan-lab-setup).
2. Set the length $L$ from the edge to the centre of the nut to 0.200 m. Measure it to 2 mm.
3. Pull the nut aside by less than one sixth of $L$, so that the amplitude is below 10°, and let it go.
4. Start the stopwatch when the nut passes the lowest point. Stop it after 10 full swings, at the same point. Do this three times, and take the mean $t_{10}$ of the three times.
5. Do steps 3 and 4 at $L = 0.500$, 0.800, 1.100 and 1.500 m.
6. Find $T = t_{10}/10$ for each length. Plot $\log T$ against $\log L$, fit a line, and find its slope and its value at $L = \qty{1}{m}$.

::: safety
Swing the nut in a clear space, away from faces, glass and screens. Tape the thread well, and keep the nut low enough that it cannot hit anything if it comes loose.
:::
:::

::: figure fig:dan-lab-setup {fig=f1-04-lab-setup width=0.8}
The pendulum of @lab:dan-pendulum-exponent. The thread is taped to the edge of a shelf, and $L$ is measured from the edge to the centre of the nut. The amplitude $\theta_0$ stays below 10°, and the stopwatch runs for 10 swings.
:::

Ten swings in place of one make the timing ten times better. The stopwatch starts and stops late by a reaction time of about 0.1 s each time, and that error is shared by 10 periods.

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. Use your own readings.

| $L$ (m) | $t_{10}$, three runs (s) | Mean $t_{10}$ (s) | $T$ (s) |
| --- | --- | --- | --- |
| 0.200 | 9.09, 9.08, 9.05 | 9.07 | 0.907 |
| 0.500 | 14.14, 14.15, 14.21 | 14.17 | 1.417 |
| 0.800 | 17.94, 17.92, 18.03 | 17.96 | 1.796 |
| 1.100 | 21.20, 21.10, 21.05 | 21.12 | 2.112 |
| 1.500 | 24.71, 24.69, 24.70 | 24.70 | 2.470 |

The fit of a line by least squares to the five points of $\log T$ against $\log L$ gives the slope $n = 0.497 \pm 0.003$ (@fig:dan-lab-loglog). The uncertainty comes from the scatter of the points about the line. The exponent differs from $\frac{1}{2}$ by one standard uncertainty, so the data agree with the law of @sec:dan-pendulum. An exponent of 0.4 or 0.6 would be far outside the uncertainty.

::: figure fig:dan-lab-loglog {fig=f1-04-lab-loglog width=0.8 interactive=dan-pendulum-length}
The periods of @lab:dan-pendulum-exponent against the length, on log-log axes, with the line of the fit. The readings are simulated. The line has the slope that dimensional analysis gives, within the uncertainty of the fit.
:::

## The value of g

At $L = \qty{1}{m}$ the line gives $T_1 = 2.012$ s. With $T = 2\pi\sqrt{L/g}$, that is $g = 4\pi^{2} \times 1\ \mathrm{m}/(2.012\ \mathrm{s})^{2} = 9.75 \pm 0.05$ m/s². The uncertainty comes from the uncertainty of the line at $L = \qty{1}{m}$. This value uses only the height of the line there, not its slope, so the correlation of the slope and the height of the fit does not enter.

The value is 0.6 % below $\const{g}$. Part of the difference comes from the amplitude: at 10° the period is 0.19 % longer than for small swings (@fig:dan-amplitude), so $g$ comes out 0.4 % low. The rest is within the uncertainty.

*What the lab shows.* The exponent $\frac{1}{2}$ came from the dimensions, with no equation of motion, and five lengths confirm it to within 1 %. The constant $2\pi$ came from the equation of motion, and the lab confirms it through $g$.

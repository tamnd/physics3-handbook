---
title: "Lab: a cooling mug"
---

Now measure a real mug. With a kitchen thermometer and the log plot of @sec:fod-limits you find its time constant, and you test Newton's law of cooling at the same time. If the law holds, all the readings lie on one straight line. So you fit the start and the end of the run separately, and see whether the two slopes agree.

::: lab lab:fod-cooling-mug (A cooling mug) {kind=home kit=kitchen}
*Goal.* Record the temperature of a mug of hot water each minute for 40 minutes, fit $\ln(T - T_\mathrm{a})$ against the time, and find the time constant with its uncertainty from the first 10 minutes and from the last 20.

*Kit.* A kitchen thermometer with a probe that reads to \qty{0.1}{°C}, a mug, a kettle, the timer of a phone, and paper or a spreadsheet. A saucer to cover the mug for @exr:fod-two-mugs.

*Steps.*

1. Put the mug on a stable table, away from a window, a heater and a fan. Hold the probe in the air beside the mug for a minute and write down the room temperature.
2. Fill the mug with water from the kettle to \qty{2}{cm} below the rim.
3. Put the probe in the middle of the water, \qty{2}{cm} below the surface, and fix the cable so that the probe does not touch the wall. Stir once, gently.
4. When the reading falls to near \qty{78}{°C}, start the timer, and write down the reading at each full minute for 40 minutes. Do not stir or move the mug.
5. Read the room again as in step 1. Take the mean of the two room readings as $T_\mathrm{a}$, and half their difference, or \qty{0.2}{°C} if that is larger, as its uncertainty.
6. Compute $\ln(T - T_\mathrm{a})$ for each reading and plot it against the time.
7. Fit a straight line to the minutes 0 to 10 and another to the minutes 20 to 40. Give each slope with its uncertainty from the scatter of the points about the line [@taylor1997], and each time constant as $-1$ over the slope.

::: safety
Hot water scalds. Use a mug on a stable table, start below \qty{80}{°C}, and keep the thermometer cable away from the edge of the table, where a hand or a pet can catch it.
:::
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. We computed them from the open cup of @eq:fod-evaporation with $\tau = \qty{40}{min}$, a start at \qty{78.0}{°C} and a room at \qty{21.4}{°C}. Then we added a noise of \qty{0.05}{°C} and rounded each reading to \qty{0.1}{°C}. The two readings of the room are \qty{21.3}{°C} and \qty{21.5}{°C}, so $T_\mathrm{a} = \qty{21.4}{°C}$ with the uncertainty \qty{0.2}{°C} of step 5. Make your own run and use your own numbers.

The temperature in \unit{°C}, at the minute of the row plus the minute of the column:

| min | +0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 77.9 | 75.3 | 72.8 | 70.5 | 68.5 | 66.4 | 64.6 | 62.9 | 61.1 | 59.5 |
| 10 | 58.0 | 56.7 | 55.4 | 54.2 | 53.0 | 51.8 | 50.7 | 49.6 | 48.7 | 47.7 |
| 20 | 46.7 | 45.9 | 45.0 | 44.2 | 43.5 | 42.7 | 41.9 | 41.3 | 40.7 | 40.0 |
| 30 | 39.4 | 38.8 | 38.2 | 37.7 | 37.1 | 36.6 | 36.1 | 35.6 | 35.2 | 34.8 |
| 40 | 34.3 | | | | | | | | | |

*The fits.* The line through the minutes 0 to 10 has the slope $-0.04324 \pm 0.00036$ per minute, and the line through the minutes 20 to 40 has $-0.03366 \pm 0.00011$ per minute. The time constant is $-1/B$ for the slope $B$, with the error $\sigma_B/B^2$: \qty{23.13(19)}{min} at the start and \qty{29.71(9)}{min} at the end. The room adds its own error. Fitted again with $T_\mathrm{a}$ at \qty{21.2}{°C} and at \qty{21.6}{°C}, the time constants move by $\pm\qty{0.10}{min}$ at the start and by $\pm\qty{0.33}{min}$ at the end, where the excess is small (@sec:fod-limits). Added in quadrature, $\tau = \qty{23.1(2)}{min}$ from the first 10 minutes and \qty{29.7(3)}{min} from the last 20.

*What the lab shows.* The two time constants differ by \qty{6.6}{min}, 16 times the error of their difference, so these readings do not follow one exponential. One line through all 41 readings gives \qty{27.55}{min}. But its residuals scatter by 0.020, five to seven times the scatter about each short line, and they bow (@fig:fod-lab-fit). The time constant grows as the water cools. This is the sign of a loss that grows faster than the excess, such as evaporation (@fig:fod-lid).

We built this trend into the readings: in the model that made them the local time constant is \qty{20.0}{min} at \qty{80}{°C} and \qty{29.9}{min} at \qty{40}{°C}. Only your own mug can put it to the test. If your two time constants agree within their errors, your mug follows Newton's law over the run. If the early one is shorter, put the saucer on and run it again (@exr:fod-two-mugs).

::: figure fig:fod-lab-fit {fig=f3-12-lab-fit width=1}
The simulated readings of @lab:fod-cooling-mug in a room at \qty{21.4}{°C}. (a) $\ln(T - T_\mathrm{a})$ against the time, with $T$ in \unit{°C} (dots), the least-squares line through the minutes 0 to 10 (dashed, \qty{23.13}{min}) and the line through the minutes 20 to 40 (solid, \qty{29.71}{min}), each drawn over the whole run. (b) The residuals $r$ of one line through all 41 readings: a bow, from 0.055 at the start to $-0.023$ in the middle.
:::

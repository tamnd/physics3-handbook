---
title: "Lab: the pressure in a stairwell"
---

@sec:grd-force-potential gives the pressure of still air a gradient that points down, with the size $\rho g$: the pressure falls as you climb. One floor of \qty{3}{m} lowers it by only about \qty{35}{Pa}, about a third of a thousandth of the pressure. The barometer of a phone sees this drop, because it measures changes much smaller than the pressure itself. This lab measures the gradient of the pressure in a stairwell, and from it the density of the air. @fig:grd-lab-setup shows the set-up.

::: figure fig:grd-lab-setup {fig=f3-05-lab-setup width=0.6}
The set-up, cut open from the side. A stairwell with a ground floor and five floors above it, each \qty{3.00}{m} higher than the one below, 18 steps of \qty{0.1667}{m}. You carry the phone up the stairs and stop on each landing for \qty{30}{s}, with the phone held still at the height of your chest (accent dots). The height $z$ of each landing above the ground floor is the number of steps times the height of one step. At the end you come back to the ground floor and take a last reading there.
:::

::: lab lab:grd-stairwell (The pressure in a stairwell) {kind=home kit=phone}
*Goal.* Measure the pressure on six landings of a stairwell, fit a straight line to the pressure against the height, and find the density of the air from its slope, $\rho = -(\mathrm{d}p/\mathrm{d}z)/g$, with its uncertainty.

*Kit.* A phone with a barometer and the app phyphox [@staacks2018], which has the experiment "Pressure". A stairwell with at least five floors above the ground floor. A tape measure, a notebook and a watch.

*Steps.*

1. Measure the noise first. Put the phone on a table on the ground floor and record the pressure for \qty{60}{s}. Split the record into six parts of \qty{10}{s}, and find the mean of each part. The six means scatter by about \qty{1}{Pa}; note your value.
2. Measure the height of one step with the tape, to \qty{1}{mm}, at three steps, and take the mean. Count the steps from the ground floor to each landing.
3. Start a record in phyphox on the ground floor. Hold the phone still at the height of your chest for \qty{30}{s}, and note the time.
4. Climb to the first landing. Stand still for \qty{30}{s}, with the phone at the same height on your body, and note the time. Do the same on each landing up to the fifth floor.
5. Go down to the ground floor in one go, and take a last reading of \qty{30}{s} there, at the same place as the first one. Stop the record.
6. For each stop, take the mean of the pressure over the middle \qty{20}{s}, so that the steps of your climb do not enter it.

A stop of \qty{30}{s} gives a mean with an error well below \qty{1}{Pa}, much less than the step of \qty{35}{Pa} between two floors. The weather changes the pressure too, often by \qty{1}{Pa} or more in ten minutes. The two readings on the ground floor measure this drift, and the analysis takes it away.

::: safety
Hold the phone in your hand or in a pocket, and keep the other hand on the rail. Do not read the screen while you walk on the stairs: stop on the landing first. Choose a time when the stairwell is quiet, and do not block it for other people.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for still air with $\rho = \qty{1.200}{kg/m^3}$ and a pressure of \qty{101240}{Pa} on the ground floor. The weather drifts by \qty{0.25}{Pa} per minute, and each mean has a random error of \qty{0.6}{Pa}. Make your own climb and use your own numbers.

The steps are \qty{0.1667}{m} high, with 18 steps from one landing to the next, so each floor is \qty{3.00}{m} higher than the one below. The table gives the mean pressure at each stop, and the pressure with the drift taken away.

| Stop | Time (min) | $z$ (m) | $p$ (Pa) | $p$ without the drift (Pa) |
| --- | --- | --- | --- | --- |
| ground floor | 0 | 0.00 | 101239.5 | 101239.5 |
| floor 1 | 2 | 3.00 | 101204.4 | 101203.9 |
| floor 2 | 4 | 6.00 | 101170.2 | 101169.1 |
| floor 3 | 6 | 9.00 | 101135.8 | 101134.2 |
| floor 4 | 8 | 12.00 | 101101.4 | 101099.3 |
| floor 5 | 10 | 15.00 | 101066.0 | 101063.3 |
| ground floor | 12 | 0.00 | 101242.7 | 101239.5 |

*The drift.* The ground floor reads \qty{3.2}{Pa} more at the end than at the start, after \qty{12}{min}. We take the drift as steady, \qty{0.267}{Pa} per minute, and take away $0.267\,t$ pascals from each reading, with $t$ in minutes. Without this step the drift adds \qty{2.7}{Pa} at the fifth floor, and the slope comes out 1.5 percent too small.

*The fit.* A straight line $p = p_0 + Sz$ through the six corrected readings gives
$$ p_0 = \qty{101239.4(3)}{Pa} , \qquad S = \frac{\mathrm{d}p}{\mathrm{d}z} = \qty{-11.71(3)}{Pa/m} . $$
The six points lie within \qty{0.5}{Pa} of the line. Their scatter of \qty{0.37}{Pa} is a little less than the error of \qty{0.6}{Pa} of each mean, which is within chance for six points. A straight line fits: over \qty{15}{m} the density of the air does not change by a measurable amount (@fig:grd-lab-results).

::: figure fig:grd-lab-results {fig=f3-05-lab-results width=1}
Simulated readings of @lab:grd-stairwell. (a) The pressure without the drift against the height of each landing, with the fitted line (accent), of the slope $S = \qty{-11.71}{Pa/m}$. The error bars of \qty{0.6}{Pa} are smaller than the dots. (b) The residuals, the pressure minus the line, with their error bars: they scatter about zero within \qty{0.5}{Pa}, with no curve.
:::

*The density.* By @eq:grd-pressure-force the air is at rest when $\mathrm{d}p/\mathrm{d}z = -\rho g$, so with $g = \const{g}$
$$ \rho = -\frac{S}{g} = \qty{1.194}{kg/m^3} . $$
The slope has an uncertainty of 0.25 percent. The height of a step has \qty{1}{mm} in \qty{167}{mm}, 0.6 percent, and it scales all heights. Together they give $\rho = \qty{1.194(8)}{kg/m^3}$. The height of the steps, not the barometer, limits the result.

*Check.* The gas law gives the density of dry air at \qty{20}{°C} and \qty{101.24}{kPa} as \qty{1.203}{kg/m^3}. Water vapour is lighter than dry air, and at a humidity of 60 percent the density is about \qty{1.197}{kg/m^3}. The measured value agrees with both within about one standard uncertainty.

*What the lab shows.* The pressure of the air is a scalar field, and in still air its gradient points straight down with the size $\rho g$, as @sec:grd-force-potential says. A phone can measure this gradient to a fraction of a percent over a few floors, because it compares pressures and does not need their absolute value. @exr:grd-lab-fit asks you to do the fit, @exr:grd-lab-floors asks how many floors you need, and @exr:grd-lab-elevator takes the phone into a lift.

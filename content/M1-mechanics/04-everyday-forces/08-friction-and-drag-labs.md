---
title: "Labs: a phone on a tilted board and falling coffee filters"
---

Two home labs test the models of this chapter. In the first you tilt a board under a phone and measure the coefficients of static and kinetic friction of @mod:dry-friction. In the second you drop stacks of coffee filters and test the law of quadratic drag, @eq:drag-quadratic, against the law of linear drag, @eq:drag-linear.

::: lab lab:friction-tilt (A phone on a tilted board) {kind=home kit=phone}
*Goal.* Measure the coefficient of static friction $\mu_s$ of a phone in its case on a board, with its uncertainty, from the angle at which the phone starts to slide. Then measure the coefficient of kinetic friction $\mu_k$ from a video of the slide, and compare the two.

*Kit.* A phone in its case, with the free app [phyphox]{.idx}. A stiff, smooth board of about $\qty{60}{cm}$, such as a shelf, and a longer one of about $\qty{1}{m}$. A pile of books, a tape measure and masking tape. A cushion or a folded towel. A second phone that films at 60 frames per second.

::: safety
The phone slides off the lower end of the board. Put a cushion or a folded towel against that end, so that the phone stops on something soft, and work over a bed or a carpet. Lift the board slowly with both hands. Do not use a board that bends or has splinters.
:::

*Method, static friction.*

1. Open the phyphox experiment "Inclination". Lay the board flat on a table and put the phone on it, screen up, with its long side along the board. Note the reading $\theta_0$. Subtract it from each later reading.
2. Start the recording. Lift the upper end of the board slowly and steadily, at about 1 to 2 degrees per second.
3. When the phone starts to slide, stop the lift and hold the board still. The phone slides onto the cushion. Stop the recording.
4. In the graph of the angle against time, read the last angle before the reading drops. This is the slip angle $\theta_s$ of the run. @fig:tilt-angle-record shows such a graph.
5. Wipe the board and the case with a dry cloth. Put the phone back at the same place and make ten runs.

*A sample record.* The numbers of this lab come from a simulated run, computed from the model of dry friction with random errors. They are not a measurement. Make your own runs and use your own numbers.

::: figure fig:tilt-angle-record {fig=m1-04-tilt-angle-record width=1}
A simulated run of the lab, not a measurement. (a) The angle that phyphox reads in one run. The board is flat for 1 s, then rises at about 1.5° per second. At 25.1° the phone slips. During the slide of 0.89 s the reading drops to about 19.5°, and it jumps when the phone hits the cushion. (b) The slip angles of ten runs, each with the reading error of 0.3°. The dashed line is their mean, 24.6°.
:::

*Analysis, static friction.* At the slip, the board is at the angle of repose of the phone, so $\mu_s = \tan\theta_s$ by @eq:repose. The ten runs scatter more than the error of one reading. In the simulated record of @fig:tilt-angle-record (b) the slip angles go from 22.5° to 26.3°, with a standard deviation of 1.2°. Dust, a small change of place on the board and the speed of the lift all change the slip angle. So take the mean of the ten runs and its standard error, the standard deviation divided by $\sqrt{10}$:
$$ \bar\theta_s = 24.6° \pm 0.4°, \qquad \mu_s = \tan\bar\theta_s = 0.46 \pm 0.01 . $$
The uncertainty of $\mu_s$ is $\sigma_\theta/\cos^2\bar\theta_s$, with $\sigma_\theta$ in radians: $0.0066/0.826 = 0.008$. One run by itself typically gives a value of $\mu_s$ between about 0.43 and 0.48. That is why you make ten.

*Method, kinetic friction.*

1. Put the long board on the pile of books at an angle steeper than $\bar\theta_s$, for example 30°. Hold the phone still on the board, and measure the angle with phyphox.
2. Put two marks of tape on the board, $d = \qty{0.80}{m}$ apart along the slope. Put the cushion below the lower mark.
3. Set the second phone at the side of the board, so that its video shows both marks. Film at 60 frames per second.
4. Hold the phone with its front edge at the upper mark, and release it without a push. Make five runs.
5. In each video, count the frames from the release to the frame where the front edge passes the lower mark. This gives the time $t$ of the slide.

*Analysis, kinetic friction.* The phone starts from rest and has a constant acceleration, so $d = \tfrac12 a t^2$ and $a = 2d/t^2$. Along the slope, as in Section 4.3, $ma = mg\sin\theta - \mu_k\,mg\cos\theta$. So
$$ \mu_k = \tan\theta - \frac{a}{g\cos\theta} . $$
In the simulated record, $\theta = 30.0°$ and $t = \qty{0.92}{s}$. Then $a = \qty{1.89}{m/s^2}$ and $\mu_k = 0.577 - 0.222 = 0.355$. An error of one frame at the start and at the end gives about $\qty{0.03}{s}$ in $t$, $\qty{0.12}{m/s^2}$ in $a$ and $0.015$ in $\mu_k$. An error of 0.3° in $\theta$ adds 0.006. The two add in quadrature, so $\mu_k = 0.355 \pm 0.016$.

The phone gives a second value of $\mu_k$ by itself. Its accelerometer measures the force of the board on the phone divided by its mass, and not gravity, as in @lab:lift-height. While the phone slides, this force per unit mass has the part $g\cos\theta$ out of the board and the part $\mu_k g\cos\theta$ of friction up the board. The app takes this force to point straight up, against gravity. So it reads the angle $\arctan\mu_k$ between the force and the normal of the board, and not $\theta$. In @fig:tilt-angle-record (a) the reading drops to 19.5° during the slide, and $\tan 19.5° = 0.354$. This value does not depend on the angle of the board.

*Comparison.* The model of dry friction, @mod:dry-friction, makes three claims that you can test. First, $\mu_k < \mu_s$. The simulated record gives $0.355 \pm 0.016$ against $0.46 \pm 0.01$, a difference of about six combined uncertainties. Second, the slip angle does not depend on the mass, because $m$ cancels in @eq:repose. Tape a few coins to the back of the case and make ten more runs. The two means should agree within about $0.5°$, the combined standard error. Third, $\mu_k$ does not depend on the speed. Repeat the slide at 35°, where the phone slides faster, and compare the two values of $\mu_k$. If your values do not agree, look at the board: a dusty or damp surface changes $\mu_s$ from run to run.
:::

::: lab lab:coffee-filters (Falling coffee filters) {kind=home kit=phone}
*Goal.* Measure the terminal speed $v_t$ of stacks of 1 to 5 nested coffee filters. Quadratic drag, @eq:terminal-speed, predicts $v_t \propto \sqrt{m}$, and linear drag predicts $v_t \propto m$. Find which law the record follows, and find the product $C_\mathrm{D}A$ of a filter.

*Kit.* Five equal paper coffee filters of the basket kind, with a flat bottom and fluted sides. A phone that films at 30 frames per second or more, on a stand or a pile of books. A tape measure, masking tape and a kitchen scale. The free program Tracker, or any program that gives the position of a point in each frame of a video.

::: safety
You release the filters from a height of 2 m. Stand on a stable step stool or on a stair with a rail, never on a chair with wheels or on a table. Ask a second person to hold the stool. Keep the floor below clear, and step down with care between drops.
:::

*Method.*

1. Put marks of tape on a wall every $\qty{0.5}{m}$, from the floor up to $\qty{2.0}{m}$. Close the windows and turn off fans, because a draught changes the speed.
2. Put the phone on its stand about $\qty{3}{m}$ from the wall, with the camera at a height of about $\qty{1.5}{m}$. The camera then looks almost straight at the last metre of the fall, where the analysis takes its data.
3. Hold one filter with the open side up and its bottom at the 2.0 m mark, about 10 cm in front of the wall. Start the video and release the filter without a push. Make five drops.
4. Nest the filters into stacks of 2, 3, 4 and 5, and make five drops of each stack.

The filters are equal, so a stack of $n$ filters has the mass $n$ times the mass of one. The test of the slope uses only these ratios. @fig:filter-fall-tracks shows the tracks of a sample run.

::: figure fig:filter-fall-tracks {fig=m1-04-filter-fall-tracks width=1}
A simulated run of the lab, not a measurement. The tracks of the first drop of each stack: the distance fallen $y$ against the time, one dot for each frame at 30 frames per second. Each track bends at first and then becomes straight, as the stack reaches its terminal speed. The straight lines are the fits over the last metre, below the dashed line. The stack of 5 filters reaches the floor in 0.97 s, one filter in 1.87 s.
:::

*Analysis.*

1. In Tracker, set the scale with the marks on the wall. Put the origin at the point of release, with the $y$ axis down.
2. Track the bottom of the stack in each frame, as in @fig:filter-fall-tracks.
3. Fit a straight line to $y(t)$ over the last metre, $y > \qty{1}{m}$. Its slope is the speed of the drop.
4. For each stack, take the mean of the five speeds and its standard error, the standard deviation divided by $\sqrt{5}$.

The fit over the last metre assumes that the stack is at its terminal speed there. By @eq:fall-tanh, the speed of one filter is within 0.1 percent of $v_t$ long before it falls 1 m. For 5 filters the speed at 1 m is 98 percent of $v_t$, so the fit gives a speed about half a percent low. That is less than the error bars, but it pulls the slope of the next fit down a little. To remove it, fit the whole track with $y = (v_t^2/g)\ln\cosh(gt/v_t)$, with $v_t$ as the free parameter.

*A sample record.* The table gives the record of a simulated run, computed from the model of quadratic drag with a random error of 3 percent in each drop and 3 mm in each position. The last two columns give the predictions of the two laws from the mean speed of one filter, $v_1$. The speeds are rounded to 0.01 m/s; the means and their errors come from the unrounded values.

| $n$ | Five speeds (m/s) | $v_t$ (m/s) | $\sqrt{n}\,v_1$ | $n\,v_1$ |
| --- | --- | --- | --- | --- |
| 1 | 1.12, 1.12, 1.08, 1.06, 1.12 | $1.097 \pm 0.013$ | 1.097 | 1.10 |
| 2 | 1.54, 1.54, 1.55, 1.55, 1.66 | $1.568 \pm 0.022$ | 1.551 | 2.19 |
| 3 | 1.88, 1.84, 1.88, 1.93, 1.84 | $1.874 \pm 0.016$ | 1.900 | 3.29 |
| 4 | 2.24, 2.16, 2.26, 2.11, 2.17 | $2.188 \pm 0.026$ | 2.194 | 4.39 |
| 5 | 2.50, 2.40, 2.39, 2.48, 2.43 | $2.441 \pm 0.021$ | 2.453 | 5.49 |

If $v_t = K m^p$, then $\ln v_t = p\ln m + \ln K$, a straight line of slope $p$ on logarithmic axes. Quadratic drag gives $p = \tfrac12$ and linear drag gives $p = 1$. The uncertainty of $\ln v_t$ is $\sigma_v/v_t$, about 1 percent. A weighted straight-line fit to the five points, as in @fig:filter-vt-vs-mass, gives
$$ p = 0.495 \pm 0.009, \qquad \chi^2 = 2.1 \text{ for 3 degrees of freedom}. $$

::: figure fig:filter-vt-vs-mass {fig=m1-04-filter-vt-vs-mass width=1}
A simulated run of the lab, not a measurement. (a) The terminal speed against the mass of the stack on logarithmic axes, from the sample record. The error bars, the standard errors of the means, are about 1 percent and smaller than the dots. The solid line is the weighted fit, of slope $0.495 \pm 0.009$. The dashed line has slope 1, the prediction of linear drag, through the point of one filter. (b) The residuals: the percent by which each mean differs from the fitted line, with the same error bars.
:::

*Comparison.* The slope $0.495 \pm 0.009$ is 0.6 standard uncertainties from $\tfrac12$ and 57 from 1. The simulated record agrees with quadratic drag and rules out linear drag. The value $\chi^2 = 2.1$ for 3 degrees of freedom says that the points scatter about the line as much as their error bars predict, and no more. The Reynolds number of a filter at $\qty{1}{m/s}$ is about 8000, in the range of quadratic drag in @fig:reynolds-scale.

For this step you need the mass of one filter: weigh ten filters from the same pack on a kitchen scale and divide by ten. In the simulated run it is 1.0 g. Now fix $p = \tfrac12$. By @eq:terminal-speed, $v_t = K\sqrt{m}$ with $K^2 = 2g/(C_\mathrm{D}\rho A)$. The weighted mean of $v_t/\sqrt{m}$, with $m$ in kilograms, gives $K = 34.5 \pm 0.2$. With $\rho = \qty{1.20}{kg/m^3}$ this gives $C_\mathrm{D}A = 2g/(\rho K^2) = 0.0137 \pm 0.0001\ \mathrm{m^2}$. A filter of 12 cm across has the area $A = \qty{0.0113}{m^2}$, so $C_\mathrm{D} \approx 1.2$, as for an open cup that falls with its open side up. Last, count the frames from the release to the floor for one filter and for four. Compare the times with the prediction of Section 4.6, 1.90 s and 1.07 s.
:::

---
title: "Lab: a lift and a falling ball"
---

Now it is your turn to measure. In the first of the two home labs you ride a lift with your phone. You find the height of the ride in two ways, from the accelerometer and from the barometer, with the tools of @sec:sensor-data. In the second you time falls from five heights by sound, and you find $g$ with its uncertainty, as in @sec:measuring-g. Each lab takes about an hour, with the analysis. Write the report of each lab as @sec:measuring-g does. Give a value, its uncertainty, a check of the pattern of the data, and a comparison with an independent value.

::: lab lab:lift-height (The height of a lift ride) {kind=home kit=phone}
The goal is to find the height of a lift ride from the acceleration and from the air pressure, and to compare the two with the height that you count from the storeys.

You need a phone with phyphox, a lift that goes up at least five storeys, and a tape measure. Most phones have a barometer. If yours has none, record the acceleration only, and compare with the storeys.

::: safety
Use only a lift in normal service, in a building where you may ride it. Do not hold the doors open and do not touch the alarm or the stop button. Put the phone on the floor away from the doors, and keep your hands out of the gap at the door. Let other people use the lift first.
:::

First learn what the sensor reads, because it is not what its name says. Put the phone flat on a table, screen up, and open the phyphox experiment "Acceleration with g". The $z$ axis points out of the screen. It reads about $\qty{9.8}{m/s^2}$, but the phone does not move. Now hold the phone loosely over a cushion and let it fall \qty{20}{cm}. During the fall the reading is close to zero, but the phone accelerates. So the accelerometer does not measure the acceleration. It measures the push of the table or of your hand on the phone, divided by its mass, and Chapter 4 explains why. For a phone that lies flat on a moving floor, the reading is $R = g + a$, with $a$ the upward acceleration of the floor. So $a = R - R_0$, where $R_0$ is the reading at rest. The subtraction also removes the offset of the sensor.

Do these steps:

1. Open the phyphox experiment "Elevator". It records the acceleration along $z$ and the pressure of the air. Some versions show the acceleration without $g$, and then $R_0$ is close to zero instead of $\qty{9.8}{m/s^2}$. The analysis is the same, because you subtract $R_0$.
2. In the lift, put the phone flat on the floor, screen up, away from the doors. Start the recording, and keep still.
3. Wait \qty{5}{s} with the doors closed. Then press the button of a floor at least five storeys up. Wait \qty{5}{s} after the lift stops, and stop the recording.
4. Repeat for the ride down, and do each ride twice.
5. Count the storeys of the ride. On the stairs, measure the height of one step and count the steps of one storey.
6. Export the data of each ride as a CSV file to your computer.

@fig:lab-lift-reading shows a simulated record of a ride of \qty{24}{m}, computed from a model of a lift; it is not a measurement. The reading is above $R_0$ while the lift speeds up, and below $R_0$ while it slows down. Take $R_0$ as the mean of the first \qty{3}{s}. Then find $v(t)$ from $a = R - R_0$ with the trapezoid rule of @eq:trapezoid, from $v = 0$ at the start. In a spreadsheet this is one new column: write @eq:trapezoid once in its second row and fill it down through all the rows. At the end of the ride the lift is at rest, so $v$ must be zero again. But your $v_\text{end}$ is not zero, because $R_0$ is not exact. Treat the error as a constant offset $\delta a = v_\text{end}/T$, where $T$ is the time of the record, and subtract $\delta a\,t$ from each $v$. Then integrate $v$ to get the height. For the barometer, use the rule of @sec:barometer: a fall of the pressure by \qty{1}{hPa} is a rise of $1/(\rho g) \times \qty{100}{Pa} = \qty{8.5}{m}$.

::: figure fig:lab-lift-reading {fig=m1-01-lab-lift-reading width=0.85}
A simulated record of a ride up \qty{24}{m}. Top: the reading of the accelerometer along $z$. At rest it is $R_0 = \qty{9.83}{m/s^2}$ (dashed). It is $\qty{1.0}{m/s^2}$ above $R_0$ for \qty{1.5}{s} while the lift speeds up, and $\qty{1.0}{m/s^2}$ below $R_0$ while it slows down. Bottom: the pressure, which falls by \qty{2.83}{hPa} during the ride.
:::

Give each height with its uncertainty, and answer these questions. Do the accelerometer and the barometer agree within their uncertainties? What was your $v_\text{end}$ before the correction, and what offset $\delta a$ does it give? Without the correction, how far would the height be wrong after the ride, by @eq:drift? What is the top speed of the lift? On the ride down, which part of the record is above $R_0$, and why?
:::

::: lab lab:free-fall-g (g from the sound of a fall) {kind=home kit=phone}
The goal is to measure $g$ to about 1 percent, with its uncertainty, and to compare it with the value at your place.

You need a phone with phyphox, a steel ball or a glass marble, a ruler, a tape measure, a wooden board for the ball to land on, and some books.

::: safety
Drop the ball only onto the board on the floor, and keep the floor around it clear. Do not climb on a chair or a table to make a high drop: use a shelf or a counter that you can reach from the floor. Pick up the ball after each drop, so that nobody steps on it, and keep marbles away from small children.
:::

The phyphox experiment "Acoustic stopwatch" starts its clock at the first loud sound and stops it at the next one. Set the threshold above the noise of the room and below the sound of a hit. Set the least delay to \qty{0.1}{s}, so that the echo of the first sound does not stop the clock. Test it with two claps.

Do these steps:

1. Choose five heights between \qty{0.4}{m} and \qty{1.5}{m}, for example a table, a kitchen counter, a shelf, and a box under the line of the fall for the short drops.
2. Build the release of @fig:lab-fall-setup. Lay the ruler flat with \qty{5}{cm} of it over the edge, and hold it down on the table with one finger near the edge. The finger is a pivot, so a sideways hit swings the free end out from under the ball. Put the ball on the free end; a small ring of tape stops it from rolling.
3. Put the board under the ball. Measure $H$ from the bottom of the ball to the board, to \qty{2}{mm}.
4. Put the phone on a pile of books beside the line of the fall, at about half of $H$ and less than \qty{0.5}{m} from the line.
5. Hit the free end of the ruler sideways with a quick, hard stroke of your other hand. The click of the hit starts the clock and the landing stops it. Write down $t$.
6. Do five drops from each height. Do the drop again if the ball touches the ruler or the board slides.

::: figure fig:lab-fall-setup {fig=m1-01-lab-fall-setup width=0.7}
The setup of the free-fall lab. A ruler lies on the table and sticks out over the edge, with the ball on its end. A quick hit moves the ruler out from under the ball, and the ball falls a height $H$ onto a board. The phone lies beside the line of the fall, at about half the height, so that the two sounds travel the same distance to it.
:::

Why half the height? Sound moves at about $\qty{343}{m/s}$, so it needs time to reach the phone. With the phone on the floor, the click needs $H/(\qty{343}{m/s})$ more time than the landing. So each $t$ is short by \qty{2.9}{ms} for each metre of $H$. For $H = \qty{1}{m}$ that makes $g$ about 1.3 percent too high. At half the height the two sounds travel about the same distance, so the delays cancel. @fig:lab-sound-record shows the sound of one drop from \qty{1.00}{m}, computed and not recorded. @exr:phone-on-the-floor shows what the error does to a set of data.

::: figure fig:lab-sound-record {fig=m1-01-lab-sound-record width=0.8}
What the microphone hears in one drop from \qty{1.00}{m}, simulated. The hit of the ruler and the landing of the ball make two short loud bursts. The clock starts when the sound first rises above the threshold (dashed) and stops at the next burst, \qty{0.452}{s} later.
:::

One error remains, and it is the same in each drop. The ruler takes a few milliseconds to leave the ball, but the clock starts at the click. Call this error of the time $\tau$. Then $H = \tfrac12 g (t - \tau)^2$, so that
$$ t = \sqrt{\frac{2}{g}}\,\sqrt{H} + \tau. $$
So the mean time $t$ is a straight line in $\sqrt{H}$, with slope $\beta = \sqrt{2/g}$ and intercept $\tau$. The error $\tau$ moves the line, but it does not change its slope, and the slope is all that you need for $g$. Plot the mean $t$ of each height against $\sqrt{H}$, with the standard uncertainty of each mean as an error bar. This is the standard deviation of its five times divided by $\sqrt 5$. Fit a straight line with any least-squares tool that gives the slope and its uncertainty, such as LINEST in a spreadsheet, and find $g = 2/\beta^2$. The slope is squared, so $\delta g / g = 2\,\delta\beta / \beta$. Then fit $H$ against $t^2$, as in @sec:measuring-g, and compare the two values of $g$.

For the value at your place, use the formula of @moritz2000. At a latitude $\varphi$ and a height $h$ in metres, it gives $g = 9.780327\,(1 + 0.0053024 \sin^2\varphi - 0.0000058 \sin^2 2\varphi) - 3.086 \times 10^{-6}\,h$ in $\mathrm{m/s^2}$. In Hanoi, at a latitude of 21.0 degrees and a height of \qty{15}{m}, it gives $\qty{9.787}{m/s^2}$. There a drop from \qty{1.00}{m} lasts \qty{0.452}{s}.

Give your $g$ with its uncertainty, and answer these questions. Does it agree with the local value? Is your $\tau$ larger than zero, and is it a few milliseconds? Do the residuals of the fit look random, or do they grow with $H$? Which height gives the largest spread of the five times, and why?
:::

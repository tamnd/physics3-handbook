---
title: "Labs: g from a phone pendulum, and the data of Cavendish"
---

This chapter has two numbers that you can find yourself, $g$ and $G$. The first lab is a home lab. You hang your phone as the bob of a pendulum and find the local $g$ to about 0.2 percent. Then you compare it with the normal gravity of @eq:normal-gravity at your place. The second is a data lab. You take the 29 measurements of Cavendish, find the density of the Earth with its uncertainty, and from it the gravitational constant.

::: lab lab:phone-pendulum-g (g from a phone pendulum) {kind=home kit=phone}
*Goal.* Measure the period of a pendulum whose bob is your phone, at five lengths. From the slope of a straight line through the data, find the local $g$ with a standard uncertainty of about 0.2 percent. Compare it with @eq:normal-gravity for your latitude and height.

*Kit.* A phone in a case, with the free app phyphox [@staacks2018]. Two strings of about \qty{1.3}{m} that do not stretch, such as kite string or fishing line. Strong tape. A tape measure. A fixed horizontal support, such as a broom handle across the backs of two heavy chairs or the top of a door frame. A cushion or a folded blanket.

::: safety
Put the phone in a case before you start. Hang it at most \qty{1}{m} above a soft floor, and put the cushion or the blanket under it. Fix the support so that it cannot fall or roll: tape the broom handle to the chairs, or use a door frame. Check each knot and each piece of tape before each run. Keep the swing small, as the method says, and stand aside from the path of the phone.
:::

*Set-up.* Tie the two strings to the support at two points about \qty{30}{cm} apart. Tape their lower ends to the two upper corners of the case, so that the phone hangs upright below the middle of the two points. The strings make a V, as @fig:pendulum-lab shows. The phone can swing only at right angles to the plane of the V, and it cannot spin. The length $L$ of the pendulum is the vertical distance from the line between the two points on the support to the centre of the phone. Measure it with the tape measure to \qty{2}{mm}. Find the centre of the phone by balancing it on a pencil.

::: figure fig:pendulum-lab {fig=m1-11-pendulum-lab width=1}
(a) The set-up: two strings in a V hold the phone below a fixed support, over a cushion. The phone swings at right angles to the page; $L$ is the vertical distance from the line of the support to the centre of the phone. (b) The plot of the analysis: $T^2L$ against $L^2$ is a straight line with the slope $4\pi^2/g$, and its intercept gives the size of the phone. The points are simulated, computed for $g = \qty{9.80}{m/s^2}$ and a radius of gyration of \qty{4.5}{cm}; they are not a measurement.
:::

*Method.* (1) Open the gyroscope in phyphox, or the experiment "Pendulum" of the app, and start the record. (2) Move the phone about \qty{5}{cm} to one side, at right angles to the plane of the V, and let it go. That is an amplitude of about $5^\circ$ for $L = \qty{0.6}{m}$. (3) Record at least 20 full swings. The rate of turn of the phone goes through zero at each end of a swing. So the time between the first and the last zero of the same kind, divided by the number of swings, is the period $T$. @fig:phone-gyro-record shows such a record. (4) Repeat for five lengths from about \qty{0.40}{m} to \qty{1.00}{m}: shorten both strings by the same amount, and measure $L$ again each time. (5) At one length, repeat with amplitudes of about $5^\circ$, $10^\circ$ and $20^\circ$.

::: figure fig:phone-gyro-record {fig=m1-11-phone-gyro-record width=1 alt="A simulated record, not a measurement. A graph of the rate of turn of the phone, in radians per second, against the time in seconds, from 0 to 40. After the release at 4 seconds it swings between plus and minus 0.35. Dots mark every second zero. A double arrow from the first marked zero to the last spans 20 periods, 31.18 seconds, so T is 1.559 seconds."}
A simulated record of the gyroscope for steps (2) and (3), computed for $L = \qty{0.6}{m}$, an amplitude of $5^\circ$, $g = \qty{9.80}{m/s^2}$ and $r_\text{g} = \qty{4.5}{cm}$; it is not a measurement. The rate of turn $\omega$ goes through zero at each end of a swing. The dots mark the zeros of one kind, where $\omega$ goes from positive to negative. The time from the first dot to the last is $20T = \qty{31.18}{s}$, so $T = \qty{1.559}{s}$.
:::

*Analysis.* Your phone is not a point. It swings as a physical pendulum with the period $T = 2\pi\sqrt{(L^2 + r_\text{g}^2)/(gL)}$, where $r_\text{g}$ is its radius of gyration about its centre. For a phone of length \qty{15}{cm}, $r_\text{g}$ is about \qty{4.5}{cm}, and the simple formula $T = 2\pi\sqrt{L/g}$ would give $g$ wrong by $r_\text{g}^2/L^2$, almost 1 percent at $L = \qty{0.5}{m}$. Square the formula and multiply by $L$:
$$ T^2 L = \frac{4\pi^2}{g}\,L^2 + \frac{4\pi^2 r_\text{g}^2}{g} . $$ {#eq:phone-pendulum-line}
So plot $T^2L$ against $L^2$, as in @fig:pendulum-lab. Fit a straight line by least squares (F2 gives the method). Then $g = 4\pi^2/b$, where $b$ is the slope, and the relative uncertainty of $g$ is the relative uncertainty of $b$. Plot the residuals, the data minus the line: they should scatter about zero with no pattern. The intercept gives $r_\text{g}$, a check on the method. A good run gives $b$ to about 0.2 percent. The period comes from 20 swings and is far better than that, so the uncertainty of $L$ sets the result.

*Comparison.* Find your latitude and height from a map or the GPS of the phone. Compute the normal gravity from @eq:normal-gravity and subtract \qty{3.086e-6}{m/s^2} for each metre of height. The difference from your $g$ should be less than twice your uncertainty. The amplitude runs of step (5) test one source of error. For a swing of amplitude $\theta_0$ in radians, the period grows by about $\theta_0^2/16$, which is 0.05 percent at $5^\circ$ and 0.8 percent at $20^\circ$. The $g$ found from the period is too small by twice that. If your result is too small, look for a string that stretches, a support that moves, or an amplitude that was too large. Can your result tell the latitude of your home from the latitude of a city \qty{1000}{km} to the north?
:::

::: lab lab:cavendish (The density of the Earth from the data of Cavendish) {kind=data data=cavendish-1798}
*Goal.* From the 29 measurements of Cavendish, find the mean density of the Earth with its standard uncertainty, and the value of $G$ that follows. Compare both with the values of today.

*Data.* Cavendish gave his results in a table at the end of his paper of 1798 [@cavendish1798]. Stigler printed the 29 values in a table of his study of estimators [@stigler1977]. The file `data/M1/cavendish-1798/extract/densities.csv` lists them in their order, as densities relative to water, with a column that marks the first six. After the sixth measurement Cavendish changed to a stiffer wire. The paper of 1798 is in the public domain.

*Method.* (1) Plot the 29 values in their order, as in @fig:cavendish-29-values. (2) Find their mean $\bar\rho$, their standard deviation $s$ and the standard uncertainty of the mean, $u = s/\sqrt{29}$. (3) Do the same for the first six values and for the last 23. Is the difference between the two means larger than its uncertainty $\sqrt{u_1^2 + u_2^2}$? (4) The smallest value, 4.88, is far from the others. How many standard deviations is it from the mean? Find the mean and the median with it and without it. (5) Find $G$ from $\bar\rho$ with @eq:density-earth, $g_\text{s} = \const{g}$ and $R = \const{R_E_mean}$, and its uncertainty.

*Analysis.* You should find $\bar\rho = 5.448$, $s = 0.221$ and $u = 0.041$. The first six values have the mean 5.312 with $u = 0.120$, and the last 23 have 5.483 with $u = 0.040$. The difference, 0.171, is 1.4 times its uncertainty, 0.126: a hint that the first wire gave lower values, but not a clear sign. The value 4.88 is 2.6 standard deviations below the mean. Without it the mean is 5.468, and the median moves only from 5.46 to 5.465. The mean density gives $G = \qty{6.75e-11}{m^3 kg^-1 s^-2}$ with the uncertainty $\qty{0.05e-11}{m^3 kg^-1 s^-2}$, as in @ex:g-from-cavendish. @fig:cavendish-wire-means shows the four means with their uncertainties.

::: figure fig:cavendish-wire-means {fig=m1-11-cavendish-wire-means width=1 alt="Four rows of grey dots on a scale of density from 4.8 to 6.0 times that of water, each with a coloured bar for the mean and its uncertainty. The first 6 values: 5.312 plus or minus 0.120. The last 23: 5.483 plus or minus 0.040. All 29: 5.448 plus or minus 0.041. All but 4.88: 5.468 plus or minus 0.037. A dashed line marks the value of today, 5.513."}
The 29 values of Cavendish in four groups: the first six, with the first wire; the last 23, with the stiffer wire; all 29; and all but the lowest value, 4.88. The grey dots are the values. The coloured bar is the mean with one standard uncertainty of the mean, $s/\sqrt{n}$, on each side. The dashed line is the value of today, 5.513. The means of the two wires differ by 0.171, 1.4 times the uncertainty of the difference.
:::

*Comparison.* The density of today, \qty{5513}{kg/m^3}, is 1.6 standard uncertainties above the mean of Cavendish, and his $G$ is 1.1 percent above $\const[3]{G}$. Within the scatter of his own data, Cavendish weighed the Earth correctly. Cavendish printed 5.48 for his mean. Find which single change in the 29 numbers gives this mean. Then compare: is the gap between 5.448 and 5.48 large or small next to $u$?
:::

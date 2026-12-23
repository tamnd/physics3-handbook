---
title: Solutions
---

## Check yourself

::: answer chk:cmb-ready
1. $d = \qty{-0.06}{m/s^2}$ and $u(d) = \sqrt{0.03^2 + 0.04^2} = \qty{0.05}{m/s^2}$. The difference is 1.2 times its standard uncertainty, within 2, so they are compatible.
2. $a^2 u^2(x_1) + (1 - a)^2 u^2(x_2)$.
3. The mean $\bar{q}$.
4. $\sqrt{1 + 1 - 2 \times 0.5} = 1$.
:::

::: answer chk:cmb-two-results
1. $d = \qty{-0.006}{m}$ and $u(d) = \qty{0.0028284}{m}$, so $\zeta = -2.12$. They are not compatible, though close to the limit.
2. $u(d) = \sqrt{9 + 16 - 2 \times 0.5 \times 3 \times 4} = \sqrt{13} = 3.61$, against 5 for independent results.
3. Two different measurands can differ in truth, as $g$ does between two cities. Then a large $\zeta$ says nothing about errors.
:::

::: answer chk:cmb-weighted-mean
1. The weights are 1 and 0.25, so $\bar{x}_\mathrm{w} = (10.0 + 0.25 \times 12.0)/1.25 = 10.4$ and $u = 1/\sqrt{1.25} = 0.894$.
2. One ninth of the weight.
3. All the weights are $1/u^2$, so they cancel from @eq:cmb-wmean and leave the plain mean. Then $W = 4/u^2$, and $u(\bar{x}_\mathrm{w}) = u/2$.
:::

::: answer chk:cmb-consistency
1. $R_\mathrm{B} = \sqrt{12/4} = 1.73$.
2. By 2. The mean does not move.
3. With 16 results $R_\mathrm{B}$ scatters less about 1, and its 95 percent limit is 1.29; with 4 results the limit is 1.61. So 1.5 is a warning for 16 results and ordinary for 4.
:::

::: answer chk:cmb-correlated
1. No. $u_2/u_1 = 0.5$, and $r = 0.6$ is above it, so the mean lies beyond $x_2$.
2. $a = (u^2 - u_{12})/(2u^2 - 2u_{12}) = 1/2$, and $u^2(\bar{x}) = (u^4 - u_{12}^2)/[2(u^2 - u_{12})] = (u^2 + u_{12})/2 = u^2(1 + r)/2$.
3. No. The error of the reference is in both readings, and it does not average away, so the mean is known no better than the reference.
:::

::: answer chk:cmb-big-g
1. $0.000038/6.674300 = 5.7 \times 10^{-6}$, about a fourth of the $2.2 \times 10^{-5}$ of CODATA, which is 3.9 times larger.
2. Every weight is divided by $3.9^2$. The ratios of the weights do not change, and the mean depends only on those ratios.
3. $R_\mathrm{B} = 3.61$, against the 95 percent limit 1.29 for sixteen results.
:::

::: answer chk:cmb-planck
1. $1.7 \times 0.000\,000\,037\,6 = 0.000\,000\,064$, in units of $10^{-34}$ J s.
2. An error shared by all the results of one method moves them together. It leaves their scatter about their own mean unchanged, and it shows only against the other method.
3. Three balances of one kind may share an error of the method, and their agreement would not reveal it. Two methods with different errors test each other.
:::

::: answer chk:cmb-lab
1. The time. Since $g = 2H/t^2$, the relative uncertainty of $t$ counts twice in that of $g$.
2. The delay is the same in every drop, so it is in the mean too. Averaging reduces only the scatter.
3. Beside the path of the fall, at mid-height, where the tap and the landing are equally far away.
:::

## Two results and the weighted mean

::: answer exr:cmb-predict-check
(a) $\qty{9.804}{m/s^2}$ with $u = \qty{0.0179}{m/s^2}$, nearer the pendulum; $\zeta = -0.67$. (b) $\zeta^2 = 1 + 2u_1u_2/(u_1^2 + u_2^2)$. (c) The falling ball in @ex:cmb-far-off.
:::

::: solution exr:cmb-predict-check
(a) The weights are $1/0.02^2 = 2500$ and $1/0.04^2 = 625$, so $W = 3125$ and $\bar{g}_\mathrm{w} = (2500 \times 9.81 + 625 \times 9.78)/3125 = \qty{9.804}{m/s^2}$, with $u = 1/\sqrt{3125} = \qty{0.0179}{m/s^2}$. The difference is $-0.03$ with $u(d) = \sqrt{0.02^2 + 0.04^2} = 0.0447$, so $\zeta = -0.67$, and the two are compatible. (b) Bars that touch have $\lvert d \rvert = u_1 + u_2$, so $\zeta^2 = (u_1 + u_2)^2/(u_1^2 + u_2^2) = 1 + 2u_1u_2/(u_1^2 + u_2^2)$. Since $0 < 2u_1u_2 \le u_1^2 + u_2^2$, $\zeta^2$ lies above 1 and at most 2. (c) A new result adds a positive weight to $W$, so $1/\sqrt{W}$ falls. In @ex:cmb-far-off the falling ball lowered the formula's $u$ from 0.0091 to 0.0087 m/s². But the four values were not consistent, and the honest $u$, expanded by $R_\mathrm{B}$, was 0.0207 m/s².
:::

::: answer exr:cmb-scales
(a) $\zeta = 1.6$: compatible. (b) $\qty{1.2591}{kg}$ with $u = \qty{0.0024}{kg}$.
:::

::: solution exr:cmb-scales
(a) $d = \qty{0.008}{kg}$ and $u(d) = \sqrt{0.004^2 + 0.003^2} = \qty{0.005}{kg}$, so $\zeta = 1.6$, within 2. (b) The weights are $1/0.004^2 = 62\,500$ and $1/0.003^2 = 111\,111$ in $\mathrm{kg^{-2}}$, so $W = 173\,611$. Then $\bar{m}_\mathrm{w} = (62\,500 \times 1.254 + 111\,111 \times 1.262)/173\,611 = \qty{1.2591}{kg}$ and $u = 1/\sqrt{173\,611} = \qty{0.0024}{kg}$. (c) The two must weigh the same parcel, their errors must be independent, so no shared calibration weight, and their uncertainties must be right.
:::

::: answer exr:cmb-weights-derive
(c) The variance is $1/W + \sum_i e_i^2 u^2(x_i)$, smallest when every $e_i = 0$.
:::

::: solution exr:cmb-weights-derive
(a) $\sum_i a_i^2 u^2(x_i)$, since the errors are independent. (b) With $u^2(x_i) = 1/w_i$,
$$ \sum_i \Bigl(\frac{w_i}{W} + e_i\Bigr)^2 \frac{1}{w_i} = \sum_i \frac{w_i}{W^2} + \frac{2}{W}\sum_i e_i + \sum_i \frac{e_i^2}{w_i} = \frac{1}{W} + \sum_i e_i^2 u^2(x_i) , $$
because $\sum_i w_i = W$ and $\sum_i e_i = 0$. (c) The last sum is never negative, and it is zero only when every $e_i = 0$, that is for $a_i = w_i/W$. Then the variance is $1/W$.
:::

::: answer exr:cmb-thermometers
(a) 20.155 °C with $u = 0.048$ °C. (b) $\chi^2 = 6.11$, $R_\mathrm{B} = 1.75$, above 1.73. (c) The cheap thermometer, 2.23 of its $u$ above the mean.
:::

::: solution exr:cmb-thermometers
(a) The weights in $\mathrm{°C^{-2}}$ are $1/0.3^2 = 11.111$, $1/0.05^2 = 400$ and $1/0.2^2 = 25$, so $W = 436.111$. The weighted mean is $(11.111 \times 20.4 + 400 \times 20.12 + 25 \times 20.6)/436.111 = 20.1546$ °C, with $u = 1/\sqrt{436.111} = 0.048$ °C. (b) The residuals over their $u$ are $0.82$, $-0.69$ and $2.23$, so $\chi^2 = 6.11$ and $R_\mathrm{B} = \sqrt{6.11/2} = 1.75$. That is a little above the limit 1.73: a chi-square this large turns up by chance with the probability 0.047. (c) The cheap thermometer gives most of $\chi^2$. Look for a cause before you expand anything: its calibration, its depth in the bath, the time it needs to settle. If you find none, expand by Birge's rule, and say so.
:::

## Consistency

::: answer exr:cmb-birge-two
(a) $\chi^2 = w_1 w_2 (x_2 - x_1)^2/W = (x_2 - x_1)^2/(u_1^2 + u_2^2)$. (b) With one degree of freedom, $R_\mathrm{B} = \sqrt{\chi^2} = \lvert \zeta \rvert$.
:::

::: solution exr:cmb-birge-two
(a) From @eq:cmb-wmean, $x_1 - \bar{x}_\mathrm{w} = w_2(x_1 - x_2)/W$ and $x_2 - \bar{x}_\mathrm{w} = w_1(x_2 - x_1)/W$. So
$$ \chi^2 = \frac{w_1 w_2^2 + w_2 w_1^2}{W^2}(x_2 - x_1)^2 = \frac{w_1 w_2}{W}(x_2 - x_1)^2 = \frac{(x_2 - x_1)^2}{u_1^2 + u_2^2} , $$
since $w_1 w_2/(w_1 + w_2) = 1/(1/w_1 + 1/w_2)$. (b) For $n = 2$, $R_\mathrm{B} = \sqrt{\chi^2/1}$, and by (a) that is $\lvert d \rvert/u(d) = \lvert \zeta \rvert$ for independent results. (c) The weighted mean of the pendulum and the ball has $R_\mathrm{B} = 3.39$, and the independent $\zeta$ is $-3.39$ (@sec:cmb-free-fall-lab).
:::

::: answer exr:cmb-resistors
(a) $\qty{99.870}{\Omega}$, $u = \qty{0.025}{\Omega}$, $\chi^2 = 22.3$, $R_\mathrm{B} = 2.36$. (b) $-1.00$, $0.37$, $-0.25$, $4.40$, $-1.34$. (c) $\qty{99.843}{\Omega}$, $u = \qty{0.025}{\Omega}$, $\chi^2 = 1.90$, $R_\mathrm{B} = 0.69$. (d) No.
:::

::: solution exr:cmb-resistors
(a) The weights in $\Omega^{-2}$ are 400, 156.25, 625, 100 and 277.78, so $W = 1559.03$. The weighted mean is $\qty{99.870}{\Omega}$ with $u = 1/\sqrt{1559.03} = \qty{0.025}{\Omega}$. Then $\chi^2 = 22.3$, and $R_\mathrm{B} = \sqrt{22.3/4} = 2.36$, well above 1.54. (b) The fourth value lies 4.40 of its $u$ above the mean; the others lie within 1.34. (c) Two wires add the resistance of the leads, so the fourth value becomes $100.31 - 0.42 = \qty{99.89}{\Omega}$. The weights do not change, so $u = \qty{0.025}{\Omega}$, the mean is $\qty{99.843}{\Omega}$, $\chi^2 = 1.90$ and $R_\mathrm{B} = 0.69$. (d) No. Before the cause was known, the fourth value might have been the right one. The leads are a cause that you can name and measure without looking at the value, so the correction is sound (@sec:cmb-consistency).
:::

::: hint exr:cmb-least-squares
Set $\mathrm{d}S/\mathrm{d}c = -2\sum_i w_i (x_i - c)$ to zero. For the second part, write $x_i - c = (x_i - \bar{x}_\mathrm{w}) - (c - \bar{x}_\mathrm{w})$, expand the square, and use $\sum_i w_i (x_i - \bar{x}_\mathrm{w}) = 0$. The answer to the last part is $u(\bar{x}_\mathrm{w})$ away on each side.
:::

::: hint exr:cmb-expected-chi2
Use the identity of @exr:cmb-least-squares with $c = \mu$: $\chi^2 = \sum_i w_i (x_i - \mu)^2 - W(\bar{x}_\mathrm{w} - \mu)^2$. The first sum has the expected value $n$, and the last term has the expected value $W u^2(\bar{x}_\mathrm{w}) = 1$.
:::

## Correlated results

::: answer exr:cmb-corr-derive
(a) $a(u_1^2 + u_2^2 - 2u_{12}) = u_2^2 - u_{12}$. (b) The numerator $u_2^2 - r u_1 u_2$ is negative. (c) The model claims that the two errors are exactly proportional.
:::

::: solution exr:cmb-corr-derive
(a) The slope is $2a u_1^2 - 2(1 - a)u_2^2 + 2(1 - 2a)u_{12}$. Setting it to zero gives $a(u_1^2 + u_2^2 - 2u_{12}) = u_2^2 - u_{12}$, the weight of @eq:cmb-corr-mean. Put $a$ and $1 - a = (u_1^2 - u_{12})/(u_1^2 + u_2^2 - 2u_{12})$ back into $u^2(\bar{x})$; the terms collect to $(u_1^2 u_2^2 - u_{12}^2)/(u_1^2 + u_2^2 - 2u_{12})$. (b) The denominator is $u^2(d) > 0$. With $u_{12} = r u_1 u_2$, the numerator is $u_2(u_2 - r u_1)$, negative when $r > u_2/u_1$. (c) With $u_{12} = u_1 u_2$ the numerator of $u^2(\bar{x})$ is zero, and the denominator is $(u_1 - u_2)^2 > 0$. The model claims that the error of $x_1$ is always $u_1/u_2$ times that of $x_2$, so the gap between the two values fixes the error exactly. Real results always have some independent part, and a small change of $r$ near 1 moves the mean far, so the result is no better than the value of $r$.
:::

::: answer exr:cmb-tree
(a) $\qty{0.010683}{m^2}$, $\qty{0.015896}{m^2}$, $\qty{0.012952}{m^2}$. (b) Weights 0.334, 0.617, 0.049; $\qty{16.651}{m}$ with $u = \qty{0.130}{m}$. (c) $\qty{16.632}{m}$ with $u = \qty{0.101}{m}$. (d) 1.16 and 1.30.
:::

::: solution exr:cmb-tree
(a) The zero has $u = 0.3^\circ/\sqrt{3} = \qty{0.0030230}{rad}$. Each covariance is $0.02^2 + c_i c_j \times 0.0030230^2$: for 8 m and 15 m, $0.0004 + 37.271 \times 30.190 \times 9.1385 \times 10^{-6} = \qty{0.010683}{m^2}$; for 8 m and 40 m, $\qty{0.015896}{m^2}$; for 15 m and 40 m, $\qty{0.012952}{m^2}$. The correlation coefficients are 0.44, 0.35 and 0.34. (b) Invert $\mathsf{V}$, add its rows, and divide by the sum of all its elements: the weights are 0.334, 0.617 and 0.049. The mean is $\qty{16.651}{m}$, and $u = \qty{0.130}{m}$. (c) With the weights $1/u^2$ and no covariances, the mean is $\qty{16.632}{m}$ with $u = \qty{0.101}{m}$. (d) The mean with the covariances lies 1.16 of its $u$ from 16.50 m, and the other 1.30. The covariances raise $u$ by 28 percent: the shared zero is in every height, and three sightings do not average it away. The $u$ of 0.130 m is barely below the 0.143 m of the best single height.
:::

## G, h and the lab

::: answer exr:cmb-g-subset
(a) $6.674267$ with $u = 0.000039$, $\chi^2 = 88.7$, $R_\mathrm{B} = 2.61$. (b) Torsion: $6.674355$, $R_\mathrm{B} = 3.59$. Others: $6.673921$, $R_\mathrm{B} = 3.64$. $\zeta = 3.80$.
:::

::: solution exr:cmb-g-subset
(a) Build the matrix of the fourteen values with the three correlations, all of which remain, and apply the matrix rule of @sec:cmb-correlated. In units of $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, the mean is 6.674267 with $u = 0.000039$, and $\chi^2 = 88.7$ with 13 degrees of freedom, so $R_\mathrm{B} = 2.61$, twice the limit 1.31. (b) The twelve torsion balances give $6.674355$ with $u = 0.000041$ and $R_\mathrm{B} = 3.59$. The four others give $6.673921$ with $u = 0.000107$ and $R_\mathrm{B} = 3.64$. The groups share no correlated pair, so $u(d) = 0.000114$ and $\zeta = 3.80$. (c) No single value or pair causes the scatter, and no single method does. The values within each kind of experiment disagree as badly as the whole set, and the kinds also disagree. Several experiments must have errors that their budgets do not cover.
:::

::: answer exr:cmb-planck-ccm
(a) Six at or below $5 \times 10^{-8}$, two Kibble balances and four spheres; four at or below $2 \times 10^{-8}$. Yes. (b) 1.92. (c) Every weight changes by the same factor.
:::

::: solution exr:cmb-planck-ccm
(a) At or below $5 \times 10^{-8}$: NRC-17 and NIST-17 among the Kibble balances, and all four spheres. At or below $2 \times 10^{-8}$: NRC-17, NIST-17, IAC-15 and IAC-17. So at least three results from both methods met the first bound, and four met the second; the conditions asked for one (@sec:cmb-planck). (b) The expansion divides every residual by 1.7: $3.26/1.7 = 1.92$, now within 2. (c) Every weight is divided by $1.7^2$, and the mean depends only on the ratios of the weights.
:::

::: answer exr:cmb-lab-result
(a) $\qty{0.45138}{s}$ with $u = \qty{0.63944}{ms}$. (b) $\qty{9.8160}{m/s^2}$ with $u = \qty{0.0304}{m/s^2}$. (c) $\zeta = 0.21$: compatible. (d) $\qty{9.8107}{m/s^2}$ with $u = \qty{0.0163}{m/s^2}$, $R_\mathrm{B} = 0.21$.
:::

::: solution exr:cmb-lab-result
(a) $t = 0.4543 - 0.00291545 = \qty{0.45138455}{s}$. The delay as a rectangle has $u = 0.3/\sqrt{3} = \qty{0.173205}{ms}$, so $u(t) = \sqrt{0.61554^2 + 0.173205^2} = \qty{0.63944}{ms}$. (b) $g = 2 \times 1.000/0.45138455^2 = \qty{9.816047}{m/s^2}$. The sensitivities are $2/t^2 = \qty{9.81605}{s^{-2}}$ and $-4H/t^3 = \qty{-43.4931}{m/s^3}$, so the contributions are $\qty{0.012352}{m/s^2}$ from $H$ and $\qty{0.027811}{m/s^2}$ from $t$, and $u(g) = \qty{0.030431}{m/s^2}$. (c) $d = 9.816047 - 9.808494 = \qty{0.007553}{m/s^2}$, and $u(d) = \sqrt{0.030431^2 + 0.019301^2} = \qty{0.036036}{m/s^2}$, so $\zeta = 0.21$. (d) The weights are $1/0.019301^2 = 2684$ and $1/0.030431^2 = 1080$, so the mean is $\qty{9.8107}{m/s^2}$ with $u = \qty{0.0163}{m/s^2}$, and $R_\mathrm{B} = \lvert \zeta \rvert = 0.21$ (@exr:cmb-birge-two). The corrected ball adds 29 percent of the weight. Chapter 12 makes the correction in full.
:::

::: answer exr:cmb-lab-own
Your own numbers. With the phone at mid-height, the two delays cancel, and $g$ should rise by about 1.3 percent for a fall of 1 m.
:::

::: solution exr:cmb-lab-own
(a) Follow @sec:cmb-free-fall-lab, and expect the phone on the table to give $g$ low by about $2\Delta t/t$, with $\Delta t$ the travel time of the sound from the floor. (b) At mid-height the tap and the landing are each about 0.5 m away, so both sounds are late by about 1.5 ms. The delays cancel in the difference of the two times. The test should now pass if the rest of the budget is right. (c) The conditions are the three of @sec:cmb-weighted-mean: one measurand, here $g$ at one place; independent errors, apart from the shared tape; and right uncertainties, which the test checks.
:::

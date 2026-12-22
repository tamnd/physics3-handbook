---
title: Exercises
---

## Two results and the weighted mean

::: exercise exr:cmb-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Combine the pendulum, $\qty{9.81}{m/s^2}$ with $u = \qty{0.02}{m/s^2}$, and the phone at rest, $\qty{9.78}{m/s^2}$ with $u = \qty{0.04}{m/s^2}$, by the weighted mean. Find its $u$ and the $\zeta$ of the pair. (b) Show that for two independent results whose bars of $\pm u$ touch at their ends, $\zeta$ lies between 1 and $\sqrt{2}$. (c) Show that one more result never raises $u(\bar{x}_\mathrm{w})$ of @eq:cmb-u-wmean. Name the case of this chapter in which the honest uncertainty grew all the same.
:::

::: exercise exr:cmb-scales {level=1 kind=computation}
A parcel is weighed on two kitchen scales (@fig:cmb-exr-scales). The first gives $\qty{1.254}{kg}$ with $u = \qty{0.004}{kg}$, and the second gives $\qty{1.262}{kg}$ with $u = \qty{0.003}{kg}$; the values are simulated. (a) Are the two results compatible? (b) Find their weighted mean and its standard uncertainty. (c) What must be true of the two scales for (b) to hold?
:::

::: figure fig:cmb-exr-scales {fig=f2-08-exr-scales width=0.8}
One parcel on two kitchen scales of @exr:cmb-scales, side by side. The display of the first reads 1.254 kg and that of the second 1.262 kg.
:::

::: exercise exr:cmb-weights-derive {level=2 kind=derivation}
Results $x_1, \ldots, x_n$ of one measurand have independent errors and the standard uncertainties $u(x_i)$. Combine them as $\sum_i a_i x_i$ with $\sum_i a_i = 1$. (a) Write the variance of the combination. (b) Write $a_i = w_i/W + e_i$, with $w_i = 1/u^2(x_i)$, $W = \sum_i w_i$ and $\sum_i e_i = 0$. Show that the variance is $1/W + \sum_i e_i^2 u^2(x_i)$. (c) Conclude that the weighted mean has the smallest variance, and that it is $1/W$.
:::

::: exercise exr:cmb-thermometers {level=1 kind=computation}
Three thermometers stand in one stirred water bath (@fig:cmb-exr-thermometers). A glass thermometer reads 20.4 °C with $u = 0.3$ °C, a calibrated digital probe 20.12 °C with $u = 0.05$ °C, and a cheap digital thermometer 20.6 °C with $u = 0.2$ °C; the readings are simulated. (a) Find the weighted mean and its $u$. (b) Find $\chi^2$ and $R_\mathrm{B}$, and compare $R_\mathrm{B}$ with the 95 percent limit for three results, 1.73. (c) Which thermometer has the largest residual, and what would you do next?
:::

::: figure fig:cmb-exr-thermometers {fig=f2-08-exr-thermometers width=0.8}
The water bath of @exr:cmb-thermometers, with a stirrer and three thermometers in it. A glass thermometer reads 20.4 °C, a digital probe 20.12 °C, and a cheap digital thermometer 20.6 °C.
:::

## Consistency

::: exercise exr:cmb-birge-two {level=2 kind=derivation}
Two independent results $x_1$ and $x_2$ have the standard uncertainties $u_1$ and $u_2$. (a) Show that their $\chi^2$ about the weighted mean is $(x_2 - x_1)^2/(u_1^2 + u_2^2)$. (b) Conclude that $R_\mathrm{B} = \lvert \zeta \rvert$. (c) Check (b) with the pendulum and the falling ball of the lab, independent: $\zeta = -3.39$ and $R_\mathrm{B} = 3.39$.
:::

::: exercise exr:cmb-resistors {level=2 kind=computation}
Five students measure one resistor with five multimeters (@fig:cmb-exr-resistors). In ohms, with the standard uncertainties in brackets, they find 99.82 (0.05), 99.90 (0.08), 99.86 (0.04), 100.31 (0.10) and 99.79 (0.06); the values are simulated. (a) Find the weighted mean, its $u$, $\chi^2$ and $R_\mathrm{B}$. The 95 percent limit for five results is 1.54. (b) Find the residuals in units of each $u$. (c) The fourth student used two wires, where the others used four, and the two leads of that meter read $\qty{0.42}{\Omega}$ when shorted together. Correct the fourth value and repeat (a). (d) Would it have been right to drop the fourth value before the cause was known?
:::

::: figure fig:cmb-exr-resistors {fig=f2-08-exr-resistors width=0.8}
The five values of the resistor of @exr:cmb-resistors, in ohms, each with a bar of one standard uncertainty, against the number of the student. Four values lie between 99.79 and 99.90, and the fourth student's value lies apart at 100.31.
:::

::: exercise exr:cmb-least-squares {level=3 kind=derivation}
Show that the weighted sum of squares $S(c) = \sum_i w_i (x_i - c)^2$ is smallest at $c = \bar{x}_\mathrm{w}$, and that its smallest value is the $\chi^2$ of @eq:cmb-chi2. Then show that $S(c) = \chi^2 + W(c - \bar{x}_\mathrm{w})^2$, and find the values of $c$ at which $S$ exceeds its minimum by 1.
:::

::: exercise exr:cmb-expected-chi2 {level=3 kind=derivation}
Let $x_1, \ldots, x_n$ have independent errors with means zero and variances $u^2(x_i)$ about one true value $\mu$. Show that the expected value of the $\chi^2$ of @eq:cmb-chi2 is $n - 1$. Why is it not $n$?
:::

## Correlated results

::: exercise exr:cmb-corr-derive {level=2 kind=derivation}
(a) Minimize $u^2(\bar{x}) = a^2 u_1^2 + (1 - a)^2 u_2^2 + 2a(1 - a)u_{12}$ over $a$, and derive @eq:cmb-corr-mean. (b) Let $u_2 < u_1$. Show that the weight $a$ of $x_1$ is negative when $r > u_2/u_1$. (c) Show that $u^2(\bar{x}) = 0$ when $r = 1$ and $u_1 \ne u_2$. What does the model claim in that case, and why should you distrust it?
:::

::: exercise exr:cmb-tree {level=2 kind=data}
The lab of @sec:prp-height-lab gave three heights of one tree, $\qty{16.803}{m}$, $\qty{16.595}{m}$ and $\qty{16.328}{m}$ from 8, 15 and 40 m, with $u_\mathrm{c} = \qty{0.169}{m}$, $\qty{0.143}{m}$ and $\qty{0.269}{m}$ (@fig:cmb-exr-tree). All three share the eye height, with $u = \qty{0.02}{m}$ and the coefficient 1, and the zero of the inclination, with $u = 0.3^\circ/\sqrt{3}$. The coefficients of the angle are $\qty{37.271}{m/rad}$, $\qty{30.190}{m/rad}$ and $\qty{45.497}{m/rad}$. (a) Find the three covariances. (b) With a spreadsheet or a short program, find the weights, the mean and its $u$ by the matrix rule of @sec:cmb-correlated. (c) Find the weighted mean and its $u$ as if the heights were independent. (d) The simulated tree is 16.50 m high. How far is each mean from it, in units of its own $u$?
:::

::: figure fig:cmb-exr-tree {fig=f2-08-exr-tree width=0.9}
The tree of @exr:cmb-tree sighted from 8 m, 15 m and 40 m. The three lines of sight start at the same eye height, and the three angles are read with the same phone and the same zero.
:::

## G, h and the lab

::: exercise exr:cmb-g-subset {level=2 kind=data}
Use `codata-g` (the table is in `data/F2/codata-g/extract/`) and a short program. (a) Leave out BIPM-14 and JILA-18, and find the weighted mean of the other fourteen with their correlations, its $u$, $\chi^2$ and $R_\mathrm{B}$. Compare $R_\mathrm{B}$ with 1.31, the 95 percent limit for fourteen results. (b) Split the sixteen values into the twelve from torsion balances and the four from other methods. Find the mean and $R_\mathrm{B}$ of each group, and $\zeta$ of the two means. (c) What do (a) and (b) say about the cause of the scatter?
:::

::: exercise exr:cmb-planck-ccm {level=1 kind=data}
Use `planck-2017`. (a) From its column of relative standard uncertainties, count the values of each method at or below $5 \times 10^{-8}$, and the values at or below $2 \times 10^{-8}$. Did the data meet the first two conditions of the CCM? (b) IAC-17 lies 3.26 of its $u$ from the weighted mean of the eight. What does that become after the expansion by 1.7? (c) Why does the expansion leave the weighted mean where it was?
:::

::: exercise exr:cmb-lab-result {level=2 kind=computation}
Correct the simulated result of the lab for the late sound (@fig:cmb-exr-lab). The mean time was $\bar{t} = \qty{0.4543}{s}$ with $u = \qty{0.61554}{ms}$, and $H = \qty{1.000}{m}$ with $u(H) = \qty{1.2583}{mm}$. The sound of the landing is late by $\qty{2.91545}{ms}$, known to within $\pm\qty{0.3}{ms}$. (a) Find the corrected time and its $u$. (b) Find $g$ and $u(g)$. (c) Test the compatibility of this $g$ with the pendulum, $\qty{9.808494}{m/s^2}$ with $u = \qty{0.019301}{m/s^2}$; neglect the shared tape. (d) If the test passes, find the weighted mean of the two and its $u$, and $R_\mathrm{B}$.
:::

::: figure fig:cmb-exr-lab {fig=f2-08-exr-lab width=0.9}
The timeline of the mean simulated drop of @exr:cmb-lab-result, in ms. The tap starts the clock at 0. The ball lands at 451.4 ms, and its sound reaches the phone 2.9 ms later, at 454.3 ms, when the clock stops.
:::

::: exercise exr:cmb-lab-own {level=2 kind=context}
Do the lab of @sec:cmb-free-fall-lab with your own phone. (a) Report $g$ with its budget, and test it against your pendulum of Chapter 5. (b) Then put the phone at the height of the middle of the fall, beside its path, so that both sounds travel about the same distance. Repeat the drops and the test. (c) Combine the two results by the weighted mean only if the test passes, and say which conditions you checked.
:::

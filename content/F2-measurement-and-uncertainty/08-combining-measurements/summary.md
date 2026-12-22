---
title: Summary
---

- Two results of one measurand are tested by their difference $d = x_2 - x_1$ and its standard uncertainty $u(d)$, with the covariance when they share an input. They have metrological compatibility when the normalized difference satisfies $\lvert \zeta \rvert = \lvert d \rvert/u(d) \le 2$. With normal errors and right uncertainties, the test fails by chance in about one pair in twenty. The phone pendulum and the falling ball give $\zeta = -3.45$ with their shared tape, and $-3.39$ without it.
- For independent results of one measurand with right uncertainties, the weights $w_i = 1/u^2(x_i)$ give the combination with the smallest uncertainty. The weighted mean is $\bar{x}_\mathrm{w} = \sum_i w_i x_i / W$, with $W = \sum_i w_i$, and $u(\bar{x}_\mathrm{w}) = 1/\sqrt{W}$. Three values of $g$ give $\qty{9.81183}{m/s^2}$ with $u = \qty{0.009101}{m/s^2}$, where the plain mean gives 9.8012 m/s² with 0.0138 m/s².
- The chi-square $\chi^2 = \sum_i w_i (x_i - \bar{x}_\mathrm{w})^2$ tests the conditions: for $n$ consistent results its expected value is $n - 1$. The Birge ratio $R_\mathrm{B} = \sqrt{\chi^2/(n - 1)}$ is near 1 then, and its 95 percent limit falls from 1.96 for two results to 1.29 for sixteen. A large $R_\mathrm{B}$ calls first for a cause, then for expanded uncertainties; never drop a result for its value. Adding the falling ball to the three values of $g$ gives $R_\mathrm{B} = 2.38$.
- Two correlated results combine with the weight $a = (u_2^2 - u_{12})/(u_1^2 + u_2^2 - 2u_{12})$. When $r$ exceeds $u_2/u_1$, the mean lies outside both values. Two pendulums with one bent hook give $\qty{9.80894}{m/s^2}$, beyond the better one. A shared error does not average away; for $n$ results the matrix $\mathsf{V}$ gives the weights.
- Sixteen values of $G$, with three correlated pairs, give $6.674300 \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ with $R_\mathrm{B} = 3.61$, and nine values lie more than $2u$ from the mean. CODATA kept them all and expanded every $u$ by 3.9, which gives $6.674\,30(15)$.
- Eight values of $h$ from 2017 give $R_\mathrm{B} = 1.83$. The Kibble balances and the silicon spheres each pass the test of $R_\mathrm{B}$, but their means differ by $\zeta = -2.99$. CODATA expanded every $u$ by 1.7, and its value became the exact $h$ of 2019.
- In the simulated lab, a ball falls 1.000 m in $\bar{t} = \qty{0.4543}{s}$, so $g = \qty{9.690}{m/s^2}$ with $u = \qty{0.029}{m/s^2}$. It is not compatible with the pendulum, so the two are not averaged. The cause is the sound of the landing, which arrives 2.9 ms late and makes $g$ low by 1.3 percent; Chapter 12 corrects it.
- Six wrong ideas turn up often. The plain mean is not fair to the better result, and a result with a large $u$ still tests the others. The farthest result is not always the wrong one. Combining does not always lower $u$, bars that touch do not show a disagreement, and results from one instrument are not independent.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x_i$ | the $i$th result of one measurand | @sec:cmb-two-results |
| $d$ | the difference of two results, $x_2 - x_1$ | @sec:cmb-two-results |
| $\zeta$ | the normalized difference, $d/u(d)$ | @sec:cmb-two-results |
| $a$ | the weight of the first of two results | @sec:cmb-weighted-mean |
| $w_i$ | the weight of the result $x_i$ in a weighted mean, $1/u^2(x_i)$ | @sec:cmb-weighted-mean |
| $W$ | the sum of the weights $w_i$ | @sec:cmb-weighted-mean |
| $\bar{x}_\mathrm{w}$ | the weighted mean of results | @sec:cmb-weighted-mean |
| $n$ | the number of results | @sec:cmb-consistency |
| $\chi^2$ | the weighted sum of the squared residuals of a weighted mean | @sec:cmb-consistency |
| $R_\mathrm{B}$ | the Birge ratio, $\sqrt{\chi^2/(n - 1)}$ | @sec:cmb-consistency |
| $u_{12}$ | the covariance of two results, $u(x_1, x_2)$ | @sec:cmb-correlated |
| $G$ | the Newtonian constant of gravitation | @sec:cmb-big-g |
| $h$ | the Planck constant | @sec:cmb-planck |
| $H$ | the height of a fall | @sec:cmb-free-fall-lab |
| $t$ | the time of fall of a ball | @sec:cmb-free-fall-lab |

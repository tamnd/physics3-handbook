---
title: Exercises
---

## Coverage and degrees of freedom

::: exercise exr:rpt-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Does an interval of $\pm 2u_\mathrm{c}$ always hold the value with 95 percent probability? (b) How many digits of a standard uncertainty should you print? (c) Do two results whose bars of one standard uncertainty do not overlap disagree? (d) Does agreement with the normal gravity of your town show that your budget is right?
:::

::: exercise exr:rpt-rectangular {level=2 kind=derivation}
A quantity is spread evenly from $-a$ to $a$. (a) Show that $u = a/\sqrt{3}$, and that $\pm k u$ holds the fraction $k/\sqrt{3}$ for $k \le \sqrt{3}$. (b) Find the coverage factors for 95 and 99 percent. (c) The sum of two such quantities is triangular, with $u = a\sqrt{2/3}$ and the half-width $2a$. Show that $\pm k u$ holds $1 - (1 - k/\sqrt{6})^2$ for $k \le \sqrt{6}$. Find $k$ for 95 percent and the fraction held by $\pm 2u$. (d) Why does the flatter shape need the smaller $k$? Use @fig:rpt-shapes.
:::

::: exercise exr:rpt-ws-bounds {level=3 kind=derivation}
Use @eq:rpt-welch with $u_\mathrm{c}^2 = \sum u_i^2$ and every $\nu_i$ finite. Write $a_i = u_i^2$. (a) Show that $\nu_\mathrm{eff} \ge \min_i \nu_i$. (b) Use the inequality of Cauchy and Schwarz to show that $\nu_\mathrm{eff} \le \sum_i \nu_i$, with equality when $u_i^2$ is proportional to $\nu_i$. (c) Two groups of five readings have the same $s(\bar{q})$. Find $\nu_\mathrm{eff}$ of the mean of the two group means. Compare it with the $2(5 - 1) = 8$ degrees of freedom of the pooled standard deviation.
:::

::: exercise exr:rpt-five-readings {level=1 kind=computation}
A stopwatch times ten swings of a pendulum five times: 18.02, 17.96, 18.05, 17.99 and 18.03 s. Its display shows 0.01 s, and the starts and stops of the hand are in the scatter. (a) Find the mean, its Type A uncertainty, and the Type B uncertainty of the display as a rectangle. (b) Find $u_\mathrm{c}$, $\nu_\mathrm{eff}$ and $U$ for 95 percent. (c) Give the period with its expanded uncertainty. (d) Why is $\nu_\mathrm{eff}$ barely above 4?
:::

::: exercise exr:rpt-budget {level=2 kind=computation}
A resistance budget has three terms. A calibration certificate gives 2.0 mΩ, taken as exact. Six readings give 3.0 mΩ. A judgement of the temperature effect gives 1.5 mΩ, trusted to about 20 percent. (a) Give each term its $\nu_i$. (b) Find $u_\mathrm{c}$, $\nu_\mathrm{eff}$, $k$ for 95 percent and $U$. (c) Find $U$ with $k = 2$, and the coverage probability that it has.
:::

## Digits, notation and plots

::: exercise exr:rpt-round {level=1 kind=computation}
Round each result by the rules of @sec:rpt-rounding, and write it in the concise form. (a) $\lambda = \qty{632.99139}{nm}$ with $u = \qty{0.0012465}{nm}$. (b) $m = \qty{100.02147}{g}$ with $u = \qty{0.35}{mg}$. (c) $t = \qty{2.6489}{s}$ with $u = \qty{0.1047}{s}$. (d) The speed of light, 299 792 458 m/s.
:::

::: exercise exr:rpt-concise {level=2 kind=data}
Use the table of `codata-g` (in `data/F2/codata-g/extract/`). (a) Write the values of NIST-82, LANL-97 and UWash-00 each as a value and a standard uncertainty, and find their relative uncertainties. Compare them with the column of printed relative uncertainties. (b) CODATA 2022 gives $6.674\,30(15)$ from all sixteen values. Why is its $u_\mathrm{r}$ larger than that of UWash-00? Use @sec:cmb-big-g. (c) Write the value of HUST_T-18 with an expanded uncertainty for $k = 2$.
:::

::: exercise exr:rpt-intermediate {level=2 kind=computation}
A student repeats @ex:rpt-book but rounds the mean to 24.4 mm and $s$ to 0.05 mm before the budget. (a) Find $u_\mathrm{c}$, $\nu_\mathrm{eff}$ and $U$. (b) By how much has the value moved, as a fraction of the correct $U$? (c) Which of the two roundings does more harm?
:::

::: exercise exr:rpt-overlap {level=2 kind=derivation}
Two independent results have the gap $\Delta$. (a) With equal $u$, show that bars of $\pm k u$ overlap exactly when $\lvert \zeta \rvert < k\sqrt{2}$. (b) With unequal $u_1$ and $u_2$, show that bars of $\pm u$ that overlap always have $\lvert \zeta \rvert < \sqrt{2}$. (c) Two results share an input, so that $u(x_1, x_2) > 0$. Does the overlap of their bars become a stricter or a looser guide than $\zeta$? Use @eq:cmb-u-difference.
:::

## The notebook, gravity and the milestone

::: exercise exr:rpt-normal-data {level=1 kind=data}
Use the table of `normal-gravity` (in `data/S14/normal-gravity/extract/`). (a) Find the difference of $\gamma_0$ between Hanoi and Oslo, in m/s² and as a fraction of the value at Hanoi. (b) A pendulum 1 m long is carried from Hanoi to Oslo. By how much does its period change? (c) Near 45°, $\gamma_0$ grows by 0.00091 m/s² per degree. What error of the latitude moves it by $u_\mathrm{d} = \qty{0.00048}{m/s^2}$?
:::

::: exercise exr:rpt-free-air {level=2 kind=derivation}
Take the Earth as a sphere of radius $R$ and mass $M$, with no spin, so that $g(h) = GM/(R + h)^2$. (a) Expand $g(h)$ to second order in $h/R$. (b) With $g = \qty{9.806198}{m/s^2}$ and $R = \qty{6371}{km}$, find the two terms at $h = \qty{1}{km}$, and compare them with the $\qty{3.086e-6}{s^{-2}}$ and the $\qty{7.2e-7}{m/s^2}$ of @sec:rpt-gravity-model. (c) The tower Burj Khalifa in Dubai, at 25.2° N, is 828 m high. Use @eq:rpt-gamma-h to find how much less a gravimeter reads at its top than at its foot.
:::

::: exercise exr:rpt-improve {level=2 kind=computation}
The final budget of @tbl:rpt-final misses the aim $u_\mathrm{r} = 10^{-3}$. (a) The balance point of the phone is found to within $\pm 0.5$ mm instead of $\pm 2$ mm. The row of $d$ falls from 0.007840 to 0.003201 m/s². Find the new $u_\mathrm{c}$, $u_\mathrm{r}$, $\nu_\mathrm{eff}$ and $U$ for $k = 2$. (b) A tape of a better class halves the row of the tape class as well. Find $u_\mathrm{c}$, $u_\mathrm{r}$ and $\nu_\mathrm{eff}$ again. (c) Is the aim reached? Which row would you work on next?
:::

::: exercise exr:rpt-mc-spread {level=3 kind=derivation}
The trials of @sec:rpt-milestone-lab have a standard deviation of 0.014908 m/s², 4 percent above $u_\mathrm{c}$. (a) A scaled $t$ variable is $s\,T$, where $T$ has Student's $t$ distribution with $\nu$ degrees of freedom. Show that its variance is $s^2 \nu/(\nu - 2)$ for $\nu > 2$. (b) Use @tbl:rpt-final to predict the standard deviation of the trials. (c) Compare your answer with the trials. Why does the Welch-Satterthwaite formula give $t_{95}$ below 2 while the trials need a factor above 2?
:::

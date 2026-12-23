---
title: Two results
---

Take the two values of $g$ from the opening. The phone pendulum of Chapter 5, with the covariance of its two lengths from Chapter 7, gives $g_1 = \qty{9.8085}{m/s^2}$ with $u = \qty{0.0193}{m/s^2}$. A steel ball dropped from 1 m and timed by sound gives $g_2 = \qty{9.6905}{m/s^2}$ with $u = \qty{0.0290}{m/s^2}$. The second value comes from the simulated readings of the lab in @sec:cmb-free-fall-lab. The two differ by 0.118 m/s². Is that gap large?

## The difference and its uncertainty

Chapter 1 answered this question for independent results. Two results $x_1$ and $x_2$ of one measurand have the difference $d = x_2 - x_1$. If both are right, $d$ scatters about zero, with a standard uncertainty that comes from those of $x_1$ and $x_2$. The difference is a linear model with the sensitivity coefficients $-1$ and $+1$. So the law with the covariance (@eq:cov-sum-difference) gives
$$ u^2(d) = u^2(x_1) + u^2(x_2) - 2\,u(x_1, x_2) . $$ {#eq:cmb-u-difference}
For independent results the covariance is zero, and this is @eq:msr-u-difference of Chapter 1. When the two share an error, the shared part cancels in $d$, and $u(d)$ shrinks.

The size of $d$ only means something against $u(d)$. So divide one by the other:
$$ \zeta = \frac{x_2 - x_1}{u(d)} . $$ {#eq:cmb-zeta}
This *normalized difference* counts the difference in units of its own standard uncertainty. Proficiency tests between laboratories call it the zeta score. Some of them use expanded uncertainties with $k = 2$ in place of $u$. That ratio is called $E_n$, and it equals $\zeta/2$ when both results use $k = 2$.

## Metrological compatibility

When is a difference small enough to count as agreement? The VIM gives a name to results that agree within their uncertainties. A set of results of one measurand has **metrological compatibility** when, for every pair, the difference is smaller than a chosen multiple of its standard uncertainty [@jcgm2012vim]. As in Chapter 1, this book takes the multiple 2:
$$ \lvert \zeta \rvert \le 2 . $$ {#eq:cmb-compatible}
The test makes sense only under three conditions. The two results must be of the same measurand, such as $g$ at one place. Their uncertainties must be standard uncertainties from complete budgets. And $u(d)$ must include the covariance whenever the two share an input. With these conditions and normal errors, $\lvert \zeta \rvert$ exceeds 2 by chance in about one pair in twenty (@sec:dis-gaussian). So a failed test does not show that a result is wrong, but it is a signal to look for a cause.

@fig:cmb-two-results shows both outcomes. The classmate's pendulum of @sec:cmb-weighted-mean gives $\qty{9.8160}{m/s^2}$ with $u = \qty{0.0108}{m/s^2}$, and it agrees with the phone pendulum: $\zeta = 0.34$. The falling ball does not.

::: figure fig:cmb-two-results {fig=f2-08-two-results width=1}
Two pairs of results for $g$, each dot with a bar of one standard uncertainty, in m/s². (a) The phone pendulum, 9.8085, and a classmate's pendulum, 9.8160 (simulated): the difference is 0.34 times its standard uncertainty, so the two are compatible. (b) The phone pendulum and the falling ball, 9.6905 (simulated): the difference is $-3.39$ times its standard uncertainty, so they are not.
:::

::: example ex:cmb-difference (The pendulum and the falling ball)
Test the compatibility of the pendulum, $g_1 = \qty{9.808494}{m/s^2}$ with $u(g_1) = \qty{0.0193009}{m/s^2}$, and the falling ball, $g_2 = \qty{9.690463}{m/s^2}$ with $u(g_2) = \qty{0.0289525}{m/s^2}$ (simulated). Do it first for independent results. Then add the one error they share. Both used the same steel tape, whose class error has the standard uncertainty $\qty{0.288675}{mm}$ in every length it reads.

*Estimate.* The difference is about 0.12 m/s², and $u(d)$ is near $\sqrt{0.02^2 + 0.03^2} = 0.036$ m/s². That is about 3.3 times, beyond the limit of 2.

*Solve.* The difference is $d = 9.690463 - 9.808494 = \qty{-0.118031}{m/s^2}$. For independent results, $u(d) = \sqrt{0.0193009^2 + 0.0289525^2} = \qty{0.034796}{m/s^2}$, and $\zeta = -3.39$.

Now the tape. Its class error $\delta_\mathrm{c}$ enters both lengths of the pendulum, the thread and the distance to the centre of mass. It also enters the height $H$ of the fall. A change of 1 m in either length of the pendulum changes $g_1$ by $\qty{12.1613}{m/s^2}$ (@ex:cov-pendulum). So the sensitivity of $g_1$ to $\delta_\mathrm{c}$ is $\qty{24.3226}{s^{-2}}$. The fall gives $g_2 = 2H/t^2$, so the sensitivity of $g_2$ is $g_2/H = \qty{9.69046}{s^{-2}}$. By @eq:cov-shared,
$$ u(g_1, g_2) = 24.3226 \times 9.69046 \times (0.288675 \times 10^{-3})^2\ \mathrm{(m/s^2)^2} = 1.9641 \times 10^{-5}\ \mathrm{(m/s^2)^2} , $$
and $r = 1.9641 \times 10^{-5}/(0.0193009 \times 0.0289525) = 0.035$. @eq:cmb-u-difference gives
$$ u(d) = \sqrt{0.0193009^2 + 0.0289525^2 - 2 \times 1.9641 \times 10^{-5}}\ \mathrm{m/s^2} = \qty{0.034227}{m/s^2} , $$
and $\zeta = -0.118031/0.034227 = -3.45$.

*Check.* The shared tape is a small part of each budget, so it changes $u(d)$ by less than 2 percent. Its sign is right: a shared error cancels in a difference, so $u(d)$ falls and $\lvert \zeta \rvert$ grows. @fig:cmb-difference draws both cases.

*Meaning.* Either way the difference is more than three times its standard uncertainty. The two results are not compatible, so at least one of them has an error that its budget does not cover. @sec:cmb-free-fall-lab finds it.
:::

::: figure fig:cmb-difference {fig=f2-08-difference width=1 interactive=compatibility}
The difference of the falling ball and the pendulum, $d = \qty{-0.1180}{m/s^2}$, with a bar of $\pm 2u(d)$ about it, against the dashed line at zero. (a) Treated as independent: $u(d) = \qty{0.0348}{m/s^2}$ and $\zeta = -3.39$. (b) With the shared tape: $u(d) = \qty{0.0342}{m/s^2}$ and $\zeta = -3.45$. In both panels the bar misses zero. In the online figure, sliders set the two values, their uncertainties and their correlation coefficient, and the figure gives $\zeta$.
:::

## When the shared part is large

The tape barely mattered here, because its class error is small next to the timing of the fall. A shared error can also dominate. Suppose two results come from one instrument whose calibration error is most of each budget. Then $r$ is close to 1, $u(d)$ can be many times smaller than for independent results, and the test becomes much stricter. Two thermometers read together in one bath are the example of Chapter 7: their difference was known ten times better than either mean. Treating such results as independent makes $u(d)$ too large, so results that disagree can pass the test.

::: check chk:cmb-two-results
1. Two independent results are $\qty{1.503}{m}$ and $\qty{1.497}{m}$, each with $u = \qty{0.002}{m}$. Find $\zeta$. Are they compatible?
2. Two results have $u(x_1) = 3$, $u(x_2) = 4$ and $r = 0.5$, in the same unit. Find $u(d)$, and compare it with the value for independent results.
3. Why must the two results be of the same measurand for the test to mean anything?
:::

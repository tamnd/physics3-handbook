---
title: Covariance and the correlation coefficient
---

The budget of @sec:cov-shared-error lost a fact: the two lengths share most of their error. How do we write that fact down? A standard uncertainty describes one estimate. It is the standard deviation of the error you might have made. A pair of estimates needs one more number, which says how their two errors vary together. That number is a covariance.

## The covariance of two errors

How can one number tell whether two errors move together? Multiply them. For two errors $\delta_1$ and $\delta_2$ with mean zero, the covariance is the mean of their product over the distribution you assign to them:
$$ \operatorname{Cov}(\delta_1, \delta_2) = \operatorname{E}(\delta_1 \delta_2) . $$ {#eq:cov-cov}
If the two errors tend to have the same sign, the product is mostly positive, and so is the covariance. If they tend to have opposite signs, it is negative. But if the sign of one tells you nothing about the other, the products cancel on average, and the covariance is zero. The covariance of an error with itself is its variance.

Now apply this to two estimates $x_1$ and $x_2$. The covariance of their errors is the **estimated covariance**, written $u(x_1, x_2)$ [@jcgm2008gum]. It is symmetric, $u(x_1, x_2) = u(x_2, x_1)$, and $u(x, x) = u^2(x)$. Its unit is the product of the units of the two estimates. You find it as you find a standard uncertainty. Type A takes it from paired readings, and Type B from a model of the shared cause.

## The correlation coefficient

A covariance is hard to read. Is it large or small? That depends on the units and on the two uncertainties. So divide it by the two standard uncertainties:
$$ r(x_1, x_2) = \frac{u(x_1, x_2)}{u(x_1)\, u(x_2)} . $$ {#eq:cov-r}
This is the correlation coefficient of the two estimates. It is a pure number, and it always lies between $-1$ and $+1$. The bound comes from the inequality of Cauchy and Schwarz. The mean of a product cannot exceed the product of the root mean squares (math3:P1, Chapter 7). At $r = +1$ one error is a fixed positive multiple of the other, and at $r = -1$ a fixed negative multiple. At $r = 0$ the errors are uncorrelated. Independent errors are uncorrelated, but @sec:cov-misconceptions shows that the converse fails.

What does a value of $r$ look like? @fig:cov-clouds draws simulated pairs of errors for four values. Each cloud has the same spread along each axis, so only the covariance changes.

::: figure fig:cov-clouds {fig=f2-07-clouds width=1 interactive=correlation-cloud}
Simulated pairs of errors $(\delta_1, \delta_2)$, 400 in each panel, each error with the standard deviation 1. (a) $r = -0.8$: the cloud runs down to the right. (b) $r = 0$: a round cloud. (c) $r = 0.5$: an oval tilted up. (d) $r = 0.93$, the value of the two lengths on one tape: a narrow oval close to a line. The dashed ellipse in each panel encloses about 39 percent of the points.
:::

## From a shared input

Where does a covariance come from? For the tape, it comes from the one scale factor in both lengths. In general, let two errors share one cause as in @eq:cov-tape-errors: $\delta_1 = a\,\delta_s + \varepsilon_1$ and $\delta_2 = b\,\delta_s + \varepsilon_2$. Here $a$ and $b$ are constants, and $\delta_s$ is the shared error, with the standard uncertainty $u_s$. To find their covariance, multiply out the product and take the mean of each term. If $\delta_s$, $\varepsilon_1$ and $\varepsilon_2$ are independent, every term but one has the mean zero, and
$$ u(x_1, x_2) = a\, b\, u_s^2 . $$ {#eq:cov-shared}
The rule holds when there is one shared cause, when it enters each estimate linearly, and when it is independent of the other errors. With several shared causes, each adds its own term $a b u_s^2$.

For the tape, $a = L_1$, $b = L_2$ and $u_s = u(k)$, so
$$ u(L_1, L_2) = 1.200 \times 0.800 \times \Bigl( \frac{0.002}{\sqrt{3}} \Bigr)^2\ \mathrm{m^2} = \qty{1.28e-6}{m^2} = \qty{1.28}{mm^2} , $$
and with the uncertainties of @sec:cov-shared-error,
$$ r(L_1, L_2) = \frac{1.28}{1.41774 \times 0.97125} = 0.930 . $$
The simulated cloud of 400 tapes in @fig:cov-opening has $r = 0.934$, close to it. The caliper of @ex:cov-caliper shares an offset instead, so $a = b = 1$ and $u(D, H) = u_0^2 = (0.02/\sqrt{3})^2\ \mathrm{mm^2} = \qty{1.3333e-4}{mm^2}$. The two uncertainties are equal, so $r(D, H) = 0.011547^2/0.011902^2 = 0.941$, the shared fraction of each variance.

## From paired readings

Often no model of the shared cause is at hand, but the readings show it. When two quantities are read together $n$ times, in pairs, the readings give a Type A covariance. The experimental covariance of the readings is
$$ s(q, w) = \frac{1}{n - 1} \sum_{k=1}^{n} (q_k - \bar{q})(w_k - \bar{w}) , $$ {#eq:cov-s-qw}
the companion of the experimental variance (@eq:rep-s). The covariance of the two means is that of the readings divided by $n$, as for a variance (@eq:rep-standard-error):
$$ s(\bar{q}, \bar{w}) = \frac{s(q, w)}{n} . $$ {#eq:cov-s-means}
The rule needs readings taken in pairs at the same moments, and pairs that are independent of one another [@jcgm2008gum]. Readings of two quantities taken at different times do not form pairs, and @eq:cov-s-qw does not apply to them.

::: example ex:cov-thermometers (Two thermometers in one bath)
Two thermometers, A and B, hang side by side in a water bath. You read both at the same moments, six times, while the bath drifts slowly upwards. The simulated readings, in °C, are 40.14, 40.12, 40.23, 40.34, 40.33, 40.36 for A and 39.94, 39.95, 40.06, 40.15, 40.15, 40.20 for B. Find the standard uncertainty of each mean, their covariance and their correlation coefficient.

*Estimate.* From the first reading to the last, column A rises by 0.22 °C and column B by 0.26 °C. That is the drift of the bath, and both thermometers see it. So the covariance is positive and $r$ is close to 1.

*Solve.* The means are $\bar{A} = 40.25333$ °C and $\bar{B} = 40.07500$ °C. @eq:rep-s gives $s(A) = 0.105767$ °C and $s(B) = 0.110408$ °C, so $u(\bar{A}) = 0.105767/\sqrt{6} = 0.043179$ °C and $u(\bar{B}) = 0.110408/\sqrt{6} = 0.045074$ °C. The sum of the products of the deviations is $\qty{0.0579}{K^2}$, so $s(A, B) = 0.0579/5\ \mathrm{K^2} = \qty{0.01158}{K^2}$ and, by @eq:cov-s-means, $u(\bar{A}, \bar{B}) = \qty{0.00193}{K^2}$. Then
$$ r(\bar{A}, \bar{B}) = \frac{0.00193}{0.043179 \times 0.045074} = 0.9916 . $$

*Check.* The correlation coefficient of the means equals that of the readings, $0.01158/(0.105767 \times 0.110408)$, because the factor $1/n$ cancels. @fig:cov-thermometers shows the two columns moving together. @sec:cov-law uses this covariance for the difference $\bar{A} - \bar{B}$.
:::

::: figure fig:cov-thermometers {fig=f2-07-thermometers width=1}
The simulated readings of two thermometers read together six times in one bath that drifts. (a) The readings of A, upper, and of B, lower, against the number of the reading, in °C. A rises by 0.22 °C and B by 0.26 °C. (b) The deviation of each reading of B from its mean against that of A, in °C, one point for each pair. The six points lie close to a line of slope 1, with $r = 0.99$.
:::

::: check chk:cov-covariance
1. Two estimates have $u(x_1) = 0.2$, $u(x_2) = 0.5$ and $u(x_1, x_2) = 0.06$. Find $r(x_1, x_2)$.
2. A tape has $u(k) = 0.001$. Find the covariance of two lengths of 2.000 m and 3.000 m read with it.
3. Can two estimates have $u(x_1) = 1$, $u(x_2) = 2$ and $u(x_1, x_2) = 3$? Why not?
:::

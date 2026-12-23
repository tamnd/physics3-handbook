---
title: Degrees of freedom
---

Two points always lie on a line, so their residuals are zero, whatever the scatter. A third point is the first that can disagree. That is the idea behind the degrees of freedom: a fit spends some of the points on its parameters, and only the rest can test it.

## Counting

A fit with $n_\mathrm{p}$ free parameters to $n$ independent points has
$$ \nu = n - n_\mathrm{p} $$ {#eq:gof-dof}
degrees of freedom. A line has $n_\mathrm{p} = 2$, so $\nu = n - 2$. A weighted mean has one parameter and $\nu = n - 1$, as in @sec:cmb-consistency. A quadratic has three. A line forced through the origin has one.

Why does each parameter cost one? The fit moves the line toward the points until the residuals obey two conditions, $\sum_i w_i d_i = 0$ and $\sum_i w_i x_i d_i = 0$. These are the normal equations of @sec:lsq-weighted. So the $n$ residuals are not free: two of them follow from the others. The fit also makes $\chi^2$ smaller than the sum about the true line would be. On average it removes exactly one unit of $\chi^2$ for each parameter, which is why the mean is $n - n_\mathrm{p}$ and not $n$. @fig:gof-histograms used $n = \nu + 2$ points for this reason.

The count needs independent points. Twenty readings that share one error from a single calibration are not twenty independent points. A parameter that you fixed before the fit, such as an intercept set to zero, costs nothing.

## The reduced chi-square

Dividing by $\nu$ gives a number that is near 1 for every $\nu$, the **reduced chi-square** $\chi^2/\nu$. It is the square of the Birge ratio of Chapter 8, $R_\mathrm{B}^2 = \chi^2/\nu$. For the pendulum, $\chi^2/\nu = 1.58/4 = 0.40$.

Its spread is the part that writers forget. By @eq:gof-mean-spread the standard deviation of $\chi^2/\nu$ is $\sqrt{2\nu}/\nu = \sqrt{2/\nu}$. For four degrees of freedom that is 0.71, so a reduced chi-square of 0.4 or 1.7 is ordinary. @fig:gof-reduced-band shows the range that holds 95 percent of the values. For $\nu = 4$ it runs from 0.12 to 2.79. For $\nu = 10$ it narrows to 0.32 to 2.05, and for $\nu = 30$ to 0.56 to 1.57.

::: figure fig:gof-reduced-band {fig=f2-10-reduced-band width=0.9}
The reduced chi-square $\chi^2/\nu$ against the degrees of freedom $\nu$ from 1 to 50, for a right model with right uncertainties. The shaded band holds 95 percent of the values, between the 2.5th and the 97.5th percentiles of the chi-square distribution divided by $\nu$. The solid line is the median. At $\nu = 4$ the band runs from 0.12 to 2.79, at $\nu = 10$ from 0.32 to 2.05, and at $\nu = 30$ from 0.56 to 1.57. A dashed line marks 1. A cross marks the pendulum fit at $\nu = 4$, $\chi^2/\nu = 0.40$, inside the band.
:::

So the reduced chi-square is a convenient scale, but it is not a verdict by itself. Always give $\chi^2$ and $\nu$ together. From the pair, the reader can find the probability of @sec:gof-reading, and nothing is lost.

::: check chk:gof-degrees-of-freedom
1. How many degrees of freedom has a quadratic fit to 15 points? A line forced through the origin with 15 points?
2. A fit has $\chi^2/\nu = 1.4$ with $\nu = 4$. Is that unusual? With $\nu = 400$?
3. Why does a line through two points have no degrees of freedom left?
:::

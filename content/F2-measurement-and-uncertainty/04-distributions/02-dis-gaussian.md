---
title: The Gaussian
---

The bell of @fig:dis-opening has a formula. The Gaussian, or normal, distribution with mean $\mu$ and standard deviation $\sigma$ has the density
$$ f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left[ -\frac{(x - \mu)^2}{2\sigma^2} \right] . $$ {#eq:dis-gaussian}
Two numbers fix it. The mean $\mu$ puts the peak, and $\sigma$ sets the width: the curve turns from concave to convex at $\mu \pm \sigma$, and its full width at half the peak height is $2\sqrt{2\ln 2}\,\sigma = 2.355\sigma$. The peak height $1/(\sigma\sqrt{2\pi})$ falls as the width grows, so that the area stays 1. With the variable $z = (x - \mu)/\sigma$, every Gaussian becomes the standard one with mean 0 and standard deviation 1.

## Three numbers to remember

The areas within $\pm\sigma$, $\pm 2\sigma$ and $\pm 3\sigma$ of the mean are
$$ P(|z| < 1) = 0.683 , \qquad P(|z| < 2) = 0.954 , \qquad P(|z| < 3) = 0.997 , $$ {#eq:dis-gaussian-fractions}
computed from the error function, $P(|z| < k) = \operatorname{erf}(k/\sqrt{2})$. @fig:dis-gaussian-bands shades them. They hold only for a Gaussian. For other shapes the fractions differ, as @sec:dis-uniform shows for the rectangle. The interval $\pm 1.960\sigma$ holds 95.0 percent, a number that comes back with coverage intervals in Chapter 13.

::: figure fig:dis-gaussian-bands {fig=f2-04-gaussian-bands width=1 interactive=gaussian-bands}
The standard Gaussian density against $z = (x - \mu)/\sigma$, computed from @eq:dis-gaussian. (a) The bands within $\pm 1$, $\pm 2$ and $\pm 3$ standard deviations, shaded from dark to light, with the areas 0.683, 0.954 and 0.997. (b) Gaussians of one mean and three standard deviations, $\sigma$, $2\sigma$ and $\sigma/2$: the wider the curve, the lower its peak.
:::

The simulated readings of the phone follow these fractions. Of the 10 000 readings, 68.2 percent lie within $\pm s$ of their mean and 95.6 percent within $\pm 2s$. There are 32 readings beyond $\pm 3s$, where the Gaussian expects 27, with a scatter of about $\sqrt{27} = 5$ (@sec:dis-poisson).

## The tails

Far from the mean the Gaussian falls fast. Beyond $\pm 3\sigma$ lie 0.27 percent of the readings, one in 370. Beyond $\pm 4\sigma$ lie $6.3 \times 10^{-5}$, one in 16 000. Beyond $\pm 5\sigma$ lie $5.7 \times 10^{-7}$, one in 1.7 million. A linear plot shows nothing out there, so @fig:dis-tails uses a logarithmic axis. On it the Gaussian is a parabola that plunges, while other shapes do not: the rectangle stops dead, and a heavy-tailed shape falls slowly.

::: figure fig:dis-tails {fig=f2-04-tails width=0.8}
The probability of a reading more than $k$ standard deviations from the mean, on a logarithmic axis, against $k$ from 0 to 5, computed from formulas for three distributions of one standard deviation. Gaussian: it falls from 0.32 at $k = 1$ to $5.7 \times 10^{-7}$ at $k = 5$. Rectangular: zero beyond $k = \sqrt{3}$. A Student $t$ distribution with three degrees of freedom, scaled to the same standard deviation: it falls only to 0.014 at $k = 3$ and 0.0032 at $k = 5$.
:::

The speed of that fall is a strong claim about errors, and real errors often break it. A slip of the thumb, a door that slams during a reading, or a digit typed wrong gives readings far out in the tails, and they come far more often than one in 370. The Gaussian is a model of the many small errors of @sec:dis-clt, not of blunders. Before you use @eq:dis-gaussian-fractions on your readings, look at their shape.

::: example ex:dis-two-sigma (Twenty readings and two standard deviations)
Twenty independent readings have Gaussian errors with standard deviation $\sigma$. How many do you expect more than $2\sigma$ from the mean $\mu$, and how likely is it that at least one is that far out?

*Estimate.* About one in twenty lies beyond $2\sigma$, so about one of the twenty.

*Solve.* A reading lies beyond $2\sigma$ with probability $1 - 0.9545 = 0.0455$. The expected number in 20 is $20 \times 0.0455 = 0.91$. All twenty lie within $2\sigma$ with probability $0.9545^{20} = 0.394$, so at least one lies outside with probability $0.606$.

*Check.* More often than not, one of twenty good readings lies beyond $2\sigma$. Such a reading is no sign of a mistake; Chapter 3 kept far readings that had no known cause (@sec:rep-misconceptions).
:::

## Is it Gaussian? The normal probability plot

A histogram of twenty readings is too ragged to judge a shape. A better picture is the normal probability plot. Sort the $n$ readings, and plot the $k$-th smallest against the value $z_k$ that a standard Gaussian leaves below it with probability $(k - \tfrac12)/n$. If the readings are Gaussian, the points lie near a straight line with slope $\sigma$ and the value $\mu$ at $z = 0$. If the tails are short, as for rounded readings, the ends bend toward the middle; if the tails are heavy, they bend away. @fig:dis-normal-plot shows both cases.

::: figure fig:dis-normal-plot {fig=f2-04-normal-plot width=1}
Normal probability plots of 50 simulated readings each, the reading against the Gaussian quantile $z_k$. (a) Readings with Gaussian errors: the points lie near the line. (b) Readings with rectangular errors of the same standard deviation: the ends bend toward the middle. (c) Readings with heavy-tailed errors, from a Student $t$ distribution with three degrees of freedom: the ends bend away from the line.
:::

## The mean of a few readings

The fractions of @eq:dis-gaussian-fractions use the true $\sigma$. In practice you know only $s$, from the same few readings. Take $n$ independent readings with Gaussian errors of one mean $\mu$ and one $\sigma$, and form
$$ t = \frac{\bar{q} - \mu}{s(\bar{q})} . $$ {#eq:dis-student-t}
Because $s(\bar{q})$ scatters from one set of readings to the next, $t$ scatters more than $z$. It follows the Student $t$ distribution with $\nu = n - 1$ degrees of freedom, whose density is proportional to $(1 + t^2/\nu)^{-(\nu + 1)/2}$. Its tails are heavier than the Gaussian's, and they shrink toward it as $\nu$ grows.

So the interval $\bar{q} \pm 2s(\bar{q})$ holds $\mu$ less often than 95.4 percent: with probability 0.884 for five readings, 0.923 for ten and 0.940 for twenty. For 95 percent, ten readings need $\pm 2.262\, s(\bar{q})$ and five need $\pm 2.776\, s(\bar{q})$. All of these numbers rest on the conditions above; for errors that are not Gaussian, the central limit theorem of @sec:dis-clt helps only when $n$ is large. Chapter 13 uses the $t$ distribution to choose coverage factors.

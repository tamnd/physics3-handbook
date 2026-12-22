---
title: Type A evaluation
---

A **Type A evaluation** of uncertainty finds a standard uncertainty by a statistical analysis of measured values taken under stated conditions [@jcgm2012vim]. Its simplest case is the mean of repeated readings, and it takes three steps.

1. Take $n$ independent readings under repeatability conditions, and plot them in order and as a dot plot.
2. Take the mean $\bar{q}$ as the estimate (@eq:rep-mean).
3. Take $u(\bar{q}) = s(\bar{q}) = s(q_k)/\sqrt{n}$ as its standard uncertainty (@eq:rep-standard-error), with $\nu = n - 1$ degrees of freedom.

The conditions are those of @sec:rep-standard-error: independent readings, one distribution, and a scatter large against the resolution. Record what you held fixed and what you let change, because the Type A uncertainty covers only the errors that changed while you repeated.

A Type A uncertainty is no more real than a Type B one. Both are standard deviations of a distribution that describes what you know. In a Type A evaluation that knowledge comes from the scatter of the readings; in a Type B one, from a certificate, a specification or the resolution (@sec:ins-type-b). A complete result usually needs both. The ten timings of a swing have a Type A term from the clicks, and a Type B term for anything every timing shares, such as a stopwatch that runs fast.

## How well $u$ is known

A Type A uncertainty comes from a finite set of readings, so it is uncertain itself. By @eq:rep-rel-s, its relative standard uncertainty is about $1/\sqrt{2\nu}$ with $\nu = n - 1$, if the errors are close to normal. The table gives values.

| $n$ | 2 | 3 | 5 | 10 | 20 | 50 |
| --- | --- | --- | --- | --- | --- | --- |
| $\nu = n - 1$ | 1 | 2 | 4 | 9 | 19 | 49 |
| $1/\sqrt{2\nu}$ | 0.71 | 0.50 | 0.35 | 0.24 | 0.16 | 0.10 |

With five readings the uncertainty is known to about a third of itself. Quote it to one significant figure, or two if the first is 1 or 2.

::: example ex:rep-five-readings (An uncertainty from five readings)
Five timings of ten swings with a stopwatch are 17.96, 18.05, 17.99, 18.00 and 17.83 s (simulated readings). Find the period, its Type A standard uncertainty, and how well that uncertainty is known.

*Estimate.* The timings spread over about 0.2 s, so $s$ is near 0.08 s, $s(\bar{q})$ near 0.04 s, and the period is uncertain by about 4 ms.

*The mean and $s$.* The mean is $\bar{q} = 17.966$ s. The deviations are $-0.006$, $0.084$, $0.024$, $0.034$ and $-0.136$ s, with the sum of squares $0.027\,32\ \mathrm{s}^2$. So $s(q_k) = \sqrt{0.02732/4}\ \mathrm{s} = 0.0826$ s.

*The mean of the period.* $s(\bar{q}) = \qty{0.08264}{s}/\sqrt{5} = \qty{0.0370}{s}$ for ten swings, so $T = \qty{1.7966}{s}$ with $u(T) = \qty{0.00370}{s}$.

*How well it is known.* With $\nu = 4$, $u(T)$ is uncertain by about $1/\sqrt{8} = 35$ percent: anywhere from about 2.4 ms to 5 ms would not be surprising. Write $T = 1.797(4)$ s.

*Check.* The value of $u$ is near the 0.0707 s/10 = 7 ms of a single timing of ten swings divided by $\sqrt{5}$, which is 3.2 ms (@ex:rep-ten-swings).
:::

The few degrees of freedom of a small $n$ matter most when you turn $u$ into an interval with a stated probability. Chapter 13 does it with the $t$ distribution: with $\nu = 4$, the interval that holds 95 percent is $\pm 2.78\,u$, not $\pm 1.96\,u$. If the readings are few but you have a larger earlier set taken under the same conditions, the GUM lets you take $s$ from the earlier set, with its larger $\nu$ [@jcgm2008gum]. That pooled $s$ is valid only if the conditions are the same.

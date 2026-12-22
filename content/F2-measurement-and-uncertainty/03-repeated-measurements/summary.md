---
title: Summary
---

- Repeated readings scatter because some errors change from one reading to the next. In a hand timing the two clicks dominate, about 0.07 s against a resolution of 0.01 s. Repeatability conditions keep the procedure, operator, system and place; reproducibility conditions let some of them change, and the spread then grows. Plot readings in order and as a dot plot before computing anything.
- The mean $\bar{q}$ is the estimate. It makes the sum of squared deviations smallest, $S(c) = S(\bar{q}) + n(c - \bar{q})^2$, for any list of numbers. The median changes little when one reading is bad: one missed stop moves the mean of ten timings by 0.10 s and the median by 0.015 s.
- The experimental standard deviation $s(q_k)$ uses the divisor $n - 1$, because the mean uses one of the $n$ degrees of freedom; then $s^2$ is right on average. It estimates the spread $\sigma$ of single readings and settles, not falls, as $n$ grows. For normal errors it is known to about $1/\sqrt{2(n - 1)}$.
- The standard deviation of the mean is $s(\bar{q}) = s/\sqrt{n}$ if the readings are independent, from one distribution, and scattered more than the resolution. A floor from the resolution, a drift, or a correlation $\rho$ stops the law; with equal correlation the variance of the mean tends to $\rho\sigma^2$. One timing of ten swings beats ten timings of one swing by $\sqrt{10}$, and the mean of ten lap times equals it, since neighbouring laps are correlated by $-1/2$.
- A Type A evaluation takes $u(\bar{q}) = s(\bar{q})$ with $\nu = n - 1$. It covers only the errors that changed while you repeated; errors that every reading shares need Type B terms.
- Cavendish's 29 densities of the Earth give $5.448(41)$. The 23 made with the second wire give $5.483(40)$, within one standard uncertainty of the modern 5.513. His third value was a misprint that moved his mean by 0.035.
- In the simulated lab, twenty timings of one swing give a period of 1.797(16) s, and twenty timings of ten swings give 1.7974(14) s. That is 1.5 standard uncertainties from the phone's 1.7952(2) s, so the two are compatible.
- Six misconceptions are to be avoided: $s$ does not fall with $n$, and the uncertainty of a mean has a floor. Far readings are not dropped without a cause, and $n - 1$ matters for small $n$. The spread of the readings is not the uncertainty of the mean, and repeating does not remove shared errors.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q_k$ | the $k$th of $n$ repeated readings | @sec:rep-mean |
| $n$ | the number of readings | @sec:rep-mean |
| $\bar{q}$ | the mean of the readings | @sec:rep-mean |
| $S(c)$ | the sum of squared deviations from a trial value $c$ | @sec:rep-mean |
| $s(x)$ | the experimental standard deviation of $x$, as $s(q_k)$ of single readings and $s(\bar{q})$ of the mean | @sec:rep-standard-deviation |
| $\sigma$ | the standard deviation of the distribution of readings | @sec:rep-standard-deviation |
| $\mu$ | the centre of the distribution of readings | @sec:rep-standard-deviation |
| $\nu$ | the degrees of freedom, here $n - 1$ | @sec:rep-standard-deviation |
| $\rho$ | the correlation coefficient of two readings | @sec:rep-standard-error |
| $\sigma_\mathrm{c}$ | the standard deviation of the error of one click | @sec:rep-standard-error |
| $b$ | a shared error of every timing | @sec:rep-pendulum-timing-lab |

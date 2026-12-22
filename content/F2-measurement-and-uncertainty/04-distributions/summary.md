---
title: Summary
---

- A histogram of $N$ readings in bins of width $\Delta$ estimates the probability density, $\hat{f}_j = n_j/(N\Delta)$. The bin width trades scatter, about $\sqrt{n_j}$ in a bin, against detail. The density gives probabilities as areas, and its mean $\mu$ and variance $\sigma^2$ are what $\bar{q}$ and $s^2$ of Chapter 3 estimate. The errors that scatter repeated readings are random errors.
- The Gaussian, or normal, distribution is fixed by $\mu$ and $\sigma$. It holds 68.3, 95.4 and 99.7 percent within $\pm\sigma$, $\pm 2\sigma$ and $\pm 3\sigma$, and 95.0 percent within $\pm 1.960\sigma$. Its tails fall fast: one in 370 beyond $3\sigma$, $6.3 \times 10^{-5}$ beyond $4\sigma$. These fractions hold only for a Gaussian; heavier tails, from blunders or a Student $t$ shape, give far more. In 20 Gaussian readings, one or more lies beyond $2\sigma$ with probability 0.61. A normal probability plot tests the shape: a Gaussian sample lies on a straight line. With $s(\bar{q})$ in place of the true standard deviation of the mean, $t = (\bar{q} - \mu)/s(\bar{q})$ follows the Student $t$ distribution with $\nu = n - 1$ degrees of freedom. Then $\pm 2s(\bar{q})$ holds $\mu$ with probability 0.923 for ten readings.
- A rectangular distribution of half-width $a$ has $\sigma = a/\sqrt{3}$ and holds 57.7 percent within $\pm\sigma$ and everything within $\pm\sqrt{3}\sigma$. Variances of independent errors add for any shapes; a sum of three rounding errors is already close to a bell.
- Counts of independent events at a steady rate follow the Poisson distribution, whose variance equals its mean. Then one count gives its own uncertainty, $u(N) = \sqrt{N}$. This rule of counting statistics has conditions: independent events, a steady rate, a direct count with no scaling and few missed events, and not too small a count. A background count measured apart is subtracted as rates, and the variances add: $R = N_\mathrm{s}/t_\mathrm{s} - N_\mathrm{b}/t_\mathrm{b}$.
- The central limit theorem makes a sum of many independent errors with finite variances close to a Gaussian, if none dominates. It explains the bell of the accelerometer, of large counts and of means. It fails when one error dominates, and for heavy tails: the mean of Cauchy readings is no better than one reading. For a sum of whole numbers the Gaussian needs the half-step; for 20 dice it gives 0.107 against the exact 0.1075.
- Rutherford and Geiger counted alpha particles in 2608 intervals of 7.5 s. Their counts follow the Poisson law with the mean 3.8715: the ratio of variance to mean is 0.955, 1.6 standard deviations below 1. The largest departure is at eight particles, 2.8 standard deviations.
- In the simulated lab, 10 000 accelerometer readings follow the Gaussian fractions within their scatter. Counts of rare events give ratios of variance to mean near 1, and the salt substitute gives a net rate of 1.34(6) counts per second above a background of 0.43 per second.
- Six misconceptions are to be avoided: not every error is Gaussian, and a reading beyond $2\sigma$ is not wrong for that reason. A histogram is not the distribution, and $\sqrt{N}$ is not the uncertainty of every count. Averaging does not always give a bell, and a wide histogram need not mean a poor instrument.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N$ | the number of readings, or a count of events | @sec:dis-histograms |
| $\Delta$ | the width of a bin | @sec:dis-histograms |
| $n_j$ | the number of readings in bin $j$ | @sec:dis-histograms |
| $\hat{f}_j$ | the estimate of the density in bin $j$ | @sec:dis-histograms |
| $f(x)$ | the probability density of a reading $x$ | @sec:dis-histograms |
| $\mu$ | the mean of a distribution | @sec:dis-histograms |
| $\sigma$ | the standard deviation of a distribution | @sec:dis-histograms |
| $z$ | the distance from the mean in units of $\sigma$, $(x - \mu)/\sigma$ | @sec:dis-gaussian |
| $t$ | the error of a mean in units of $s(\bar{q})$ | @sec:dis-gaussian |
| $\nu$ | the degrees of freedom of $t$ | @sec:dis-gaussian |
| $a$ | the half-width of a rectangular distribution | @sec:dis-uniform |
| $r$ | the centre of a rectangular distribution, the reading | @sec:dis-uniform |
| $k$ | the number of events in one interval | @sec:dis-poisson |
| $P(k)$ | the probability of $k$ events in one interval | @sec:dis-poisson |
| $\bar{k}$ | the mean of a set of counts | @sec:dis-poisson |
| $R$ | a rate of events | @sec:dis-poisson |
| $N_\mathrm{s}$ | the count with the source | @sec:dis-poisson |
| $t_\mathrm{s}$ | the counting time with the source | @sec:dis-poisson |
| $N_\mathrm{b}$ | the count of the background | @sec:dis-poisson |
| $t_\mathrm{b}$ | the counting time of the background | @sec:dis-poisson |
| $\gamma$ | the half-width of a Cauchy distribution | @sec:dis-clt |

---
title: Misconceptions
---

Six wrong ideas about power laws in data are common.

::: misconception mis:pwl-line-law (A straight line on a log-log plot shows a power law)
Over one decade a log-normal curve and a power law with a cut-off also look straight. They differ from a power law by at most about 12 % there. A line is good evidence only over several decades, or when a model predicts its exponent (@sec:pwl-log-log).
:::

::: misconception mis:pwl-histogram (Least squares on a histogram gives the exponent of a tail)
Bins with few values in the tail lift the right end of the line. For a sample with the exponent 2.5, linear bins gave 1.66 and log bins 2.38. The maximum likelihood gave 2.47 (@sec:pwl-likelihood).
:::

::: misconception mis:pwl-typical-size (A power-law tail has a typical size)
For an exponent of 2 or less the mean of a tail does not exist. The mean of a sample then grows with the sample, and its largest values dominate it. The energies of earthquakes are such a tail (@sec:pwl-likelihood).
:::

::: misconception mis:pwl-integer-dimension (A dimension must be a whole number)
The length of a coast keeps growing as the ruler gets shorter. Its fractal dimension is between 1 and 2: 1.27 for Great Britain from 10 to 160 km. The Koch curve has $\ln 4/\ln 3 = 1.26$ (@sec:pwl-fractals).
:::

::: misconception mis:pwl-more-data (More data always fix a bad fit)
More data make the uncertainty of a fit smaller, but not its bias. Least squares on histograms of 10 000 values still gave 1.39 and 1.19 in place of 2.5. A wrong method with more data gives a wrong answer with a small uncertainty (@sec:pwl-likelihood).
:::

::: misconception mis:pwl-predict-quake (The Gutenberg-Richter law tells when the next large earthquake comes)
The law gives the mean number of earthquakes in a year, and so the mean time between them. It does not tell when the next one comes (@sec:pwl-gutenberg-richter).
:::

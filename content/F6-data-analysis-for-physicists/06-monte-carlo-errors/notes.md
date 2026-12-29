---
title: Notes
---

## History

::: note {for=history}
Alan Sokal, a physicist at New York University, set the errors of Monte Carlo chains on a firm footing. With Neal Madras he worked out the variance of the estimated time in 1988 [@madras1988]. His lectures at Cargèse in 1996 gave the window that grows with the time it measures [@sokal1997]. His convention with the half in $\tau_\mathrm{int}$ is the one of this chapter. Statisticians and the program `emcee` count twice his time.
:::

::: note {for=history}
H. Flyvbjerg and H. G. Petersen wrote the method of blocks as a recipe for simulations of molecules in 1989 [@flyvbjerg1989]. Their halving of the chain needs no choice of window, and it shows the plateau in a few lines of output. Physicists and chemists still use it under their names.
:::

::: note {for=history}
Bradley Efron, a statistician at Stanford, introduced the bootstrap in 1979 [@efron1979]. He set it beside the jackknife. Maurice Quenouille had devised that method in 1949 to correct the bias of an estimate. John Tukey turned it into an error in 1958. The name comes from the phrase about pulling oneself up by one's own bootstraps. The data give their own error without a formula. The method needed computers, and it spread with them through the 1980s. Efron and Robert Tibshirani wrote its textbook in 1993 [@efron1993].
:::

## Where it goes

The next sections of this chapter take up the jackknife. It leaves out one reading at a time and corrects the bias of a nonlinear statistic. They show where resampling fails: for correlated data, for the largest reading of a sample, and for samples that are too small. The lab of the chapter times a pendulum with the gyroscope of a phone. It gives the error of the period by blocks and by the bootstrap. Chapter 7 finds the distribution of a test statistic from toys. These are simulated data sets like the bootstrap samples, but drawn from a model.

The bootstrap and the jackknife are treated as mathematics in math3:P7, and the autocorrelation of time series in math3:C5.

## Other books

Efron and Tibshirani [@efron1993] teach the bootstrap from its first examples to its intervals, with little mathematics. Sokal's lectures [@sokal1997] treat the errors of Monte Carlo chains in physics, with the autocorrelation time, its window and its error.

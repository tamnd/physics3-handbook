---
title: Monte Carlo errors
---

::: figure fig:mce-opening {fig=f6-06-opening width=1}
Two Metropolis chains of a million steps on the posterior of a Poisson mean from 12 counts. The prior is flat, and the exact mean is 13. (a) The first 2000 steps of each. The upper chain takes steps of width 8 and accepts 45.7 percent of them. The lower chain takes steps of width 0.35 and accepts 96.8 percent. (b) The mean of the first $n$ steps of each chain, for $n$ from 100 to a million. At the end the two means are 13.007 and 12.990. The bands are one error on each side, $0.0079 \sqrt{10^6/n}$ and $0.079 \sqrt{10^6/n}$.
:::

Chapter 5 sampled posteriors with Markov chains and used the mean of a chain as the mean of the posterior. It never said how far to trust that mean. @fig:mce-opening runs two chains of a million steps on the posterior of 12 counts, whose mean is 13 exactly. Both chains are correct, and both end near 13: the first at 13.007, the second at 12.990. Their traces in panel (a) look nothing alike. The first jumps across the posterior in a few steps, while the second needs thousands of short steps to cross it.

How many digits of each mean are right? The formula of independent draws, $\sigma/\sqrt{N}$, gives the same answer for both. Each chain has the standard deviation 3.6 and a million points, so $\sigma/\sqrt{N} = 0.0036$. That answer is wrong for both chains, and badly wrong for the second. Estimated in @sec:mce-autocorrelation, the error of the first mean comes to 0.0079, and the error of the second is ten times larger, 0.079. The first chain gives $13.007 \pm 0.008$, good to about a hundredth: 13.01. The second gives $12.99 \pm 0.08$, good to about a tenth: 13.0. The bands of panel (b) show these errors. At the end each mean lies within one error of 13. On the way the second strays as far as 15.4 near step 8000, nearly three of its errors from 13. Its slow swings are the same correlation, seen on a longer scale.

The two errors differ because the points of a chain are correlated. Each point lies near the one before, and the timid chain repeats nearly the same value for hundreds of steps. A million such points carry the information of about 2000 independent draws, and this chapter measures that loss and turns it into an error.

@sec:mce-autocorrelation measures the correlation of the points with the autocorrelation function, and sums it into the integrated time $\tau_\mathrm{int}$. The error of a mean is then $\sigma \sqrt{2\tau_\mathrm{int}/N}$. The chain of the AR(1) process, whose $\tau_\mathrm{int}$ is known exactly, tests the method. @sec:mce-binning gets the same error from the means of blocks of the chain, without the autocorrelation function. The error grows with the length of the blocks and stops at a plateau. @sec:mce-bootstrap turns to errors that no formula gives, such as the error of a median or of a ratio. It finds them by resampling the data. @sec:mce-jackknife finds errors and biases by leaving out one reading at a time. @sec:mce-failures breaks the methods on correlated readings, on statistics that jump and on small samples. The lab of @sec:mce-pendulum-lab times a phone that swings as a pendulum. There the periods pull against each other, and neither the bootstrap nor the blocks give the error of their mean. @sec:mce-misconceptions lists three wrong ideas. The code is the Go package `examples/F6/mcerr`, and the simulation `bootstrap` writes the data of the figures.

## Goals

After this chapter you can:

- explain why $\sigma/\sqrt{N}$ underestimates the error of the mean of a chain;
- compute the autocorrelation function of a chain, and its integrated time with the window of Sokal;
- turn the integrated time into an error and an effective sample size;
- find the error of a mean from blocks, and read the plateau of the error against the length of the blocks;
- give the error of a median or a ratio by the bootstrap, and its percentile interval;
- say how many bootstrap samples an error needs;
- find the error and the bias of a statistic with the jackknife;
- tell when the bootstrap and the jackknife fail, and what to use instead;
- time a pendulum with the gyroscope of a phone, and give the error of its mean period.

## Are you ready?

This chapter uses the standard error of a mean (@sec:rep-standard-error), the variance of a sum (@sec:cov-law) and the propagation of errors (@sec:prp-products). It also uses the Metropolis chain on the posterior of 12 counts (@sec:mcm-metropolis-hastings). Try the questions.

::: check chk:mce-ready
1. One hundred independent draws have the standard deviation 2. What is the error of their mean? How many draws give the error 0.02? (@sec:rep-standard-error)
2. Two variables $x$ and $y$ have the variances 1 and the correlation $\rho$. What is the variance of $x + y$? (@sec:cov-law)
3. A quantity $R = a/b$ has $a = 10.0 \pm 0.2$ and $b = 5.0 \pm 0.1$, with independent errors. What is the error of $R$? (@sec:prp-products)
4. A Metropolis chain accepts 97 percent of its steps. Is it a timid chain or a bold one? (@sec:mcm-tuning)
:::

## Predict

Before you read on, write down your answers. (1) A chain of a million steps has neighbours with the correlation 0.9, and the correlation of points $k$ steps apart is $0.9^k$. By what factor is the error of its mean larger than $\sigma/\sqrt{N}$: about 1.1, about 4, or about 10? (2) You cut a chain into blocks of $b$ steps and compute the error of the mean from the spread of the block means. Does that error grow, shrink or stay the same as $b$ grows? (3) You draw 15 numbers at random, with replacement, from 15 measured periods. How many of the 15 periods appear in the new sample, on average? @sec:mce-autocorrelation, @sec:mce-binning and @sec:mce-bootstrap give the answers, and @exr:mce-predict-check asks you to check yours.

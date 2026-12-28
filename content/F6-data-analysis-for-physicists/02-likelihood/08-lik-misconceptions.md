---
title: Misconceptions
---

Four wrong ideas about the likelihood turn up in fits of real data, each with the evidence against it.

::: misconception mis:lik-probability (The likelihood is the probability that the parameter has a value)
The likelihood is the probability of the data, read as a function of the parameter (@sec:lik-function). Its area over the parameter need not be 1, and it changes when the parameter is renamed. The likelihood of 12 counts has the area 1 over $\mu$ but $1/132$ over $1/\mu$ (@exr:lik-reparam). What survives a renaming is the ratio of two values. That is why the interval of the rate is the interval of the lifetime turned upside down (@sec:lik-intervals). A probability for the parameter needs a prior, which Chapter 4 adds.
:::

::: misconception mis:lik-unbiased (The maximum of the likelihood is unbiased)
The mean of 5 decay times gives the lifetime right on average. The same likelihood gives the rate $1/\hat\tau$, which is too high by a quarter on average (@sec:lik-toys). Both are maxima of one curve, and only one of them is unbiased. Bias belongs to an estimate in a given parameter, not to the likelihood. It falls as $1/n$, so it matters for small samples only.
:::

::: misconception mis:lik-chi2-any (The chi-square is right for any histogram)
The chi-square is $-2\ln L$ for Gaussian errors (@eq:lik-chi2 of @sec:lik-least-squares). For bins that hold 0, 1 or 2 counts the errors are not Gaussian. On the sidebands of Chapter 1, Neyman's chi-square gives 37 events where there are 14. Even at 20 counts a bin it is 5 percent low, and more bins do not cure that. The Poisson likelihood has neither fault.
:::

::: misconception mis:lik-narrow (A narrower interval is always a better one)
An interval is good when it holds the truth as often as it promises. Slightly above $\mu = 0.5$, the interval of one count holds the true mean only 31 percent of the time (@fig:lik-coverage of @sec:lik-toys). Fixing the fraction of the peak at its best value would sharpen the top of $\ln L$ and shorten the interval of $M$, but only by ignoring what is not known about $s$ (@sec:lik-intervals). A short interval that misses too often is worse than a longer honest one.
:::

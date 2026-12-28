---
title: Notes
---

## History

::: note {for=history}
Thomas Bayes, an English minister, found how to reason from an observed frequency back to the chance behind it. He took every value of the chance as equally likely before the data, which is the flat prior of @sec:bay-priors. He never published the result. After his death Richard Price sent the essay to the Royal Society, which printed it in 1763 [@bayes1763]. Pierre-Simon Laplace found the same rule on his own in 1774 and used it far more. He applied it to the births in Paris and London, and found it near certain that a birth is more often a boy than a girl [@stigler1986].
:::

::: note {for=history}
In the century after Laplace, statisticians grew uneasy with the flat prior, because it changes with the variable, as @sec:bay-theorem showed. Harold Jeffreys, a geophysicist at Cambridge, defended reasoning by degrees of belief in his book of 1939. In 1946 he gave a prior built from the Fisher information, which gives the same answers in every variable [@jeffreys1946]. Fisher and Neyman had built much of the frequentist statistics of Chapter 2 in the decades before, partly to do without a prior at all.
:::

::: note {for=history}
Hubble's diagram of 1929 used 24 galaxies and distances from Cepheids and bright stars [@hubble1929]; Lemaître had found the same relation two years before [@lemaitre1927]. Type Ia supernovae became standard candles once Phillips showed in 1993 that the brighter ones fade more slowly [@phillips1993]. In 1998 two teams used them to find that the expansion speeds up [@riess1998; @perlmutter1999]. The Dark Energy Survey found its 1635 supernovae from 2013 to 2018 with one camera, which keeps the calibration of the distant sample uniform. Its release adds 194 nearby supernovae from earlier surveys [@sanchez2024; @des2024].
:::

## Where it goes

Later in this chapter, a posterior of two parameters is reduced to one by integrating out the other. The mean, the median and the mode are compared as summaries. Credible intervals are set beside the confidence intervals of Chapter 2, and the lab finds $H_0$ from the supernovae with the absolute magnitude of the Cepheids. Chapter 5 samples posteriors in many dimensions with Markov chains, and fits $H_0$ and the matter density from DES-SN5YR with its covariance. Chapter 10 compares models by their evidence.

Bayesian statistics, the gamma densities of this chapter and priors that do not change with the variable are treated as mathematics in math3:P2 and math3:P7.

## Other books

Sivia [@sivia2006] builds data analysis on Bayes' theorem in a short book, with the Poisson mean and the choice of priors among its first examples. Cowan [@cowan1998] sets Bayesian and frequentist estimates side by side for physicists.

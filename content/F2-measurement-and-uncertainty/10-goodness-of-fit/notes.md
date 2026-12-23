---
title: Notes
---

## History

::: note {for=history}
Karl Pearson introduced the chi-square in 1900, as a criterion for whether a set of observed counts could have arisen by chance from a given theory [@pearson1900]. He summed the squared differences between the observed and the expected counts, each divided by the expected count, and he found the distribution of that sum. One of his examples was a long record of throws of twelve dice, which showed more fives and sixes than fair dice should give. Pearson took the degrees of freedom to be the number of classes less one, even when the theory had parameters fitted from the same counts. Ronald Fisher showed in 1922 that each fitted parameter removes one more degree of freedom [@fisher1922]. That is the rule $\nu = n - n_\mathrm{p}$ of this chapter.
:::

## Where it goes

Chapter 11 propagates uncertainties by simulation, as @fig:gof-histograms simulated the chi-square, and it handles cases where no formula gives the distribution. A fit that cannot be made into a line, such as $a_0 e^{-t/\tau}$ with a beat, has no closed form for its parameters, and a program searches for the minimum of $\chi^2$. Near that minimum the same $\chi^2$, $\nu$ and residual plot judge it. The chi-square distribution is treated in math3:P2, Chapter 2, its use as a test in math3:P2, Chapter 6, and the normal linear model with its residuals in math3:P2, Chapter 12.

## Other books

Taylor [@taylor1997] tests a distribution with the chi-squared in his Chapter 12, and gives a table of its probabilities in an appendix. Hughes and Hase [@hughes2010] test fits with the chi-square, the reduced chi-square and the residuals in their Chapter 8. NIST publishes the Pontius data with its certified values among its reference data sets for regression [@nist-strd-pontius].

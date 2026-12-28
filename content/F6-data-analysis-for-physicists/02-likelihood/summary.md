---
title: Summary
---

- The likelihood $L(\theta)$ is the probability of the data read as a function of the parameter, with the data held fixed. For independent events it is a product of densities. Code works with the sum $\ln L$, which does not underflow.
- The likelihood is not a probability of the parameter. Its area changes when the parameter is renamed, and only ratios of its values have meaning.
- The maximum-likelihood estimate $\hat\theta$ makes $L$ largest. There the score $S = \mathrm{d}\ln L/\mathrm{d}\theta$ is zero and its slope is negative. For a count it is the count, and for decay times it is their mean.
- Where no formula gives the zero of the score, Newton's method finds it from a start that far events hardly move, such as the median. From a poor start it can run away, so check $S$ and $S'$ at the end.
- For Gaussian errors, $-2\ln L$ is the chi-square plus a constant. Least squares is a maximum likelihood, and right only for Gaussian errors.
- For bins with few counts, fit with the Poisson likelihood. Neyman's and Pearson's chi-square are biased there, and their bias does not shrink with more bins.
- An unbinned fit uses each event once: $\ln L$ is the sum of $\ln f(m_i \mid \theta)$. Bins lose information, and a binned result moves with the width of the bins. The density must have the area 1 over the range for every value of the parameters.
- Near its top $\ln L$ is a parabola, and its curvature gives $\hat\sigma$. The likelihood interval holds every $\theta$ where $\ln L$ lies within $1/2$ of its top. It need not be symmetric, and it does not change when the parameter is renamed.
- With the resolution in the model, the Z peak of 47 events gives 90.63 GeV, 1.2 standard deviations below the mass of the Z. That is not surprising.
- Toys test a fit. Pulls should have the mean 0 and the standard deviation 1, and an interval should cover the truth in 68 percent of toys. For few events neither holds exactly, and a lost fit shows as a pull far out.
- The 28 CMS events put the peak at $124.6^{+1.4}_{-1.3}$ GeV. The assumed width of the peak moves it more than the range of the fit does.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta$ | a parameter of a model | @sec:lik-function |
| $L(\theta)$ | the likelihood: the probability of the data as a function of $\theta$ | @sec:lik-function |
| $f(x \mid \theta)$ | the density of one value $x$ when the parameter is $\theta$ | @sec:lik-function |
| $\tau$ | the mean lifetime of a decay | @sec:lik-function |
| $t_i$ | the decay time of event $i$ | @sec:lik-function |
| $M$ | the mass at the centre of a peak | @sec:lik-function |
| $m_i$ | the mass of event $i$ | @sec:lik-function |
| $\hat\theta$ | the maximum-likelihood estimate of $\theta$ | @sec:lik-maximum |
| $S(\theta)$ | the score, the derivative of $\ln L$ with respect to $\theta$ | @sec:lik-maximum |
| $\Gamma$ | the full width of a Breit-Wigner peak | @sec:lik-maximum |
| $\chi^2(\theta)$ | the chi-square, the sum of squared residuals in units of their uncertainties | @sec:lik-least-squares |
| $b$ | a flat level: the expected count in each bin | @sec:lik-least-squares |
| $s$ | the fraction of the events that belong to the peak | @sec:lik-binned-unbinned |
| $A(M)$ | the area of the Gaussian peak that lies inside the range of the fit | @sec:lik-binned-unbinned |
| $\hat\sigma$ | the uncertainty of $\hat\theta$ from the curvature of $\ln L$ | @sec:lik-intervals |
| $\lambda$ | the decay rate, $1/\tau$ | @sec:lik-intervals |
| $I(\theta)$ | the Fisher information, the mean curvature of $\ln L$ | @sec:lik-intervals |

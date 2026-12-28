---
title: Summary
---

- Bayes' theorem for a parameter reads $p(\theta \mid D) = L(\theta)\,p(\theta)/P(D)$. The prior $p(\theta)$ is what you believe before the data, the likelihood $L$ is the probability of the data, and the posterior is what you believe after them. The evidence $P(D)$ sets the area to 1 and does not change the shape.
- Bayesian inference gives a probability for every value of a parameter. It reads a probability as a degree of belief, which the likelihood by itself cannot give.
- With a flat prior, 12 counts give the gamma density $\mu^{12} e^{-\mu}/12!$: the mean 13, the standard deviation 3.61, the mode 12 and the median 12.67. The probability that $\mu$ lies above 15 is 0.268.
- The posterior of one run is the prior of the next. Counts of 8 and then 12 give the posterior of 20 counts in a run twice as long, with the mean 10.5 and the standard deviation 2.29.
- A flat prior is a choice: flat in $\tau = 1/\mu$, it gives the mean 11 for 12 counts in place of 13. The prior flat in $\ln \mu$ suits an unknown scale. The prior of Jeffreys, $\mu^{-1/2}$ for a Poisson mean, gives the same answers whatever the parameter is called.
- The prior moves the posterior by about one count, while the width grows as $\sqrt{k}$. It matters for 3 counts and hardly at all for 300.
- After 0 counts the 95 percent upper limit is 3.00 under a flat prior and 1.92 under the prior of Jeffreys. The prior flat in $\ln \mu$ gives no posterior, though a grid still returns a number.
- A Gaussian prior from an earlier result times a Gaussian likelihood gives the weighted mean of F2. Test that the two results agree first: Planck and SH0ES differ by 4.9 standard deviations, and their combination describes neither.
- A grid computes any posterior of one or two parameters. It works with logarithms and subtracts the top before the exponential. It fails on an infinite density, which a change of variable cures, and on a range that cuts the posterior, which `Edge` detects.
- The 955 supernovae below $z = 0.5$ give the offset of the moduli $\Delta = 0.0317 \pm 0.0082$ and the deceleration $q_0 = -0.449 \pm 0.027$, correlated by 0.835, with statistical uncertainties only. The offset holds $M$ and $H_0$ together, so $H_0$ needs a calibrated $M$.
- A grid of 100 cells per axis needs $100^d$ cells for $d$ parameters, $10^{40}$ for 20. Chapter 5 samples instead.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta$ | a parameter | @sec:bay-theorem |
| $D$ | the data | @sec:bay-theorem |
| $p(\theta)$ | the prior density | @sec:bay-theorem |
| $p(\theta \mid D)$ | the posterior density | @sec:bay-theorem |
| $P(D)$ | the evidence | @sec:bay-theorem |
| $\mu$ | the mean of a Poisson count | @sec:bay-theorem |
| $\tau$ | the mean time between counts, $1/\mu$ | @sec:bay-theorem |
| $I(\mu)$ | the Fisher information | @sec:bay-priors |
| $w_i$ | the weight $1/u_i^2$ of a result | @sec:bay-priors |
| $h$ | the width of a cell of the grid | @sec:bay-grid |
| $d_L$ | the luminosity distance | @sec:bay-grid |
| $q_0$ | the deceleration of the expansion | @sec:bay-grid |
| $j_0$ | the jerk of the expansion, fixed at 1 | @sec:bay-grid |
| $y_i$ | the distance modulus of supernova $i$, as DES prints it | @sec:bay-grid |
| $M_{70}$ | the absolute magnitude that DES subtracts, $-19.3232$ | @sec:bay-grid |
| $\Delta$ | the offset of the moduli, $M - M_{70} - 5\log_{10}(H_0/70)$ | @sec:bay-grid |

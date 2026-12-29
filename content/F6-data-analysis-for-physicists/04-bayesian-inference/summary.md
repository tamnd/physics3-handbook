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
- A gamma prior of mean $\mu_\mathrm{p}$ and rate 4 acts like 4 earlier intervals. After $n$ counts the posterior mean is $w \mu_\mathrm{p} + (1 - w) \bar k$ with $w = 4/(4 + n)$. Twenty counts with the mean 6.10 move a prior of mean 4 to $5.75 \pm 0.49$.
- A grid computes any posterior of one or two parameters. It works with logarithms and subtracts the top before the exponential. It fails on an infinite density, which a change of variable cures, and on a range that cuts the posterior, which `Edge` detects.
- The 955 supernovae below $z = 0.5$ give the offset of the moduli $\Delta = 0.0317 \pm 0.0082$ and the deceleration $q_0 = -0.449 \pm 0.027$, correlated by 0.835, with statistical uncertainties only. The offset holds $M$ and $H_0$ together, so $H_0$ needs a calibrated $M$.
- Marginalisation integrates out a parameter that the question does not ask about. The marginal of $\Delta$ is $0.0317 \pm 0.0082$. A slice at the mode of $q_0$ is narrower by $\sqrt{1 - r^2}$, at 0.0045, and a slice at $q_0 = -0.55$ moves the mean to 0.0052.
- The mean, the median and the mode answer different questions. Only the median follows a change of variable: in $\tau = 1/\mu$ the mode and the mean of 12 counts change places.
- A credible interval holds a stated probability of the posterior. For 12 counts at 95 percent, the central interval runs from 6.92 to 20.96 and the interval of highest density from 6.40 to 20.19. At 68 percent the latter is the likelihood interval of Chapter 2.
- On a known background of 4.2, with a flat prior on the signal, 0 counts give the upper limit 3.00. The classical limit leaves no signal at all, and for 2 counts it is half the credible limit.
- With $M = -19.253 \pm 0.027$ from SH0ES, the 955 supernovae give $H_0 = 71.27 \pm 0.93$ km/s/Mpc, with 0.89 of the uncertainty from $M$. SH0ES finds 73.04 with the same $M$. The gap of 0.054 magnitude in $\Delta$ comes from a different standardisation and sample, not from chance.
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
| $\mu_\mathrm{p}$ | the mean of a gamma prior of rate 4 | @sec:bay-priors |
| $w$ | the weight of the prior in the posterior mean | @sec:bay-priors |
| $\bar k$ | the mean count of $n$ intervals | @sec:bay-priors |
| $r$ | the correlation of two parameters | @sec:bay-marginal |
| $\sigma_{\Delta \mid q_0}$ | the standard deviation of $\Delta$ on a slice at fixed $q_0$ | @sec:bay-marginal |
| $s$ | the mean of a signal | @sec:bay-intervals |
| $b$ | the known mean of a background | @sec:bay-intervals |
| $H_0$ | the Hubble constant | @sec:bay-hubble-lab |
| $M$ | the absolute magnitude of a type Ia supernova | @sec:bay-hubble-lab |

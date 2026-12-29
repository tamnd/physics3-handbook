---
title: Summary
---

- The points of a Markov chain are correlated, and $\sigma/\sqrt{N}$ underestimates the error of their mean. Two chains of a million steps on the posterior of 12 counts both give $\sigma/\sqrt{N} = 0.0036$. Their errors, estimated from the autocorrelation, are 0.0079 and 0.079.
- The variance of a correlated mean is $2\tau_\mathrm{int}\sigma^2/N$, with the integrated autocorrelation time $\tau_\mathrm{int} = \tfrac12 + \sum_k \rho(k)$. The effective sample size is $N/(2\tau_\mathrm{int})$. Many programs call $2\tau_\mathrm{int}$ the time.
- The AR(1) chain $x_t = \phi x_{t-1} + \sqrt{1 - \phi^2}\, z_t$ has $\rho(k) = \phi^k$ and $\tau_\mathrm{int} = (1 + \phi)/(2(1 - \phi))$, which is 9.5 for $\phi = 0.9$. It tests every method of the chapter.
- The estimate $\hat\rho(k)$ follows $0.9^k$ down to about 0.05 and then runs below it by the noise of the chain, about 0.004. Summed over every lag, $\tfrac12 + \sum_k \hat\rho(k)$ is exactly 0 for every chain, so the sum must stop at a window. Sokal's window stops at the first $W \ge 5\hat\tau(W)$. On $2^{20}$ steps it gives $\tau_\mathrm{int} = 9.28 \pm 0.13$ and the error 0.0042 of the mean, against the exact 0.00426.
- Over 400 chains of 16 384 steps, the spread of the means is 0.0340, and the error from $\hat\tau$ averages 0.0339. The naive error is 0.0078.
- The tuned chain of the opening has $\hat\tau = 2.39$ and counts as 209 000 independent draws. The timid chain has $\hat\tau = 241$ and counts as 2075.
- Binning cuts the chain into blocks of $b$ steps and treats the block means as independent. The error climbs with $b$ and stops at a plateau, the true error. For the AR(1) chain the climb is $F(b) = 2\tau_\mathrm{int} - 2\phi(1 - \phi^b)/(b(1 - \phi)^2)$.
- The plateau needs blocks of at least $20\tau_\mathrm{int}$ steps and about a hundred blocks, so a chain of some $2000\,\tau_\mathrm{int}$ steps. On the AR(1) chain the blocks of 256 to 1024 steps give 0.0041 to 0.0042. Blocks of 512 steps give $\tau_\mathrm{int} = 9.15$.
- The bootstrap draws $N$ readings with replacement from the $N$ readings and computes the statistic again. The spread of $B$ such values is its error. A bootstrap sample holds about 64 percent of the readings.
- For the mean of 15 periods the bootstrap gives 0.0134 s, against $s/\sqrt{N} = 0.0137$ s. For their median, 2.03 s, it gives 0.0238 s, and the bootstrap medians fall only on the readings. The large-sample formula gives 0.0171 s.
- The ratio of the periods of two pendulums is $2.031 \pm 0.025$, against 2 for lengths in the ratio 4. The bootstrap error 0.0247 and the propagated 0.0253 agree to 2 percent. The percentile interval runs from 1.984 to 2.080.
- A bootstrap error from $B$ samples has the random error $1/\sqrt{2B}$ of its value. A few hundred samples suffice for an error, and an interval needs more. No $B$ removes the uncertainty of a small sample. Resampling single points of a chain gives the naive error, and blocks of the chain must be resampled instead.
- The jackknife leaves out one reading at a time and multiplies the variance of the $N$ values by $N - 1$. For the mean it gives $s/\sqrt{N}$ exactly, with no random error.
- Quenouille's bias $b_\mathrm{J} = (N - 1)(\bar\theta_{(\cdot)} - \theta)$ removes the term in $1/N$. For the variance with $1/N$ it gives $s^2$ exactly. For $g = 4\pi^2 L/\bar T^2$ it gives 0.00132 m/s$^2$, the value of the second order of propagation and 1 percent of the error: $g = 9.64 \pm 0.13$ m/s$^2$.
- For the ratio of the two periods the jackknife gives $2.0308 \pm 0.0253$, against 0.02532 from propagation.
- The block bootstrap and the blocked jackknife resample blocks of a chain. On the AR(1) chain of 16 384 steps, blocks of 256 steps give 0.0346 and 0.0335, against the exact 0.0340.
- The 15 jackknife medians take two values, and the corrected median, 2.142 s, lies above every reading. For the largest of 50 readings, 63.6 percent of the bootstrap samples return the largest reading, and none goes above it.
- For three normal readings the 95 percent percentile interval holds the true mean 74 times in 100, and Student's interval 95 times.
- In the lab the noise of the crossings gives neighbouring periods the correlation $-1/2$, and $\tau_\mathrm{int} = 0$. The mean period is $(t_N - t_0)/N$, with the error $s/N = 0.0168$ ms. That is about a tenth of the naive and bootstrap error, 0.176 ms. Blocks find no plateau, since the period drifts by 1.6 ms as the swing dies.
- The amplitude moves $g$ from 9.7925 to 9.8102 m/s$^2$, and the length sets the error: $g = 9.810 \pm 0.025$ m/s$^2$.
- Thinning a chain never lowers the error of its mean.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\rho(k)$ | the autocorrelation of points $k$ steps apart | @sec:mce-autocorrelation |
| $\tau_\mathrm{int}$ | the integrated autocorrelation time, in steps | @sec:mce-autocorrelation |
| $\hat\rho(k)$, $\hat\tau$ | their estimates from a chain | @sec:mce-autocorrelation |
| $\hat C(k)$ | the estimated covariance at the lag $k$ | @sec:mce-autocorrelation |
| $\phi$ | the correlation of neighbouring points of an AR(1) chain | @sec:mce-autocorrelation |
| $W$ | the window: the last lag summed into $\hat\tau$ | @sec:mce-autocorrelation |
| $c$ | the factor of Sokal's window, $W \ge c\,\hat\tau(W)$ | @sec:mce-autocorrelation |
| $b$ | the number of steps in a block | @sec:mce-binning |
| $m_j$ | the mean of block $j$ | @sec:mce-binning |
| $s_m$ | the standard deviation of the block means | @sec:mce-binning |
| $\epsilon(b)$ | the error of the mean from blocks of $b$ steps | @sec:mce-binning |
| $F(b)$ | $b$ times the variance of a block mean, for $\sigma = 1$ | @sec:mce-binning |
| $\theta$, $\theta^*$ | a statistic of the data, and its value for a bootstrap sample | @sec:mce-bootstrap |
| $B$ | the number of bootstrap samples | @sec:mce-bootstrap |
| $\theta_{(i)}$ | the statistic of the readings without reading $i$ | @sec:mce-jackknife |
| $\bar\theta_{(\cdot)}$ | the mean of the $N$ jackknife values | @sec:mce-jackknife |
| $\sigma_\mathrm{J}$ | the jackknife error | @sec:mce-jackknife |
| $b_\mathrm{J}$, $\theta_\mathrm{J}$ | the jackknife bias, and the statistic corrected for it | @sec:mce-jackknife |
| $t_i$, $T_i$ | the time of crossing $i$, and the period $t_i - t_{i-1}$ | @sec:mce-pendulum-lab |
| $\sigma_t$ | the random error of a crossing time | @sec:mce-pendulum-lab |
| $A$ | the amplitude of a swing | @sec:mce-pendulum-lab |

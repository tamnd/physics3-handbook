---
title: Summary
---

- Estimates whose errors share a cause are correlated input quantities. The causes are one instrument for two inputs, one calibration or reference, one condition, one reading used twice, and readings taken together. A shared error can be a scale factor, as for a tape, or an offset, as for the zero of a caliper. Each input then has a shared part and an independent part.
- The estimated covariance $u(x_1, x_2)$ is the covariance of the errors of two estimates, and $r(x_1, x_2) = u(x_1, x_2)/[u(x_1)u(x_2)]$ lies between $-1$ and $1$. A shared input that enters as $a\delta_s$ and $b\delta_s$ gives $u(x_1, x_2) = ab\,u_s^2$: 1.28 mm² and $r = 0.930$ for two lengths on one tape. Paired readings give $s(\bar{q}, \bar{w}) = s(q, w)/n$: $r = 0.992$ for two thermometers in one drifting bath.
- With covariances the law of propagation gains the cross terms $2c_i c_j u(x_i, x_j)$. A sum gets a shared error twice and a difference loses it. For the two lengths on one tape, the sum has $u = \qty{2.348}{mm}$ and the difference $u = \qty{0.627}{mm}$, against 1.719 mm for both if the lengths were independent. Two thermometers read together give a difference known ten times better than their means.
- For a product of powers the cross terms are $2p_i p_j u(x_i, x_j)/(x_i x_j)$. A shared calibration factor enters with the power $\sum_i p_i$, so it cancels in a ratio. Two masses on one scale give a ratio known to 0.031 percent, against 0.82 percent if the masses were independent. A shared offset does not cancel. For one coin it adds 15 percent to $u_\mathrm{r}(\rho)$, because $D$ and $H$ are both divided.
- The uncertainty matrix $\mathsf{V}$ holds the variances and covariances, and $u_\mathrm{c}^2(y) = \mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c}$. $\mathsf{V}$ is symmetric and positive semidefinite. With its two lengths on one tape, the pendulum of Chapter 5 has $r(\ell, d) = 0.13$, and its $u_\mathrm{c}(g)$ grows by 3.5 percent.
- CODATA's constants are correlated. The masses of the electron and the proton share the error of $\alpha$, with $r = 0.99845$, so their ratio is known to $1.74 \times 10^{-11}$, 25 times better than either mass. When $r$ is near $\pm 1$, rounding decides the formula, so use the published ratio.
- In the simulated lab, ten coins give $\rho = 7.256$ g/cm³ with $u_\mathrm{c} = 0.025$ g/cm³. The covariance of $D$ and $H$ from one caliper adds 5.7 percent. The alloy is near 8.9 g/cm³, 65 times $u_\mathrm{c}$ away: the stack is not a solid cylinder.
- Six misconceptions are to be avoided. Correlated inputs are common, and a correlation can help as well as hurt. A zero $r$ does not mean independence. Two instruments of one make are not correlated without a shared cause. A shared error is not two independent ones, and a correlation is not a cause.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $u(x_1, x_2)$ | the covariance of the errors of two estimates | @sec:cov-covariance |
| $r(x_1, x_2)$ | the correlation coefficient of two estimates | @sec:cov-covariance |
| $u_s$ | the standard uncertainty of a shared error | @sec:cov-covariance |
| $s(q, w)$ | the experimental covariance of paired readings | @sec:cov-covariance |
| $k$ | the scale factor of a tape | @sec:cov-shared-error |
| $\mathsf{V}$ | the uncertainty matrix of the input estimates | @sec:cov-matrix |
| $\mathbf{c}$ | the column of sensitivity coefficients | @sec:cov-matrix |
| $\rho$ | the density of the metal of a coin | @sec:cov-ratio |
| $D$ | the diameter of a coin | @sec:cov-ratio |
| $H$ | the thickness of a coin, or the height of a stack of coins | @sec:cov-ratio |

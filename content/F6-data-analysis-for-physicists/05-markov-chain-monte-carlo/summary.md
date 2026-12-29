---
title: Summary
---

- A grid of 100 cells per axis needs $10^{40}$ cells for 20 parameters. A Markov chain samples the posterior with a count of evaluations that grows roughly in proportion to the number of parameters.
- The Metropolis algorithm proposes a nearby point and moves there with the probability $\min(1, p(\theta')/p(\theta))$. Otherwise it stays, and the old point counts once more. The evidence cancels in the ratio.
- On the posterior of 12 counts, 100 000 steps of width 4 give the mean 12.93 and the standard deviation 3.56, against 13 and 3.61. The chain accepts 66.7 percent of its steps.
- A refused step must repeat the point. The distinct points by themselves follow $p(\theta)\, a(\theta)$, and for 12 counts their mean is 13.14.
- A kernel with detailed balance, $\pi_i P_{ij} = \pi_j P_{ji}$, keeps its target. On three states with the target $(0.5, 0.3, 0.2)$, a chain from state 3 reaches the target to within $10^{-4}$ in 10 steps.
- A proposal that is not symmetric needs the factor of Hastings. For the step $\mu e^{sz}$ it is $\mu'/\mu$. Without it the chain on 12 counts gives the mean 12.03, the posterior of the prior flat in $\ln \mu$.
- On the supernovae of Chapter 4 the chain gives $\Delta = 0.0317 \pm 0.0082$, $q_0 = -0.449 \pm 0.027$. Their correlation is 0.837, as on the grid.
- A timid chain accepts nearly every step and crawls. A bold chain refuses nearly every step and stands still. The mean squared jump measures the progress: the tuned chain on the supernovae jumps 36 times as far as the timid one.
- On a Gaussian target the acceptance rate of a step of width $s$ is $(2/\pi) \arctan(2/s)$. The jump is largest near $s = 2.4$, where the rate is 0.44. In $d$ dimensions the best step is $2.38/\sqrt{d}$ standard deviations, with the rate 0.234.
- Steps along the axes of a correlated posterior are refused more often. A step drawn from the covariance makes the rate independent of the correlation.
- The burn-in is the walk from the start to the posterior. From two starts far outside it, the chains on the supernovae arrive at steps 94 and 66. In the posterior, $\ln p$ lies on average $d/2$ below its peak.
- The chain of 100 000 steps on the offsets of 20 bins of supernovae accepts 24.8 percent of its steps. It finds every exact mean to within 0.055 standard deviations.
- With the jerk free, $q_0$ and $j_0$ are correlated by $-0.960$, and the posterior is a long, thin valley. Steps along the axes stop gaining near the mean squared jump 0.02 in $j_0$.
- The stretch move of Goodman and Weare proposes $y = x_j + z(x_k - x_j)$, with $g(z) \propto 1/\sqrt{z}$ on $[1/a, a]$. It accepts with the probability $\min(1, z^{d-1} p(y)/p(x_k))$. It has no step size and does not change under any linear map of the parameters.
- In the valley, 32 walkers jump 3.3 times as far per evaluation as the best Metropolis chain. The walkers must span the space, and the move suits posteriors of few parameters with one peak.
- Hamiltonian Monte Carlo draws a momentum $\phi$, follows $H = U + \tfrac12 \sum \phi_i^2$ with $L$ leapfrog steps of $\epsilon$, and accepts with the probability $\min(1, e^{-\Delta H})$. The leapfrog keeps volume and is reversible, so the accept step is exact.
- The leapfrog is stable only for $\epsilon < 2\sigma_\text{min}$. On a Gaussian with the correlation 0.9 the limit is 0.632, and at 0.65 the chain accepts 5.4 percent.
- On a normal target in 100 dimensions the mean squared jump of the Hamiltonian chain per gradient is 28.5 times that of the Metropolis chain per evaluation. A trajectory that lasts a whole period returns to its start.
- On the damped sine of Chapter 3, chains from 3.5 and 4.5 Hz stay in false minima for 20 000 steps. There $\ln p$ is about 1170 below the truth, yet their traces look steady.
- $\hat R$ compares the variance between chains with the variance within them. The four chains of the damped sine give 33 for $f$. Near the true peak it falls below 1.03 by 1000 steps and to 1.001 by 5000.
- Four chains that start in the same false minimum give $\hat R = 1.0035$. No statistic of the chains can see a region that none of them visited.
- With the systematic errors of DES-SN5YR in the covariance of 20 nodes, flat $\Lambda$CDM gives $\Omega_m = 0.353 \pm 0.017$ and $H_0 = 71.6 \pm 1.0$ km/s/Mpc, with $\hat R$ below 1.001. Without the systematic errors, $\Omega_m = 0.364 \pm 0.011$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta_t$ | the point of the chain after $t$ steps | @sec:mcm-metropolis-hastings |
| $\theta'$ | a proposed point | @sec:mcm-metropolis-hastings |
| $s$ | the width of a Gaussian step | @sec:mcm-metropolis-hastings |
| $z$ | a draw from $N(0, 1)$; in the stretch move, the factor of the step | @sec:mcm-metropolis-hastings |
| $\alpha$ | the probability that a proposal is accepted | @sec:mcm-metropolis-hastings |
| $q(\theta' \mid \theta)$ | the density of a proposal from $\theta$ | @sec:mcm-metropolis-hastings |
| $P_{ij}$ | the kernel: the probability of a step from state $i$ to state $j$ | @sec:mcm-metropolis-hastings |
| $\pi_i$ | the target probability of state $i$ | @sec:mcm-metropolis-hastings |
| $a(s)$ | the acceptance rate on a Gaussian target | @sec:mcm-tuning |
| $d$ | the number of parameters | @sec:mcm-tuning |
| $j_0$ | the jerk of the expansion | @sec:mcm-ensemble |
| $x_k$ | a walker of the ensemble, moved along the line through another walker $x_j$ | @sec:mcm-ensemble |
| $K$ | the number of walkers | @sec:mcm-ensemble |
| $a$ | the largest stretch, usually 2 | @sec:mcm-ensemble |
| $g(z)$ | the density of the factor of the stretch move | @sec:mcm-ensemble |
| $\phi$ | the momenta of Hamiltonian Monte Carlo | @sec:mcm-hamiltonian |
| $U(\theta)$ | the potential energy, $-\ln p(\theta)$ | @sec:mcm-hamiltonian |
| $H$ | the energy, $U + \tfrac12 \sum \phi_i^2$ | @sec:mcm-hamiltonian |
| $\epsilon$ | the leapfrog step | @sec:mcm-hamiltonian |
| $L$ | the number of leapfrog steps in a trajectory | @sec:mcm-hamiltonian |
| $\hat R$ | the potential scale reduction of Gelman and Rubin | @sec:mcm-convergence |
| $W$, $B$ | the variance within the chains, and $n$ times the variance of their means | @sec:mcm-convergence |
| $\Omega_m$ | the density of matter, as a fraction of the critical density | @sec:mcm-supernova-lab |
| $M$ | the absolute magnitude of a type Ia supernova | @sec:mcm-supernova-lab |

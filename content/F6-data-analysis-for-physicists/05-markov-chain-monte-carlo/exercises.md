---
title: Exercises
---

## The Metropolis-Hastings algorithm

::: exercise exr:mcm-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Of the chains of @fig:mcm-traces, one accepts 92.7 percent and another 21.4 percent. Which jumps farther in the mean square, and by what factor? (b) Look at panel (b) of @fig:mcm-burnin. Are the first 50 points of either chain a sample of the posterior? (c) In the table of @sec:mcm-ensemble, what happens to the jump of $j_0$ once the step grows past 0.4 of the full step? What kind of step would suit the valley? (d) Four chains of @sec:mcm-convergence start in the same false minimum. What is their $\hat R$ for $f$, and have they found the posterior?
:::

::: exercise exr:mcm-first-steps {level=1 kind=computation}
The chain of `TestPoisson` samples $p(\mu) \propto \mu^{12} e^{-\mu}$ from $\mu = 12$. (a) Its first proposal is 10.658. Compute the probability of the move. (b) The chain moves, and its second proposal is 8.004. Compute the probability of that move. (c) The third proposal is refused. What is the third point of the chain? (d) A proposal of $-1.5$ comes up. What does the chain do, and why?
:::

::: exercise exr:mcm-repeat {level=2 kind=derivation}
Let $a(\theta)$ be the probability that a step from $\theta$ is accepted. (a) Once the chain has moved to $\theta$, show that it stays there for $1/a(\theta)$ steps on average. (b) The chain spends a fraction $p(\theta)$ of its steps near $\theta$. Show that the distinct points of the chain, with the repeats left out, follow a density proportional to $p(\theta)\, a(\theta)$. (c) For 12 counts and the step 4, $a$ is 0.58 at $\mu = 6$, 0.65 at 12 and 0.68 at 20. Which way does leaving out the repeats move the mean, and why is $a$ smallest at small $\mu$?
:::

::: exercise exr:mcm-two-state {level=2 kind=derivation}
A chain has two states with the target $(\pi_1, \pi_2)$, and the proposal is always the other state. (a) Use `Kernel` to write the matrix $P$ for $\pi = (0.7, 0.3)$, and check detailed balance. (b) Show that at each step the difference between the distribution of the chain and the target is multiplied by $1 - P_{12} - P_{21}$. Compute the factor. (c) Now take $\pi = (0.5, 0.5)$. Write $P$, and describe the chain from state 1. Is the target stationary? Does the chain reach it?
:::

::: exercise exr:mcm-hastings-factor {level=2 kind=derivation}
The proposal $\mu' = \mu\, e^{s z}$, with $z$ from $N(0, 1)$, makes $\ln \mu'$ Gaussian about $\ln \mu$ with the width $s$. (a) Use @eq:prb-density-change to write the density $q(\mu' \mid \mu)$. (b) Show that $q(\mu \mid \mu')/q(\mu' \mid \mu) = \mu'/\mu$. (c) A chain leaves the factor out. Show that it has detailed balance with the target $p(\mu)/\mu$. (d) For 12 counts with a flat prior, what is the mean of that target?
:::

::: exercise exr:mcm-cost {level=1 kind=computation}
A grid of 100 cells along each axis needs $100^d$ evaluations for $d$ parameters. Suppose a Metropolis chain needs $50\,000\, d$ steps for the same posterior, one evaluation each. (a) For $d = 2$, which is cheaper, and by what factor? (b) From which $d$ on is the chain cheaper? (c) For $d = 20$, at one microsecond per evaluation, how long does each take?
:::

## Tuning a chain

::: exercise exr:mcm-rate {level=3 kind=derivation}
Derive @eq:mcm-rate. The target is $p = N(0, 1)$ and the step is $\theta' = \theta + s z$. (a) Write the mean acceptance as a double integral of $p(\theta)\, q(\theta' \mid \theta) \min[1, p(\theta')/p(\theta)]$. Show that it equals $\iint q \min[p(\theta), p(\theta')]$. Then use the symmetry of $q$ to show that it is twice the probability that $|\theta'| < |\theta|$ for $\theta$ drawn from $p$. (b) Write $\theta'^2 - \theta^2 = u v$ with $u = s z$ and $v = 2\theta + s z$. Find the variances of $u$ and $v$ and their correlation $\rho$. (c) Two Gaussian variables of mean 0 and correlation $\rho$ have the same sign with the probability $\tfrac12 + \arcsin(\rho)/\pi$. Show that $a(s) = 1 - (2/\pi) \arctan(s/2) = (2/\pi) \arctan(2/s)$.
:::

::: exercise exr:mcm-tilt {level=2 kind=derivation}
A posterior is Gaussian with the mean $m$ and the covariance matrix $\Sigma = L L^\mathsf{T}$. A chain proposes $\theta' = \theta + s L z$, with $z$ from $N(0, 1)$ in each coordinate. (a) Change variables to $u = L^{-1}(\theta - m)$. Show that the target becomes $N(0, 1)$ in each coordinate of $u$, and that the proposal becomes $u' = u + s z$. (b) Conclude that the acceptance rate does not depend on the correlation. (c) For two parameters and $s = 2.38/\sqrt{2}$, what rate do you expect, from panel (b) of @fig:mcm-accept? Compare it with the 21.4 percent of the chain on the supernovae.
:::

::: exercise exr:mcm-burnin-level {level=2 kind=computation}
For a Gaussian posterior of $d$ parameters, $\ln p - \ln p_\mathrm{max} = -\chi^2/2$, where $\chi^2$ follows the chi-squared distribution with $d$ degrees of freedom. (a) Find the mean and the standard deviation of $\ln p - \ln p_\mathrm{max}$. (b) For $d = 2$, the two chains of @fig:mcm-burnin average $-0.87$ and $-0.83$ over the 151 steps from 150 to 300. Compare these with (a), first as if the points were independent. (c) Why are the differences no cause for worry?
:::

::: exercise exr:mcm-moving {level=1 kind=context}
In the moving figure of @fig:mcm-chain set the correlation to 0.99. (a) With the step 1 the chain accepts 11.8 percent, and with the step 0.3 it accepts 35.8 percent. Why must the step be shorter for a stronger correlation? (b) Compute the width of the target across the ellipse, $\sqrt{1 - r^2}$, for $r = 0.9$ and $r = 0.99$. (c) At the step 0.3 the readout gives the standard deviation of $x$ as 0.71, though the target has 1. What does that say about 1000 steps?
:::

## An ensemble of walkers

::: exercise exr:mcm-zdraw {level=1 kind=computation}
(a) For $g(z) \propto 1/\sqrt{z}$ on $[1/a, a]$, find the constant that makes the area 1. (b) Show that $z = u^2/a$, with $u$ uniform on $[1, a]$, has the density $g$. (c) For $a = 2$, find the mean and the median of $z$.
:::

::: exercise exr:mcm-zfactor {level=3 kind=derivation}
Show that the stretch move has detailed balance with the factor $z^{d-1}$. Let $r = |x_k - x_j|$. (a) The proposal puts the probability $g(z)\, \mathrm{d}z$ on a point at the distance $zr$ from $x_j$ along the ray through $x_k$. In polar coordinates about $x_j$ the element of volume is $\rho^{d-1}\, \mathrm{d}\rho\, \mathrm{d}\Omega$. Show that the density of the proposal in $d$ dimensions is proportional to $g(z)/(r^d z^{d-1})$. (b) The move back from $y$ to $x_k$ uses the same $x_j$ and the factor $1/z$. Show that $g(1/z) = z\, g(z)$, and that the ratio of the two densities of the proposal is $z^{d-1}$. (c) Conclude @eq:mcm-stretch-accept from @eq:mcm-hastings.
:::

::: exercise exr:mcm-line {level=2 kind=context}
(a) Three walkers in three dimensions all start in the plane $j_0 = 1$. Show that no stretch move ever takes a walker out of that plane. (b) The walkers of `TestJerk` start with the spreads 0.01, 0.03 and 0.1 about $(0.03, -0.45, 1)$. Why does a spread this small do no harm? (c) Why do $K$ walkers with $K$ larger than $d$ suffice in principle, and why is $2d$ a safer minimum?
:::

::: exercise exr:mcm-per-eval {level=1 kind=computation}
Use the numbers of @sec:mcm-ensemble. (a) The variance of $j_0$ is $0.78^2$. How many evaluations does the best Metropolis chain need, on average, to move this far in the mean square? How many sweeps does a walker of the ensemble need, how many evaluations is that, and what does it cost for each walker? (b) The ensemble ran 2000 sweeps of 32 walkers, and discarded 250 sweeps. How many points remain, and how many are drawn in panel (a) of @fig:mcm-valley, which keeps every tenth sweep?
:::

## Hamiltonian Monte Carlo

::: exercise exr:mcm-leapfrog-exact {level=2 kind=derivation}
Show that the accept step of @eq:mcm-hmc-accept makes Hamiltonian Monte Carlo exact. (a) A half kick changes $\phi$ by an amount that depends only on $\theta$. A drift changes $\theta$ by an amount that depends only on $\phi$. Show that the Jacobian of each is 1, so that $L$ leapfrog steps keep the volume of phase space. (b) Run $L$ steps from $(\theta, \phi)$ to $(\theta', \phi')$, reverse the momentum, and run $L$ more. Show that you return to $(\theta, -\phi)$. (c) Combine the map with the reversal of the momentum at its end. Show that this proposal is its own inverse and keeps volume, and conclude from @eq:mcm-hastings that the accept probability is $\min(1, e^{-\Delta H})$.
:::

::: exercise exr:mcm-hmc-period {level=2 kind=computation}
On the standard normal target the leapfrog of step $\epsilon$ gives $\theta_n = \theta_0 \cos n\vartheta + (\epsilon \phi_0/\sin\vartheta) \sin n\vartheta$, with $\cos\vartheta = 1 - \epsilon^2/2$. (a) Check the formula for $n = 1$. (b) For $\epsilon = 0.3$, find $\vartheta$. With $\theta_0$ and $\phi_0$ drawn from $N(0, 1)$, find the mean of $(\theta_L - \theta_0)^2$ for $L = 10$ and $L = 20$. (c) Each trajectory costs $L + 1$ evaluations. Compare the jump per evaluation with the table of @sec:mcm-hamiltonian. Why do the two values for $L = 10$ in that table differ by 15 percent?
:::

::: exercise exr:mcm-hmc-ridge {level=2 kind=computation}
On the damped sine of @sec:mcm-convergence, the false minimum at 3.47 Hz has $\chi^2 = 2419.2$, and the ridge at 3.18 Hz has $\chi^2 = 2430.7$. (a) How many units of $U$ must a chain climb to cross the ridge? (b) In two dimensions the kinetic energy $\tfrac12(\phi_1^2 + \phi_2^2)$ of a fresh momentum has the density $e^{-K}$. With what probability does it exceed the height of (a)? (c) Could a Hamiltonian chain leave the false minimum in 10 000 trajectories? What does (b) leave out? (d) From the minimum at 4.18 Hz, with $\chi^2 = 2403.9$, the ridge at 3.83 Hz has $\chi^2 = 2436.0$. Repeat (a) and (b).
:::

## Has the chain converged?

::: exercise exr:mcm-rhat-two {level=2 kind=derivation}
Two chains of $n$ independent points each sample normal distributions of the same variance $\sigma^2$. (a) Both have the mean $\mu$. Show that $W$ and $B$ both have expected values close to $\sigma^2$, so that $\hat R$ is close to 1. (b) If their means are $\mu \pm \delta$, show that $B$ is close to $2 n \delta^2$ and $\hat R^2$ close to $1 + 2\delta^2/\sigma^2$ for large $n$. (c) Find $\hat R$ for $\delta = \sigma/2$ and for $\delta = 0.05\sigma$. Which one does the threshold 1.01 catch?
:::

::: exercise exr:mcm-rhat-ring {level=1 kind=computation}
The four chains of @sec:mcm-convergence have the mean frequencies 2.0073, 2.0074, 3.4713 and 4.1825 Hz, and $\hat R = 33.05$. (a) Compute the variance of the four means. (b) For large $n$, $\hat R^2 - 1$ is close to that variance divided by $W$. Estimate $W$ and its square root. (c) The two chains at the true peak have the standard deviation 0.005 Hz. Which chains set $W$?
:::

## Lab: the Hubble constant and the density of matter

::: exercise exr:mcm-lab-low-z {level=2 kind=derivation}
Expand @eq:mcm-lcdm for small $z$. (a) Show that $1/E(z) = 1 - \tfrac32 \Omega_m z + O(z^2)$. (b) Show that $d_L = (cz/H_0)[1 + (1 - \tfrac34 \Omega_m) z + O(z^2)]$. (c) Compare with @eq:bay-dl and show that $q_0 = \tfrac32 \Omega_m - 1$.
:::

::: exercise exr:mcm-lab-cost {level=1 kind=computation}
The lab spends 256 000 evaluations of the posterior. (a) Each takes $n^2$ products for $n$ moduli. At one nanosecond per product, how long do the products take with the 1829 supernovae and with the 20 nodes? (b) `MuFlat` computes 9 values of $1/E$ for each node: Simpson's rule on 8 slices. How many values of $1/E$ does the lab compute in all? (c) Why is the inverse of the covariance computed once, outside the posterior?
:::

::: exercise exr:mcm-lab-tension {level=1 kind=computation}
Planck gives $\Omega_m = 0.315 \pm 0.007$. (a) Find the difference between the lab's $0.3529 \pm 0.0168$ and Planck, in units of the combined standard deviation. (b) Repeat with the fit that ignores the systematic errors, $0.3635 \pm 0.0114$. (c) What would a report that left out the covariance of DES have claimed?
:::

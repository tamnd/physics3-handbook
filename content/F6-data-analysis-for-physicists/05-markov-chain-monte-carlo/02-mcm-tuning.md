---
title: Tuning a chain
---

The Metropolis algorithm samples the posterior for any step size, after enough steps. How many steps are enough depends on the size of the step. This section chooses it, and finds how long a chain takes to forget where it started.

## Timid and bold

@fig:mcm-traces runs three chains on the posterior of the supernovae, from the same start and with the same random numbers. Only the step differs. The middle chain has the step of @sec:mcm-metropolis-hastings. The top chain has one twentieth of it, and the bottom chain twenty times as much.

::: figure fig:mcm-traces {fig=f6-05-traces width=1}
Three step sizes on the posterior of $\Delta$ and $q_0$ from the supernovae. Each row is the trace of $q_0$ over the first 2000 steps of a Metropolis chain from the mean. The middle chain has the step $2.38/\sqrt{2}$ times the standard deviation of each parameter, the top chain one twentieth of it and the bottom chain twenty times as much. The dashed lines are the mean of $q_0$ on the grid of Chapter 4 and two standard deviations on each side. The timid chain accepts 92.7 percent of its proposals and drifts. The bold chain accepts 0.08 percent and stands still. The tuned chain accepts 21.4 percent and crosses the posterior many times.
:::

The timid chain accepts nearly every step, because a short step barely changes the posterior. It still crawls, and in 2000 steps it drifts across the posterior only once. The bold chain proposes points far out in the tails, where the posterior is tiny, and refuses almost all of them. In 2000 steps it moves once. Both chains give poor samples, for opposite reasons.

A useful measure of the progress is the *mean squared jump*, the average of $(\theta_{t+1} - \theta_t)^2$ over the chain. A refused step adds zero, and a short accepted step adds little, and the function `Jump` computes it for one parameter. For the offset $\Delta$ the three chains of 100 000 steps give:

| Step | Accepted | Mean squared jump of $\Delta$ |
|---|---|---|
| One twentieth | 92.7 percent | $4.3 \times 10^{-7}$ |
| Tuned | 21.4 percent | $1.55 \times 10^{-5}$ |
| Twenty times | 0.08 percent | $1.3 \times 10^{-7}$ |

In the mean square, the tuned chain jumps 36 times as far as the timid one, and 120 times as far as the bold one. A high acceptance rate is not the aim, and the aim is to move far while still being accepted often enough.

## The acceptance rate of a Gaussian

A Gaussian target makes this exact. Let the target be $N(0, 1)$ and the proposal $\theta' = \theta + s z$. Once the chain has reached the target, the fraction of steps it accepts is
$$ a(s) = \frac{2}{\pi} \arctan \frac{2}{s} . $$ {#eq:mcm-rate}
The derivation averages $\min(1, p(\theta')/p(\theta))$ over $\theta$ from the target and $z$ from $N(0, 1)$. It reduces to the probability that two correlated Gaussian variables have opposite signs (@exr:mcm-rate). For $s = 1$ the rate is $(2/\pi) \arctan 2 = 0.705$, and for $s = 2.4$ it is $(2/\pi) \arctan 0.833 = 0.442$. The function `Accept` writes the formula out:

```go file=examples/F6/mcmc/mcmc.go region=accept
// Accept is the acceptance rate of the Metropolis algorithm on a standard normal target
// with a Gaussian proposal of width s, once the chain is in the target: (2/pi) arctan(2/s).
func Accept(s float64) float64 { return 2 / math.Pi * math.Atan(2/s) }
```

The test `TestAccept` runs a chain of 200 000 steps for each of nine step sizes. The measured rates agree with @eq:mcm-rate to within 0.004:

| Step $s$ | Accepted | @eq:mcm-rate | Mean squared jump |
|---|---|---|---|
| 0.3 | 0.905 | 0.905 | 0.073 |
| 1 | 0.705 | 0.705 | 0.454 |
| 2.4 | 0.440 | 0.442 | 0.743 |
| 5 | 0.241 | 0.242 | 0.569 |
| 30 | 0.043 | 0.042 | 0.111 |

The mean squared jump is largest near $s = 2.4$, in units of the standard deviation of the target. There the chain accepts 44 percent of its steps. Panel (a) of @fig:mcm-accept shows both curves. The jump falls off slowly on either side of its peak, so the step need not be exact. The steps 2 and 3 both give 0.727, within 3 percent of the best.

::: figure fig:mcm-accept {fig=f6-05-accept width=1}
The acceptance rate and the length of the jumps. (a) A Metropolis chain on the standard normal target with a Gaussian step of width $s$. The accent dots are the acceptance rates from 200 000 steps for each $s$, on the curve $(2/\pi) \arctan(2/s)$. The black dots are the mean squared jumps, joined by a line to guide the eye. They peak near $s = 2.4$, where the rate is 0.44. (b) The acceptance rate in $d$ dimensions with the step $2.38/\sqrt{d}$ in each coordinate, from 100 000 steps for each $d$. It falls from 0.355 in two dimensions toward 0.234 (dashed).
:::

In $d$ dimensions each step changes every coordinate, and the chances of a refusal add up. Roberts, Gelman and Gilks found the best step for a target of $d$ independent Gaussian parameters, as $d$ grows large [@roberts1997]. It is $2.38/\sqrt{d}$ times the standard deviation in each coordinate, and the chain then accepts 23.4 percent of its steps. Panel (b) of @fig:mcm-accept shows the rate with this step. It is 0.355 for $d = 2$, 0.247 for $d = 20$, and 0.238 for $d = 100$. A rate between 20 and 50 percent is the usual rule of thumb that follows from this.

The step falls as $1/\sqrt{d}$, so each coordinate moves less per step as $d$ grows. A chain needs about $d$ times as many steps to cross the posterior. That is the linear growth quoted at the end of @sec:mcm-metropolis-hastings. It is slow next to the grid, whose cost multiplies by 100 with each new parameter.

The chain on the supernovae used the step $2.38/\sqrt{2}$ times the standard deviations, yet it accepted 21.4 percent, not 35.5. The two parameters are correlated by 0.835, and the oval of @fig:mcm-path leans. Across the oval it is narrower than either standard deviation, by the factor $\sqrt{1 - r^2} = 0.55$ of @eq:bay-slice. Steps along the axes cross that narrow width more often than they would on a round target, and more of them are refused. A step drawn from the covariance matrix of the posterior would follow the lean (@exr:mcm-tilt).

@fig:mcm-chain is a Gaussian target of two parameters with the correlation 0.9. The chain takes 1000 steps of width 1 from the origin and accepts 309 of them. In the moving figure you can change the correlation and the step. With the step 0.1 the chain accepts 88.7 percent, but its mean squared jump is only 0.008. With the step 5 it accepts 2.6 percent, and the trace is a row of long flat runs. With the correlation 0 and the step 2.4 it accepts 22.9 percent and fills the circle.

::: figure fig:mcm-chain {fig=f6-05-chain width=1 interactive=mcm-chain}
A Metropolis chain on a Gaussian target of two parameters, with the means 0, the standard deviations 1 and the correlation 0.9. The chain takes 1000 steps of width 1 from the origin and accepts 309 of them. (a) The points of the chain on the ellipses of one and two standard deviations. The first 100 steps are joined by a line. (b) The trace of $x$.
:::

## Burn-in

A chain started far from the posterior spends its first steps walking toward it. Those points are not a sample of the posterior. They are a record of the start, and they are called the **burn-in** of the chain. @fig:mcm-burnin starts two chains with the tuned step from two points far outside the posterior: $(\Delta, q_0) = (0.3, 0.5)$ and $(-0.2, -1.5)$.

::: figure fig:mcm-burnin {fig=f6-05-burnin width=1}
Two Metropolis chains that start far from the posterior of $\Delta$ and $q_0$, with the tuned step. One starts at $(0.3, 0.5)$ and the other at $(-0.2, -1.5)$. (a) The first 150 steps of each. The posterior is the small oval near $(0.03, -0.45)$, the 95 percent curve of Chapter 4. (b) The log of the posterior less its value at the mean of the grid, against the step. It is $-461$ and $-1302$ at the two starts. The chains first come within two standard deviations of the mean in both parameters at steps 94 and 66 (dots), and then stay near 0.
:::

At the first start the log of the posterior lies 461 below its value at the mean of the grid. At the second it lies 1302 below. The posterior there is $e^{-461}$ times its value near the peak. Every step uphill is accepted, so the chains climb quickly. They first come within two standard deviations of the mean, in both parameters, at steps 94 and 66.

Panel (b) of @fig:mcm-burnin gives a first test of when a chain has arrived. Plot $\ln p$ against the step: during the burn-in it climbs. Once the chain is in the posterior it fluctuates about a level and stops rising. For a Gaussian posterior of $d$ parameters, $\ln p$ lies on average $d/2$ below its peak. From step 150 to step 300 the two chains average $-0.87$ and $-0.83$, near $-1$ for $d = 2$.

The usual practice is to discard the burn-in, the points before the chain arrives. Discarding too much costs only time: the first 1000 steps of 100 000 are 1 percent. Discarding too little biases every mean and every quantile. Two chains from different starts that end with the same histogram are a better test than either chain by itself. A later section of this chapter makes that test a number.

## Twenty offsets

The chain behind panel (b) of @fig:mcm-opening follows this recipe. The 955 supernovae are sorted by redshift and split into 20 bins of 47 or 48. The function `Bins` subtracts the curve of Chapter 4, with $\Delta = 0.0317$ and $q_0 = -0.449$, from every modulus. Each bin then gets its own offset, a parameter of its own. `BinPost` is the posterior of the twenty offsets with flat priors.

The residuals of one bin depend only on the offset of that bin. So the posterior is a product of 20 Gaussians, and the offset of each bin has an exact answer, the weighted mean of its residuals. This is the target of Roberts, Gelman and Gilks, with $d = 20$. The step in each offset is $2.38/\sqrt{20}$ times its standard deviation. The test `TestBins` runs 100 000 steps from zero and discards the first 5000.

The chain accepts 24.8 percent of its steps, close to the 24.7 percent of panel (b) of @fig:mcm-accept for $d = 20$. Each of the twenty means agrees with the weighted mean of its bin. The largest difference is 0.055 of a standard deviation. The first bin, at the mean redshift 0.028, shows the size of the agreement:

| First bin, 47 supernovae | Offset | Standard deviation |
|---|---|---|
| Weighted mean | 0.00077 | 0.01786 |
| Chain | 0.00078 | 0.01808 |

No bin lies more than 2 standard deviations from zero, so the curve of Chapter 4 fits within the errors at every redshift below 0.5. Since the bins are independent, twenty grids of one parameter each would also give these numbers. The chain does not use that: it treats the twenty offsets as one posterior, and it would work as well if they were coupled.

::: check chk:mcm-tuning
1. A chain on the target $N(0, 1)$ has the step $s = 2$. What fraction of its steps does it accept?
2. A posterior of 50 independent Gaussian parameters has the standard deviations $\sigma_i$. What step would you give each coordinate, and what acceptance rate do you expect?
3. The log of the posterior of a chain, less its largest value, is $-2000$ at the start, climbs, and from step 300 on fluctuates near $-2$. Which points do you discard?
:::

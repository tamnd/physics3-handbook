---
title: Exercises
---

## From likelihood to posterior

::: exercise exr:bay-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Look at @fig:bay-priors. For which count does the choice of the prior move the posterior more, compared with its width? (b) What density in $\mu$ does a prior flat in $\tau = 1/\mu$ give, by the end of @sec:bay-theorem? (c) How many cells does a grid of 100 cells per axis need for 20 parameters, by @sec:bay-grid? Where your guess was off, say which idea of the chapter you had missed.
:::

::: exercise exr:bay-signal {level=2 kind=computation}
Chapter 1 found 12 events in a window where the background by itself gives the mean 4.2, and the probability of 12 or more from the background was 0.00137 (@sec:prb-poisson). Compare two hypotheses: no signal, so that $\mu = 4.2$, and a signal of 8 events on top, so that $\mu = 12.2$. (a) Compute $P(12 \mid \mu)$ for both. (b) Before the data, you give the signal the probability 0.5. What is the probability that there is no signal, given the 12 events? (c) Repeat with the probability 0.01 for the signal, for a search with no reason to expect it. (d) Why is neither answer the tail probability 0.00137?
:::

::: exercise exr:bay-gamma {level=2 kind=derivation}
Under a flat prior, $k$ counts give the posterior $p(\mu \mid k) = \mu^k e^{-\mu}/k!$. Use $\int_0^\infty \mu^n e^{-\mu}\,\mathrm{d}\mu = n!$. (a) Show that the area of $p$ is 1. (b) Show that its mean is $k + 1$ and its variance $k + 1$. (c) Show that its mode is at $\mu = k$. (d) For $k = 12$, how many standard deviations lies the mean above the mode?
:::

::: exercise exr:bay-two-runs {level=2 kind=derivation}
A source gives counts at a rate $\lambda$ per second. A run of $t_1$ seconds gives $k_1$ counts, and a second run of $t_2$ seconds gives $k_2$. (a) Write the likelihood of each run. (b) Start from a flat prior in $\lambda$. Find the posterior after the first run, and use it as the prior of the second. (c) Show that the result is the posterior of $k_1 + k_2$ counts in one run of $t_1 + t_2$ seconds. (d) What are its mean and standard deviation?
:::

::: exercise exr:bay-tau {level=2 kind=derivation}
A run gives 12 counts. (a) Take a prior flat in $\tau = 1/\mu$. Use @eq:prb-density-change to show that it is proportional to $1/\mu^2$ as a density in $\mu$. (b) Show that the posterior is $\mu^{10} e^{-\mu}/10!$, and give its mean and mode. (c) @exr:lik-reparam found that the likelihood has the area 1 over $\mu$ and $1/132$ over $\tau$. Which of the two posteriors, flat in $\mu$ or flat in $\tau$, is the likelihood scaled to the area 1 over its own variable?
:::

## Priors

::: exercise exr:bay-jeffreys {level=3 kind=derivation}
The prior of Jeffreys is proportional to $\sqrt{I(\theta)}$, where $I(\theta)$ is the Fisher information of @sec:lik-intervals. (a) For one Poisson count, $\ln L = k \ln \mu - \mu - \ln k!$. Show that $I(\mu) = 1/\mu$, using that the mean of $k$ is $\mu$. (b) Write the likelihood in $\tau = 1/\mu$. Show that $I(\tau) = I(\mu)\,(\mathrm{d}\mu/\mathrm{d}\tau)^2 = 1/\tau^3$, so the rule gives the prior $\tau^{-3/2}$. (c) Transform the prior $\mu^{-1/2}$ to $\tau$ with @eq:prb-density-change, and show that it is the prior of (b). Why does this make the rule independent of the name of the parameter?
:::

::: exercise exr:bay-zero-levels {level=1 kind=computation}
A search sees 0 events with no background. (a) Under a flat prior, find the upper limits at 90 percent and at 99 percent. (b) Do the same under the prior of Jeffreys, using that $\mu = z^2/2$ with $z$ Gaussian, as in @ex:bay-zero. The Gaussian holds 90 percent within $\pm 1.645$ and 99 percent within $\pm 2.576$. (c) By what factor do the two limits differ at each level?
:::

::: exercise exr:bay-gauss-product {level=2 kind=derivation}
A Gaussian prior of mean $x_1$ and width $u_1$ meets a Gaussian likelihood of mean $x_2$ and width $u_2$. (a) Expand the exponent of their product as $-\tfrac{1}{2}(a\theta^2 - 2b\theta + c)$, and find $a$ and $b$. (b) Complete the square and show that the posterior is a Gaussian of mean $b/a$ and width $1/\sqrt{a}$. (c) Show that this is @eq:bay-gauss-product. (d) Which of the two results has the larger effect on the posterior, and why?
:::

::: exercise exr:bay-h0-order {level=1 kind=context}
Take the two values of $H_0$ of @sec:bay-priors, $67.4 \pm 0.5$ from Planck and $73.04 \pm 1.04$ from SH0ES. (a) Use SH0ES as the prior and Planck as the data. What is the posterior? Why is it the same as before? (b) Compute the $\chi^2$ of the two results about their weighted mean (@sec:cmb-consistency). (c) F2 would multiply the uncertainty of the weighted mean by the Birge ratio $\sqrt{\chi^2/\nu}$. What would that give? Is the combined value then of any use?
:::

## Posteriors on a grid

::: exercise exr:bay-cells {level=2 kind=computation}
Compute the posterior of 12 counts under a flat prior with `Posterior`, on the range 0 to 40. (a) Find the mean for 10, 20 and 40 cells. (b) The mean stops improving at about $13 - 6 \times 10^{-6}$. Show that this is the mean of the gamma density of shape 13 cut off at 40. (c) The grid in $\mu$ for 0 counts and the prior of Jeffreys needed 10 000 cells for two digits (@fig:bay-grid1). Why does this posterior need so few?
:::

::: exercise exr:bay-sqrt {level=2 kind=derivation}
The posterior of Jeffreys for 0 counts is $p(\mu) = \mu^{-1/2} e^{-\mu}/\sqrt{\pi}$. (a) Use @eq:prb-density-change to show that $s = \sqrt{\mu}$ has the density $2e^{-s^2}/\sqrt{\pi}$. (b) A Go function that gives $\ln p$ in $s$, up to a constant, is `PoissonPost(0, JeffreysPrior)(s*s) + math.Log(2*s)`. Explain each of its two terms. (c) Why does a grid in $s$ give the 95 percent point with 100 cells, when a grid in $\mu$ does not with 10 000?
:::

::: exercise exr:bay-cost {level=1 kind=computation}
A computer evaluates a posterior in $10^6$ cells per second. (a) How long does a grid of 30 cells per axis take for the six parameters of the standard model of cosmology? (b) For 20 parameters? Compare it with the age of the universe, $1.4 \times 10^{10}$ years. (c) Why does a coarser grid not save the second case?
:::

::: exercise exr:bay-offset {level=2 kind=derivation}
(a) Start from @eq:bay-modulus with the luminosity distance of @eq:bay-dl, and derive @eq:bay-offset. (b) The supernovae give $\Delta = 0.0317$. What absolute magnitude $M$ would $H_0 = 73$ require? And $H_0 = 67.4$? (c) By how much must the two values of $M$ differ? Why must the calibration of $M$ come from outside the Hubble diagram?
:::

## Marginalisation

::: exercise exr:bay-gauss-slice {level=2 kind=derivation}
A posterior of two parameters $x$ and $y$ is a Gaussian with the means 0, the standard deviations $\sigma_x$ and $\sigma_y$ and the correlation $r$. Up to a constant, its logarithm is
$$ \ln p = -\frac{1}{2(1 - r^2)} \left[ \frac{x^2}{\sigma_x^2} - \frac{2rxy}{\sigma_x \sigma_y} + \frac{y^2}{\sigma_y^2} \right] . $$
(a) Fix $y = y_0$ and complete the square in $x$. Show that the slice is a Gaussian of mean $r \sigma_x y_0/\sigma_y$ and standard deviation $\sigma_x \sqrt{1 - r^2}$, as in @eq:bay-slice. (b) Complete the square in $y$ instead, and integrate over $y$. Show that the marginal of $x$ is a Gaussian of standard deviation $\sigma_x$. (c) For the supernovae, $\sigma_\Delta = 0.0082$, $\sigma_{q_0} = 0.0267$ and $r = 0.835$. By (a), how far does the mean of the slice move when $q_0$ goes from $-0.449$ to $-0.55$? The grid moves it from 0.0317 to 0.0052.
:::

::: exercise exr:bay-log-centres {level=2 kind=computation}
The posterior of 12 counts with a flat prior is the gamma density of shape 13. Write it in $\lambda = \ln \mu$. (a) Use @eq:prb-density-change to show that the density in $\lambda$ is proportional to $e^{13\lambda} \exp(-e^{\lambda})$. (b) Find its mode, and turn it back into $\mu$. (c) Why is its median $\ln 12.668$? (d) Its mean is $\psi(13) = 2.5260$, where $\psi$ is the digamma function. Which $\mu$ does that give? Put the three centres in order, and compare with the order in $\mu$.
:::

::: exercise exr:bay-slices {level=2 kind=computation}
Use `Posterior` and `LogLikeSN` with the 955 supernovae below $z = 0.5$, as the test does for $q_0 = -0.55$. (a) Compute the slice of $\Delta$ at $q_0 = -0.40$ and at $q_0 = -0.50$. Give the mean of each, and $H_0$ from @eq:bay-h0 with $M = -19.253$. (b) Find the slope of the mean of the slice against $q_0$. Compare it with $r \sigma_\Delta/\sigma_{q_0}$ from @exr:bay-gauss-slice. (c) Multiply the slope by $\sigma_{q_0} = 0.0267$, and add the result in quadrature to the width 0.0045 of the slice. Compare the sum with the width of the marginal.
:::

## Credible intervals

::: exercise exr:bay-three-intervals {level=1 kind=computation}
A run gives 3 counts, and the prior is flat, so the posterior is the gamma density of shape 4. (a) Use `Quantile` and `HPD` to find the central interval and the interval of highest density at 95 percent. (b) How long is each? (c) A theory predicts $\mu = 1$. Which of the two intervals holds it? What does that say about testing a theory against an interval?
:::

::: exercise exr:bay-signal-prior {level=3 kind=computation}
@sec:bay-intervals put a flat prior on the signal $s$. Try instead $p(s) \propto 1/\sqrt{s + b}$ for $s \ge 0$, the prior of Jeffreys for the mean $s + b$ of the count. (a) Write the posterior for 0 counts, and show that it now depends on $b$. (b) Find the 95 percent upper limit on a grid for $b = 1$ and for $b = 4.2$. (c) Show that for $b = 0$ the limit is the 1.92 of @ex:bay-zero. (d) Toward which limit do the values move as $b$ grows, and why?
:::

::: exercise exr:bay-one-count {level=2 kind=computation}
A counter with the background $b = 4.2$ sees 1 count. (a) With a flat prior on $s \ge 0$, find the 95 percent credible upper limit on $s$. Use the ratio of @sec:bay-intervals or a grid. (b) Find the classical limit: the mean $\mu$ for which $P(k \le 1 \mid \mu) = 0.05$, less the background. (c) Place the two limits in the table of @sec:bay-intervals, between 0 and 2 counts.
:::

## The lab

::: exercise exr:bay-hubble-prior {level=2 kind=derivation}
The lab put a flat prior on $H_0$. Take a prior flat in $\ln H_0$ instead. (a) Show that the new posterior is the old one times $1/H_0$, divided by a constant. (b) The old posterior is close to a Gaussian of mean $\bar H$ and width $\sigma$, with $\sigma \ll \bar H$. Show that the mean moves by about $-\sigma^2/\bar H$. (c) How far does it move for $71.27 \pm 0.93$? The test finds 71.258 on the grid.
:::

::: exercise exr:bay-hubble-fifty {level=3 kind=computation}
A smaller lab takes the 50 supernovae of DES-SN5YR with the lowest redshifts, up to $z = 0.0312$. (a) Fix $q_0 = -0.449$, and find the posterior of $\Delta$ with `Posterior` and `LogLikeSN`. (b) Turn it into the posterior of $H_0$ with `PostH0`, using $M = -19.253 \pm 0.027$. (c) How much of the uncertainty of $H_0$ comes from the supernovae, and how much from $M$? Compare with the lab. (d) Repeat (a) with $q_0 = -0.55$. Does the choice of $q_0$ matter for these supernovae?
:::

::: exercise exr:bay-update {level=2 kind=computation}
Take the prior of @fig:bay-update, the gamma density of shape 16 and rate 4. (a) Use `GammaUpdate` with the first 5 counts of `UpdateCounts`: 5, 5, 6, 8 and 5. Give the posterior mean and standard deviation, and the weight $w$ of @eq:bay-gamma-update. (b) Do the same with all 20 counts. (c) Start instead from the flat prior, the shape 1 and the rate 0, and use all 20 counts. (d) How many counts in how many intervals is the prior worth?
:::

---
title: Exercises
---

## Correlated samples

::: exercise exr:mce-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) For the chain with $\rho(k) = 0.9^k$, by what factor is the error of the mean larger than $\sigma/\sqrt{N}$? (b) Look at panel (a) of @fig:mce-plateau. How does the error from blocks change as $b$ grows, and where does it stop? (c) How many distinct periods does a bootstrap sample of 15 hold on average, and how many did the three samples of @fig:mce-resample hold?
:::

::: exercise exr:mce-ch5-chain {level=1 kind=computation}
The chain of @sec:mcm-metropolis-hastings, with steps of width 4, ran 100 000 steps on the posterior of 12 counts. It gave the mean 12.926 and the standard deviation 3.56, and `TauInt` gives it $\hat\tau = 3.84$. (a) Compute the error of the mean. (b) How many errors does the mean lie from the exact 13? Is that cause for alarm? (c) How many steps would bring the error to 0.01?
:::

::: exercise exr:mce-var-mean {level=2 kind=derivation}
(a) Write $\operatorname{Var}(\bar x)$ as $N^{-2} \sum_{s, t} \operatorname{Cov}(x_s, x_t)$, and count the pairs at each distance to derive @eq:mce-var-mean. (b) Show that for $\rho(k) = \phi^k$ the bracket equals $F(N)$ of @eq:mce-block-ar1. (c) `TestToys` uses chains of 16 384 steps with $\phi = 0.9$. Compute the exact error of one mean, and compare it with $\sqrt{19/16\,384}$.
:::

::: exercise exr:mce-negative {level=2 kind=derivation}
An AR(1) chain has $\phi = -0.5$, so that each point tends to lie on the other side of the mean from the one before. (a) Compute $\tau_\mathrm{int}$ from @eq:mce-tau-ar1. (b) By what factor is the error of the mean smaller than $\sigma/\sqrt{N}$? What is the effective sample size of a chain of $N$ steps? (c) Can a Metropolis chain behave like this? Think of a chain whose proposal is the reflection of the point about the mean.
:::

::: exercise exr:mce-window-tail {level=2 kind=computation}
For the AR(1) chain of $2^{20}$ steps with $\phi = 0.9$, take three windows, $W = 30$, 47 and 100. (a) For each, compute the true correlation left out after $W$, $\phi^{W+1}/(1 - \phi)$. (b) Compute the noise of $\hat\tau(W)$ from @eq:mce-tau-error, with $\tau_\mathrm{int} = 9.5$. (c) Add the two in quadrature. Which window gives the smallest total error of $\hat\tau$?
:::

::: exercise exr:mce-sum-zero {level=2 kind=derivation}
The full sum of the estimated autocorrelation is always zero. (a) For the chain 1, 2, 6, compute $\hat C(0)$, $\hat C(1)$ and $\hat C(2)$ from @eq:mce-rho-hat. Check that $\tfrac12 + \hat\rho(1) + \hat\rho(2) = 0$. (b) Prove it for every chain of $N$ points, starting from the square of $\sum_t (x_t - \bar x)$. (c) On the AR(1) chain of $2^{20}$ steps, the window $W = 47$ gives $\hat\tau = 9.278$. What do the lags from 48 to $N - 1$ sum to?
:::

::: exercise exr:mce-ess-cost {level=1 kind=computation}
Each step of a chain takes one millisecond. (a) How long does the tuned chain of the opening take to reach the error 0.0079? (b) How many steps, and how long, would the timid chain need to reach the same error? Use $\hat\tau = 2.39$ and 241. (c) What does this say about the value of tuning a chain before running it long?
:::

## Binning

::: exercise exr:mce-block-ar1 {level=2 kind=derivation}
(a) Put $b$ for $N$ in @eq:mce-var-mean. Show that $b$ times the variance of a block mean of the AR(1) chain is $F(b)$ of @eq:mce-block-ar1. (b) Show that for large $b$, $F(b)/2\tau_\mathrm{int} \approx 1 - 2\phi/(2\tau_\mathrm{int} b (1 - \phi)^2)$, which is $1 - 9.47/b$ for $\phi = 0.9$. (c) How long must the blocks be for the error from blocks to reach 99 percent of the plateau?
:::

::: exercise exr:mce-blocks-few {level=1 kind=computation}
The standard deviation of $n$ independent normal values has the relative uncertainty $1/\sqrt{2(n - 1)}$. (a) What is the relative uncertainty of $\epsilon(b)$ from 64 blocks? From 8 blocks? (b) How many blocks give 5 percent? (c) For a chain with $\tau_\mathrm{int} = 241$, blocks must have at least $20\tau_\mathrm{int}$ steps. How many steps does the chain need for 5 percent?
:::

::: exercise exr:mce-tuned-blocks {level=1 kind=computation}
The tuned chain of the opening has the naive error 0.003607. Its errors from blocks of 64, 256 and 1024 steps are 0.007719, 0.007812 and 0.007887. (a) From the blocks of 256 steps, compute $\tau_\mathrm{int}$. (b) Compare it with $\hat\tau = 2.39$ from the window. (c) How many blocks does the chain of a million steps have at $b = 1024$, and how large is the uncertainty of $\epsilon(1024)$?
:::

## The bootstrap

::: exercise exr:mce-boot-distinct {level=2 kind=derivation}
A bootstrap sample draws $N$ readings with replacement from $N$. (a) Show that a given reading is left out with the probability $(1 - 1/N)^N$. (b) Show that the sample holds on average $N[1 - (1 - 1/N)^N]$ distinct readings. Compute it for $N = 15$. (c) Find the limit of the fraction of distinct readings for large $N$.
:::

::: exercise exr:mce-boot-factor {level=2 kind=derivation}
Let $\bar x$ and $s$ be the mean and the standard deviation, with $N - 1$, of $N$ readings. A bootstrap sample has the mean $\bar x^*$. (a) Show that each draw of the sample has the mean $\bar x$ and the variance $(N - 1)s^2/N$, over the random choice. (b) Show that $\operatorname{Var}(\bar x^*) = \frac{N - 1}{N} \frac{s^2}{N}$. (c) For the 15 periods, compute the bootstrap error that an endless run of samples would give, and compare it with 0.0134 s.
:::

::: exercise exr:mce-median-exact {level=3 kind=derivation}
The bootstrap distribution of a median can be computed without random numbers. Sorted, the first eight periods of the long pendulum are 1.92, 1.95, 1.98, 1.99, 2.00, 2.00, 2.00 and 2.03 s. The other seven are 2.03, 2.06, 2.06, 2.07, 2.08, 2.09 and 2.10 s. (a) The median of a sample of 15 is the eighth smallest value. Show that it is at most $v$ when at least 8 of the 15 draws are at most $v$. (b) A draw is at most 2.00 s with the probability $7/15$. Write the probability that the median is at most 2.00 s as a sum over the binomial distribution. (c) Compute the probabilities that the median is 2.00, 2.03 and 2.06 s. Compare them with the counts 3769, 3836 and 1876 of 10 000.
:::

::: exercise exr:mce-ratio-prop {level=1 kind=computation}
The long pendulum gives $2.0240 \pm 0.0137$ s and the short one $0.9967 \pm 0.0105$ s. (a) Compute the relative error of each mean. (b) Propagate them to the error of the ratio, as in @sec:prp-products. (c) The bootstrap gives 0.0247. How many errors does the ratio lie from 2?
:::

::: exercise exr:mce-block-bootstrap {level=2 kind=derivation}
A chain of $N$ steps with $\tau_\mathrm{int} \gg 1$ is resampled point by point. (a) Use @exr:mce-boot-factor to show that the bootstrap error of its mean is close to $s/\sqrt{N}$. (b) For the timid chain of the opening, compare that with the error from $\hat\tau$. (c) Now cut the chain into $n$ blocks of $b \gg \tau_\mathrm{int}$ steps and resample whole blocks. Show that the bootstrap error of the mean is then close to the error from blocks, $\epsilon(b)$.
:::

## The jackknife

::: exercise exr:mce-jack-mean {level=1 kind=derivation}
Let $\theta$ be the mean of $N$ readings. (a) Show that $\bar x_{(i)} - \bar x = -(x_i - \bar x)/(N - 1)$. (b) Show that the jackknife means have the mean $\bar x$, so that $b_\mathrm{J} = 0$. (c) Put the jackknife means into @eq:mce-jack-error, and show that $\sigma_\mathrm{J} = s/\sqrt N$.
:::

::: exercise exr:mce-jack-var {level=2 kind=derivation}
Let $d_i = x_i - \bar x$, $S = \sum_i d_i^2$ and $v = S/N$. (a) Leave out $x_i$. Show that the other $N - 1$ readings have the sum of squares $S - N d_i^2/(N - 1)$ about their own mean. (b) Find the mean of the $N$ jackknife values of $v$, and show that $b_\mathrm{J} = -S/(N(N - 1))$. (c) Show that $\theta_\mathrm{J} = s^2$. For the 15 periods $v = 0.0026107$ s$^2$. Check $b_\mathrm{J} = -0.0001865$ s$^2$.
:::

::: exercise exr:mce-g-bias {level=2 kind=derivation}
The mean period $\bar T$ scatters about the true period $\mu$ with the error $\sigma_{\bar T}$. (a) Expand $g(T) = 4\pi^2 L/T^2$ to second order about $\mu$. Show that the mean of $g(\bar T)$ exceeds $g(\mu)$ by $3g\,\sigma_{\bar T}^2/\mu^2$. (b) Show that the bias divided by the error $2g\,\sigma_{\bar T}/\mu$ is $1.5\,\sigma_{\bar T}/\mu$. Compute the bias, the error and their ratio for $\bar T = 2.0240$ s, $\sigma_{\bar T} = 0.013656$ s and $L = 1.00$ m. (c) How large must the relative error of $\bar T$ be for the bias to reach a tenth of the error?
:::

## When resampling fails

::: exercise exr:mce-block-jack {level=2 kind=derivation}
A chain of $N$ steps is cut into $n = N/b$ blocks with the means $m_j$. The blocked jackknife leaves out one block at a time. (a) Show that the mean of the chain without block $j$ is $(n\bar x - m_j)/(n - 1)$. (b) Apply @exr:mce-jack-mean to the block means. Show that the blocked jackknife error of the mean is $\epsilon(b)$ of @eq:mce-blocks. (c) The AR(1) chain of 16 384 steps gives $\epsilon(1) = 0.0078$ and $\epsilon(256) = 0.0335$. What errors do the jackknife of single points and the jackknife of blocks of 256 steps give?
:::

::: exercise exr:mce-boot-max {level=2 kind=derivation}
Draw $N$ readings evenly between 0 and 1. Call the largest $x_{[1]}$ and the second largest $x_{[2]}$. (a) Show that the largest value of a bootstrap sample is $x_{[1]}$ with the probability $1 - (1 - 1/N)^N$. Compute it for $N = 50$, and compare it with 6321 samples of 10 000. (b) Show that it is $x_{[2]}$ with the probability $(1 - 1/N)^N - (1 - 2/N)^N$. Compute it for $N = 50$, and compare it with the bar of 2348 samples at 0.9795. (c) Show that the largest of $N$ readings has the density $N x^{N-1}$, the mean $N/(N + 1)$ and the variance $N/((N + 1)^2 (N + 2))$.
:::

::: exercise exr:mce-coverage {level=1 kind=computation}
For large $B$ the 95 percent percentile interval of a mean is close to $\bar x \pm 1.96\sqrt{(N - 1)/N}\; s/\sqrt N$. (a) For $N = 3$, compare its half width with that of Student's interval, $4.303\, s/\sqrt N$. (b) Do the same for $N = 30$, with Student's factor 2.045. (c) For 2 degrees of freedom, Student's variable $(\bar x - \mu)\sqrt N/s$ lies within $\pm 1.600$ with the probability 0.749. It lies within $\pm 1.96$ with the probability 0.811. Compare these with the table of @sec:mce-failures.
:::

## Lab: a period from a phone

::: exercise exr:mce-lab-ends {level=2 kind=derivation}
The crossings come at the times $t_i = t_i^0 + e_i$. The $t_i^0$ are the times without noise, and the $e_i$ are independent, with the mean zero and the variance $\sigma_t^2$. (a) Show that the periods $T_i = t_i - t_{i-1}$ have the variance $2\sigma_t^2$, and that neighbours have the covariance $-\sigma_t^2$. (b) Put $\rho(1) = -1/2$ and $\rho(k) = 0$ for $k > 1$ into @eq:mce-var-mean. Show that $\operatorname{Var}(\bar T) = 2\sigma_t^2/N^2$, and check it against $\bar T = (t_N - t_0)/N$. (c) The lab gives $s = 1.85$ ms from 110 periods. Find $\sigma_t$ and the error of the mean period. How many independent periods would give the same error? Treat $\sigma_t$ as constant here, though it grows as the swing dies.
:::

::: exercise exr:mce-lab-amplitude {level=1 kind=computation}
The simulated pendulum has the period of small swings 1.79428 s. (a) A swing of amplitude $A$ lasts $1 + A^2/16$ times as long. Compute the periods of swings of 0.150 rad and 0.093 rad, and their difference. (b) The mean period is 1.00090 times the period of small swings. By how many percent does $4\pi^2 L/\bar T^2$ fall below $g$? (c) The amplitude falls as $\mathrm{e}^{-t/\tau_\mathrm{d}}$, from 0.150 rad to 0.093 rad in 196 s. Estimate $\tau_\mathrm{d}$, and compare it with the 400 s of the simulation.
:::

::: exercise exr:mce-lab-data {level=2 kind=data}
Read the crossings and the 110 periods from the file `lab-periods.csv` of the simulation `bootstrap`. (a) Compute the mean period in two ways, as the mean of the periods and as $(t_{110} - t_0)/110$. Compute $\hat\rho(1)$. (b) Compute the means of the first 55 periods and of the last 55. Find the error of each from its two ends, $s/55$, and the naive error $s/\sqrt{55}$, with $s = 1.85$ ms. (c) How many errors apart are the two halves, by each error? Is the drift of the period real?
:::

## Misconceptions

::: exercise exr:mce-thin {level=2 kind=derivation}
A chain of $N$ steps is thinned by $k$: only every $k$th step is kept. (a) The chain holds $k$ thinned chains, which start at the steps $1, 2, \dots, k$. Their means have the same variance. Show that the mean of the whole chain is the average of their means. Show that its variance is at most that of one of them. (b) Thinning the AR(1) chain with $\phi = 0.9$ by $k$ gives the AR(1) chain with $\phi^k$ and the same $\sigma$. Compute $\tau_\mathrm{int}$ of the thinned chain for $k = 10$ and $k = 100$. (c) Take $N = 2^{20}$ and $\sigma = 1$. Compute the exact errors of the means for $k = 1$, 10 and 100 from @eq:mce-tauint. Which $k$ gives the smallest error?
:::

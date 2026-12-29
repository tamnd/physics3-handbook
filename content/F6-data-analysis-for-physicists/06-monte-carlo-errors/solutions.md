---
title: Solutions
---

## Check yourself

::: answer chk:mce-ready
1. $2/\sqrt{100} = 0.2$. The error 0.02 needs $(2/0.02)^2 = 10\,000$ draws.
2. $\operatorname{Var}(x + y) = 1 + 1 + 2\rho = 2(1 + \rho)$.
3. $R = 2.0$, and both relative errors are 0.02. Added in quadrature they give 0.028, so the error of $R$ is 0.057.
4. A timid chain: its steps are short, and nearly all are accepted.
:::

::: answer chk:mce-autocorrelation
1. $\rho(2) = 0.5^2 = 0.25$ and $\tau_\mathrm{int} = 1.5/(2 \times 0.5) = 1.5$.
2. The error is $2\sqrt{100/200\,000} = 0.045$, and the effective sample size is $200\,000/100 = 2000$.
3. The program's time is $2\tau_\mathrm{int}$, so $\tau_\mathrm{int} = 10$.
:::

::: answer chk:mce-binning
1. The blocks need at least $20 \times 30 = 600$ steps, and about a hundred of them, so at most 1000 steps. Blocks of 600 steps leave 166 blocks, and blocks of 1000 steps leave 100. The chain of $3300\,\tau_\mathrm{int}$ steps leaves only this narrow range.
2. $\tau_\mathrm{int} = \tfrac12 (0.010/0.002)^2 = 12.5$.
3. Probably. The 100 blocks of 1000 steps give the error to about 7 percent, and the 10 blocks of 10 000 steps to about 24 percent. The two agree well within these uncertainties. Quote 0.051, from the 100 blocks.
:::

::: answer chk:mce-bootstrap
1. $(14/15)^{15} = 0.355$.
2. The median of an odd number of values is the middle one of them. Every value of a bootstrap sample is one of the readings.
3. By $\sqrt{2\tau_\mathrm{int}} = 10$.
:::

## Correlated samples

::: answer exr:mce-predict-check
(a) About 4, by $\sqrt{19} = 4.36$. (b) It grows and stops at a plateau near $b = 256$. (c) About 9.7, and the three samples held 10, 11 and 8.
:::

::: solution exr:mce-predict-check
(a) The chain is the AR(1) chain with $\phi = 0.9$. Its time is 9.5 steps by @eq:mce-tau-ar1, and the error of its mean is $\sqrt{2 \times 9.5} = 4.36$ times $\sigma/\sqrt{N}$. A guess of 1.1 takes only the correlation of neighbours into account. A guess of 10 belongs to $\phi = 0.98$. (b) The error from blocks of one step is the naive 0.00097. It climbs as the blocks grow and reaches 0.0041 at $b = 256$. It stays near 0.0042 up to $b = 1024$, and longer blocks give a noisy value. (c) A sample of 15 holds on average $15[1 - (14/15)^{15}] = 9.7$ distinct readings (@exr:mce-boot-distinct). The three samples of @fig:mce-resample held 10, 11 and 8.
:::

::: answer exr:mce-ch5-chain
(a) 0.031. (b) 2.4 errors. (c) About a million.
:::

::: solution exr:mce-ch5-chain
(a) By @eq:mce-tauint the error is $3.56\sqrt{2 \times 3.84/100\,000} = 0.0312$. The test `TestChapter5` checks it. (b) The mean lies $(13 - 12.926)/0.0312 = 2.4$ errors from 13. A deviation as large as this, in either direction, comes about once in 60 chains. It is worth a second chain, not alarm. (c) The error falls as $1/\sqrt{N}$, so $N = 2 \times 3.84 \times 3.56^2/0.01^2 = 973\,000$ steps, about a million.
:::

::: answer exr:mce-var-mean
(a) $N$ pairs at the distance 0 and $2(N - k)$ at the distance $k$. (b) The two sums are the same. (c) 0.0340, the same to three figures.
:::

::: solution exr:mce-var-mean
(a) The mean is $\bar x = N^{-1}\sum_t x_t$, so $\operatorname{Var}(\bar x) = N^{-2}\sum_{s,t}\operatorname{Cov}(x_s, x_t)$. The covariance is $\sigma^2\rho(|s - t|)$. Of the $N^2$ pairs, $N$ have $s = t$, and $2(N - k)$ have $|s - t| = k$. The pairs with $t = s + k$ have $s$ from 1 to $N - k$, and the swapped pairs are as many. So $\operatorname{Var}(\bar x) = N^{-2}\sigma^2[N + 2\sum_k (N - k)\rho(k)]$, which is @eq:mce-var-mean. (b) With $\rho(k) = \phi^k$ the bracket is $1 + 2\sum_{k=1}^{N-1}(1 - k/N)\phi^k$. This is the sum of @eq:mce-block-ar1 with $b = N$, so it equals $F(N)$. (c) $F(16\,384) = 19 - 1.8/(16\,384 \times 0.01) = 18.989$, and the error is $\sqrt{18.989/16\,384} = 0.03404$. The large-$N$ form gives $\sqrt{19/16\,384} = 0.03405$. A chain of 1700 times $\tau_\mathrm{int}$ is long enough for @eq:mce-tauint.
:::

::: answer exr:mce-negative
(a) $1/6$. (b) By $\sqrt{1/3} = 0.58$, and the effective sample size is $3N$. (c) Yes, in part, by mixing reflections with ordinary steps.
:::

::: solution exr:mce-negative
(a) $\tau_\mathrm{int} = (1 - 0.5)/(2 \times 1.5) = 1/6$. (b) The error is $\sigma\sqrt{2\tau_\mathrm{int}/N} = \sigma\sqrt{1/(3N)}$, which is 0.58 of $\sigma/\sqrt{N}$. The chain counts as $N/(2\tau_\mathrm{int}) = 3N$ independent draws. Negative correlations cancel part of the noise of the mean. (c) For a target symmetric about its mean, the reflected point has the same density, and the move is always accepted. A chain of nothing but reflections jumps between two points and never explores. Mixed with ordinary steps, reflections make neighbouring points lie on opposite sides of the mean. Physicists use such moves under the name of overrelaxation in models of spins.
:::

::: answer exr:mce-window-tail
(a) 0.38, 0.064 and 0.0002. (b) 0.10, 0.13 and 0.19. (c) 0.40, 0.14 and 0.19: the window 47 is best.
:::

::: solution exr:mce-window-tail
(a) $0.9^{31}/0.1 = 0.38$, $0.9^{48}/0.1 = 0.064$ and $0.9^{101}/0.1 = 0.0002$. These are 4.0, 0.67 and 0.003 percent of 9.5. (b) $\sqrt{2(2W + 1)/2^{20}} \times 9.5$ gives 0.103, 0.128 and 0.186. (c) In quadrature the totals are 0.395, 0.143 and 0.186. The short window loses true correlation, and the long one sums noise. Sokal's window with $c = 5$ sits near the best balance for an exponential $\rho$.
:::

::: answer exr:mce-sum-zero
(a) $\hat C(0) = 14/3$, $\hat C(1) = -1/3$ and $\hat C(2) = -2$, so $\tfrac12 - \tfrac1{14} - \tfrac37 = 0$. (b) The square is zero and equals $N\hat C(0) + 2N\sum_k \hat C(k)$. (c) $-9.278$.
:::

::: solution exr:mce-sum-zero
(a) The mean is 3, so the deviations are $-2$, $-1$ and 3. Then $\hat C(0) = (4 + 1 + 9)/3 = 14/3$, $\hat C(1) = (2 - 3)/3 = -1/3$ and $\hat C(2) = -6/3 = -2$. So $\hat\rho(1) = -1/14$ and $\hat\rho(2) = -3/7$, and $\tfrac12 - \tfrac1{14} - \tfrac6{14} = 0$. (b) Write $d_t = x_t - \bar x$, whose sum is zero. Expanding the square, $(\sum_t d_t)^2 = \sum_t d_t^2 + 2\sum_{k=1}^{N-1} \sum_{t=1}^{N-k} d_t d_{t+k} = N\hat C(0) + 2N\sum_{k=1}^{N-1} \hat C(k)$. It is zero, and dividing by $2N\hat C(0)$ gives the result. (c) The full sum is zero, so the lags after 47 sum to $-9.278$. Each of them is tiny, about $-9.3/N$ on average, but together they cancel the whole time. So the sum must stop at a window, and a longer sum does not tend to $\tau_\mathrm{int}$.
:::

::: answer exr:mce-ess-cost
(a) 1000 s, about 17 minutes. (b) About $10^8$ steps, 28 hours. (c) Tuning is cheap and saves a factor of 100.
:::

::: solution exr:mce-ess-cost
(a) The tuned chain reaches 0.0079 with its million steps, in $10^6 \times 10^{-3}$ s $= 1000$ s. (b) The error scales as $\sqrt{\tau_\mathrm{int}/N}$, so the same error needs $N = 10^6 \times 241/2.39 = 1.0 \times 10^8$ steps, or $1.0 \times 10^5$ s, 28 hours. (c) A few short runs to tune the step cost minutes, and they save more than a day for each result. A long run of an untuned chain wastes nearly all its time.
:::

## Binning

::: answer exr:mce-block-ar1
(a) The bracket of @eq:mce-var-mean with $N = b$. (b) The term $\phi^b$ vanishes. (c) About 480 steps, some 50 times $\tau_\mathrm{int}$.
:::

::: solution exr:mce-block-ar1
(a) A block of $b$ steps is a chain of $b$ steps. By @eq:mce-var-mean, $b$ times the variance of its mean is $1 + 2\sum_{k=1}^{b-1}(1 - k/b)\phi^k$, for $\sigma = 1$. Use $\sum_{k=1}^{b-1}\phi^k = (\phi - \phi^b)/(1 - \phi)$ and $\sum_{k=1}^{b-1}k\phi^k = \phi[1 - b\phi^{b-1} + (b - 1)\phi^b]/(1 - \phi)^2$. Collecting terms gives $F(b) = 2\tau_\mathrm{int} - 2\phi(1 - \phi^b)/(b(1 - \phi)^2)$. (b) For $b \gg \tau_\mathrm{int}$, $\phi^b$ is negligible, and $F(b)/2\tau_\mathrm{int} = 1 - 2\phi/(2\tau_\mathrm{int}\, b(1 - \phi)^2)$. For $\phi = 0.9$ the coefficient is $1.8/(19 \times 0.01) = 9.47$. (c) The error is $\sqrt{F(b)/2\tau_\mathrm{int}}$ of the plateau, and 0.99 needs $F/2\tau_\mathrm{int} = 0.980$, so $9.47/b = 0.0199$ and $b = 476$. That is 50 times $\tau_\mathrm{int}$. The rule of $20\tau_\mathrm{int}$ in @sec:mce-binning reaches 97.5 percent.
:::

::: answer exr:mce-blocks-few
(a) 8.9 and 27 percent. (b) 201 blocks. (c) About a million steps.
:::

::: solution exr:mce-blocks-few
(a) $1/\sqrt{126} = 0.089$ and $1/\sqrt{14} = 0.27$. (b) $1/\sqrt{2(n - 1)} = 0.05$ gives $n - 1 = 200$, so $n = 201$. (c) The blocks need $20 \times 241 = 4820$ steps, and 201 of them make 969 000 steps. The timid chain of a million steps is at that limit, which is why its plateau in @fig:mce-plateau is barely there.
:::

::: answer exr:mce-tuned-blocks
(a) 2.35. (b) 2 percent below. (c) 976 blocks, and 2.3 percent.
:::

::: solution exr:mce-tuned-blocks
(a) $\tau_\mathrm{int} = \tfrac12(0.007812/0.003607)^2 = 2.35$. (b) It lies 2 percent below 2.39, which is within the uncertainty of the error from blocks. (c) $10^6/1024 = 976$ blocks, with the relative uncertainty $1/\sqrt{2 \times 975} = 0.023$. The errors from 256 and 1024 steps agree within it.
:::

## The bootstrap

::: answer exr:mce-boot-distinct
(a) Each draw misses it with the probability $1 - 1/N$. (b) 9.67 for $N = 15$. (c) $1 - 1/\mathrm{e} = 0.632$.
:::

::: solution exr:mce-boot-distinct
(a) Each of the $N$ draws picks the given reading with the probability $1/N$, independently, so it is never picked with the probability $(1 - 1/N)^N$. (b) The number of distinct readings is the sum over the $N$ readings of 1 if the reading is picked and 0 if not. Its mean is $N[1 - (1 - 1/N)^N]$. For $N = 15$ this is $15(1 - 0.355) = 9.67$. (c) $(1 - 1/N)^N$ tends to $\mathrm{e}^{-1} = 0.368$, so the fraction tends to 0.632.
:::

::: answer exr:mce-boot-factor
(a) Each draw is a reading picked with the weight $1/N$. (b) Divide the variance of a draw by $N$. (c) 0.0132 s.
:::

::: solution exr:mce-boot-factor
(a) A draw takes each reading $x_i$ with the probability $1/N$. Its mean is $N^{-1}\sum_i x_i = \bar x$, and its variance is $N^{-1}\sum_i (x_i - \bar x)^2 = (N - 1)s^2/N$. (b) The $N$ draws of a sample are independent, so the variance of their mean is the variance of one draw divided by $N$: $\operatorname{Var}(\bar x^*) = (N - 1)s^2/N^2$. (c) $\sqrt{14/15} \times 0.0137 = 0.0132$ s. The 10 000 samples gave 0.0134 s, which differs by 0.0002 s. The random error of $B = 10\,000$ samples is $0.0132/\sqrt{20\,000} = 0.0001$ s.
:::

::: hint exr:mce-median-exact
Each bootstrap draw is at most $v$ with the probability $n_v/15$, where $n_v$ is the number of readings at most $v$. Count how many of the 15 draws must lie at or below $v$ for the eighth smallest to lie there too.
:::

::: answer exr:mce-median-exact
(a) The eighth smallest is at most $v$ exactly when 8 or more values are. (b) $\sum_{j=8}^{15}\binom{15}{j}(7/15)^j(8/15)^{15-j}$. (c) 0.371, 0.391 and 0.188.
:::

::: solution exr:mce-median-exact
(a) If at least 8 draws are at most $v$, the eighth smallest is among them and is at most $v$. If 7 or fewer are, the eighth smallest is larger than $v$. (b) The number of draws at most 2.00 s follows the binomial distribution with 15 tries and $p = 7/15$. The median is at most 2.00 s when that number is 8 or more. (c) The same sum with $p = 4/15$, 7/15, 9/15 and 11/15 gives 0.0255, 0.3964, 0.7870 and 0.9747. These are the probabilities that the median is at most 1.99, 2.00, 2.03 and 2.06 s. Their differences give 0.371 for 2.00 s, 0.391 for 2.03 s and 0.188 for 2.06 s. The bootstrap counts were 0.377, 0.384 and 0.188. They differ from the exact values by at most 0.007, about one and a half times the random error $\sqrt{0.37 \times 0.63/10\,000} = 0.005$.
:::

::: answer exr:mce-ratio-prop
(a) 0.68 and 1.05 percent. (b) 0.025. (c) 1.2 errors.
:::

::: solution exr:mce-ratio-prop
(a) $0.0137/2.0240 = 0.0068$ and $0.0105/0.9967 = 0.0105$. (b) The relative error of the ratio is $\sqrt{0.0068^2 + 0.0105^2} = 0.0125$. Times the ratio 2.0308 it gives 0.0254, or 0.0253 from the unrounded errors. (c) $(2.0308 - 2)/0.0247 = 1.25$ errors. The data agree with a period that grows as the square root of the length.
:::

::: answer exr:mce-block-bootstrap
(a) It is $\sqrt{(N - 1)/N}\, s/\sqrt{N}$. (b) 0.0036 against 0.079, too small by 22. (c) The block means take the place of the readings.
:::

::: solution exr:mce-block-bootstrap
(a) Resampling ignores the order of the points. By @exr:mce-boot-factor the bootstrap error of the mean is $\sqrt{(N - 1)/N}\, s/\sqrt{N}$, which for large $N$ is the naive $s/\sqrt{N}$. (b) For the timid chain, $3.58/\sqrt{10^6} = 0.0036$, against 0.079 from $\hat\tau$. The ratio is 22, close to $\sqrt{2 \times 241} = 21.9$. (c) The mean of the chain is the mean of the $n$ block means $m_j$. A sample of $n$ blocks drawn with replacement has a mean whose bootstrap variance is, by @exr:mce-boot-factor applied to the $m_j$, $(n - 1)s_m^2/n^2$. For blocks much longer than $\tau_\mathrm{int}$ the block means are nearly independent, and this is $\epsilon(b)^2$ of @eq:mce-blocks, up to the factor $(n - 1)/n$.
:::

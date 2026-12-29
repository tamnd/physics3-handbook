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

::: answer chk:mce-jackknife
1. 40 values, each from 39 readings.
2. $\sigma_\mathrm{J} = \sqrt{N - 1} \times 0.03 = 3 \times 0.03 = 0.09$.
3. $b_\mathrm{J} = 19 \times 0.01 = 0.19$, so the corrected value is $5.00 - 0.19 = 4.81$.
:::

::: answer chk:mce-failures
1. No. The blocks should hold at least $20\,\tau_\mathrm{int} = 400$ steps. Blocks of 50 steps cut through the correlation and give an error that is too small.
2. The median of 14 values is the mean of the seventh and the eighth. Leaving out a reading below the median gives 2.03 s, and leaving out any other gives 2.015 s.
3. $1 - (1 - 1/200)^{200} = 1 - 0.367 = 0.633$.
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

## The jackknife

::: answer exr:mce-jack-mean
(a) Subtract $\bar x$ from $(N\bar x - x_i)/(N - 1)$. (b) The deviations $x_i - \bar x$ sum to zero. (c) $\sigma_\mathrm{J}^2 = \sum_i (x_i - \bar x)^2/(N(N - 1)) = s^2/N$.
:::

::: solution exr:mce-jack-mean
(a) Without $x_i$ the sum of the readings is $N\bar x - x_i$, so $\bar x_{(i)} = (N\bar x - x_i)/(N - 1)$. Then $\bar x_{(i)} - \bar x = (N\bar x - x_i - (N - 1)\bar x)/(N - 1) = -(x_i - \bar x)/(N - 1)$. (b) Summed over $i$, the right side gives $-\sum_i (x_i - \bar x)/(N - 1) = 0$. So $\bar\theta_{(\cdot)} = \bar x = \theta$, and $b_\mathrm{J} = (N - 1)(\bar x - \bar x) = 0$. The mean has no bias, and the jackknife finds none. (c) By (a) and (b), $\theta_{(i)} - \bar\theta_{(\cdot)} = -(x_i - \bar x)/(N - 1)$. Then @eq:mce-jack-error gives $\sigma_\mathrm{J}^2 = \frac{N - 1}{N} \sum_i \frac{(x_i - \bar x)^2}{(N - 1)^2} = \frac{1}{N} \frac{\sum_i (x_i - \bar x)^2}{N - 1} = \frac{s^2}{N}$.
:::

::: hint exr:mce-jack-var
Without $x_i$ the mean moves to $\bar x - d_i/(N - 1)$, and the other deviations sum to $-d_i$.
:::

::: answer exr:mce-jack-var
(a) Expand the squares of $d_j + d_i/(N - 1)$ over $j \ne i$. (b) The mean is $S(N - 2)/(N - 1)^2$. (c) $\theta_\mathrm{J} = S/N + S/(N(N - 1)) = S/(N - 1)$, and $b_\mathrm{J} = -0.00018648$ s$^2$.
:::

::: solution exr:mce-jack-var
(a) By @exr:mce-jack-mean the mean without $x_i$ is $\bar x - d_i/(N - 1)$. The other readings deviate from it by $d_j + d_i/(N - 1)$. The sum of their squares is $\sum_{j \ne i} d_j^2 + \frac{2 d_i}{N - 1}\sum_{j \ne i} d_j + \frac{d_i^2}{N - 1}$. The first sum is $S - d_i^2$ and the second is $-d_i$. The total is $S - d_i^2 - d_i^2/(N - 1) = S - N d_i^2/(N - 1)$. (b) The jackknife value is $\theta_{(i)} = [S - N d_i^2/(N - 1)]/(N - 1)$. The mean of $d_i^2$ over $i$ is $S/N$, so $\bar\theta_{(\cdot)} = [S - S/(N - 1)]/(N - 1) = S(N - 2)/(N - 1)^2$. Then $b_\mathrm{J} = (N - 1)[S(N - 2)/(N - 1)^2 - S/N] = S\,\frac{N(N - 2) - (N - 1)^2}{N(N - 1)} = -\frac{S}{N(N - 1)}$. (c) $\theta_\mathrm{J} = S/N + S/(N(N - 1)) = S/(N - 1) = s^2$. For the 15 periods $S = 15 \times 0.0026107 = 0.039161$ s$^2$, and $b_\mathrm{J} = -0.039161/210 = -0.00018648$ s$^2$.
:::

::: answer exr:mce-g-bias
(a) $g'' = 6g/T^2$. (b) 0.00132 m/s$^2$ and 0.130 m/s$^2$, a ratio of 0.010. (c) 6.7 percent.
:::

::: solution exr:mce-g-bias
(a) The derivatives are $g' = -8\pi^2 L/T^3 = -2g/T$ and $g'' = 24\pi^2 L/T^4 = 6g/T^2$. To second order, $g(\bar T) = g(\mu) + g'(\mu)(\bar T - \mu) + \tfrac12 g''(\mu)(\bar T - \mu)^2$. The linear term has the mean zero, and the square has the mean $\sigma_{\bar T}^2$. So the mean of $g(\bar T)$ exceeds $g(\mu)$ by $3g\,\sigma_{\bar T}^2/\mu^2$. (b) The ratio is $(3g\,\sigma_{\bar T}^2/\mu^2)/(2g\,\sigma_{\bar T}/\mu) = 1.5\,\sigma_{\bar T}/\mu$. With $g = 9.637$ m/s$^2$ and $\sigma_{\bar T}/\bar T = 0.006747$, the bias is $3 \times 9.637 \times 0.006747^2 = 0.00132$ m/s$^2$. The error is $2 \times 9.637 \times 0.006747 = 0.130$ m/s$^2$, and the ratio is 0.0101. (c) $1.5\,\sigma_{\bar T}/\mu = 0.1$ needs $\sigma_{\bar T}/\mu = 0.067$. A single period of the long pendulum scatters by only 2.6 percent. So the bias of $g$ from timed periods stays below a tenth of the error, even for one period.
:::

## When resampling fails

::: answer exr:mce-block-jack
(a) The chain without block $j$ sums to $b(n\bar x - m_j)$ over $b(n - 1)$ steps. (b) The jackknife error of the $n$ block means is $s_m/\sqrt n$. (c) 0.0078, the naive error, and 0.0335.
:::

::: solution exr:mce-block-jack
(a) The chain sums to $N\bar x = b\sum_j m_j = bn\bar x$. Without block $j$ it sums to $b(n\bar x - m_j)$ over $b(n - 1)$ steps, and its mean is $(n\bar x - m_j)/(n - 1)$. (b) These are the jackknife means of the $n$ numbers $m_j$, whose mean is $\bar x$. By @exr:mce-jack-mean their jackknife error is $s_m/\sqrt n$, where $s_m$ is the standard deviation of the block means. With $n = N/b$ this is $\epsilon(b)$ of @eq:mce-blocks, exactly. (c) Single points are blocks of one step, so the jackknife gives $\epsilon(1) = 0.0078$, the naive error. Blocks of 256 steps give $\epsilon(256) = 0.0335$, close to the exact 0.0340. The jackknife of single points gives 1/4.4 of the exact error.
:::

::: answer exr:mce-boot-max
(a) 0.636, against 0.632 from the samples. (b) 0.234, against 0.235. (c) The largest is at most $x$ when all $N$ readings are, with the probability $x^N$. For $N = 50$ the mean is 0.980 and the standard deviation 0.0192.
:::

::: solution exr:mce-boot-max
(a) The largest value of a sample is $x_{[1]}$ when the sample holds $x_{[1]}$. By @exr:mce-boot-distinct, a sample leaves it out with the probability $(1 - 1/N)^N$. For $N = 50$, $1 - 0.98^{50} = 1 - 0.3642 = 0.6358$. The 6321 samples fall short of 6358 by 37, within the random error $\sqrt{10\,000 \times 0.636 \times 0.364} = 48$. (b) The largest value is $x_{[2]}$ when the sample lacks $x_{[1]}$ and holds $x_{[2]}$. It lacks $x_{[1]}$ with the probability $(1 - 1/N)^N$, and it lacks both with the probability $(1 - 2/N)^N$. The difference is the probability sought. For $N = 50$ it is $0.3642 - 0.96^{50} = 0.3642 - 0.1299 = 0.2343$. The bar holds 2348 samples, and the random error is 42. (c) The readings are independent, so all $N$ lie below $x$ with the probability $x^N$. Its derivative is the density $N x^{N-1}$. The mean is $\int_0^1 x \cdot N x^{N-1}\, dx = N/(N + 1)$, and the mean square is $N/(N + 2)$. The variance is $N/(N + 2) - N^2/(N + 1)^2 = N/((N + 1)^2 (N + 2))$. For $N = 50$ the mean is 0.9804 and the standard deviation 0.0192. The bootstrap gave 0.0170.
:::

::: answer exr:mce-coverage
(a) 1.600 against 4.303: Student's interval is 2.69 times wider. (b) 1.927 against 2.045, only 6 percent wider. (c) 0.749 against 0.741, and 0.811 against 0.813.
:::

::: solution exr:mce-coverage
(a) $1.96\sqrt{2/3} = 1.600$, and $4.303/1.600 = 2.69$. (b) $1.96\sqrt{29/30} = 1.927$, and $2.045/1.927 = 1.061$. (c) The percentile interval reaches about $\pm 1.600$ in units of $s/\sqrt N$. So it should hold the true mean with the probability 0.749, and the toys gave 0.741. The interval $\pm 1.96\,s/\sqrt N$ should hold it with the probability 0.811, and the toys gave 0.813. Both differ by less than the random error of 4000 samples, $\sqrt{0.75 \times 0.25/4000} = 0.007$. Most of the shortfall comes from a normal factor where Student's factor belongs.
:::

## Lab: a period from a phone

::: answer exr:mce-lab-ends
(a) $T_i$ and $T_{i+1}$ share the crossing $t_i$ with opposite signs. (b) The bracket of @eq:mce-var-mean is $1/N$. (c) $\sigma_t = 1.31$ ms, the error is 0.0168 ms, and 12 100 independent periods would match it.
:::

::: solution exr:mce-lab-ends
(a) $T_i = t_i^0 - t_{i-1}^0 + e_i - e_{i-1}$, so $\operatorname{Var}(T_i) = \sigma_t^2 + \sigma_t^2 = 2\sigma_t^2$. Neighbours share $e_i$, with the sign $+$ in $T_i$ and $-$ in $T_{i+1}$. So $\operatorname{Cov}(T_i, T_{i+1}) = -\sigma_t^2$. Periods further apart share no crossing, and their covariance is zero. (b) The bracket is $1 + 2(1 - 1/N)(-\tfrac12) = 1/N$. With $\sigma^2 = 2\sigma_t^2$, $\operatorname{Var}(\bar T) = 2\sigma_t^2/N^2$. From the ends, $\operatorname{Var}((t_N - t_0)/N) = (\sigma_t^2 + \sigma_t^2)/N^2$, the same. (c) $\sigma_t = s/\sqrt2 = 1.31$ ms, and the error is $s/N = 1.85/110 = 0.0168$ ms. Independent periods give $s/\sqrt{N'}$, which equals $s/N$ for $N' = N^2 = 12\,100$. That is six hours of swinging.
:::

::: answer exr:mce-lab-amplitude
(a) 1.79680 s and 1.79525 s, 1.55 ms apart. (b) 0.18 percent. (c) About 410 s.
:::

::: solution exr:mce-lab-amplitude
(a) $1.79428 \times (1 + 0.150^2/16) = 1.79428 \times 1.001406 = 1.79680$ s, and $1.79428 \times (1 + 0.093^2/16) = 1.79428 \times 1.000541 = 1.79525$ s. They differ by 1.55 ms, the fall of the model line in @fig:mce-lab-periods. (b) $g$ goes as $1/T^2$, so the simple formula gives $g/1.00090^2 = 0.99820\,g$, which is 0.18 percent low. (c) $\tau_\mathrm{d} = 196/\ln(0.150/0.093) = 196/0.478 = 410$ s. That is 2.5 percent above 400 s. The amplitudes are read to about a percent, and an error of 1 percent in their ratio moves $\tau_\mathrm{d}$ by 2 percent.
:::

::: answer exr:mce-lab-data
(a) Both give 1.795879 s, and $\hat\rho(1) = -0.485$. (b) 1.796255 s and 1.795504 s, with the errors 0.034 ms from the ends and 0.25 ms naive. (c) 16 errors by the ends and 2.1 by the naive error. The drift is real.
:::

::: solution exr:mce-lab-data
(a) The mean of the periods is 1.7958793 s and $(198.6087 - 1.0620)/110 = 1.7958791$ s. They differ only by the rounding of the crossings in the file, since the sum of the periods is $t_{110} - t_0$. The correlation of neighbours is $\hat\rho(1) = -0.485$. (b) The first 55 periods have the mean 1.796255 s and the last 55 have 1.795504 s. The error from the ends is $1.85/55 = 0.034$ ms for each, and the naive error is $1.85/\sqrt{55} = 0.25$ ms. (c) The halves differ by 0.751 ms. The error of the difference is $\sqrt2 \times 0.034 = 0.048$ ms from the ends, so the difference is 16 errors. By the naive error, $\sqrt2 \times 0.25 = 0.35$ ms, it is only 2.1 errors. The drift is real, and the model of the amplitude explains it. The naive error would have hidden it.
:::

## Misconceptions

::: answer exr:mce-thin
(a) $\operatorname{Var}\big(\frac1k\sum_j \bar x_j\big) \le \big(\frac1k\sum_j \sigma_{\bar x_j}\big)^2$. (b) 1.035 and 0.500. (c) 0.00426, 0.00444 and 0.00977: the whole chain, $k = 1$, is best.
:::

::: solution exr:mce-thin
(a) Take $N$ a multiple of $k$. Each step belongs to one thinned chain, and each thinned chain has $N/k$ steps. So the mean of the whole chain is $\frac1k\sum_j \bar x_j$. Its variance is $k^{-2}\sum_{j,l}\operatorname{Cov}(\bar x_j, \bar x_l)$. Each covariance is at most the common variance $\sigma_1^2$ of the thinned means, so the variance is at most $\sigma_1^2$. It equals $\sigma_1^2$ only if the $k$ means are perfectly correlated. (b) For $k = 10$, $0.9^{10} = 0.3487$ and $\tau_\mathrm{int} = 1.3487/(2 \times 0.6513) = 1.035$. For $k = 100$, $0.9^{100} = 0.00003$ and $\tau_\mathrm{int} = 0.500$. (c) The error is $\sqrt{2\tau_\mathrm{int}\,k/N}$. For $k = 1$, $\sqrt{19/1\,048\,576} = 0.00426$. For $k = 10$, $\sqrt{2.070/104\,858} = 0.00444$. For $k = 100$, $\sqrt{1.000/10\,486} = 0.00977$. The whole chain gives the smallest error, as (a) requires.
:::

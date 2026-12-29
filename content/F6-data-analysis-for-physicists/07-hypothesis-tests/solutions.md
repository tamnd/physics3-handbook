---
title: Solutions
---

## Check yourself

::: answer chk:hyp-ready
1. $P(0 \mid 3) = e^{-3} = 0.0498$, and $P(n \ge 6 \mid 3) = 0.0839$.
2. $1 - \Phi(2) = 0.0228$.
3. $L(\mu) = \mu^n e^{-\mu}/n!$, and $\ln L = n \ln\mu - \mu - \ln n!$.
4. The fraction is 0.0050, with the standard error $\sqrt{0.005 \times 0.995/10\,000} = 0.0007$.
:::

::: answer chk:hyp-tests
1. The first is simple: it fixes the distribution completely. The second is composite: it is a family of Poisson distributions, one for each mean above 4.2.
2. By $\ln(1 + 2/4.2) = 0.389$.
3. A region chosen after the data can be put where the data happen to lie. It then rejects a true $H_0$ far more often than its stated level.
:::

::: answer chk:hyp-p-values
1. $p = 46/200\,000 = 0.00023$, with the error $\sqrt{0.00023/200\,000} = 0.000034$.
2. One-sided, $Z = 2.00$. Two-sided, each tail holds 0.0114, and $Z = 2.28$.
3. In 1 experiment of 100.
:::

::: answer chk:hyp-errors
1. The power is $1 - 0.3 = 0.7$. It rejects a true $H_0$ at most once in 100 experiments.
2. The counts jump. Eight counts or more have the probability 0.064 under $H_0$, above 0.05, and 9 or more have 0.028. No cut lies in between.
3. $1 - \Phi(3 - 4) = \Phi(1) = 0.841$.
:::

## Tests and statistics

::: answer exr:hyp-predict-check
(a) About 3, by $Z = 2.99$. (b) At most 5 times, and for this count 2.8 times. (c) In about 4 experiments of 100.
:::

::: solution exr:hyp-predict-check
(a) $Z = \Phi^{-1}(1 - 0.00137) = 2.99$ (@ex:hyp-twelve). The guess of 4 comes from the naive $(12 - 4.2)/\sqrt{4.2} = 3.8$. (b) The p-value of a count takes only the values of the Poisson tail. The largest of them at or below 0.05 is $P(n \ge 9 \mid 4.2) = 0.028$, so $p \le 0.05$ happens only when $n \ge 9$, with the probability 0.028 (@fig:hyp-p-cdf). A continuous statistic would give exactly 0.05. (c) The test at five sigma rejects from 19 counts, and a count on 12.2 reaches 19 with the probability 0.043 (@ex:hyp-power).
:::

::: answer exr:hyp-ratio-twelve
(a) 2.67, 4.80 and 1.02. (b) $s = 7.8$, with $\ln\lambda = 4.798$. (c) For one window the count orders the data in the same way for every $s$.
:::

::: solution exr:hyp-ratio-twelve
(a) $12\ln(1 + 2/4.2) - 2 = 12 \times 0.3895 - 2 = 2.67$. For $s = 8$, $12 \times 1.0664 - 8 = 4.80$. For $s = 20$, $12 \times 1.7513 - 20 = 1.02$. (b) The derivative of $n\ln(1 + s/b) - s$ in $s$ is $n/(b + s) - 1$, zero at $s = n - b = 7.8$. There $\ln\lambda = 12\ln(12/4.2) - 7.8 = 4.798$. (c) The largest value rises with $n$ for $n > b$, so a cut on it is again a cut on $n$, and the count is simpler. The fitted signal matters when no single statistic is best, as with the masses.
:::

::: answer exr:hyp-np-gauss
(a) $\ln\lambda = N\mu_1\bar x/\sigma^2 - N\mu_1^2/(2\sigma^2)$. (b) For $\mu_1 > 0$ it rises with $\bar x$. (c) Reject when $\bar x \le -c$. No test has the highest power against both signs at once.
:::

::: solution exr:hyp-np-gauss
(a) The likelihood is $\prod_i \exp(-(x_i - \mu)^2/(2\sigma^2))$ up to a constant. Its logarithm is $-\sum_i (x_i - \mu)^2/(2\sigma^2)$. The difference between $\mu = \mu_1$ and $\mu = 0$ is $\sum_i (2 x_i \mu_1 - \mu_1^2)/(2\sigma^2) = N\mu_1\bar x/\sigma^2 - N\mu_1^2/(2\sigma^2)$. (b) For $\mu_1 > 0$ the coefficient of $\bar x$ is positive. A cut $\lambda \ge k$ is then a cut $\bar x \ge c$. The level fixes $c$ through $P(\bar x \ge c \mid H_0) = \alpha$, with $\bar x$ Gaussian of mean 0 and width $\sigma/\sqrt N$. So $c = z_\alpha\sigma/\sqrt N$, the same for every $\mu_1 > 0$. (c) For $\mu_1 < 0$ the coefficient is negative, and the best test rejects when $\bar x \le -c$. The best region for one sign is the worst for the other. So no test has the highest power against every $\mu_1 \ne 0$ at once, and the usual compromise is the two-sided test, $|\bar x| \ge z_{\alpha/2}\sigma/\sqrt N$.
:::

::: answer exr:hyp-two-windows
(a) $\ln\lambda = 1.066\,n_1 + 0.389\,n_2 - 10$. (b) 1.93 and $-0.10$. (c) No. The total count is best when the ratio $s/b$ is the same in both windows.
:::

::: solution exr:hyp-two-windows
(a) The counts are independent, so their likelihoods multiply and the logarithms of the ratios add. With @eq:hyp-ln-ratio for each window, $\ln\lambda = n_1\ln(1 + 8/4.2) + n_2\ln(1 + 2/4.2) - 10 = 1.066\,n_1 + 0.389\,n_2 - 10$. (b) $9 \times 1.066 + 6 \times 0.389 - 10 = 1.93$, and $6 \times 1.066 + 9 \times 0.389 - 10 = -0.10$. (c) The first outcome favours the signal, by the factor $e^{1.93} = 6.9$. The second is a little more probable without it. The total count, 15 in both, cannot tell them apart. It is the best statistic only when both windows have the same weight $\ln(1 + s_i/b_i)$, that is the same ratio of signal to background.
:::

::: answer exr:hyp-masses
(a) 1.72, 1.06 and 0.12. (b) The event at 125 GeV adds more than the count gives it, and the event at 127 GeV about as much. The event at 129 GeV adds about a tenth. (c) The count weighs events far from the peak too much, and events at its top too little.
:::

::: solution exr:hyp-masses
(a) The signal density at the peak is $1/(1.5\sqrt{2\pi}) = 0.266$ per GeV. At 127 GeV it is $0.266\,e^{-0.89} = 0.109$, and at 129 GeV $0.266\,e^{-3.56} = 0.0076$. The ratio $s f_s/(b f_b)$ is $8 f_s/(4.2/9) = 17.1 f_s$, which gives 4.56, 1.87 and 0.130. The terms $\ln(1 + \cdot)$ are 1.72, 1.06 and 0.12. (b) The count gives every event 1.066. The event at the peak counts 1.6 times as much in the ratio with masses. The event at 129 GeV counts only 0.11 times as much. (c) An event far from the peak is most likely background, and the ratio with masses weighs it nearly zero. This is how a statistic with the masses gains power over the count.
:::

## The p-value

::: answer exr:hyp-p-uniform
(a) $P(p \le \alpha) = P(T \ge t_\alpha) = \alpha$. (b) The p-value takes only the values of the tail. (c) 0.0279 for $\alpha = 0.05$, and 0.0041 for $\alpha = 0.01$.
:::

::: solution exr:hyp-p-uniform
(a) The function $p(t)$ falls steadily from 1 to 0 as $t$ grows. For each $\alpha$ let $t_\alpha$ be the value with $p(t_\alpha) = \alpha$. Then $p(T) \le \alpha$ exactly when $T \ge t_\alpha$, which has the probability $p(t_\alpha) = \alpha$. (b) For a count, $p(n) = P(N \ge n)$ takes only the values of the tail. Let $c$ be the smallest count with $p(c) \le \alpha$. Then $p(N) \le \alpha$ exactly when $N \ge c$, with the probability $p(c) \le \alpha$. (c) For $\alpha = 0.05$, $c = 9$ and $P(N \ge 9 \mid 4.2) = 0.0279$. For $\alpha = 0.01$, $c = 11$ and $P(N \ge 11 \mid 4.2) = 0.0041$.
:::

::: answer exr:hyp-toys-cost
(a) About 300 000 toys, 0.3 s. (b) About 1.4 billion toys, 23 minutes. (c) Draw the toys from a distribution that reaches the tail often, and weight them.
:::

::: solution exr:hyp-toys-cost
(a) The relative error of $p$ from $N$ toys is $\sqrt{(1 - p)/(pN)}$. For 0.05 it needs $N = (1 - p)/(0.0025\,p)$. With $p = 0.00135$ that gives $2.96 \times 10^5$ toys, which take 0.3 s. (b) With $p = 2.87 \times 10^{-7}$ it gives $1.4 \times 10^9$ toys, which take 1400 s, about 23 minutes. A statistic that needs a fit for each toy takes far longer. (c) Draw the toys from $H_0$ with a larger mean, so that many reach the observed value. Weight each by the ratio of its probability under $H_0$ to its probability under the shifted model. This is importance sampling. The second half of this chapter uses a formula for large samples instead.
:::

::: answer exr:hyp-z-table
(a) 1.645, 2.326 and 3.090. (b) $Z = 5.91$. (c) For 2.5, 0.0062 and 0.0124. For 4, $3.17 \times 10^{-5}$ and $6.33 \times 10^{-5}$.
:::

::: solution exr:hyp-z-table
(a) $Z = \Phi^{-1}(1 - p)$ gives 1.645 for 0.05, 2.326 for 0.01 and 3.090 for 0.001. (b) $\Phi^{-1}(1 - 1.7 \times 10^{-9}) = 5.91$, which rounds to the 5.9 of ATLAS. (c) $1 - \Phi(2.5) = 0.0062$, and twice that is 0.0124. $1 - \Phi(4) = 3.17 \times 10^{-5}$, and twice that is $6.33 \times 10^{-5}$.
:::

::: answer exr:hyp-naive-z
(a) 1.85, 3.81 and 5.76, against 1.52, 2.99 and 4.29. (b) The Poisson distribution tends to the Gaussian as its mean grows. (c) It errs high, and so it claims more than the data show.
:::

::: solution exr:hyp-naive-z
(a) $(8 - 4.2)/2.049 = 1.85$, $(12 - 4.2)/2.049 = 3.81$ and $(16 - 4.2)/2.049 = 5.76$. The gap grows from 0.3 to 1.5 as $n$ moves into the tail. (b) The naive value treats the count as Gaussian with the mean $b$ and the width $\sqrt b$. For a large mean the Poisson distribution is close to that Gaussian, even some way into the tail. For $b = 100$ the gap near three sigma is 0.16, against 0.8 for $b = 4.2$. (c) The Poisson tail on the high side is longer than the Gaussian one. Large counts are more probable than the Gaussian says, and the naive $Z$ is too high. A search that used it would announce excesses that are not significant.
:::

::: answer exr:hyp-two-sided
(a) The two-sided $p = 0.028$. (b) $P(0 \mid 3) = 0.050$. It is no evidence for a particle. A search for an excess gives it $p = P(n \ge 0) = 1$.
:::

::: solution exr:hyp-two-sided
(a) A deviation either way would have counted against the accepted value, so both tails count. The two-sided p-value is $2(1 - \Phi(2.2)) = 0.028$, against the one-sided 0.014. (b) $P(0 \mid 3) = e^{-3} = 0.050$. A particle can only add events, so a deficit counts against it, not for it. The p-value of a search for an excess is $P(n \ge 0 \mid 3) = 1$. An empty window is a modest fluctuation down, or a sign that the background is smaller than 3.
:::

## Errors and power

::: answer exr:hyp-critical
(a) 9, 11 and 13, with the sizes 0.0279, 0.0041 and 0.00043. (b) 0.858, 0.673 and 0.447. (c) About 0.2 of power each.
:::

::: solution exr:hyp-critical
(a) The smallest counts with $P(n \ge c \mid 4.2)$ at most 0.05, 0.01 and 0.001 are 9, 11 and 13. Their sizes are 0.0279, 0.0041 and 0.00043. (b) $P(n \ge 9 \mid 12.2) = 0.858$, $P(n \ge 11 \mid 12.2) = 0.673$ and $P(n \ge 13 \mid 12.2) = 0.447$. (c) Each tenfold cut in the level moves the cut by about two counts and lowers the power by about 0.2. The risk of a false discovery falls faster than the power.
:::

::: answer exr:hyp-gauss-mu6
(a) 0.9987 and 0.841. (b) 0.159. (c) 6.28.
:::

::: solution exr:hyp-gauss-mu6
(a) By @eq:hyp-gauss-power, $1 - \Phi(3 - 6) = 0.9987$ and $1 - \Phi(5 - 6) = 0.841$. (b) The observed significance is Gaussian with the mean 6 and the width 1. It falls below 5 with the probability $\Phi(-1) = 0.159$, the complement of the power at five sigma. (c) The power is 0.9 when $\mu - 5 = \Phi^{-1}(0.9) = 1.28$, so $\mu = 6.28$.
:::

::: answer exr:hyp-luminosity
(a) 2.44 times the data. (b) 3.85 times. (c) It falls to $3.2/\sqrt 2 = 2.26$.
:::

::: solution exr:hyp-luminosity
(a) The expected significance grows as the square root of the data, so the data must grow by $(5/3.2)^2 = 2.44$. (b) The power 0.9 at five sigma needs $\mu = 6.28$ (@exr:hyp-gauss-mu6), so the data must grow by $(6.28/3.2)^2 = 3.85$. (c) For a small signal on a large background the significance is about $s/\sqrt b$. Twice the background lowers it by $\sqrt 2$, to 2.26. The search then needs twice the data for the same expected significance.
:::

::: hint exr:hyp-design
The critical counts depend only on the background: 13 at three sigma and 19 at five sigma. Raise $s$ until $P(n \ge c \mid 4.2 + s)$ reaches 0.9.
:::

::: answer exr:hyp-design
(a) $s = 13.6$. (b) $s = 20.6$. (c) The test at five sigma has the power 0.27 against 12 events, and the test at three sigma 0.82.
:::

::: solution exr:hyp-design
(a) With $c = 13$, `Power(13, 4.2, s)` passes 0.9 at $s = 13.6$, a mean of 17.8 counts. (b) With $c = 19$, it passes 0.9 at $s = 20.6$. (c) Against 12 events the test at three sigma has the power $P(n \ge 13 \mid 16.2) = 0.82$, and the test at five sigma $P(n \ge 19 \mid 16.2) = 0.27$. The experiment can hope for evidence, not for a discovery. A count below 13 would then speak against the theory, since the test would have found its signal in 82 experiments of 100. A count below 19 would say little, since the test at five sigma misses the signal in 73 of 100.
:::

::: answer exr:hyp-not-significant
(a) 0.17. (b) No. The test would miss the signal in 83 experiments of 100. (c) An upper limit on the signal, or the power of the test.
:::

::: solution exr:hyp-not-significant
(a) The test at 0.05 rejects from 9 counts. Against $s = 2$ its power is $P(n \ge 9 \mid 6.2) = 0.17$. (b) The 5 events are what the background gives most of the time, and also what the signal gives. A test with the power 0.17 keeps $H_0$ in 83 experiments of 100 even when the model is true. The data cannot tell the two apart, so they rule out nothing. (c) The report should give an upper limit on $s$, which here would lie above 2, or at least the power of its test.
:::

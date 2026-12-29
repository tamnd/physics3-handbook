---
title: A test and its statistic
---

Chapter 1 asked how often the background by itself would give 12 events in the window, and found 0.00137. A test turns that question into a rule. It names the hypotheses and picks a number to compute from the data. It also fixes in advance which values of that number reject the hypothesis of no signal.

## Two hypotheses

The window from 121 to 130 GeV holds 12 events, and the sidebands give the background $b = 4.2$ (@eq:prb-sideband). Two descriptions of the data compete. In the first there is no new particle, and the count is Poisson with the mean $b$. In the second a particle adds a signal of mean $s$, and the mean is $b + s$. The first is the null hypothesis $H_0$, the one that the test tries to reject. The second is the alternative $H_1$:
$$ H_0 :\ n \sim \mathrm{Poisson}(b) , \qquad H_1 :\ n \sim \mathrm{Poisson}(b + s) . $$ {#eq:hyp-hypotheses}

A hypothesis that fixes the distribution of the data completely is called simple. $H_0$ is simple once $b$ is known. $H_1$ with an unknown $s > 0$ is composite: it is a family of hypotheses, one for each $s$. For now take $s = 8$, near the excess $12 - 4.2 = 7.8$. This section also treats $b$ as exact. Its uncertainty, 1.12 events, is a nuisance parameter, the subject of Chapter 8.

A **hypothesis test** is a rule, fixed before the data are seen, that rejects $H_0$ or keeps it. The rule needs one number computed from the data, the **test statistic** $t$. The test rejects $H_0$ when $t$ falls in a set of values chosen in advance, the critical region. In a search for a signal, large values of $t$ count against $H_0$. The critical region is then $t \ge c$, for a critical value $c$.

The rule comes first because a rule chosen after the data can always be made to reject. Pick the window, the statistic or the cut after looking, and almost any data set shows an excess somewhere. @fig:hyp-opening shows the danger: of the 101 windows of the scan, the best one is not the window of Chapter 1. Chapter 9 counts the cost of choosing among many windows.

## The count as a statistic

The natural statistic here is the count $n$ itself. Its distribution under each hypothesis is known exactly (@fig:hyp-counts). Under $H_0$ the count peaks at 4, with the probability 0.194, and 12 counts have the probability 0.00094. Under $H_1$ the count peaks at 12, with 0.114, and 11 counts have nearly as much, 0.112. The observed 12 is typical of $H_1$ and lies far out in the tail of $H_0$. The test must turn that picture into a rule and a number.

::: figure fig:hyp-counts {fig=f6-07-counts width=1}
The Poisson probabilities of the count $n$ in the window from 121 to 130 GeV. The grey bars are for the background by itself, $b = 4.2$, and the coloured bars for the background and a signal of 8 events, $b + s = 12.2$. The bars of each count stand side by side. The dashed line marks the observed count, 12.
:::

The count throws away the masses of the 12 events. Inside the window, an event at 125 GeV is more likely to be signal than an event at 129 GeV. A statistic that uses the masses might do better. Which statistic does best?

## The likelihood ratio

For two simple hypotheses Jerzy Neyman and Egon Pearson answered that question in 1933 [@neyman1933]. Compare the likelihoods of the data under the two hypotheses through their ratio
$$ \lambda = \frac{L(H_1)}{L(H_0)} = \frac{P(\text{data} \mid H_1)}{P(\text{data} \mid H_0)} . $$ {#eq:hyp-ratio}
Their lemma says this. Take all tests whose chance of rejecting a true $H_0$ is at most $\alpha$. Among them, the test that rejects when $\lambda \ge k$ has the largest chance of rejecting $H_0$ when $H_1$ is true. Here $k$ is set by $\alpha$. No other statistic finds a true signal more often at the same risk of a false one.

The argument is short. Let $R$ be the region $\lambda \ge k$, and $R'$ any other region with $P(R' \mid H_0) \le P(R \mid H_0)$. The two regions share their overlap, so only the parts outside it matter. In the part of $R$ outside $R'$, each point has $p_1 \ge k\,p_0$. In the part of $R'$ outside $R$, each point has $p_1 < k\,p_0$. For counts, with sums over the points of each part,
$$ P(R \mid H_1) - P(R' \mid H_1) = \sum_{R \setminus R'} p_1 - \sum_{R' \setminus R} p_1 \ge k \Big( \sum_{R \setminus R'} p_0 - \sum_{R' \setminus R} p_0 \Big) \ge 0 . $$ {#eq:hyp-np}
The last step holds because $R'$ has no more probability under $H_0$ than $R$.

For the count in the window, the Poisson likelihood of @sec:lik-function gives
$$ \ln \lambda(n) = \ln \frac{(b + s)^n e^{-(b + s)}/n!}{b^n e^{-b}/n!} = n \ln\!\Big(1 + \frac{s}{b}\Big) - s . $$ {#eq:hyp-ln-ratio}
The package computes it in one line:

```go file=examples/F6/hyptest/hyptest.go region=ratio
// LogRatio returns ln of the likelihood ratio P(n | b + s)/P(n | b) of n
// counts, for the signal s on the background b: n ln(1 + s/b) - s. It
// grows with n for every s > 0.
func LogRatio(n int, b, s float64) float64 {
    return float64(n)*math.Log1p(s/b) - s
}
```

@eq:hyp-ln-ratio is a straight line in $n$ with a positive slope for every $s > 0$ (@fig:hyp-ratio). A cut $\lambda \ge k$ is therefore a cut $n \ge c$. For one window the count is the statistic of Neyman and Pearson, and for every signal at once. A test whose critical region is the same for every hypothesis of $H_1$ has the highest power against all of them at once. Statistics books call it a UMP test. For $s = 8$ the slope is $\ln(1 + 8/4.2) = 1.066$ per count. The line crosses zero between 7 and 8 counts, and at 12 counts it reaches 4.80. The 12 events are $e^{4.80} = 121$ times more probable with the signal than without.

::: figure fig:hyp-ratio {fig=f6-07-ratio width=1}
The logarithm of the likelihood ratio, $\ln\lambda = n \ln(1 + s/b) - s$, against the count $n$, for the background $b = 4.2$ and the signals $s = 2$, 8 and 20. Each line rises with $n$, so each orders the counts in the same way as $n$ itself. The dots are the whole counts for $s = 8$. That line crosses zero between 7 and 8 counts and reaches 4.80 at 12.
:::

`TestNeymanPearson` checks the lemma by brute force. It takes every set of counts from 0 to 20, $2^{21}$ sets in all, and adds the counts above 20 to each. Some of these sets have at most the probability of $n \ge 9$ under $H_0$, which is 0.0279. Among them, the set with the most probability under $H_1$ is $n \ge 9$ itself.

## The ratio with masses

When each event has a mass, the likelihood is a product over the events (@sec:lik-binned-unbinned). Let the signal have the density $f_s(m)$ in the masses and the background the density $f_b(m)$, with the total count Poisson. The logarithm of the ratio is then
$$ \ln \lambda = \sum_{i=1}^{n} \ln\!\Big(1 + \frac{s\,f_s(m_i)}{b\,f_b(m_i)}\Big) - s . $$ {#eq:hyp-ln-ratio-masses}
Each event adds the logarithm of one plus its own ratio of signal to background. An event at the top of the peak adds much, and an event far from it adds nearly nothing. With both densities flat over the window, every event adds $\ln(1 + s/b)$, and @eq:hyp-ln-ratio returns.

With the masses, the best ordering of the data sets depends on $s$ and on the mass of the particle. No test then has the highest power for every $s$ at once. Physicists fit $s$ to the data and use the ratio at the fitted value, the profile likelihood ratio. Section 5 of this chapter builds that statistic.

::: check chk:hyp-tests
1. Is the hypothesis "the count is Poisson with the mean 4.2" simple or composite? And "the mean exceeds 4.2"?
2. For $b = 4.2$ and $s = 2$, by how much does $\ln\lambda$ grow per count?
3. Why must the critical region be chosen before the data are seen?
:::

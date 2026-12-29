---
title: The p-value and the significance
---

A test at a fixed level says only "reject" or "keep". Physicists report more than that: how far into the tail of $H_0$ the data lie. That number is the p-value.

## The p-value

The **p-value** of the data is the probability, under $H_0$, of a test statistic at least as extreme as the one observed:
$$ p = P(t \ge t_\mathrm{obs} \mid H_0) . $$ {#eq:hyp-p}
For the count in the window, $t = n$, and the p-value is the Poisson tail of @eq:prb-tail. @ex:prb-tail found $p = P(n \ge 12 \mid 4.2) = 0.00137$. A small p-value means that $H_0$ makes such data rare. It is a probability of data, computed with $H_0$ taken as true. It is not the probability that $H_0$ is true (@mis:prb-transposed).

The test of @sec:hyp-tests at the level $\alpha$ rejects exactly when $p \le \alpha$. So the p-value is the smallest level at which the data reject $H_0$. Anyone who prefers another level can decide from $p$.

If $H_0$ is true and the statistic is continuous, the p-value is uniform between 0 and 1, and $P(p \le \alpha) = \alpha$. For a count, $p$ takes only the values of the tail. The fraction of experiments with $p \le \alpha$ then climbs in steps and never exceeds $\alpha$ (@fig:hyp-p-cdf). At $\alpha = 0.05$ it is 0.0279, the probability of 9 counts or more on 4.2. A count of 8 already has $p = 0.064$.

::: figure fig:hyp-p-cdf {fig=f6-07-p-cdf width=1}
The fraction of 200 000 toys whose p-value is at most $\alpha$, when $H_0$ is true. (a) For a Gaussian measurement (dots) the fraction equals $\alpha$. For a count on the background 4.2 (line) it climbs in steps that touch the diagonal from below. (b) The count near zero, with the toys as dots and the exact steps as a line. At $\alpha = 0.05$ the fraction is 0.028.
:::

## The p-value from toys

The sum of @eq:prb-tail needs the distribution of the statistic under $H_0$ in a formula. Most statistics have none, such as the ratio with masses of @eq:hyp-ln-ratio-masses. Toys replace the formula (@sec:lik-toys). Draw many data sets from $H_0$, compute the statistic of each, and count the fraction that reach the observed value:

```go file=examples/F6/hyptest/hyptest.go region=toys
// Toys draws k counts on the background b and returns the fraction of
// them that reach n, the p-value of n by toys, with its standard error.
func Toys(n int, b float64, k int, r *rand.Rand) (p, u float64) {
    hits := 0
    for range k {
        if counts.Draw(b, r) >= n {
            hits++
        }
    }
    p = float64(hits) / float64(k)
    return p, math.Sqrt(p * (1 - p) / float64(k))
}
```

A million toys on 4.2 give 1341 counts of 12 or more (@fig:hyp-toys). So $p = 0.001341$, with the binomial error $\sqrt{p(1 - p)/K} = 0.000037$ for $K$ toys. The sum gives 0.0013739, within one error.

::: figure fig:hyp-toys {fig=f6-07-toys width=1}
The counts of $10^6$ toys drawn from the Poisson distribution of mean 4.2, on a log scale. The coloured bars, of 12 counts and more, hold 1341 toys. The dots are the expected numbers, $10^6\,P(n \mid 4.2)$.
:::

The error of the toys sets their cost. Their relative error is about $1/\sqrt{Kp}$, so an error of 10 percent needs about $100/p$ toys. For $p = 0.00137$ that is 73 000 toys. For five sigma, $p = 2.9 \times 10^{-7}$, it is $3.5 \times 10^8$ toys, each a full analysis of a simulated experiment. Section 5 of this chapter replaces most of them with a formula for large samples.

## The significance

A p-value such as $2.9 \times 10^{-7}$ is hard to say and to compare. Physicists turn it into the number of Gaussian standard deviations that cut off the same tail on one side. That number is the **significance** $Z$:
$$ Z = \Phi^{-1}(1 - p) , \qquad p = 1 - \Phi(Z) , $$ {#eq:hyp-z}
with the function $\Phi$ of @sec:prb-gaussian. @fig:hyp-p-area shows the two tails of the same area for the count of 12. The package computes both directions with the complementary error function:

```go file=examples/F6/hyptest/hyptest.go region=pvalue
// PValue returns the probability of n or more counts on the background b
// only: the p-value of the count n.
func PValue(n int, b float64) float64 {
    return counts.Tail(n, b)
}

// Z returns the significance of the p-value p: the number of standard
// deviations beyond which a Gaussian has the area p on one side.
func Z(p float64) float64 {
    return math.Sqrt2 * math.Erfcinv(2*p)
}

// P returns the one-sided p-value of the significance z, 1 - Phi(z).
func P(z float64) float64 {
    return 0.5 * math.Erfc(z/math.Sqrt2)
}
```

::: figure fig:hyp-p-area {fig=f6-07-p-area width=1}
The p-value as a tail. (a) The Poisson probabilities of $n$ on the background 4.2, on a log scale. The coloured bars, of 12 counts and more, add up to the p-value 0.00137. (b) The Gaussian density of width 1. The shaded tail beyond $Z = 2.99$ has the same area. The dashed line marks $(12 - 4.2)/\sqrt{4.2} = 3.81$, where a Gaussian count would put the excess.
:::

The significance is only a new unit for the p-value. It does not assume that the data are Gaussian. The count of 12 on 4.2 has $Z = 2.99$, though its distribution is Poisson. The Gaussian estimate $(12 - 4.2)/\sqrt{4.2} = 3.81$ is another thing: it treats the count as Gaussian, and it overstates the significance (@mis:prb-gaussian-sigma). The table gives the levels that physicists quote.

| $Z$ | one-sided $p$ | two-sided $p$ |
| --- | --- | --- |
| 1 | 0.159 | 0.317 |
| 2 | 0.0228 | 0.0455 |
| 3 | 0.00135 | 0.00270 |
| 4 | $3.17 \times 10^{-5}$ | $6.33 \times 10^{-5}$ |
| 5 | $2.87 \times 10^{-7}$ | $5.73 \times 10^{-7}$ |

::: example ex:hyp-twelve (The significance of 12 events on 4.2)
The window holds 12 events on the background 4.2. What is the significance of the excess?

*Estimate.* The excess is 7.8 events, and the background scatters by $\sqrt{4.2} = 2.05$. A Gaussian count would lie 3.8 standard deviations out. The Poisson tail is longer than the Gaussian one (@sec:prb-gaussian), so the same count is less rare. Expect a significance nearer 3.

*Solve.* The p-value is 0.0013739 (@ex:prb-tail). By @eq:hyp-z, $Z = \Phi^{-1}(1 - 0.0013739) = 2.99$. The level of three sigma has $p = 0.00135$, a little less than ours, so $Z$ falls a little short of 3.

*Check.* The function `Z` gives 2.9946, and `P(2.9946)` returns the p-value. The million toys give $p = 0.001341 \pm 0.000037$, which is $Z = 3.002 \pm 0.008$.
:::

@fig:hyp-z-of-p plots $Z$ against $p$ over ten decades. Each sigma costs more decades than the last. From 1 to 2 sigma the p-value falls by a factor of 7, and from 4 to 5 sigma by a factor of 110.

::: figure fig:hyp-z-of-p {fig=f6-07-z-of-p width=1}
The significance $Z$ against the p-value on a log scale, for one-sided p-values, $Z = \Phi^{-1}(1 - p)$ (solid), and for two-sided ones, $Z = \Phi^{-1}(1 - p/2)$ (dashed). The dots mark one to five sigma on the one-sided line. The ring marks the count of 12 on 4.2, with $p = 0.00137$ and $Z = 2.99$.
:::

## One side or two

A search for a new particle looks for an excess. A deficit, with fewer events than $b$, is no sign of a particle that adds events. So the extreme data are those with the larger statistic, and the p-value is one-sided, as in @eq:hyp-p. Particle physics quotes one-sided values for discoveries: five sigma means $p = 2.87 \times 10^{-7}$.

A test of a prediction is different. If theory gives a value and the measurement may miss it either way, a miss either way counts against the theory. The p-value then adds both tails. For a Gaussian statistic it is $p = 2[1 - \Phi(|Z|)]$, twice the one-sided value. The same p-value then means a larger $Z$: $p = 0.05$ is 1.64 sigma one-sided and 1.96 sigma two-sided.

The side belongs to the test, so it too must be chosen before the data. Choosing it after seeing the direction of the deviation halves the p-value for free.

::: check chk:hyp-p-values
1. Of 200 000 toys, 46 reach the observed value. What are the p-value and its error?
2. Which $Z$ has the one-sided $p = 0.0228$? Which $Z$ has the two-sided $p = 0.0228$?
3. If $H_0$ is true and the statistic is continuous, how often is $p \le 0.01$?
:::

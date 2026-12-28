---
title: Credible intervals
---

A posterior gives a probability for every range of the parameter. So the natural interval is one that holds a chosen probability, such as 68 or 95 percent. An interval that holds the probability $p$ of the posterior is a **credible interval** at the level $p$. Many intervals hold the same probability, and two choices are common.

## Central and highest-density intervals

The central interval leaves $(1 - p)/2$ of the posterior on each side. Its ends are quantiles: for 95 percent, the points below which the posterior holds 0.025 and 0.975. For 12 counts with a flat prior it runs from 6.92 to 20.96.

The interval of highest density takes the values of largest density first, until they hold $p$. Every value inside it has a higher density than every value outside. For a posterior with one peak it is the shortest interval with the probability $p$, and the density is the same at its two ends. For the 12 counts it runs from 6.40 to 20.19. Its length is 13.80, against 14.04 for the central interval. The central interval of this skewed posterior keeps values near 21 and leaves out values near 6.5, which are more probable. For a symmetric posterior the two intervals are the same.

The method `HPD` sorts the cells by their density and takes them in that order:

```go file=examples/F6/posterior/posterior.go region=hpd
// HPD returns the interval of highest density that holds the probability p: the cells of the largest
// density, taken in turn until they hold p. For a posterior with one peak the cells touch, and the
// interval is the shortest one with the probability p.
func (g Grid) HPD(p float64) (lo, hi float64) {
    idx := make([]int, len(g.P))
    for i := range idx {
        idx[i] = i
    }
    sort.SliceStable(idx, func(a, b int) bool { return g.P[idx[a]] > g.P[idx[b]] })
    lo, hi = math.Inf(1), math.Inf(-1)
    c := 0.0
    for _, i := range idx {
        lo, hi = math.Min(lo, g.X[i]-g.DX/2), math.Max(hi, g.X[i]+g.DX/2)
        if c += g.P[i] * g.DX; c >= p {
            break
        }
    }
    return lo, hi
}
```

The test `TestIntervals` checks both intervals of the 12 counts against the gamma density. Which interval should you give? The central one does not change when the parameter is renamed. Its ends are quantiles, and a quantile follows the variable as the median does (@sec:bay-marginal). The interval of highest density depends on the variable, as the mode does. Give the central interval when others may use another variable, and the interval of highest density when the shortest range matters.

## Against the interval of Chapter 2

The likelihood interval of 12 counts, from 8.86 to 15.81, holds 68.0 percent of the posterior under a flat prior (@sec:bay-theorem). The interval of highest density at 68 percent is the same interval, to 0.01. That is no accident. With a flat prior the posterior is the likelihood, scaled. Its region of highest density is a region where $L$ lies above some level, and so is the likelihood interval (@eq:lik-half). The two differ only in the level, and for this count the levels nearly agree.

The numbers agree, but the statements do not. The credible interval says: given these 12 counts and the flat prior, the probability that $\mu$ lies between 8.86 and 15.81 is 0.68. The likelihood interval says: intervals made by the fall of one half hold the true mean in about 68 percent of experiments. That is their coverage, which lies between 0.62 and 0.75 for means from 10 to 20 (@sec:lik-toys). The first is a probability of $\mu$, for the one data set you have. The second is a frequency over the data sets that you might have had, for a fixed $\mu$. Toys can check the second. Only the first answers the question of this chapter, what to believe after the data.

## A signal near zero

A counter expects a background of $b = 4.2$ counts, known well, and looks for a signal of mean $s \ge 0$ on top of it. The count $n$ is Poisson with the mean $s + b$ (@eq:prb-mean-count). A flat prior on $s \ge 0$ gives the posterior
$$ p(s \mid n) \propto (s + b)^n e^{-s} , \qquad s \ge 0 . $$ {#eq:bay-signal}
The 95 percent upper limit on $s$ is the point below which the posterior holds 0.95. Integrate by parts, as in @sec:bay-theorem, and the probability above $s$ becomes $P(k \le n \mid s + b)/P(k \le n \mid b)$. That ratio equals 0.05 at the limit.

The classical upper limit asks a different question. It is the signal for which a count of at most $n$ has the probability 0.05. Chapter 8 builds it and checks its coverage. The two limits for four counts:

| Count $n$ | Credible upper limit on $s$ | Classical upper limit on $s$ |
| --- | --- | --- |
| 0 | 3.00 | none: $-1.20$ |
| 2 | 4.14 | 2.10 |
| 5 | 6.79 | 6.31 |
| 12 | 15.24 | 15.24 |

For 12 counts the limits agree, because $P(k \le 12 \mid 4.2)$ is nearly 1. That posterior has its mode at 7.80 and its interval of highest density at 95 percent from 2.20 to 15.98. It leaves out $s = 0$.

Below the background the two part company. For 2 counts the posterior has its mode at $s = 0$. Only 76.3 percent of it lies below the classical limit of 2.10, which is half the credible limit. For 0 counts the classical rule wants $s + b$ below 3.00, so $s$ below $-1.20$, and no allowed signal is left. A counter that saw less background than it expected would then exclude every signal, even zero. The credible limit is 3.00, the same as with no background at all (@sec:bay-priors). For $n = 0$ the factor $(s + b)^n$ is 1, and the posterior forgets $b$. The flat prior on $s$ decides these limits, and @exr:bay-signal-prior tries another one. @fig:bay-intervals draws the intervals.

::: figure fig:bay-intervals {fig=f6-04-intervals width=1}
Credible intervals. (a) The posterior of 12 counts with a flat prior. The upper bar is the central interval at 95 percent, from 6.92 to 20.96. The lower bar is the interval of highest density, from 6.40 to 20.19, whose ends lie at the same height of the density (dotted line). (b) The posterior of a signal $s$ on a background of 4.2 after 2 counts, with a flat prior on $s \ge 0$. Its mode is at $s = 0$. The shaded area, below 4.14, holds 95 percent; the classical limit, 2.10 (dashed), leaves 23.7 percent above it.
:::

## Where it fails

A posterior with two peaks has a region of highest density in two pieces. `HPD` then returns the span from the lowest cell to the highest, which holds more than $p$. Plot the posterior before you trust any interval of it.

A credible interval is only as good as its prior and its model. Its 95 percent is a probability given both. It is not a promise that 95 percent of such intervals, in repeated experiments, hold the true value. Whether they do is a question of coverage, which toys can answer for each true value, as Chapter 8 does for limits.

::: check chk:bay-intervals
1. A posterior is the exponential density $e^{-x}$ for $x \ge 0$. What are its central interval and its interval of highest density at 90 percent?
2. Why does the interval of highest density of 12 counts at 68 percent match the likelihood interval of Chapter 2?
3. A counter with a background of 4.2 sees 0 counts. Why does the classical upper limit on the signal fail, and what does the flat prior give?
:::

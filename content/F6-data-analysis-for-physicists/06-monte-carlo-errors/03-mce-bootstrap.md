---
title: The bootstrap
---

The error of a mean has a formula, $s/\sqrt{N}$, and the sections above extend it to correlated chains. Many statistics have no such formula, or only one for large samples. The median of 15 readings is one, and the ratio of two means is another. The **bootstrap method** of Efron finds their errors with a computer instead of a formula [@efron1979]. It treats the sample as the best picture of the density it came from, and draws new samples from it.

## Resampling the data

Take $N$ independent readings $x_1, \dots, x_N$ and a statistic $\theta(x_1, \dots, x_N)$, such as their median. Had we the density of the readings, we could draw many samples of $N$ from it, compute $\theta$ for each, and take the spread. That spread is the error of $\theta$. We do not have the density. The bootstrap uses the sample in its place, and it puts the weight $1/N$ on each reading.

A sample of $N$ drawn from this weighted sample is a list of $N$ readings picked at random, with replacement, from the $N$ readings. Some readings appear twice or more, and some not at all. Compute $\theta^*$ for each of $B$ such samples. The standard deviation of the $B$ values $\theta^*$ is the bootstrap error of $\theta$:

```go file=examples/F6/mcerr/mcerr.go region=bootstrap
// Bootstrap returns nb bootstrap values of the statistic stat of the data x. Each value comes from a sample of
// len(x) points drawn from x with replacement, so a point can appear twice or not at all.
func Bootstrap(x []float64, stat func([]float64) float64, nb int, rng *rand.Rand) []float64 {
    vals := make([]float64, nb)
    y := make([]float64, len(x))
    for b := range vals {
        for i := range y {
            y[i] = x[rng.IntN(len(x))]
        }
        vals[b] = stat(y)
    }
    return vals
}
```

Our data are 15 periods of a pendulum 1.00 m long, timed one swing at a time with a stopwatch. They are simulated readings, drawn once from a normal density with the mean 2.006 s and the width 0.04 s and rounded to 0.01 s:

```go file=examples/F6/mcerr/mcerr.go region=periods
// Long and Short are 15 periods each, in seconds, of a pendulum 1.00 m long and one 0.25 m long, timed one swing
// at a time with a stopwatch. They are simulated readings: drawn once from normal densities with the means 2.006 s
// and 1.003 s of the two lengths and the width 0.04 s of a hand on a stopwatch, and rounded to 0.01 s.
var (
    Long  = []float64{2.00, 2.09, 1.92, 2.10, 2.03, 1.95, 2.06, 1.98, 2.08, 1.99, 2.03, 2.07, 2.06, 2.00, 2.00}
    Short = []float64{1.02, 1.01, 0.92, 0.94, 1.00, 0.98, 1.02, 0.98, 0.98, 1.05, 1.07, 1.01, 0.99, 1.03, 0.95}
)
```

@fig:mce-resample shows three bootstrap samples of the 15 periods. The first holds 10 of the 15 readings, the second 11, and the third 8. In the third, the shortest period 1.92 s appears six times, and the mean of that sample falls to 1.985 s. The three are the first samples of the simulation, not picked ones. The third is a rare one: a sample in which some reading appears six times or more comes about once in 260. A sample of $N$ leaves out each reading with the chance $(1 - 1/N)^N$, which is 0.355 for $N = 15$ and close to $1/\mathrm{e}$ for large $N$. So a bootstrap sample holds about 64 percent of the readings, 9.7 of 15 on average.

::: figure fig:mce-resample {fig=f6-06-resample width=1}
The 15 periods of the long pendulum (top row) and the first three bootstrap samples of the simulation, drawn from them with replacement. Each dot is a reading, and a stack of dots is a reading drawn more than once. The samples hold 10, 11 and 8 distinct readings. The bar under each row is its mean: 2.024 s for the data, and 2.007 s, 2.028 s and 1.985 s for the three samples.
:::

The first test of the method is the mean, whose error we know. The 15 periods have the mean 2.024 s and the standard deviation 0.0529 s, so that $s/\sqrt{N} = 0.0137$ s. The bootstrap with $B = 10\,000$ gives 0.0134 s, within 3 percent of the formula. The bootstrap uses the weight $1/N$ where the formula for $s$ uses $1/(N - 1)$. Exercise @exr:mce-boot-factor shows that it should give $\sqrt{14/15}$ times the formula, or 0.0132 s. The remaining 0.0002 s is twice the random error of 10 000 samples.

## The median of 15 readings

The median of the 15 periods is 2.03 s. For large $N$ and normal readings, the error of a median is $\sqrt{\pi/2}\,\sigma/\sqrt{N}$, which is 25 percent larger than that of the mean. With $\sigma = 0.0529$ s it gives 0.0171 s. The call `Bootstrap(Long, Median, 10000, rng)` gives 0.0238 s, 40 percent more.

@fig:mce-boot-median shows why the two differ. A median of 15 readings is always one of the readings, so the 10 000 bootstrap medians take only the values of the data. Three values take 95 percent of them: 2.00 s for 3769, 2.03 s for 3836, and 2.06 s for 1876. The data have three readings at 2.00 s, two at 2.03 s and two at 2.06 s, with gaps of 0.03 s between them. The bootstrap error measures how the median jumps across those gaps. The formula assumes a smooth density, and the 15 rounded readings are far from one.

Neither number is exact. The formula holds only for large $N$. The bootstrap error of a median converges slowly as $N$ grows, because it rests on the few readings near the middle. For a median of 15 readings, quote the error to one figure, as 0.02 s.

::: figure fig:mce-boot-median {fig=f6-06-boot-median width=1}
The medians of 10 000 bootstrap samples of the 15 periods, counted in bins of 0.005 s. The medians fall only on the values of the readings, and three of them, 2.00 s, 2.03 s and 2.06 s, take 95 percent. The dashed line marks the median of the data, 2.03 s. The grey band is the 95 percent interval from 1.99 s to 2.07 s.
:::

The bootstrap values give an interval as well as an error. The percentile interval runs from the 2.5 percent point to the 97.5 percent point of the $B$ values $\theta^*$. For the median it runs from 1.99 s to 2.07 s, and its ends are readings too. For a statistic whose bootstrap values form a normal density, the percentile interval and $\theta \pm 1.96$ errors agree. Where they differ, the percentile interval follows the shape that the data give it.

## The ratio of two periods

A second pendulum, 0.25 m long, was timed in the same way. Its 15 periods, `Short` in the listing above, have the mean 0.9967 s and the standard deviation 0.0405 s.

The period of a pendulum grows as the square root of its length. The ratio of the two periods should be $\sqrt{1.00/0.25} = 2$. The ratio of the two means is $2.0240/0.9967 = 2.0308$. Its error by the propagation of @sec:prp-products adds the relative errors of the two means in quadrature:

```go file=examples/F6/mcerr/mcerr.go region=propratio
// PropRatio returns the error of Ratio(x, y) by the propagation of F2: the relative errors of the two means,
// SD/sqrt(n) over the mean, added in quadrature.
func PropRatio(x, y []float64) float64 {
    ex := SD(x) / math.Sqrt(float64(len(x))) / Mean(x)
    ey := SD(y) / math.Sqrt(float64(len(y))) / Mean(y)
    return Ratio(x, y) * math.Hypot(ex, ey)
}
```

That gives 0.0253. The bootstrap needs no derivative. It resamples each pendulum from its own 15 periods, since the two sets were measured apart, and computes the ratio of the two new means:

```go file=examples/F6/mcerr/mcerr.go region=bootpairs
// BootPairs is Bootstrap for a statistic of two samples x and y that are measured apart: each bootstrap value
// resamples x and y, each from itself, and computes stat of the two.
func BootPairs(x, y []float64, stat func(x, y []float64) float64, nb int, rng *rand.Rand) []float64 {
    vals := make([]float64, nb)
    bx, by := make([]float64, len(x)), make([]float64, len(y))
    for b := range vals {
        for i := range bx {
            bx[i] = x[rng.IntN(len(x))]
        }
        for i := range by {
            by[i] = y[rng.IntN(len(y))]
        }
        vals[b] = stat(bx, by)
    }
    return vals
}
```

With $B = 10\,000$ the bootstrap error is 0.0247, 2 percent below the propagated 0.0253. @fig:mce-boot-ratio shows the 10 000 ratios. They form a close match to a normal density, and the percentile interval runs from 1.984 to 2.080. That is close to $2.0308 \pm 1.96 \times 0.0247$, from 1.982 to 2.079. The ratio 2 lies inside, 1.2 errors below the measured 2.031. For a ratio of two means with errors near 1 percent, propagation and the bootstrap agree. The bootstrap earns its place where no formula exists, or where the errors are large enough that the first order of propagation fails.

::: figure fig:mce-boot-ratio {fig=f6-06-boot-ratio width=1}
The ratio of the mean periods of the two pendulums for 10 000 bootstrap samples, counted in bins of 0.004. The curve is a normal density with the mean 2.0308 and the propagated error 0.0253. The grey band is the percentile interval from 1.984 to 2.080. The dashed line is the ratio 2 of a pendulum four times as long.
:::

## Choosing the number of samples

The bootstrap error comes from $B$ random samples, so it has a random error of its own. For a standard deviation from $B$ values that error is about $1/\sqrt{2B}$ of the result, as for the spread of the block means. Ten thousand samples fix the bootstrap error to 0.7 percent, and a thousand to 2 percent. A percentile interval needs more, since only 2.5 percent of the samples fall beyond each end. With $B = 10\,000$, each end rests on 250 values.

More samples cannot make up for a small sample of data. The bootstrap error of the mean of 15 periods is itself uncertain by about $1/\sqrt{2 \times 14} = 19$ percent, because $s$ is. That uncertainty belongs to the data, and no value of $B$ removes it. Efron and Tibshirani find that 200 samples are seldom too few for an error, and they advise about 1000 for an interval [@efron1993].

The bootstrap assumes independent readings. Resampling single points of a Markov chain breaks the correlation from step to step. The bootstrap then returns the naive error $\sigma/\sqrt{N}$ of the uncorrelated case. The fix joins this section to the one before it. Resample whole blocks of the chain, with blocks much longer than $\tau_\mathrm{int}$, so that each block carries its own correlation. This block bootstrap does for any statistic of a chain what the method of blocks does for its mean. @sec:mce-failures tests it on the AR(1) chain.

::: check chk:mce-bootstrap
1. A bootstrap sample of 15 readings is drawn. What is the chance that a given reading is left out?
2. Why can a bootstrap median of 15 readings take only the values of the readings?
3. A Markov chain with $\tau_\mathrm{int} = 50$ is resampled point by point. By what factor is the bootstrap error of its mean too small?
:::

---
title: When resampling fails
---

The bootstrap and the jackknife replace a formula with the data. They work when the sample is a fair picture of the density it came from, and when the statistic changes smoothly with the readings. This section breaks each condition in turn. The readings are correlated, the statistic jumps, or the sample is too small to picture anything.

## Correlated readings

The bootstrap of single points treats the points of a chain as independent. Take an AR(1) chain of 16 384 steps with $\phi = 0.9$. The exact error of its mean is 0.0340, and the bootstrap of single points gives 0.0076, the naive error. The block bootstrap of @sec:mce-bootstrap cuts the chain into blocks of $b$ steps and draws whole blocks, so that the correlation within a block survives [@kunsch1989]:

```go file=examples/F6/mcerr/jackknife.go region=blockboot
// BlockBoot is Bootstrap for a chain: it cuts x into len(x)/b blocks of b steps, draws that many blocks with
// replacement, and joins them into a new chain of the same length. Within a block the correlation survives.
func BlockBoot(x []float64, b int, stat func([]float64) float64, nb int, rng *rand.Rand) []float64 {
    m := len(x) / b
    vals := make([]float64, nb)
    y := make([]float64, m*b)
    for k := range vals {
        for j := 0; j < m; j++ {
            copy(y[j*b:(j+1)*b], x[rng.IntN(m)*b:])
        }
        vals[k] = stat(y)
    }
    return vals
}
```

@fig:mce-block-boot shows its error against $b$, beside the error from blocks of @sec:mce-binning. The two climb together and reach the plateau at $b = 256$, with 0.0346 and 0.0335. The chain has 64 blocks of that length. At $b = 1024$ only 16 blocks remain, and both errors drop to about 0.028 by chance. The block bootstrap needs the same long chain as the blocks do. This chain, with $\tau_\mathrm{int} = 9.5$, runs for about $1700\,\tau_\mathrm{int}$, a little short of the $2000\,\tau_\mathrm{int}$ of @sec:mce-binning. So its plateau is short. In return it gives the error of any statistic of the chain, not only of the mean.

::: figure fig:mce-block-boot {fig=f6-06-block-boot width=1}
The error of the mean of an AR(1) chain of 16 384 steps with $\phi = 0.9$, against the length $b$ of the blocks. Dots: the block bootstrap with 2000 samples. Rings: the error from blocks. The curve is the exact error from blocks of $b$ steps, and the dashed line the exact error of the mean, 0.0340. For $b = 1$ the two give 0.0076 and 0.0078, the naive error.
:::

The jackknife fails in the same way. Leaving out one point of a chain gives the naive error, since the point's neighbours stay in. Leaving out one block of $b$ steps at a time gives the blocked jackknife [@kunsch1989]. For the mean its error equals the error from blocks exactly (@exr:mce-block-jack). For both methods the cure is blocks, and the blocks must be long against $\tau_\mathrm{int}$.

## Statistics that jump

The median of 15 periods jumps from reading to reading. The bootstrap coped with that in @sec:mce-bootstrap, but the jackknife does not. Leave out a reading below the median, and the median of the other 14 is the mean of the old eighth and ninth, 2.03 s. Leave out any other reading, and it is the mean of the seventh and eighth, 2.015 s. So the 15 jackknife medians take only two values. The error from @eq:mce-jack-error is 0.028 s, against 0.024 s from the bootstrap. The correction for bias is absurd: $\theta_\mathrm{J} = 2.142$ s, longer than the longest reading. Efron showed that the jackknife error of a median does not settle on the true error as $N$ grows [@efron1982].

The largest reading defeats the bootstrap too. Draw 50 readings evenly between 0 and 1, so that the true end of the density is 1. The largest of the 50 is 0.9996, and the next are 0.9795 and 0.9538. A bootstrap sample leaves out the largest reading with the chance $(1 - 1/50)^{50} = 0.364$. So 63.6 percent of the samples hold it, and their largest value is 0.9996 exactly. Of 10 000 bootstrap samples, 6321 do.

@fig:mce-boot-max compares the bootstrap maxima with the true density of the largest of 50 readings, $50\,x^{49}$. That density is smooth, with the mean $50/51 = 0.980$ and the standard deviation 0.0192. The bootstrap maxima stack on a few readings, and none lies above the largest. Their standard deviation, 0.0170, has the right size, because the gaps between the top readings have it. The shape is wrong, and the bootstrap cannot see that the end lies above every reading. The largest reading depends on the edge of the density, and the sample holds almost nothing about the edge. An error for it needs a model of the edge.

::: figure fig:mce-boot-max {fig=f6-06-boot-max width=1}
The largest value of 10 000 bootstrap samples of 50 readings drawn evenly between 0 and 1, counted in bins of 0.002. Tall bar: the 6321 samples whose largest value is the largest reading, 0.9996. Small bars: the next readings, 0.9795, 0.9538 and below. The curve is the true density of the largest of 50 readings, $50\,x^{49}$, scaled to the same bins. The dashed line is the true end, 1. Five samples fall below 0.90, off the scale.
:::

## Small samples

A sample of three readings is a poor picture of any density. The table counts how often the 95 percent percentile interval holds the true mean, over 4000 samples of $N$ normal readings. Each interval uses $B = 1000$. Beside it stand the interval $\bar x \pm 1.96\,s/\sqrt N$ and Student's interval $\bar x \pm t\,s/\sqrt N$, with the factor $t$ of Student for $N - 1$ degrees of freedom (@sec:rpt-dof).

| $N$ | percentile interval | $\bar x \pm 1.96\,s/\sqrt N$ | Student's interval |
| --- | --- | --- | --- |
| 3 | 0.741 | 0.813 | 0.946 |
| 5 | 0.833 | 0.875 | 0.950 |
| 10 | 0.901 | 0.919 | 0.948 |
| 15 | 0.918 | 0.932 | 0.952 |
| 30 | 0.934 | 0.937 | 0.947 |

For three readings the percentile interval holds the true mean only 74 times in 100. It has two faults. It uses the spread with $1/N$, which is too narrow by $\sqrt{(N - 1)/N}$. And it uses the tails of the sample, which has no tails: three readings cannot show how far the density reaches. The bootstrap cannot add what the sample lacks. Student's interval knows that $s$ is uncertain, and for normal readings it is exact, within the random error of 0.003 of the toys. Even for 30 readings the percentile interval holds the mean 93 times in 100. The refined intervals of Efron and Tibshirani correct part of the shortfall [@efron1993]. For the mean of a few normal readings, use Student.

The three failures share one cause. The bootstrap treats the sample as the density, and the jackknife treats small changes of the sample as its spread. Where the sample is a poor picture of the density, both inherit its faults. No number of samples $B$ repairs that.

::: check chk:mce-failures
1. A chain has $\tau_\mathrm{int} = 20$. Is the block bootstrap with blocks of 50 steps safe?
2. Why do the 15 jackknife medians of the periods take only two values?
3. What fraction of bootstrap samples of 200 readings hold the largest reading?
:::

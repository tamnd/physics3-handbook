---
title: Testing an estimate with toys
---

The interval 123.31 to 126.05 GeV should hold the true mass in about 68 percent of experiments. But that rests on a Gaussian scatter, and 28 events are few. How can we find out whether the promise holds?

## Simulated experiments

We cannot repeat the CMS experiment, but a computer can repeat a model of it. Draw 28 events from @eq:lik-peak-bg with a known peak at 125 GeV and $s = 0.25$. Fit them exactly as the real data were fitted. Do it 10 000 times, and look at the 10 000 results. Physicists call such simulated experiments toys.

```go file=examples/F6/higgs4l/higgs4l_test.go region=toys
// Simulated experiments like the CMS data: 28 events from 110 to 150 GeV,
// a quarter of them in a peak at 125 GeV. Each is fitted, and the pull of
// its peak position is taken from the side of the interval facing 125 GeV.
func toys(n, count int, seed uint64) (pulls []float64, covered, lost int) {
    p := Model{110, 150, 2}
    r := rand.New(rand.NewPCG(seed, seed))
    for i := 0; i < count; i++ {
        m := p.Draw(n, 125, 0.25, r)
        M, _, lo, hi := p.Fit(m)
        pull := (M - 125) / (M - lo)
        if M < 125 {
            pull = (M - 125) / (hi - M)
        }
        pulls = append(pulls, pull)
        if lo <= 125 && 125 <= hi {
            covered++
        }
        if math.Abs(M-125) > 5 {
            lost++
        }
    }
    sort.Float64s(pulls)
    return pulls, covered, lost
}
```

For each toy the test records three things. Does the interval hold 125 GeV? Did the fit land more than 5 GeV away, where it has lost the peak? And how far did $\hat M$ land from 125 GeV, in units of its interval?

The last number is the pull, and over many toys the values of $(\hat\theta - \theta_\mathrm{true})/\hat\sigma$ form the **pull distribution**. Since the interval need not be symmetric, $\hat\sigma$ is taken from the side of the interval that faces the truth. If the estimate is fair and its interval right, the pulls follow a standard Gaussian, with mean 0 and standard deviation 1. A mean away from 0 shows a bias, and a spread above 1 shows intervals that are too short.

## What the toys show

The test runs 10 000 toys of 28 events, like the CMS data, and 2000 toys of four times as many events:

| Quantity | 28 events | 112 events | Standard Gaussian |
| --- | --- | --- | --- |
| mean of the pulls | 0.44 | 0.01 | 0 |
| standard deviation of the pulls | 3.37 | 1.05 | 1 |
| intervals that hold 125 GeV | 0.584 | 0.670 | 0.683 |
| fits more than 5 GeV away | 0.100 | 0.0005 | |

With 112 events all is as promised, but with 28 events two things go wrong. One fit in ten loses the peak and settles on a chance cluster of background somewhere else. Panel (a) of @fig:lik-pulls shows these fits as a low floor that runs from 110 to 150 GeV. Their pulls are huge, and they make the standard deviation 3.37.

::: figure fig:lik-pulls {fig=f6-02-pulls width=1}
Toy experiments with a peak of a quarter of the events at 125 GeV on a flat background from 110 to 150 GeV. (a) The fitted $\hat M$ of 10 000 toys of 28 events, on a logarithmic axis. Most lie near 125 GeV, but a floor of fits that lost the peak covers the whole range. (b) The pulls of 2000 toys of 112 events, in bins of $1/2$, with the standard Gaussian.
:::

The few far pulls hardly touch the middle ones, and the middle of the pulls of 28 events is close to the promise. The median of all 10 000 is 0.05, and two thirds of them lie between $-1.17$ and 1.34, against $-1$ and 1 for a Gaussian. So even there the intervals are a little short. In all, the interval holds the truth in 58 percent of the toys, not 68. With 112 events the pulls follow the Gaussian of panel (b).

What does this say about the CMS fit? Its interval, 123.31 to 126.05 GeV, comes from 28 events too. So it holds the true mass with a chance closer to 60 percent than to 68, and a careful result says so.

## The bias of an estimate

The mean of the 20 decay times gives $\tau$ right on average, as the toys of @sec:lik-maximum showed. The decay rate $\lambda = 1/\tau$ comes from the same likelihood, and its estimate is $\hat\lambda = 1/\hat\tau$. Is it right on average too?

It is not: for $n$ decay times the mean of $1/\hat\tau$ is $n/(n - 1)$ times the true rate. For 5 times it is too high by a quarter. The test `TestRateBias` draws 100 000 sets of 5 times and finds the mean of $\hat\tau$ within 0.01 μs of 2.197 μs. The mean of $\hat\lambda$ is $1.25/\tau$. The bias falls as $1/n$, faster than the scatter, which falls as $1/\sqrt{n}$. So for large samples it does not matter, but for 5 events it does.

The likelihood interval does not share this trouble. The interval of $\lambda$ is that of $\tau$ turned upside down, and it holds the true rate exactly when the other holds the true lifetime.

## The coverage of one count

For a single count no simulation is needed, since every count has a known probability. The interval of the count $k$ holds the true mean $\mu$ when $\ln L(\mu)$ lies within $1/2$ of its top at $k$. So the probability that it holds $\mu$, its coverage, is the sum of $P(k \mid \mu)$ over those $k$:

```go file=examples/F6/likelihood/likelihood.go region=coverage
// Coverage returns the probability that the interval of one Poisson count
// holds the true mean mu. The interval of the count k holds mu when
// ln L(mu) lies within 1/2 of its top, ln L(k), so it need not be found.
func Coverage(mu float64) float64 {
    c := 0.0
    for k := 0; k < int(mu+10*math.Sqrt(mu)+20); k++ {
        if LogPoisson(k, mu) >= LogPoisson(k, float64(k))-0.5 {
            c += math.Exp(LogPoisson(k, mu))
        }
    }
    return c
}
```

::: figure fig:lik-coverage {fig=f6-02-coverage width=1}
The probability that the likelihood interval of one Poisson count holds the true mean $\mu$. The curve jumps wherever an end of the interval of some count crosses $\mu$. The dashed line is 0.683. For means below 5 the coverage swings from 0.30 to nearly 1; from 10 to 20 it stays between 0.62 and 0.75.
:::

@fig:lik-coverage draws the result. Take $\mu = 1$: the count 0 has the interval from 0 to 0.5, which misses 1. The counts 1 and 2 have intervals that hold 1, and the count 3 has one that does not. So the coverage is $P(1 \mid 1) + P(2 \mid 1) = e^{-1}(1 + \tfrac{1}{2}) = 0.552$. Slightly above $\mu = 0.5$ the count 0 stops covering, and the coverage falls to 0.30. At $\mu = 10$ it is 0.644, and for a mean of 2000 it is 0.683. The rule of the fall by $1/2$ keeps its promise only for large counts.

## Where it fails

A toy answers a question about the model that drew it, and ours had a flat background and a peak of width 2 GeV. If the real background is not flat, or the width is not 2 GeV, the toys cannot tell. To test that, draw toys from another model and fit them with the first one.

Toys are counts too, and they scatter. A coverage of 0.584 from 10 000 toys has the binomial uncertainty $\sqrt{0.584 \times 0.416/10\,000} = 0.005$. Ten times fewer toys would leave it uncertain by 0.016.

A toy study needs a true value to draw from, and the coverage can change with it. The toys of 28 events used $s = 0.25$, and with a smaller peak the fit would lose it more often. A careful study repeats the toys over the range of values that the data allow.

::: check chk:lik-toys
1. A thousand toys give pulls with the mean $-0.3$ and the standard deviation 1.0. What is wrong with the estimate?
2. Three decay times are measured. By what factor is the mean of $1/\hat\tau$ too large?
3. What is the coverage of the interval of one count when $\mu = 0.3$? The intervals of 0 and 1 are 0 to 0.5 and 0.302 to 2.358.
:::

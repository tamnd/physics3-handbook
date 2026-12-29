---
title: Has the chain converged?
---

A chain gives a sample of the posterior only after it has forgotten its start and visited every region that matters. Nothing in the output says when that has happened. This section runs chains on a posterior with false peaks. It asks what a trace can tell, what several chains can tell, and what the statistic $\hat R$ of Gelman and Rubin can tell.

## A posterior with false peaks

Chapter 3 fitted a damped sine, $A e^{-t} \cos(2\pi f t)$, to 61 readings with the uncertainty 0.05 (@sec:nlf-traps). The true values were $A = 1$ and $f = 2$ Hz. The method of Levenberg and Marquardt found them from $f = 1.5$ Hz but stopped at a false minimum from 3.5 Hz. `RingPost` is the posterior of $A$ and $f$ with flat priors, $-\chi^2/2$. The model is linear in $A$, so for each $f$ the best $A$ follows from a weighted sum. `RingProfile` returns the $\chi^2$ at that best $A$, which panel (a) of @fig:mcm-modes draws against $f$. The true minimum has $\chi^2 = 64.1$ at $f = 2.007$ Hz. The false minima near 3.47 and 4.18 Hz have $\chi^2 = 2419$ and 2404. Between the minima the $\chi^2$ rises higher still, to ridges of 2431 at 3.18 Hz and 2436 at 3.83 Hz.

The test `TestRing` starts four Metropolis chains at $A = 0.5$ and $f = 1.5$, 2.5, 3.5 and 4.5 Hz. Each takes 20 000 steps of $(0.035, 0.0084)$, about $2.38/\sqrt{2}$ times the standard deviations at the true peak. The first 2000 steps are dropped:

| Start $f$ (Hz) | Mean $A$ | Mean $f$ (Hz) | $\ln p$ at the end | Accepted |
|---|---|---|---|---|
| 1.5 | 1.0395 | 2.0073 | $-32$ | 35.7 percent |
| 2.5 | 1.0400 | 2.0074 | $-35$ | 34.9 percent |
| 3.5 | 0.126 | 3.4713 | $-1210$ | 55.5 percent |
| 4.5 | 0.151 | 4.1825 | $-1202$ | 54.6 percent |

The first two chains find the truth. The last two stay in two false minima for all 20 000 steps. The difference in $\ln p$ is near 1170, so the true peak is $e^{1170}$ times higher. To reach it, the chain from 3.5 Hz must first climb 5.7 units of $\ln p$ to the ridge at 3.18 Hz. That ridge lies 0.29 Hz away, 35 steps of 0.0084 Hz. A random walk seldom makes so long a climb, and in 20 000 steps this one did not. Its farthest points, at 3.34 and 3.63 Hz, lie only 2.4 and 3.2 units above the minimum on the curve of panel (b) of @fig:mcm-modes. The chain from 4.5 Hz faces a ridge 16 units high.

::: figure fig:mcm-modes {fig=f6-05-modes width=1}
Four chains on the damped sine of Chapter 3, with $A$ and $f$ free. (a) The $\chi^2$ with the best amplitude for each frequency, on a logarithmic axis. The true minimum is at $f = 2.007$ Hz with $\chi^2 = 64.1$. The false minima near 3.47 and 4.18 Hz have $\chi^2$ near 2400. The four triangles mark the starts of the chains. (b) The same curve from 3 to 5 Hz on a linear axis. The minimum at 3.47 Hz lies 11.4 below the ridge at 3.18 Hz and 16.8 below the ridge at 3.83 Hz. The minimum at 4.18 Hz lies 32.0 below the ridge at 3.83 Hz. In $\ln p$ these are 5.7, 8.4 and 16 units, and a few tens of $\chi^2$ hold a Metropolis chain for 20 000 steps. (c) The traces of $f$, every tenth step of 20 000. The chains from 1.5 and 2.5 Hz meet at 2.007 Hz within a few hundred steps. The chains from 3.5 and 4.5 Hz stay at 3.47 and 4.18 Hz.
:::

Look at the trace of the chain from 3.5 Hz in panel (c) of @fig:mcm-modes. It settles within a few hundred steps and then wanders evenly about 3.47 Hz, with no drift and no sticking. By itself it looks like a chain that has converged. The trace tests whether a chain has settled. It does not test whether it has settled in the right place.

## Several chains and $\hat R$

Chains from starts spread over the prior should agree if they have converged. Gelman and Rubin turned that into a number in 1992 [@gelman1992]. Take $m$ chains of $n$ points each, after the burn-in. For one parameter, let $\bar\theta_j$ be the mean of chain $j$ and $s_j^2$ its variance. Then
$$ W = \frac{1}{m} \sum_j s_j^2 , \qquad B = \frac{n}{m - 1} \sum_j \left(\bar\theta_j - \bar\theta\right)^2 , \qquad \hat R = \sqrt{\frac{\frac{n-1}{n} W + \frac{1}{n} B}{W}} , $$ {#eq:mcm-rhat}
where $\bar\theta$ is the mean of the $m$ chain means. $W$ is the variance within the chains, and $B/n$ is the variance of their means. If all the chains sample the same posterior, $B/n$ is about $W/n$, and the numerator is close to $W$. Then $\hat R$ is close to 1. If the chains sit in different places, $B$ is large and $\hat R$ is large. The square of $\hat R$ estimates how much the variance would fall if the chains ran forever, so $\hat R$ is the **potential scale reduction**:

```go file=examples/F6/mcmc/hmc.go region=rhat
// RHat returns the potential scale reduction of Gelman and Rubin for coordinate i of m chains of n
// points each: W is the mean of the variances within the chains, B/n the variance of their means, and
// R = sqrt(((n-1)/n W + B/n)/W). It is near 1 when the chains agree.
func RHat(chains [][][]float64, i int) float64 {
    m, n := len(chains), len(chains[0])
    means, w := make([]float64, m), 0.0
    for c, ch := range chains {
        for _, p := range ch {
            means[c] += p[i]
        }
        means[c] /= float64(n)
        s := 0.0
        for _, p := range ch {
            s += (p[i] - means[c]) * (p[i] - means[c])
        }
        w += s / float64(n-1) / float64(m)
    }
    mm := 0.0
    for _, v := range means {
        mm += v / float64(m)
    }
    b := 0.0
    for _, v := range means {
        b += (v - mm) * (v - mm) * float64(n) / float64(m-1)
    }
    v := float64(n-1)/float64(n)*w + b/float64(n)
    return math.Sqrt(v / w)
}
```

For the four chains of the damped sine, $\hat R = 24.1$ for $A$ and $33.1$ for $f$. An older rule runs on until $\hat R$ falls below 1.1. Vehtari and colleagues asked for 1.01 in 2021, from a refined version of the statistic [@vehtari2021]. The four chains fail by a wide margin, and they fail at once: the statistic needs no knowledge of where the truth lies.

## How long is long enough?

Four chains that do converge show how $\hat R$ approaches 1. `TestRHatLength` starts them near the true peak, at $f = 1.9$, 1.95, 2.05 and 2.1 Hz, with $A$ from 0.8 to 1.25. It computes $\hat R$ on the first $n$ steps of each chain in two ways. The first drops the first half of each chain as the burn-in. The second keeps every step and cuts each chain in two halves, so that the 4 chains become 8. This split $\hat R$ sees a chain whose first half differs from its second half, as a chain does while it still drifts from its start:

| Steps $n$ | $\hat R$ of $A$, second halves | $\hat R$ of $f$, all steps | split $\hat R$ of $f$, all steps |
|---|---|---|---|
| 50 | 1.352 | 1.250 | 1.855 |
| 200 | 1.034 | 1.045 | 1.082 |
| 1000 | 1.006 | 1.012 | 1.022 |
| 5000 | 1.001 | 1.001 | 1.001 |

After 50 steps the chains have not yet forgotten their starts, and every version of $\hat R$ says so. The split version says it loudest, since the drift of each chain from its start shows up as a difference between its halves. After 200 steps the chains pass the old threshold of 1.1, and after 5000 steps the strict one of 1.01. The steps were tuned for the peak, so these chains mix fast. A chain on a harder posterior can need a hundred times longer.

## What $\hat R$ cannot see

$\hat R$ compares chains with each other, and only with each other. `TestRing` starts four more chains at $A = 0.13$ and $f = 3.40$, 3.45, 3.50 and 3.55 Hz, all inside the false minimum. They agree with each other: $\hat R = 1.0001$ for $A$ and 1.0035 for $f$. Both pass the old threshold, and the value for $A$ passes the strict one. All four chains are wrong. The split $\hat R$ of the chain from 3.5 Hz by itself is 1.038, which also passes 1.1.

A statistic computed from the chains cannot know of a region that no chain has visited. The defence lies in the starts and in comparisons beyond the chains. Spread the starts over the whole prior, wider than you expect the posterior to be. Compare the $\ln p$ that the chains reach. The false chains sit about 1170 below the true ones, and no posterior with one peak can explain that. Use what you know of the problem. Here a fit near 2 Hz with $\chi^2 = 64$ for 59 degrees of freedom is acceptable, and one with $\chi^2 = 2419$ is not (@sec:gof-degrees-of-freedom). And when the posterior may have several peaks, use a method built to cross between them. Parallel tempering is one: it runs extra chains on a flattened posterior.

::: check chk:mcm-convergence
1. Four chains have the means 2.00, 2.01, 1.99 and 2.00, each with the variance 0.0004, from 1000 points each. Compute $W$, $B$ and $\hat R$.
2. Why does the split $\hat R$ catch a chain that is still drifting, when the plain $\hat R$ of the second halves may not?
3. Four chains from nearby starts give $\hat R = 1.002$. What can you conclude, and what can you not?
:::

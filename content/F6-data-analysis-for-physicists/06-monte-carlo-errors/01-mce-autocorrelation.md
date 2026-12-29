---
title: Correlated samples
---

The error of a mean of $N$ independent draws is $\sigma/\sqrt{N}$. The points of a chain are not independent, since each step starts where the last one ended. This section measures how strongly the points are correlated, and sums the correlation into one number, the integrated autocorrelation time. That number gives the error of the mean.

## The variance of a correlated mean

Let $x_1, \dots, x_N$ be the points of a chain that has forgotten its start, each with the same mean $\mu$ and the same variance $\sigma^2$. The covariance of two points depends only on their distance $k$ along the chain. The autocorrelation function of the time series of math3:C5 is
$$ \rho(k) = \frac{\operatorname{Cov}(x_t, x_{t+k})}{\sigma^2} , $$ {#eq:mce-rho}
with $\rho(0) = 1$. The variance of the mean $\bar x$ is the sum of all the covariances, divided by $N^2$. Of the $N^2$ pairs of points, $N$ have the distance 0 and $2(N - k)$ have the distance $k$, so
$$ \operatorname{Var}(\bar x) = \frac{\sigma^2}{N} \left[ 1 + 2 \sum_{k=1}^{N-1} \left(1 - \frac{k}{N}\right) \rho(k) \right] . $$ {#eq:mce-var-mean}
For independent draws every $\rho(k)$ with $k \ge 1$ is zero, and the bracket is 1. For a chain the bracket is larger than 1, because neighbouring points are positively correlated.

In a long chain, $\rho(k)$ dies out long before $k$ comes near $N$. Wherever $\rho$ is not negligible, the factor $1 - k/N$ is close to 1. Then
$$ \operatorname{Var}(\bar x) = \frac{2 \tau_\mathrm{int}\, \sigma^2}{N} , \qquad \tau_\mathrm{int} = \frac12 + \sum_{k=1}^{\infty} \rho(k) . $$ {#eq:mce-tauint}
The number $\tau_\mathrm{int}$ is the *integrated autocorrelation time*, counted in steps, and the error of the mean is $\sigma \sqrt{2\tau_\mathrm{int}/N}$. The chain gives the same error as $N/(2\tau_\mathrm{int})$ independent draws, and this number is its **effective sample size**. Independent draws have $\tau_\mathrm{int} = \tfrac12$, and their effective sample size is $N$.

The half in @eq:mce-tauint is the convention of Sokal [@sokal1997], which this chapter follows. Many statisticians, and the program `emcee`, call $1 + 2\sum_k \rho(k)$ the autocorrelation time, twice ours. Their effective sample size is $N$ divided by their time, the same number as ours. Check which convention a program uses before you compare times.

## The AR(1) chain

One chain has an autocorrelation known exactly, and it tests every method of this chapter. The AR(1) chain, the autoregressive chain of order 1, takes each point from the one before:
$$ x_t = \phi\, x_{t-1} + \sqrt{1 - \phi^2}\; z_t , $$ {#eq:mce-ar1}
with each $z_t$ drawn from $N(0, 1)$. The factor $\sqrt{1 - \phi^2}$ keeps the variance at 1: if $x_{t-1}$ has the variance 1, then $x_t$ has the variance $\phi^2 + (1 - \phi^2) = 1$. The function `AR1` draws the first point from $N(0, 1)$, so the chain needs no burn-in:

```go file=examples/F6/mcerr/mcerr.go region=ar1
// AR1 returns n steps of the chain x_t = phi x_(t-1) + sqrt(1 - phi^2) z_t, with each z_t from N(0, 1). The
// first point is drawn from N(0, 1), so every point has the mean 0 and the variance 1, and two points k steps
// apart have the correlation phi^k.
func AR1(n int, phi float64, rng *rand.Rand) []float64 {
    x := make([]float64, n)
    c := math.Sqrt(1 - phi*phi)
    v := rng.NormFloat64()
    for t := range x {
        if t > 0 {
            v = phi*v + c*rng.NormFloat64()
        }
        x[t] = v
    }
    return x
}
```

Multiply @eq:mce-ar1 by $x_{t-1}$ and take the mean. The noise $z_t$ is independent of $x_{t-1}$, so $\operatorname{Cov}(x_t, x_{t-1}) = \phi$, and repeating the step gives $\rho(k) = \phi^k$. The sum in @eq:mce-tauint is a geometric series:
$$ \tau_\mathrm{int} = \frac12 + \frac{\phi}{1 - \phi} = \frac{1 + \phi}{2(1 - \phi)} . $$ {#eq:mce-tau-ar1}
For $\phi = 0.9$ this is 9.5 steps. The error of the mean is $\sqrt{19} = 4.36$ times $\sigma/\sqrt{N}$, and a million steps count as 52 600 independent draws. For $\phi = 0.98$ the time is 49.5 steps, and the error grows by the factor $\sqrt{99} = 9.95$. That is the factor of ten in @fig:mce-opening.

::: figure fig:mce-ar1 {fig=f6-06-ar1 width=1}
The first 500 steps of three AR(1) chains, each with the mean 0 and the variance 1. Top: $\phi = 0$, independent draws, $\tau_\mathrm{int} = 0.5$. Middle: $\phi = 0.9$, $\tau_\mathrm{int} = 9.5$. Bottom: $\phi = 0.99$, $\tau_\mathrm{int} = 99.5$. The dashed lines are the mean and two standard deviations on each side.
:::

@fig:mce-ar1 shows three chains with the same mean and variance. With $\phi = 0$ the points are independent, and the trace is a dense band. With $\phi = 0.9$ the trace makes small swings of about ten steps, and with $\phi = 0.99$ the swings last about a hundred steps. That chain stays on one side of zero for long stretches, and the mean of its 500 steps is far less certain.

## Measuring the autocorrelation

A real chain does not come with its $\rho(k)$, and the chain itself must give it. The estimate replaces the covariance by an average along the chain:
$$ \hat\rho(k) = \frac{\hat C(k)}{\hat C(0)} , \qquad \hat C(k) = \frac{1}{N} \sum_{t=1}^{N-k} (x_t - \bar x)(x_{t+k} - \bar x) . $$ {#eq:mce-rho-hat}
The sum has $N - k$ terms, but it is divided by $N$, which makes the far lags, where few pairs are left, smaller and less noisy. The function `Autocorr` computes $\hat\rho(k)$ for each lag up to `kmax`:

```go file=examples/F6/mcerr/mcerr.go region=autocorr
// Autocorr returns the autocorrelation rho(k) of x for k = 0, 1, ..., kmax. It sums (x_t - m)(x_(t+k) - m)
// over the n - k pairs and divides by n, as Sokal does, then by the same sum for k = 0. Dividing by n, not by
// n - k, keeps the far lags, where few pairs are left, from adding noise.
func Autocorr(x []float64, kmax int) []float64 {
    d := centre(x)
    rho := make([]float64, kmax+1)
    for k := range rho {
        rho[k] = lagged(d, k) / lagged(d, 0)
    }
    return rho
}
```

The test `TestAR1Chain` runs the AR(1) chain with $\phi = 0.9$ for $2^{20} = 1\,048\,576$ steps. The estimates follow $0.9^k$ closely. They give $\hat\rho(1) = 0.8996$ against 0.9, $\hat\rho(10) = 0.3453$ against 0.3487, and $\hat\rho(40) = 0.0107$ against 0.0148. Panel (b) of @fig:mce-acf shows the same values on a log scale. From lag 15 on, the estimate lies below the line by 0.002 to 0.005. The gap shows on the log scale once $0.9^k$ falls under 0.05, near lag 28. The gap is noise: each $\hat\rho(k)$ is a mean along the chain, with an error of the order of $\sqrt{2\tau_\mathrm{int}/N} = 0.004$ of its own. The errors of neighbouring lags are strongly correlated, since both sums run over the same stretch of the chain. So the estimate drifts to one side of the line and does not scatter about it.

::: figure fig:mce-acf {fig=f6-06-acf width=1}
The autocorrelation of an AR(1) chain of $2^{20}$ steps with $\phi = 0.9$. (a) The estimate $\hat\rho(k)$ of @eq:mce-rho-hat as dots, and the exact $0.9^k$ as a line, for lags up to 60. (b) The same on a log scale, where the estimates below 0.001 have no point. The estimate follows the line down to about 0.05, near lag 28. Beyond it the estimate runs below the line by up to 0.005, the noise of the chain.
:::

## The window of Sokal

The time $\tau_\mathrm{int}$ is the sum of all the $\rho(k)$, but summing all the $\hat\rho(k)$ does not work. Each far lag adds almost nothing true and a little noise. Madras and Sokal showed that the sum up to a lag $W$ has the variance
$$ \operatorname{Var}\big(\hat\tau(W)\big) \approx \frac{2(2W + 1)}{N}\, \tau_\mathrm{int}^2 , $$ {#eq:mce-tau-error}
which grows with $W$ [@madras1988]. The formula holds for windows long against $\tau_\mathrm{int}$ and short against $N$, and in that range the noise grows with the window. The full sum tells nothing at all, because it is always zero. The deviations $x_t - \bar x$ sum to zero, so the square of their sum is zero too. That square is $N\hat C(0) + 2N \sum_{k=1}^{N-1} \hat C(k)$, so $\tfrac12 + \sum_{k=1}^{N-1} \hat\rho(k) = 0$ for every chain (@exr:mce-sum-zero). Stopping too soon fails the other way, because it leaves out true correlation: for the AR(1) chain, the lags after $W$ hold $\phi^{W+1}/(1 - \phi)$.

Sokal's answer is a window that grows with the time it measures [@sokal1997]. Sum $\hat\rho(k)$ up to $W$, and stop at the first $W$ with $W \ge c\, \hat\tau(W)$. Sokal notes that $c$ near 4 suffices when $\rho$ is close to a pure exponential, since the left-out tail is then about $\mathrm{e}^{-4}$, 2 percent of $\tau_\mathrm{int}$. When $\rho$ has a tail that falls more slowly than an exponential, he advises $c$ of at least 6, and up to 10. The chains of this chapter have a $\rho$ close to an exponential, so the chapter takes $c = 5$. The left-out tail is then below one percent of $\tau_\mathrm{int}$, and the noise stays small. The function `TauInt` applies the rule:

```go file=examples/F6/mcerr/mcerr.go region=tauint
// TauInt returns the integrated autocorrelation time tau = 1/2 + rho(1) + ... + rho(W) of x, and the window W:
// the smallest W with W >= c tau(W), the automatic window of Sokal. A window much shorter than tau misses
// correlation; a window much longer adds the noise of the far lags. Sokal finds c near 4 enough for an
// exponential rho, and advises at least 6, up to 10, for a slower tail. The chapter takes c = 5.
func TauInt(x []float64, c float64) (tau float64, w int) {
    d := centre(x)
    c0 := lagged(d, 0)
    tau = 0.5
    for w = 1; w < len(d)/4; w++ {
        tau += lagged(d, w) / c0
        if float64(w) >= c*tau {
            break
        }
    }
    return tau, w
}
```

On the AR(1) chain with $c = 5$, the window stops at $W = 47$ with $\hat\tau = 9.278$. @eq:mce-tau-error gives this estimate the error 0.125, so the chain gives $\tau_\mathrm{int} = 9.28 \pm 0.13$, against the exact 9.5. The tail after lag 47 holds $9 \times 0.9^{47} = 0.064$ of the exact time. The rest of the gap, a little more than one error, is the noise of this chain. @fig:mce-window shows the sum as the window grows. It climbs along the exact curve, then wanders between 8.96 and 9.34 for windows from 50 to 400. Once the window passes $5\tau_\mathrm{int}$, a longer window adds only noise.

::: figure fig:mce-window {fig=f6-06-window width=1}
The sum $\hat\tau(W) = \tfrac12 + \sum_{k=1}^{W} \hat\rho(k)$ for the AR(1) chain of @fig:mce-acf, against the window $W$ from 1 to 400 (dots), and the exact sum $\tfrac12 + 9(1 - 0.9^W)$ (line). The dashed line is the exact $\tau_\mathrm{int} = 9.5$. The rising line is $W/5$. Sokal's window is the first $W$ where the sum falls below it, $W = 47$, with $\hat\tau = 9.278$.
:::

With the time in hand, the error follows from @eq:mce-tauint. The function `ErrMean` gives it:

```go file=examples/F6/mcerr/mcerr.go region=errmean
// ErrMean returns the error of the mean of a chain x with the integrated time tau: sqrt(2 tau / n) times its
// standard deviation. The chain counts as n/(2 tau) independent draws, its effective sample size.
func ErrMean(x []float64, tau float64) float64 {
    return SD(x) * math.Sqrt(2*tau/float64(len(x)))
}
```

The chain has the mean $-0.0030$ and the standard deviation 0.9976. The error from $\hat\tau$ is 0.0042, against the exact $\sqrt{19/2^{20}} = 0.00426$. The mean lies 0.7 errors from the true 0. The formula $\sigma/\sqrt{N}$ would give 0.00097 and place the true mean three of its errors away.

Does the error from $\hat\tau$ hold up chain after chain? `TestToys` runs 400 AR(1) chains of 16 384 steps with $\phi = 0.9$. The spread of their 400 means is 0.0340, the true error of one mean, and the exact value from @eq:mce-var-mean is 0.0340 as well. The error from $\hat\tau$, averaged over the chains, is 0.0339. The naive $\sigma/\sqrt{N}$ is 0.0078, smaller by the factor 4.4.

## The two chains of the opening

The same method gives the errors of @fig:mce-opening. @fig:mce-poisson-acf shows the autocorrelation of each chain. The tuned chain, with steps of width 8, has $\hat\rho(1) = 0.65$, and its correlation is gone by lag 10. Its window is 12 steps and $\hat\tau = 2.39$, so a million steps count as 209 000 independent draws and the error of the mean is 0.0079.

The timid chain, with steps of width 0.35, has $\hat\rho(1) = 0.9955$. Its correlation falls to one half only near lag 160, and to 0.02 near lag 1000. Its window is 1205 steps and $\hat\tau = 241$, so a million steps count as 2075 draws and the error is 0.079. The ratio of the two errors is $\sqrt{241/2.39} = 10.0$. The two chains cost the same, a million evaluations of the posterior each, but the tuned chain buys a hundred times more information with them.

::: figure fig:mce-poisson-acf {fig=f6-06-poisson-acf width=1}
The autocorrelation $\hat\rho(k)$ of the two chains of @fig:mce-opening, against the lag on a log scale from 1 to 5000. The tuned chain (steps of width 8) loses its correlation within 10 steps, and its $\hat\tau$ is 2.39. The timid chain (steps of width 0.35) keeps half of it for 160 steps, and its $\hat\tau$ is 241. The marks are Sokal's windows, at lags 12 and 1205.
:::

The time belongs to the quantity averaged, not only to the chain. The mean of $\mu$ and the mean of $\mu^2$ from the same chain can have different times, and each mean needs its own. The slowest quantity of interest sets how long the chain must run.

::: check chk:mce-autocorrelation
1. An AR(1) chain has $\phi = 0.5$. What are $\rho(2)$ and $\tau_\mathrm{int}$?
2. A chain of 200 000 steps has $\tau_\mathrm{int} = 50$ and the standard deviation 2. What is the error of its mean, and its effective sample size?
3. A program reports the autocorrelation time 20 in the convention $1 + 2\sum_k \rho(k)$. What is $\tau_\mathrm{int}$ in the convention of this chapter?
:::

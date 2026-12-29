---
title: The jackknife
---

The bootstrap draws thousands of random samples. An older method needs only $N$ of them, and no random numbers: it leaves out one reading at a time. Maurice Quenouille devised it to correct the bias of an estimate [@quenouille1949; @quenouille1956]. John Tukey used the same values for an error. He called the method the **jackknife method**, after a pocket knife that serves for many jobs [@efron1982]. This section applies it to the periods of the two pendulums and compares it with the formulas and with the bootstrap.

## Leaving one out

Take $N$ readings and a statistic $\theta$ of them. Leave out reading $i$ and compute the statistic of the other $N - 1$, and call it $\theta_{(i)}$. These $N$ jackknife values have the mean $\bar\theta_{(\cdot)}$. Any two of them share $N - 2$ readings, so they lie close together, far closer than the error of $\theta$. The jackknife scales the variance of their values up by the factor $N - 1$:
$$ \sigma_\mathrm{J}^2 = \frac{N - 1}{N} \sum_{i=1}^{N} \left( \theta_{(i)} - \bar\theta_{(\cdot)} \right)^2 . $$ {#eq:mce-jack-error}
The function returns the jackknife values, the estimate corrected for bias of the next subsection, and the error:

```go file=examples/F6/mcerr/jackknife.go region=jackknife
// Jackknife returns the jackknife values of the statistic stat of x, its estimate corrected for bias, and its
// error. The value loo[i] leaves out point i. With tbar the mean of the n values, the bias of stat(x) is
// (n - 1)(tbar - stat(x)), and the error is the square root of (n - 1)/n times the sum of (loo[i] - tbar)^2.
func Jackknife(x []float64, stat func([]float64) float64) (loo []float64, est, err float64) {
    n := len(x)
    loo = make([]float64, n)
    y := make([]float64, n-1)
    for i := range x {
        copy(y, x[:i])
        copy(y[i:], x[i+1:])
        loo[i] = stat(y)
    }
    theta, tbar, s := stat(x), Mean(loo), 0.0
    for _, v := range loo {
        s += (v - tbar) * (v - tbar)
    }
    return loo, theta - float64(n-1)*(tbar-theta), math.Sqrt(float64(n-1) / float64(n) * s)
}
```

The factor comes from the mean. Leaving out $x_i$ gives $\bar x_{(i)} = (N\bar x - x_i)/(N - 1)$. That lies $(x_i - \bar x)/(N - 1)$ from $\bar x$, on the other side from $x_i$. So the jackknife means are the readings, reflected through their mean and shrunk by $N - 1$. Put into @eq:mce-jack-error, they give $\sigma_\mathrm{J} = s/\sqrt{N}$ exactly (@exr:mce-jack-mean). For the 15 periods of the long pendulum both are 0.013656 s. Unlike the bootstrap, the jackknife has no random error and no factor $\sqrt{(N - 1)/N}$.

@fig:mce-jack-values shows the reflection. The readings spread over 0.18 s, from 1.92 s to 2.10 s. Their jackknife means spread over 0.0128 s, from 2.0186 s to 2.0314 s, 1/14 of the spread of the readings.

::: figure fig:mce-jack-values {fig=f6-06-jack-values width=1}
The 15 periods of the long pendulum (top scale) and their 15 jackknife means (bottom scale). Each line joins a reading to the mean of the other 14. The bottom scale is 14 times finer than the top one, and both are centred on the mean 2.024 s. All the lines then cross at one point, since each jackknife mean is its reading reflected through the mean and shrunk by 14. The longest period, 2.10 s, gives the smallest mean, 2.0186 s.
:::

## Correcting the bias

A statistic is biased when its mean over many samples differs from the quantity it estimates. For many statistics the bias falls as $1/N$, so the mean of $\theta$ is $\Theta + a/N$ plus terms in $1/N^2$. A jackknife value comes from $N - 1$ readings, so its bias is $a/(N - 1)$. The difference of the two biases is $a/(N(N - 1))$, and $N - 1$ times it is the bias $a/N$ of $\theta$. Quenouille's estimate of the bias, and the estimate corrected for it, are
$$ b_\mathrm{J} = (N - 1)\left( \bar\theta_{(\cdot)} - \theta \right), \qquad \theta_\mathrm{J} = \theta - b_\mathrm{J} . $$ {#eq:mce-jack-bias}
The correction removes the term in $1/N$ and leaves a bias of order $1/N^2$.

The test is the variance with $1/N$, $v = \frac1N \sum_i (x_i - \bar x)^2$. Its mean is $(N - 1)\sigma^2/N$, so its bias is $-\sigma^2/N$. For the 15 periods $v = 0.0026107$ s$^2$. The jackknife gives $b_\mathrm{J} = -0.0001865$ s$^2$ and $\theta_\mathrm{J} = 0.0027971$ s$^2$. That is $s^2$, the variance with $N - 1$, to every digit, and it is $s^2$ for every sample (@exr:mce-jack-var). The jackknife finds the textbook correction without being told it.

A pendulum of length $L$ gives the acceleration of gravity as $g = 4\pi^2 L/T^2$. With $L = 1.00$ m and the mean period 2.0240 s, $g = 9.637$ m/s$^2$. The curve $1/T^2$ bends upward, so $g$ from a mean period is biased upward. The second order of propagation gives the bias $3g\,\sigma_{\bar T}^2/\bar T^2$, with $\sigma_{\bar T} = s/\sqrt{N} = 0.0137$ s, and that is 0.00132 m/s$^2$ (@exr:mce-g-bias). The jackknife gives $b_\mathrm{J} = 0.00132$ m/s$^2$ too, and the error $\sigma_\mathrm{J} = 0.130$ m/s$^2$. Propagation gives the error $2g\,\sigma_{\bar T}/\bar T = 0.130$ m/s$^2$, the same to three digits. So the pendulum gives $g = 9.64 \pm 0.13$ m/s$^2$, 1.3 errors below 9.81 m/s$^2$.

The bias is 1 percent of the error, and correcting it changes nothing that matters. That is the common case for a smooth function of means: the bias falls as $1/N$ and the error as $1/\sqrt N$. The jackknife earns its place by saying so with numbers. It also corrects the bias where the bias does matter, as for $v$ with few readings, or for a function of means with large errors.

## A function of two samples

The ratio of the two mean periods depends on two samples measured apart. The jackknife leaves out each period of the long pendulum in turn, with the short one whole. Then it does the same for the short one. The two biases add, and the two errors add in quadrature:

```go file=examples/F6/mcerr/jackknife.go region=jackpairs
// JackPairs is Jackknife for a statistic of two samples x and y measured apart. It leaves out each point of x with
// y whole, then each point of y with x whole. The two biases add, and the two errors add in quadrature.
func JackPairs(x, y []float64, stat func(x, y []float64) float64) (est, err float64) {
    theta := stat(x, y)
    _, ex, sx := Jackknife(x, func(a []float64) float64 { return stat(a, y) })
    _, ey, sy := Jackknife(y, func(b []float64) float64 { return stat(x, b) })
    return theta + (ex - theta) + (ey - theta), math.Hypot(sx, sy)
}
```

::: example ex:mce-jack-ratio (The jackknife error of a ratio)
The long pendulum gives the 15 periods `Long` and the short one the 15 periods `Short` of @sec:mce-bootstrap. Find the ratio of the mean periods, its bias and its error by the jackknife, and compare them with propagation and with the bootstrap.

*Estimate.* The two means have the relative errors $0.0137/2.0240 = 0.68$ percent and $0.0105/0.9967 = 1.05$ percent. In quadrature they give 1.25 percent, so the error of a ratio near 2.03 should be about 0.025. The bias of $1/\bar y$ is of second order, about $\bar x/\bar y$ times the squared relative error of $\bar y$, $2.03 \times 0.0105^2 = 0.0002$.

*Solve.* `JackPairs(Long, Short, Ratio)` computes 30 ratios. The 15 values that leave out a long period run from 2.0253 to 2.0382. The 15 that leave out a short period run from 2.0197 to 2.0415. With @eq:mce-jack-error the first set gives the error 0.0137 and the second 0.0213. Added in quadrature they give 0.0253. The ratio is linear in the long mean, so the first set has no bias. The second gives the bias 0.00022 by @eq:mce-jack-bias. So the ratio is $2.0308 \pm 0.0253$, or 2.0305 after the correction of the bias.

*Check.* Propagation gave 0.02532 in @sec:mce-bootstrap, and the jackknife gives 0.02531. The bootstrap gave 0.0247. By @exr:mce-boot-factor it should give $\sqrt{14/15}$ of the propagated error, 0.0245, and the gap lies within its random error. The bias 0.00022 agrees with the estimate, and it is less than a hundredth of the error.
:::

For a smooth function of means, the jackknife and propagation agree to first order. The jackknife error is the bootstrap error of the linear part of the statistic [@efron1982]. The jackknife needs no derivative and no random numbers, and only $N$ evaluations of the statistic. It costs less than the bootstrap when each evaluation is a long computation. Young's notes for physicists use it in this way, for functions of means and their bias [@young2015]. Its weakness is the other side of its strength. It sees the statistic only through small changes, one reading at a time, so it needs a statistic that changes smoothly. @sec:mce-failures shows what happens when it does not.

::: check chk:mce-jackknife
1. How many jackknife values does a sample of 40 readings have, and how many readings does each use?
2. The jackknife values of a statistic of 10 readings have the standard deviation 0.03, computed with $1/N$. What is the jackknife error?
3. A statistic of 20 readings is 5.00, and the mean of its jackknife values is 5.01. Estimate its bias, and give the corrected value.
:::

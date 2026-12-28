---
title: Intervals from the likelihood
---

The fit puts the peak at 124.64 GeV. How far from that could the true mass be? And the Z peak sits 0.7 GeV below the mass of the Z. Is that a sign of trouble, or the scatter of 47 events?

## The width of the top

Near its top $\ln L$ looks like a parabola, so expand it about $\hat\theta$ to second order. The first derivative is zero there, so
$$ \ln L(\theta) \approx \ln L(\hat\theta) + \frac{1}{2} \frac{\mathrm{d}^2 \ln L}{\mathrm{d}\theta^2} (\theta - \hat\theta)^2 . $$
The log of a Gaussian of standard deviation $\hat\sigma$ is $-(\theta - \hat\theta)^2/2\hat\sigma^2$ plus a constant. The two match when
$$ \frac{1}{\hat\sigma^2} = -\frac{\mathrm{d}^2 \ln L}{\mathrm{d}\theta^2} \bigg|_{\hat\theta} . $$ {#eq:lik-curvature}
A sharp top gives a small $\hat\sigma$, and a flat top a large one. The rule returns results you know from F2:

| Case | $-\mathrm{d}^2\ln L/\mathrm{d}\theta^2$ at the top | $\hat\sigma$ | Value |
| --- | --- | --- | --- |
| 12 masses, each with $\sigma = 2$ GeV | $n/\sigma^2$ | $\sigma/\sqrt{n}$ | 0.58 GeV |
| a count of 12 | $k/\mu^2 = 1/k$ | $\sqrt{k}$ | 3.46 |
| 20 decay times | $n/\hat\tau^2$ | $\hat\tau/\sqrt{n}$ | 0.50 μs |
| the Z peak of @sec:lik-maximum | $-S'(\hat M) = 7.148$ GeV⁻² | $1/\sqrt{7.148}$ | 0.37 GeV |

The first row is the uncertainty of a mean, $\sigma/\sqrt{n}$, and the second is the rule $u = \sqrt{N}$ for a count. The likelihood gives both from one rule.

## The fall by one half

Put $\theta - \hat\theta = \pm\hat\sigma$ into the parabola, and it has fallen by exactly $1/2$. That suggests a rule that works without the parabola. Take as the interval all values of $\theta$ where $\ln L$ lies within $1/2$ of its top:
$$ \ln L(\theta) \ge \ln L(\hat\theta) - \tfrac{1}{2} . $$ {#eq:lik-half}
This set is the **likelihood interval**. Where $\ln L$ is a parabola it is $\hat\theta \pm \hat\sigma$; elsewhere it is not symmetric about $\hat\theta$.

::: example ex:lik-count-interval (The interval of 12 counts)
A bin holds 12 counts. Find the likelihood interval of its mean $\mu$.

*Estimate.* The curvature gives $\hat\sigma = \sqrt{12} = 3.46$, so the interval should be near 8.5 to 15.5.

*Solve.* With @eq:lik-half, the ends solve $12\ln\mu - \mu = 12\ln 12 - 12 - \tfrac{1}{2}$. A search on each side of 12 finds $\mu = 8.86$ and $\mu = 15.81$. So $\mu = 12^{+3.81}_{-3.14}$.

*Check.* At 8.86, $12\ln(8.86/12) + 3.14 = -3.64 + 3.14 = -0.50$. The interval is longer above 12 than below, because the Poisson $\ln L$ falls more slowly toward large $\mu$.
:::

The search is the function `Interval`. It walks out from the top until $\ln L$ has fallen by more than $1/2$, then halves the last step until the end is found:

```go file=examples/F6/likelihood/likelihood.go region=interval
// Interval returns the values on each side of top, the maximum of the
// log-likelihood l, where l has fallen by 1/2. It walks out from top in
// steps of step and then halves the last step 50 times. If l has not
// fallen by 1/2 at the limit lo or hi of the parameter, it returns the limit.
func Interval(l func(float64) float64, top, step, lo, hi float64) (a, b float64) {
    cut := l(top) - 0.5
    edge := func(dir, limit float64) float64 {
        in := top
        for in != limit {
            out := in + dir*step
            if (out-limit)*dir > 0 {
                out = limit
            }
            if l(out) < cut {
                for i := 0; i < 50; i++ {
                    mid := (in + out) / 2
                    if l(mid) >= cut {
                        in = mid
                    } else {
                        out = mid
                    }
                }
                return (in + out) / 2
            }
            in = out
        }
        return limit
    }
    return edge(-1, lo), edge(1, hi)
}
```

The 20 decay times of @ex:lik-muon give $\hat\tau = 2.25$ μs and the interval from 1.81 to 2.84 μs. It reaches 0.59 μs above the estimate and 0.44 μs below, against $\pm 0.50$ from the curvature. @fig:lik-curve draws the curve and its interval, and in the moving figure sliders set the number of times and the sample. With one time, the interval runs from 1.32 to 10.31 μs. With 200 its length is only 0.31 μs, and it looks symmetric.

::: figure fig:lik-curve {fig=f6-02-lik-curve width=1 interactive=lik-curve}
The fall of $\ln L$ for the lifetime, with the likelihood interval shaded and the true lifetime, 2.197 μs, dashed. (a) The 20 times of @ex:lik-muon: $\hat\tau = 2.25$ μs, and the interval from 1.81 to 2.84 μs holds the true value. (b) The first five of those times: $\hat\tau = 3.43$ μs, and the interval from 2.26 to 5.56 μs misses it.
:::

The peak of the CMS events has an interval too: the curve of @fig:lik-unbinned has fallen by $1/2$ at 123.31 and at 126.05 GeV. So $\hat M = 124.64^{+1.41}_{-1.33}$ GeV.

## Why one half

Why should this interval mean anything? Suppose $\hat\theta$ scatters about the true $\theta$ as a Gaussian of standard deviation $\hat\sigma$. Then $\hat\theta \pm \hat\sigma$ holds the true value in 68.3 percent of experiments, by @sec:dis-gaussian. The fall by $1/2$ is the same statement in the language of $\ln L$, and a fall by 2 gives $\pm 2\hat\sigma$ and 95.4 percent.

The fall works even where the parabola does not. Renaming the parameter does not change the values of $L$, as @sec:lik-function showed. So if $\ln L$ is a parabola in some other parameter, the fall by $1/2$ finds the same interval there. Take the decay rate $\lambda = 1/\tau$. Its interval is $1/2.84$ to $1/1.81$, or 0.352 to 0.551 μs⁻¹, with no new work. The curvature rule gives a different interval in $\lambda$ than in $\tau$, and the two cannot both be right (@exr:lik-rate-interval).

How narrow can an interval be? Average the curvature of @eq:lik-curvature over many data sets drawn at the true $\theta$. That mean is the Fisher information $I(\theta)$. The Cramér-Rao bound says that no unbiased estimate has a variance below $1/I(\theta)$. For $n$ decay times $I = n/\tau^2$, so the bound is $\tau^2/n$. The mean time reaches it, as the toys of @sec:lik-maximum found. An estimate from the median scatters more (@exr:lik-cramer-rao). For many events the maximum-likelihood estimate comes close to the bound, which is why physicists use it. math3:P2 derives the bound.

## Is the Z where it should be?

::: example ex:lik-z-gap (The Z peak with the resolution in the model)
The 47 events from 80 to 100 GeV gave $\hat M = 90.48$ GeV with a bare Breit-Wigner line. The mass of the Z is 91.1876 GeV [@navas2024]. Is a gap of 0.7 GeV surprising once the resolution of the detector is in the model?

*Estimate.* The curvature gave $\hat\sigma = 0.37$ GeV, so the gap is about two standard deviations. The resolution of about 1.5 GeV from @sec:prb-transform widens each event, so the interval should grow and the gap shrink.

*Solve.* A measured mass is the true mass plus a Gaussian error of standard deviation $\sigma_\mathrm{det}$. Its density is the Breit-Wigner averaged over that error. The type `Voigt` of the package computes the average by Simpson's rule over six standard deviations on each side. It then divides by the area from 80 to 100 GeV. The table gives the fit for four resolutions; the last column is the fall of $\ln L$ from its top to 91.1876 GeV.

| $\sigma_\mathrm{det}$ (GeV) | $\hat M$ (GeV) | Likelihood interval (GeV) | Fall at 91.1876 GeV |
| --- | --- | --- | --- |
| 0 | 90.48 | 90.12 to 90.88 | 1.50 |
| 0.9 | 90.62 | 90.23 to 91.01 | 1.04 |
| 1.5 | 90.63 | 90.16 to 91.10 | 0.70 |
| 2.1 | 90.75 | 90.24 to 91.26 | 0.36 |

With $\sigma_\mathrm{det} = 1.5$ GeV the interval misses the Z mass by 0.09 GeV. Where $\ln L$ is a parabola, a fall of $\Delta$ means a distance of $z = \sqrt{2\Delta}$ standard deviations. A fall of 0.70 gives $z = \sqrt{1.40} = 1.18$.

*Check.* A Gaussian lands 1.18 standard deviations or more from its mean, on either side, with the probability 0.24. So about one set of 47 events in four would show a gap this large. Without the resolution, the fall of 1.50 gives $z = 1.73$ and the probability 0.08.
:::

So the gap is not surprising, once the model knows what the detector does. The resolution acts twice. It moves the estimate up by 0.15 GeV, and it widens the interval from 0.76 to 0.94 GeV. Over the range of resolutions that Chapter 1 allowed, $z$ runs from 1.44 to 0.85. Some gap remains, and one known cause is missing from the model. A lepton that radiates a photon loses energy, which gives the peak a tail on its low side. @fig:lik-interval draws the curves.

::: figure fig:lik-interval {fig=f6-02-interval width=1}
Likelihood intervals from the fall of $\ln L$ by $1/2$, at the thin horizontal line. (a) A count of 12: the Poisson $\ln L$ (accent) gives 8.86 to 15.81, and the parabola of the same curvature (dashed) gives $12 \pm 3.46$. (b) The 47 events of the Z peak: a bare Breit-Wigner line (dashed) and the same line smeared by a resolution of 1.5 GeV (accent). At the mass of the Z, 91.19 GeV (dotted), they have fallen by 1.50 and by 0.70.
:::

## Where it fails

A count of zero gives $\ln L = -\mu$, with its top at the edge, $\mu = 0$, where the slope is not zero. The fall by $1/2$ gives the interval from 0 to 0.5, which is too short, as @sec:lik-toys shows. The rule assumed a top with zero slope, and any top at the edge of the allowed range breaks it.

With two parameters, the interval of one must let the other take its best value. The curve of @fig:lik-unbinned does this, since it finds the best $s$ at every $M$. Fixing $s$ at 0.253 instead would give a sharper top and too short an interval. Chapter 8 calls the curve of best values the profile likelihood.

A curve with two tops of nearly the same height gives a set in two pieces. Then the interval says little, and a plot of $\ln L$ on a grid tells more than any one number.

The meaning of 68.3 percent rests on a Gaussian scatter of $\hat\theta$. For 28 events, or for a count near 1, that is a hope, which the next section checks.

::: check chk:lik-intervals
1. A log-likelihood is $\ln L(\theta) = -2(\theta - 5)^2$. What are $\hat\sigma$ and the likelihood interval?
2. A bin holds 100 counts, and the likelihood interval is 90.33 to 110.34. Why is it more nearly symmetric than the interval of 12 counts?
3. The Z fit with $\sigma_\mathrm{det} = 2.1$ GeV has fallen by 0.36 at 91.19 GeV. How many standard deviations is that?
:::

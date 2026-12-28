---
title: The likelihood function
---

A counter records 12 events in one run, and the mean rate of the source is unknown. Which mean would have made 12 the most likely result?

## A formula read backwards

The Poisson distribution of @eq:dis-poisson gives the probability of $k$ counts when the mean is $\mu$:
$$ P(k \mid \mu) = \frac{\mu^k e^{-\mu}}{k!} . $$
So far we have read it one way: the mean is fixed, and the count varies from run to run. Panel (a) of @fig:lik-poisson-12 shows it so for $\mu = 12$. Its bars give the probabilities of $k = 0, 1, 2$ and so on, and they add up to 1.

After the run the situation is the other way round, because the count is known and the mean is what we want. So fix $k = 12$ and let $\mu$ vary, and the same formula becomes a function of $\mu$, drawn in panel (b). It is small for a mean of 6 and for a mean of 20, since neither would often give 12. It is largest at $\mu = 12$, where it is 0.114.

::: figure fig:lik-poisson-12 {fig=f6-02-poisson-12 width=1}
One formula read two ways. (a) $P(k \mid 12)$ as a function of the count $k$: a distribution, whose bars add up to 1. (b) $P(12 \mid \mu)$ as a function of the mean $\mu$: the likelihood of the mean after 12 counts. It is largest at $\mu = 12$, where it is 0.114, and it falls more slowly to the right.
:::

This is the whole idea: read the probability of the data as a function of the unknown parameter $\theta$, with the data held fixed. That function is the **likelihood function**:
$$ L(\theta) = P(\text{data} \mid \theta) . $$ {#eq:lik-def}
For the counter, $\theta$ is $\mu$ and the data are the one count. Values of $\theta$ with a large $L$ would often give the data we saw. Values with a small $L$ would seldom give them.

The table puts numbers on panel (b):

| $\mu$ | 6 | 8 | 10 | 12 | 14 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $L(\mu) = P(12 \mid \mu)$ | 0.011 | 0.048 | 0.095 | 0.114 | 0.098 | 0.066 | 0.018 |

A mean of 8 gives the data the probability 0.048, against 0.114 at $\mu = 12$. So 12 counts are 2.4 times more probable under $\mu = 12$ than under $\mu = 8$. This is how the likelihood compares values of the parameter: by ratios.

## Many events: a product

Most data sets hold many values, not one count. Take independent values $x_1$ to $x_n$, each with the density $f(x \mid \theta)$. By the product rule of @sec:prb-rules, the probability of the whole set is the product of the single ones. For a continuous $x$ each factor is a density:
$$ L(\theta) = \prod_{i=1}^{n} f(x_i \mid \theta) . $$ {#eq:lik-product}
The factors $\mathrm{d}x_i$ that would turn densities into probabilities do not depend on $\theta$, so they are left out.

A muon at rest decays after a random time $t$. The times follow the exponential density $f(t \mid \tau) = e^{-t/\tau}/\tau$, where $\tau$ is the mean lifetime. Suppose three muons decay after 3.11, 3.79 and 0.79 μs. Panel (a) of @fig:lik-three-times shows the likelihood of each time separately, and each curve is largest where $\tau$ equals its own time. The early decay at 0.79 μs favours short lifetimes, and the other two favour long ones.

::: figure fig:lik-three-times {fig=f6-02-three-times width=1}
The likelihood of a lifetime $\tau$ from three decay times, 3.11, 3.79 and 0.79 μs. (a) The density $f(t_i \mid \tau) = e^{-t_i/\tau}/\tau$ of each time as a function of $\tau$; each is largest at $\tau = t_i$. (b) The product of the three, largest at their mean, 2.56 μs.
:::

Panel (b) multiplies the three curves, and the product is largest at 2.56 μs, the mean of the three times. Each event pulls on the answer, and the product weighs the pulls against each other. Its top is only 0.0030 μs⁻³, but the height has no meaning of its own. What matters is how $L$ changes from one $\tau$ to another.

## Why the logarithm

A product of many small numbers soon becomes tiny. For 20 decay times like these, $L$ at its top is about $2 \times 10^{-16}$ μs⁻²⁰, and a thousand times would give about $10^{-780}$. That is far below the smallest normal `float64`, about $2 \times 10^{-308}$, so the computer stores 0 (@sec:flt-floats). Every value of $\tau$ then looks the same.

The cure is to take the logarithm. A product becomes a sum:
$$ \ln L(\theta) = \sum_{i=1}^{n} \ln f(x_i \mid \theta) . $$ {#eq:lik-log}
For a thousand decay times $\ln L$ is about $-1800$, an ordinary number. The logarithm rises whenever its argument rises, so $\ln L$ is largest at the same $\theta$ as $L$ and nothing is lost. A sum is also easier to differentiate than a product, as the next section shows.

For the lifetime, each term is $\ln f(t_i \mid \tau) = -\ln\tau - t_i/\tau$. The package adds these terms:

```go file=examples/F6/likelihood/likelihood.go region=expo
// LogExp returns ln L(tau) for decay times t, each with the density
// exp(-t/tau)/tau. A sum of logs does not underflow as a product would.
func LogExp(t []float64, tau float64) float64 {
    s := 0.0
    for _, x := range t {
        s += -math.Log(tau) - x/tau
    }
    return s
}

// Lifetime returns the tau that makes LogExp largest: the mean time.
func Lifetime(t []float64) float64 {
    s := 0.0
    for _, x := range t {
        s += x
    }
    return s / float64(len(t))
}
```

`LogExp` is @eq:lik-log for this density. `Lifetime` gives the value of $\tau$ where it is largest; the next section derives it.

## A likelihood is not a probability of the parameter

Panel (b) of @fig:lik-poisson-12 looks like a density of $\mu$, and its area is even exactly 1, since $\int_0^\infty \mu^{12} e^{-\mu}\,\mathrm{d}\mu = 12!$. Is $L(\mu)$ then the probability distribution of the mean? It is not, and a change of variable shows why.

Describe the same source instead by $\tau = 1/\mu$, the mean time between counts, in units of the run. The data have not changed, so the likelihood at $\tau$ is that at $\mu = 1/\tau$. Its top is at $\tau = 1/12$, as it should be. But its area over $\tau$ is $1/132$, not 1. A true density of $\mu$ would gain the factor $|\mathrm{d}\mu/\mathrm{d}\tau| = 1/\tau^2$ when the variable changes, and that factor would keep its area at 1. The likelihood gains no factor, because it is a probability of the data, and the data stay the same. @exr:lik-reparam works through the two areas.

So $L(\theta)$ is not $P(\theta \mid \text{data})$: its area means nothing, and only ratios of its values do. To speak of the probability of a value of the parameter, you need a prior and Bayes' theorem of @sec:prb-rules. Chapter 4 takes that road.

## The mass of the peak, a first try

Now the question of the chapter. The window from 121 to 130 GeV holds 12 events, with masses from 121.56 to 129.91 GeV. As a first model, suppose that each event is the new particle, so that its measured mass is Gaussian about the true mass $M$. The spread is the resolution of the detector, which Chapter 1 found near 1.6 percent of the mass at the Z peak. If it grows in proportion to the mass, it is 2.0 GeV at 125 GeV. So take
$$ f(m_i \mid M) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left[ -\frac{(m_i - M)^2}{2\sigma^2} \right] , \qquad \sigma = 2 \text{ GeV} , $$
the Gaussian of @eq:dis-gaussian with the mean $M$.

Panel (a) of @fig:lik-mass draws one factor for each event as a function of $M$. Panel (b) shows the sum of their logarithms minus its largest value, which is a parabola with its top at 125.22 GeV. That is the mean of the 12 masses, and @sec:lik-least-squares shows why. One GeV from the top the curve has fallen by 1.5, and two GeV away by 6.

::: figure fig:lik-mass {fig=f6-02-mass-likelihood width=1}
The likelihood of the mass $M$ of the peak from the 12 events of the window. (a) The Gaussian factor of each event, $f(m_i \mid M)$ with $\sigma = 2$ GeV; the short lines mark the 12 masses. (b) $\ln L(M)$ minus its largest value: a parabola with its top at the mean mass, 125.22 GeV.
:::

## Where it fails

The model of the mass is too simple. Chapter 1 estimated that about 4.2 of the 12 events are background, spread evenly over the window and carrying no information on $M$. Here they still pull $M$ toward the middle of the window, 125.5 GeV. The window also cuts off the Gaussian of each event at its edges, which the model ignores.

The likelihood is only as good as the model in it. Here the cure is a better model: a peak plus a flat background, fitted to the events over a wider range. Later in this chapter that model replaces the window.

::: check chk:lik-function
1. A run gives 0 counts. Write $L(\mu)$. Where is its largest value?
2. Two independent events have the densities 0.2 and 0.5 at some value of $\theta$. What are $L(\theta)$ and $\ln L(\theta)$ there?
3. Why may a factor that does not depend on $\theta$ be left out of $L(\theta)$?
:::

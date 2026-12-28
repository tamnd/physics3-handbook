---
title: Counts on a background
---

A window of 9 GeV around 125 GeV holds 12 events. Without a new particle, the smooth background would put about 4 events there. How often would the background by itself give 12 or more?

## The Poisson distribution again

You met the Poisson distribution in @sec:dis-poisson. A count with the mean $\mu$ has the probabilities $P(k) = \mu^k e^{-\mu}/k!$ of @eq:dis-poisson, with the variance equal to the mean (@eq:dis-poisson-variance). A single count $N$ has the standard uncertainty $\sqrt{N}$ (@eq:dis-sqrt-n), and a background is subtracted as in @eq:dis-net-rate. This section takes those results as known. It adds three things: where the distribution comes from, how counts add, and how likely a large count is.

## The limit of many trials

The LHC collided protons about $10^{15}$ times in the years of these data. Each collision had a chance of order $10^{-13}$ to give one of the events in the files. So the count of events is binomial, with an enormous $n$ and a tiny $\varepsilon$. Their product, the mean $\mu = n\varepsilon$, is a modest number.

Follow @eq:prb-binomial as $n$ grows with $\mu$ fixed. Three steps do it. First, for $k$ much smaller than $n$, the ratio $n!/(n-k)! = n(n-1)\cdots(n-k+1)$ is close to $n^k$. So the binomial coefficient is close to $n^k/k!$, and $n^k \varepsilon^k = \mu^k$. Second, $(1 - \varepsilon)^{n-k}$ is close to $(1 - \varepsilon)^n$, since $k$ factors near 1 change little. Third, $(1 - \mu/n)^n$ tends to $e^{-\mu}$, by the same step $\ln(1 - x) \approx -x$ that gave the rule of three. Together,
$$ \binom{n}{k} \varepsilon^k (1 - \varepsilon)^{n-k} \;\to\; \frac{\mu^k e^{-\mu}}{k!} \quad \text{as } n \to \infty \text{ with } n\varepsilon = \mu . $$ {#eq:prb-poisson-limit}
The right side is @eq:dis-poisson. The Poisson distribution is the binomial of many trials, each of which seldom succeeds. The binomial variance $n\varepsilon(1 - \varepsilon)$ becomes $\mu$, because $1 - \varepsilon$ is close to 1.

::: figure fig:prb-poisson-limit {fig=f6-01-poisson-limit width=1}
The binomial distribution, as bars, and the Poisson distribution with the same mean 2, as dots. (a) $n = 1000$, $\varepsilon = 0.002$: the two agree within 0.0003. (b) $n = 10$, $\varepsilon = 0.2$: the binomial is narrower, and the two differ by up to 0.03.
:::

@fig:prb-poisson-limit shows how good the limit is. With 1000 trials the bars and the dots agree to the width of a line. With 10 trials of probability 0.2 they do not. There the binomial cannot pass 10, and its variance is $2 \times 0.8 = 1.6$, not 2. The rule of thumb: use the Poisson distribution when $\varepsilon$ is small, whatever the size of $n$.

## Counts add

The 12 events of the window come from three final states: four muons, four electrons, and two electrons with two muons. Each was recorded in 2011 and in 2012. @fig:prb-channels shows the six counts. Each is a Poisson count of its own. What is the distribution of their sum?

::: figure fig:prb-channels {fig=f6-01-channels width=1}
The 12 events from 121 to 130 GeV by final state and year. Four muons: 0 in 2011 and 3 in 2012. Four electrons: 1 and 2. Two electrons and two muons: 0 and 6. Counted in the CMS open data.
:::

Take two independent counts with the means $\mu_1$ and $\mu_2$. Their sum is $k$ when the first is $j$ and the second is $k - j$, for any $j$ from 0 to $k$. The product rule gives each case, and the sum rule adds them:
$$ \sum_{j=0}^{k} \frac{\mu_1^j e^{-\mu_1}}{j!}\,\frac{\mu_2^{k-j} e^{-\mu_2}}{(k-j)!} = \frac{(\mu_1 + \mu_2)^k e^{-(\mu_1 + \mu_2)}}{k!} . $$ {#eq:prb-poisson-sum}
To see the right side, take out $e^{-(\mu_1 + \mu_2)}/k!$. What is left is $\sum_j \binom{k}{j} \mu_1^j \mu_2^{k-j}$, which is $(\mu_1 + \mu_2)^k$ by the binomial theorem. So the sum of independent Poisson counts is a Poisson count, and the means add. The six counts of @fig:prb-channels may be pooled into one count of 12, whose mean is the sum of the six means.

The same rule splits a mean by its source. Events in the window come from the background and, perhaps, from a signal. If the two are independent, the count is Poisson with the mean
$$ \mu = s + b , $$ {#eq:prb-mean-count}
where $s$ is the expected signal and $b$ the expected background. The question of the chapter is now sharp. Is 12 events a likely count when $s = 0$?

## The background from sidebands

To answer we need $b$. Near 125 GeV the main background is the direct production of two Z bosons, and its spectrum is smooth. Physicists estimate it from the data on either side of the window, in regions called sidebands. A sideband should hold no signal and lie close enough for the background to be the same.

@fig:prb-sidebands shows the choice of this chapter. The window runs from 121 to 130 GeV, so $w = 9$ GeV. The sidebands run from 103 to 118 GeV and from 133 to 148 GeV, so $w_\mathrm{sb} = 30$ GeV. They hold 3 and 11 events, $N_\mathrm{sb} = 14$ in all. If the background has the same density per GeV in the window as in the sidebands, the **sideband estimate** of the background in the window is
$$ b = N_\mathrm{sb}\,\frac{w}{w_\mathrm{sb}} , \qquad u(b) = \sqrt{N_\mathrm{sb}}\,\frac{w}{w_\mathrm{sb}} . $$ {#eq:prb-sideband}
The uncertainty is that of a scaled count, as in @sec:dis-poisson: $\sqrt{N_\mathrm{sb}}$ times the scale factor. Here $b = 14 \times 9/30 = 4.2$ and $u(b) = \sqrt{14} \times 0.3 = 1.12$. In a bin of 3 GeV the background is 1.4 events.

::: figure fig:prb-sidebands {fig=f6-01-sidebands width=1}
The masses of four leptons from 97 to 154 GeV in bins of 3 GeV. The window from 121 to 130 GeV and the sidebands from 103 to 118 GeV and from 133 to 148 GeV are shaded. The sidebands hold 3 and 11 events, 14 in 30 GeV. The dashed line is the flat background of that density, 1.4 events per bin, or 4.2 in the window, which holds 12.
:::

The two sidebands do not agree well: 3 events on the left and 11 on the right. This hints that the background rises with the mass. That is why the sidebands sit at equal distances from the window. Their centres, 110.5 and 140.5 GeV, average to 125.5 GeV, the centre of the window. For a background that rises in a straight line, the estimate is then still right.

## How often chance does it

Now the question can be answered. If $s = 0$, the count in the window is Poisson with the mean $b$. The probability of a count of $N$ or more is the **tail probability**
$$ P(k \ge N \mid b) = \sum_{k=N}^{\infty} \frac{b^k e^{-b}}{k!} = 1 - \sum_{k=0}^{N-1} \frac{b^k e^{-b}}{k!} . $$ {#eq:prb-tail}
We ask for $N$ or more, not for exactly $N$. Any single count is unlikely, even the most probable one. What would surprise us is a count this large or larger.

::: example ex:prb-tail (Twelve events on a background of 4.2)
The window holds $N = 12$ events, and the sidebands give $b = 4.2$. How often would the background by itself give 12 or more?

*Estimate.* The excess is $12 - 4.2 = 7.8$ events. The background scatters by $\sqrt{4.2} = 2.05$, so the excess is about 3.8 of its standard deviations. That suggests a chance near one in ten thousand. The Poisson distribution has a longer tail on the right than the Gaussian, so expect somewhat more.

*Solve.* By @eq:prb-tail, $P(k \ge 12 \mid 4.2) = 0.00137$. The largest term is $P(12) = 0.00094$, and the terms fall by the factor $4.2/(k+1)$ from one to the next. The background by itself gives 12 or more about once in 730 repeats of the experiment.

*Check.* The function `Tail` of the package gives 0.0013739. A test draws 400 000 counts of mean 4.2 and finds 12 or more in the fraction that @eq:prb-tail predicts, within its scatter.
:::

The package adds the terms from $N$ upward, each found from the last:

```go file=examples/F6/counts/counts.go region=poisson
// Poisson returns the probability of k counts when the mean is mu.
func Poisson(k int, mu float64) float64 {
    if k < 0 {
        return 0
    }
    if mu == 0 {
        return b2f(k == 0)
    }
    return math.Exp(float64(k)*math.Log(mu) - mu - lgamma(k+1))
}

// Tail returns the probability of k or more counts when the mean is mu.
// It adds the terms from k upward, so a small tail keeps its digits.
func Tail(k int, mu float64) float64 {
    if k <= 0 {
        return 1
    }
    sum, term := 0.0, Poisson(k, mu)
    for j := k; term > 1e-17*sum || j < int(mu)+1; j++ {
        sum += term
        term *= mu / float64(j+1)
    }
    return sum
}
```

Why not take 1 minus the sum below $N$, which has fewer terms? For a small tail the two numbers subtracted are close to 1 and to each other. Their difference keeps few of their digits, as @sec:flt-cancellation showed. A tail of $10^{-20}$ would come out as 0. The sum from $N$ upward keeps the digits.

The test runs the method on simulated counts first. Counts are drawn with a known mean, and their mean, their variance and their tail are compared with the formulas:

```go file=examples/F6/counts/counts_test.go region=draws
// Simulated counts of a known mean: their mean, their variance and the
// fraction of 12 or more agree with the formulas.
func TestTailToys(t *testing.T) {
    const mu, toys = 4.2, 400000
    r := rand.New(rand.NewPCG(3, 0))
    var s, s2, big float64
    for range toys {
        k := float64(Draw(mu, r))
        s, s2 = s+k, s2+k*k
        if k >= 12 {
            big++
        }
    }
    mean := s / toys
    p := Tail(12, mu)
    near(t, "mean", mean, mu, 3*math.Sqrt(mu/toys))
    near(t, "variance", s2/toys-mean*mean, mu, 0.03)
    near(t, "fraction of 12 or more", big/toys, p, 3*math.Sqrt(p/toys))
}
```

::: figure fig:prb-tail {fig=f6-01-tail width=1 interactive=prb-poisson-tail}
The Poisson probabilities $P(k \mid 4.2)$ for $k$ from 0 to 15, on a logarithmic axis. The bars from 12 on, in the accent, add up to 0.00137, the probability of 12 or more counts when 4.2 are expected. The dashed line marks the mean 4.2.
:::

@fig:prb-tail shows the distribution on a logarithmic axis, where the tail can be seen. In the moving figure you choose $b$ and the observed count, and it gives the tail as a number and as one time in so many.

## How much the background matters

The answer depends on $b$, and $b$ is uncertain by 1.12. @fig:prb-tail-vs-b plots the tail against $b$. Over $b = 4.2 \pm 1.12$ the tail runs from 0.00009 to 0.0087, a factor of nearly a hundred. The count of 12 is exact, but the background it is compared with is not.

::: figure fig:prb-tail-vs-b {fig=f6-01-tail-vs-b width=1}
The probability of 12 or more counts, $P(k \ge 12 \mid b)$, against the expected background $b$ from 2 to 6.5, on a logarithmic axis. The dot is the sideband estimate $b = 4.2$, and the band spans its standard uncertainty 1.12. The hollow dots are the estimates from narrower sidebands, $b = 2.25$, and from wider ones, $b = 4.5$.
:::

The choice of sidebands moves $b$ as well. Narrow sidebands, from 112 to 118 GeV and from 133 to 139 GeV, hold 3 events in 12 GeV, so $b = 2.25$ and the tail is $4.5 \times 10^{-6}$. Wide ones, from 100 to 118 GeV and from 133 to 151 GeV, hold 18 events in 36 GeV, so $b = 4.5$ and the tail is 0.0024. Both choices look reasonable. Their answers differ by a factor of 500. A fair analysis fixes the sidebands before it looks at the window, and @exr:prb-sideband-choice asks you to argue for one choice.

Return to the bin of the opening. It holds 7 events, and a flat background gives 1.4 per bin. The tail is $P(k \ge 7 \mid 1.4) = 0.00062$, about one in 1600. That answers the first question of the prediction. But @fig:prb-opening has 37 bins. The chance that at least one of them reaches such a tail is $1 - (1 - 0.00062)^{37} = 0.023$, about one in 44. Where you look changes what is surprising.

## Where it fails

The tail probability assumes that the window and the sidebands were fixed before anyone looked. Here they were chosen around a peak that was already known. Chapter 9 counts the price of looking, as the 37 bins above began to do.

The flat or straight background is an assumption too. The real ZZ spectrum curves, and the events of other backgrounds have shapes of their own. Chapter 2 fits a shape to the whole spectrum instead. Physicists often quote a tail as the number of Gaussian standard deviations with the same one-sided tail. Our 0.00137 is then 3.0 standard deviations. The analysis example of the open data models the background by simulation and finds about 2 [@jomhari2017]. The paper of the discovery found 3.2 in this channel, with more information per event. The method matters as much as the count.

Last, the tail is the probability of the data if there were no signal. It is not the probability that there is no signal. Mixing the two is the transposed conditional of @sec:prb-rules, and Chapter 4 shows how far apart they can be.

::: check chk:prb-poisson
1. Two independent counts have the means 1.5 and 2.5. What distribution does their sum follow, and what is its mean?
2. Sidebands of total width 40 GeV hold 20 events. What background, with its standard uncertainty, do they give for a window of 10 GeV?
3. A background of $b = 1$ is expected. What is the probability of 1 or more counts?
:::

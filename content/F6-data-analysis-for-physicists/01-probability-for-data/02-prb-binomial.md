---
title: Efficiency and the binomial distribution
---

An event of four leptons counts only if the detector finds all four. Suppose each lepton is found with the probability 0.95. What fraction of the events does the detector find whole?

## Four leptons

The probability that a selection accepts an object it should accept is its **selection efficiency**, written $\varepsilon$. For one lepton here $\varepsilon = 0.95$. If the four leptons are found independently, the product rule of @sec:prb-rules multiplies their probabilities:
$$ \varepsilon_{4\ell} = \varepsilon^4 = 0.95^4 = 0.81 . $$ {#eq:prb-four}
One event in five is lost, though each lepton is lost only one time in twenty. @fig:prb-four-leptons shows how fast the loss grows. At $\varepsilon = 0.9$ the event efficiency is 0.66, and at 0.98 it is 0.92. A small gain for one lepton is a large gain for the event, which is why experiments work so hard on the last percent.

::: figure fig:prb-four-leptons {fig=f6-01-four-leptons width=1}
The efficiency of a whole event of four leptons, $\varepsilon^4$, against the efficiency $\varepsilon$ for one lepton, for $\varepsilon$ from 0.8 to 1. The dashed line is the efficiency of one lepton. The dot marks $\varepsilon = 0.95$, where four leptons are found together with the probability 0.81.
:::

## The binomial distribution

Now count. A selection is tried on $n$ objects, each passing with the probability $\varepsilon$, independently. What is the probability that exactly $k$ of them pass? Take $n = 3$ and $k = 2$ first. The passes can come as pass, pass, fail, or pass, fail, pass, or fail, pass, pass. Each order has the probability $\varepsilon^2 (1 - \varepsilon)$, and there are three orders. In general one order of $k$ passes and $n - k$ fails has the probability $\varepsilon^k (1 - \varepsilon)^{n-k}$. The number of orders is the number of ways to choose which $k$ of the $n$ pass. So
$$ P(k \mid n, \varepsilon) = \binom{n}{k} \varepsilon^k (1 - \varepsilon)^{n-k} , \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!} , \qquad k = 0, 1, \ldots, n . $$ {#eq:prb-binomial}
This is the binomial distribution. Its mean and variance are
$$ \bar{k} = n\varepsilon , \qquad \sigma^2 = n\varepsilon(1 - \varepsilon) . $$ {#eq:prb-binomial-moments}
The quickest way to see this counts one trial at a time. Let $x_i$ be 1 if trial $i$ passes and 0 if it fails. Its mean is $\varepsilon$. Since $x_i^2 = x_i$, its variance is $\varepsilon - \varepsilon^2 = \varepsilon(1 - \varepsilon)$. The count $k$ is the sum of the $n$ values $x_i$. Means add, and for independent trials variances add, which gives @eq:prb-binomial-moments.

::: figure fig:prb-binomial {fig=f6-01-binomial width=1}
The binomial distribution of the number of passes $k$ in $n = 20$ trials, computed from @eq:prb-binomial. (a) $\varepsilon = 0.5$: the bars are symmetric about the mean 10. (b) $\varepsilon = 0.9$: the bars crowd against $k = 20$, with the mean at 18. In each panel the dashed line marks the mean, and the bracket above it spans one standard deviation on each side: 2.24 in (a) and 1.34 in (b).
:::

@fig:prb-binomial shows the distribution for 20 trials. At $\varepsilon = 0.5$ it is symmetric, with $P(10) = 0.176$ at its top. At $\varepsilon = 0.9$ it is lopsided, because no count can pass 20. Its top is $P(18) = 0.285$, and all 20 pass with $0.9^{20} = 0.122$. The width shrinks as $\varepsilon$ nears 0 or 1, through the factor $\varepsilon(1 - \varepsilon)$.

The package `examples/F6/counts` computes @eq:prb-binomial with logarithms, so that $n!$ never overflows for large $n$:

```go file=examples/F6/counts/counts.go region=binomial
// Binomial returns the probability of k passes in n independent trials,
// each of which passes with the probability eps.
func Binomial(k, n int, eps float64) float64 {
    if k < 0 || k > n {
        return 0
    }
    lc := lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1) // ln of n!/(k!(n-k)!)
    switch {
    case eps == 0:
        return b2f(k == 0)
    case eps == 1:
        return b2f(k == n)
    }
    return math.Exp(lc + float64(k)*math.Log(eps) + float64(n-k)*math.Log1p(-eps))
}
```

## Measuring an efficiency

Turn the question around. You do not know $\varepsilon$, and you measure it. You find $k$ passes in $n$ trials. The natural estimate is the fraction $\hat\varepsilon = k/n$, and its standard uncertainty is the standard deviation of @eq:prb-binomial-moments divided by $n$:
$$ \hat\varepsilon = \frac{k}{n} , \qquad u(\hat\varepsilon) = \sqrt{\frac{\hat\varepsilon(1 - \hat\varepsilon)}{n}} . $$ {#eq:prb-efficiency}
The band of @fig:prb-frequency is this uncertainty with the true $\varepsilon$ in place of $\hat\varepsilon$.

Where do the trials come from? A detector cannot be handed a muon that is known to be real. Physicists use a method called tag and probe [@behnke2013]. They take events where a Z boson decays to two muons. One muon, the tag, passes a strict selection. The mass of the pair must be close to that of the Z. This makes the other track, the probe, a real muon with high purity. The probes were chosen without the identification under test, so the fraction that pass it measures its efficiency.

::: example ex:prb-tag-probe (A simulated tag and probe)
A simulation draws 1000 probes, each passing with the true efficiency 0.94, from a generator with a fixed seed. It finds 940 passes. What is the estimate of the efficiency, and is the true value inside its uncertainty?

*Estimate.* With 1000 trials the standard deviation of the count is about $\sqrt{1000 \times 0.06} \approx 8$, so the fraction should be good to about 0.008.

*Solve.* By @eq:prb-efficiency, $\hat\varepsilon = 940/1000 = 0.940$ and $u(\hat\varepsilon) = \sqrt{0.940 \times 0.060/1000} = 0.0075$. The result is $\hat\varepsilon = 0.940 \pm 0.008$.

*Check.* The true value 0.94 lies inside, here by luck exactly at the estimate. One run cannot test the uncertainty. The test below repeats the simulation 2000 times.
:::

The test is written before the formula is trusted on real data. It simulates selections of known efficiency and checks that the estimates scatter about the truth with the width that @eq:prb-efficiency claims:

```go file=examples/F6/counts/counts_test.go region=toys
// Simulated selections with a known efficiency: the estimates scatter
// about it with the standard deviation that Efficiency gives.
func TestEfficiencyToys(t *testing.T) {
    const n, eps, toys = 1000, 0.94, 2000
    r := rand.New(rand.NewPCG(7, 0))
    var s, s2 float64
    for range toys {
        e, _ := Efficiency(Simulate(n, eps, r), n)
        s += e
        s2 += e * e
    }
    mean := s / toys
    sd := math.Sqrt((s2 - toys*mean*mean) / (toys - 1))
    want := math.Sqrt(eps * (1 - eps) / n) // 0.00751
    near(t, "mean of the estimates", mean, eps, 3*want/math.Sqrt(toys))
    near(t, "their standard deviation", sd, want, 3*want/math.Sqrt(2*toys))
}
```

The tolerance is three standard errors of the mean of 2000 toys, and three of their standard deviation. The test passes. A formula with $n$ in place of $\sqrt{n}$ would fail it at once.

## When every trial passes

A new trigger is tested on 20 events, and all 20 pass. @eq:prb-efficiency gives $\hat\varepsilon = 1$ with the uncertainty 0. That cannot be right. A trigger that fails one time in fifty would often pass 20 events in a row.

Ask a better question: how large can the inefficiency $1 - \varepsilon$ be before 20 passes in 20 become unlikely? All $n$ pass with the probability $\varepsilon^n$. Set this to 0.05:
$$ \varepsilon^n = 0.05 , \qquad 1 - \varepsilon = 1 - 0.05^{1/n} \approx \frac{3}{n} . $$ {#eq:prb-rule-of-three}
The last step uses $\ln 0.05 = -3.0$ and $\varepsilon^n = e^{n \ln \varepsilon} \approx e^{-n(1 - \varepsilon)}$ for $\varepsilon$ near 1. For $n = 20$ the exact bound is 0.139, and $3/n$ gives 0.15. For $n = 100$ they give 0.0295 and 0.03. This is the rule of three. After $n$ passes in $n$ trials, report that the inefficiency is below $3/n$ at 95 percent confidence. @fig:prb-all-pass shows where the bound comes from.

::: figure fig:prb-all-pass {fig=f6-01-all-pass width=1}
The probability that all 20 of 20 trials pass, $(1 - d)^{20}$, against the inefficiency $d = 1 - \varepsilon$. The dashed line is the level 0.05. It meets the curve at $d = 0.139$: a trigger that fails more often than that would pass 20 in a row less than one time in twenty. The tick $3/n$ at 0.15 is the rule of three.
:::

## Where it fails

The binomial distribution needs trials that are independent and share one $\varepsilon$. Real efficiencies depend on the momentum and the direction of each lepton. So a single number averages over a spectrum, and the average depends on the sample. The four leptons of one event are not fully independent either. A gap in the detector or a busy event can cost two of them at once. @eq:prb-efficiency also fails at the edges. Near $k = 0$ or $k = n$ the uncertainty shrinks toward zero, and the interval $\hat\varepsilon \pm u$ can reach past 1. There the rule of three, or an interval from the likelihood of Chapter 2, is the honest report.

::: check chk:prb-binomial
1. Each of two photons is found with the probability 0.9. What is the probability that both are found?
2. A coin is tossed 4 times. Use @eq:prb-binomial to find the probability of exactly 2 heads.
3. A selection passes 50 of 50 test events. What upper bound on its inefficiency does the rule of three give?
:::

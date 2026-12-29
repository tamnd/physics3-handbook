---
title: Two kinds of error
---

A test can go wrong in two ways. It can reject $H_0$ when $H_0$ is true, and announce a signal that is not there. Or it can keep $H_0$ when $H_1$ is true, and miss a signal that is there. Neyman and Pearson set the two errors side by side [@neyman1933]. Statisticians call them the errors of the first and the second kind.

## Size and power

An error of the first kind rejects a true $H_0$. Its probability is the size of the test. A test at the level $\alpha$ keeps its size at or below $\alpha$, and for a continuous statistic the size equals the level. An error of the second kind keeps $H_0$ when $H_1$ is true, with the probability $\beta$. Its complement $1 - \beta$ is the **statistical power** of the test: the probability that the test finds a signal that is there. For the critical region $t \ge c$ and a continuous statistic,
$$ \alpha = P(t \ge c \mid H_0) , \qquad \beta = P(t < c \mid H_1) , \qquad 1 - \beta = P(t \ge c \mid H_1) . $$ {#eq:hyp-alpha-beta}

The level comes first. For a count, the critical value $c$ is the smallest count whose p-value is at most the level:

```go file=examples/F6/hyptest/hyptest.go region=power
// Critical returns the smallest count c whose p-value on the background b
// is at most alpha. The test rejects the background only when n >= c.
func Critical(b, alpha float64) int {
    c := int(b)
    for PValue(c, b) > alpha {
        c++
    }
    return c
}

// Power returns the probability that a count on b + s reaches c: the power
// of the test with the critical count c against the signal s.
func Power(c int, b, s float64) float64 {
    return counts.Tail(c, b+s)
}

// GaussPower returns the power of the one-sided test at the level alpha of
// a Gaussian measurement of standard deviation 1, when its true mean is
// mu: 1 - Phi(z_alpha - mu).
func GaussPower(mu, alpha float64) float64 {
    return P(Z(alpha) - mu)
}
```

For $b = 4.2$ and the level 0.05, the critical count is 9. The size is 0.0279, not 0.05, because counts jump: 8 counts or more already have the probability 0.064. Against the signal $s = 8$ the power is $P(n \ge 9 \mid 12.2) = 0.858$, so $\beta = 0.142$ (@fig:hyp-alpha-beta). In the moving figure you set the signal and the cut, and watch $\alpha$ and $\beta$ trade against each other.

::: figure fig:hyp-alpha-beta {fig=f6-07-alpha-beta width=1 interactive=hyp-power}
The two errors of the count test with the critical count 9. (a) The background $b = 4.2$ by itself. The coloured bars, of 9 counts and more, add up to the size $\alpha = 0.028$. (b) The background and a signal of 8, with the mean 12.2. The coloured bars below 9 add up to $\beta = 0.142$, and the rest to the power 0.858. The dashed line is the cut.
:::

A cut further right lowers $\alpha$ and raises $\beta$. For fixed data no cut lowers both. Only more data, or a better statistic, lowers both at once. The lemma of Neyman and Pearson says that the likelihood ratio gives the smallest $\beta$ for each $\alpha$.

## The power of a count test

::: example ex:hyp-power (The power of a count test for a signal of 8 events)
The window has the background 4.2. A particle would add 8 events on average. How often does a test at three sigma find it? And a test at five sigma?

*Estimate.* Under $H_1$ the count has the mean 12.2 and the standard deviation 3.5. A Gaussian of width 2.05 would put the cut of three sigma near $4.2 + 3 \times 2.05 = 10.4$. The Poisson tail is longer, so the cut lies higher, near the mean of $H_1$. Expect a power near one half. The Gaussian cut of five sigma lies near 14.5, and the true cut higher still. Expect a small power.

*Solve.* Three sigma is $p = 0.00135$. Twelve counts have $p = 0.00137$, a little above it, and 13 counts have 0.00043. So $c = 13$, and the power is $P(n \ge 13 \mid 12.2) = 0.447$. Five sigma is $p = 2.87 \times 10^{-7}$. Then $c = 19$, with the size $1.08 \times 10^{-7}$, and the power is $P(n \ge 19 \mid 12.2) = 0.043$.

*Check.* `Critical` and `Power` give 13 and 0.4469, and 19 and 0.0428 (`TestCritical`). The observed 12 lies one count below the cut of three sigma. So it fails the test at three sigma, as its $Z = 2.99$ says.
:::

A test at five sigma finds a signal of 8 events in only 4 experiments of 100. @fig:hyp-power shows the power against the size of the signal. At three sigma the power reaches one half near $s = 8.5$. At five sigma it needs about 14.5 events for one half, and 20 events for 88 experiments in 100. The strict level costs signals: a weak one is seldom found.

::: figure fig:hyp-power {fig=f6-07-power width=1}
The power of the count test on the background 4.2 against the signal $s$. The curves are for the tests at the level 0.05 ($c = 9$), at three sigma ($c = 13$) and at five sigma ($c = 19$). At $s = 0$ each curve starts at the size of its test. The dots mark $s = 8$, with the powers 0.858, 0.447 and 0.043.
:::

## The Gaussian case

Many statistics are close to Gaussian for large samples. Take a measurement $x$, Gaussian with the width 1 and the mean $\mu$. Test $H_0 : \mu = 0$ against $H_1 : \mu > 0$. The test at the level $\alpha$ rejects when $x \ge z_\alpha$, with $z_\alpha = \Phi^{-1}(1 - \alpha)$. Its power is
$$ 1 - \beta = 1 - \Phi(z_\alpha - \mu) . $$ {#eq:hyp-gauss-power}
At $\mu = z_\alpha$ the power is one half (@fig:hyp-gauss-errors). A signal whose expected significance is 5 is found at five sigma in only half of the experiments. For the power 0.977 the test at five sigma needs $\mu = 7$.

::: figure fig:hyp-gauss-errors {fig=f6-07-gauss-errors width=1}
The errors of a test on a Gaussian measurement of width 1. (a) The densities of $x$ for the true means 0 (grey) and 3 (coloured), with the cut at $z = 1.645$ of the level 0.05. The grey tail above the cut is $\alpha$, and the coloured tail below it is $\beta = 0.088$. (b) The power $1 - \Phi(z_\alpha - \mu)$ against $\mu$, for the levels 0.05, three sigma and five sigma. Each curve passes one half where $\mu$ equals its cut.
:::

Under $H_1$ the significance $Z = x$ scatters about $\mu$ with the width 1. Its median, $\mu$, is the expected significance, which experiments compute before they look at the data. CMS expected 5.8 sigma at 125 GeV and observed 5.0 [@chatrchyan2012], a shortfall of less than one unit of that scatter.

The expected significance grows with the data. A signal grows in proportion to the data, and the scatter of the background as its square root. So $\mu$ grows as the square root of the amount of data. Going from three sigma to five takes $(5/3)^2 = 2.8$ times the data.

A test that keeps $H_0$ has not shown that there is no signal. With the power 0.04, a test at five sigma keeps $H_0$ in 96 experiments of 100 even when the signal of 8 events is there. A result that is not significant says little unless the power was high. An upper limit on the signal says more.

::: check chk:hyp-errors
1. A test has $\alpha = 0.01$ and $\beta = 0.3$. What is its power? How often does it reject a true $H_0$?
2. For $b = 4.2$, why is the size of the test at the level 0.05 only 0.0279?
3. A Gaussian statistic has the expected significance 4. What is the power of a test at three sigma?
:::

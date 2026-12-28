---
title: Least squares from the likelihood
---

F2 fitted lines by making a sum of squares as small as possible. Why squares, and not some other measure of the misfit? And is the rule right for a histogram whose bins hold 0, 1 or 2 events?

## Gaussian errors give the chi-square

Take readings $y_i$ at the points $x_i$, with a model $y = g(x; \theta)$. Suppose that each reading is Gaussian about the model with a known standard uncertainty $u_i$, so that by @eq:dis-gaussian its density is
$$ f(y_i \mid \theta) = \frac{1}{u_i\sqrt{2\pi}} \exp\!\left[ -\frac{(y_i - g(x_i; \theta))^2}{2u_i^2} \right] . $$
The log-likelihood of @eq:lik-log is the sum of the logarithms. Each logarithm holds a square and a constant, $-\ln(u_i\sqrt{2\pi})$, that does not depend on $\theta$. Multiply by $-2$ to find
$$ -2 \ln L(\theta) = \sum_{i=1}^{n} \left( \frac{y_i - g(x_i; \theta)}{u_i} \right)^2 + \text{const} = \chi^2(\theta) + \text{const} . $$ {#eq:lik-chi2}
The sum is the chi-square of the weighted fit, @eq:lsq-chi2 and @eq:gof-chi2. So the largest likelihood and the smallest chi-square give the same $\theta$. When all the $u_i$ are equal they cancel, and the rule becomes the plain least squares of @eq:lsq-sum.

@sec:lsq-least-squares said in one sentence that least squares makes the readings most probable for Gaussian errors, and @eq:lik-chi2 is that sentence worked out. It also says when the rule is right. The squares come from the Gaussian, and for errors of another shape the likelihood gives another rule.

The mass of the peak in @sec:lik-function is such a fit, with $g = M$ and $u_i = \sigma$ for every event:

```go file=examples/F6/likelihood/likelihood.go region=gauss
// LogGauss returns ln L(M) for masses m, each Gaussian about the peak
// position M with the standard deviation sigma.
func LogGauss(m []float64, M, sigma float64) float64 {
    s := 0.0
    for _, x := range m {
        z := (x - M) / sigma
        s += -0.5*z*z - math.Log(sigma*math.Sqrt(2*math.Pi))
    }
    return s
}
```

Here $\chi^2(M) = \sum (m_i - M)^2/\sigma^2$, and its derivative with respect to $M$ is $-2\sum(m_i - M)/\sigma^2$. That is zero when $M$ is the mean of the $m_i$, so $\hat M = 125.22$ GeV. The parabola of @fig:lik-mass follows from one more step. Write $m_i - M = (m_i - \hat M) + (\hat M - M)$ and expand the square. The cross terms add up to zero, because the $m_i - \hat M$ do. What is left is
$$ \ln L(M) - \ln L(\hat M) = -\frac{n (M - \hat M)^2}{2\sigma^2} . $$ {#eq:lik-gauss-parabola}
For 12 events with $\sigma = 2$ GeV the factor is $12/8 = 1.5$ per GeV squared. With a different $u_i$ for each event, the same steps give the weighted mean of @eq:cmb-wmean (@exr:lik-weighted-mean).

## Bins with few counts

A count in a bin follows the Poisson distribution, not the Gaussian. For a large mean the two are close, with $u = \sqrt{\mu}$, but for a mean near 1 they are not. Then what does least squares do?

Try it on the sidebands of Chapter 1, from 103 to 118 GeV and from 133 to 148 GeV, in bins of 1 GeV. The 30 bins hold 14 events: 21 bins are empty, 6 hold one event, 2 hold two and one holds four. We fit one flat level $b$, the same for every bin, and three rules are in use.

*Neyman's chi-square* takes the variance of a bin from its count, $u_i^2 = k_i$, as the rule $u = \sqrt{N}$ of F2 does. An empty bin would have $u = 0$, so it must be left out. Setting the derivative of $\sum (k_i - b)^2/k_i$ to zero gives $\sum (1 - b/k_i) = 0$. So $\hat b$ is the number of bins that are not empty, divided by the sum of $1/k_i$ over those bins.

*Pearson's chi-square* takes the variance from the model, $u_i^2 = b$. Its minimum, worked out in @exr:lik-pearson-bias, is at $\hat b^2$ equal to the mean of the $k_i^2$.

*The Poisson likelihood* needs no variance at all. Its log is $\sum (k_i \ln b - b - \ln k_i!)$. Its score is $\sum k_i/b - N_\text{bins}$, which is zero when $\hat b$ is the mean count.

The package has all three:

```go file=examples/F6/likelihood/likelihood.go region=levels
// Three fits of one mean b to every bin of a histogram. Neyman's
// chi-square weights a bin by 1/k and must leave out the empty bins;
// Pearson's weights it by 1/b; the Poisson likelihood needs no weight.
func LevelNeyman(k []int) float64 { // minimum of sum (k-b)^2/k over k > 0
    n, inv := 0.0, 0.0
    for _, x := range k {
        if x > 0 {
            n++
            inv += 1 / float64(x)
        }
    }
    return n / inv
}

func LevelPearson(k []int) float64 { // minimum of sum (k-b)^2/b
    s := 0.0
    for _, x := range k {
        s += float64(x * x)
    }
    return math.Sqrt(s / float64(len(k)))
}

func LevelPoisson(k []int) float64 { // maximum of sum ln P(k | b)
    s := 0
    for _, x := range k {
        s += x
    }
    return float64(s) / float64(len(k))
}
```

On the sidebands the three rules disagree by a factor of nearly three:

| Rule | Variance of a bin | $\hat b$ per bin | Events in 30 bins |
| --- | --- | --- | --- |
| Neyman's chi-square | $k_i$ | 1.24 | 37 |
| Pearson's chi-square | $b$ | 1.00 | 30 |
| Poisson likelihood | none needed | 0.467 | 14 |

The last column multiplies $\hat b$ by the 30 bins, and only the Poisson fit puts back the 14 events that are there. Neyman's leaves out the 21 empty bins, so it fits only the bins that happened to catch an event. Pearson's is pulled up by the bin of four, because the square of 4 is 16.

## Testing the rules on toys

One data set could be a fluke. So the test draws 10 000 histograms of 20 bins at each of six true levels $b$. It fits each with the three rules and averages $\hat b/b$:

| True $b$ | Neyman | Pearson | Poisson |
| --- | --- | --- | --- |
| 0.5 | 2.30 | 1.69 | 1.00 |
| 1 | 1.32 | 1.39 | 1.00 |
| 2 | 0.88 | 1.21 | 1.00 |
| 5 | 0.79 | 1.09 | 1.00 |
| 10 | 0.89 | 1.05 | 1.00 |
| 20 | 0.95 | 1.02 | 1.00 |

```go file=examples/F6/likelihood/likelihood_test.go region=levels-toys
// Toy histograms of 20 bins with the same mean b: the Poisson likelihood
// gives b on average; Pearson's chi-square gives too much, and Neyman's
// gives too much at small b and too little from b = 2 on (the table of the text).
func TestLevelToys(t *testing.T) {
    r := rand.New(rand.NewPCG(7, 7))
    table := [][4]float64{ // b, then the mean estimate over b: Neyman, Pearson, Poisson
        {0.5, 2.30, 1.69, 1.00}, {1, 1.32, 1.39, 1.00}, {2, 0.88, 1.21, 1.00},
        {5, 0.79, 1.09, 1.00}, {10, 0.89, 1.05, 1.00}, {20, 0.95, 1.02, 1.00},
    }
    const toys = 10000
    for _, row := range table {
        b := row[0]
        var est [3]float64
        for i := 0; i < toys; i++ {
            k := make([]int, 20)
            for j := range k {
                k[j] = counts.Draw(b, r)
            }
            est[0] += LevelNeyman(k) / b / toys
            est[1] += LevelPearson(k) / b / toys
            est[2] += LevelPoisson(k) / b / toys
        }
        t.Logf("b = %g: %.3f %.3f %.3f", b, est[0], est[1], est[2])
        for m, name := range []string{"Neyman", "Pearson", "Poisson"} {
            near(t, name, est[m], row[m+1], 0.01)
        }
    }
    near(t, "Neyman of 1 and 3", LevelNeyman([]int{1, 3}), 1.5, 1e-12)
    near(t, "Pearson of 1 and 3", LevelPearson([]int{1, 3}), math.Sqrt(5), 1e-12)
    near(t, "Poisson of 1 and 3", LevelPoisson([]int{1, 3}), 2, 1e-12)
}
```

@fig:lik-chi2-bias draws the table. The Poisson fit is right at every level, while Pearson's errs upward by a little less than half a count per bin. The reason is short: the mean of $k^2$ is the variance plus the square of the mean, $b + b^2$. So $\hat b \approx \sqrt{b^2 + b}$, which is close to $b + \tfrac{1}{2}$. Neyman's errs downward by about one count per bin once $b$ reaches 5. Bins that fall low get the large weights $1/k_i$, and they drag the fit down. At $b = 1$ and below, the dropped empty bins push it up instead.

::: figure fig:lik-chi2-bias {fig=f6-02-chi2-bias width=1}
The mean of three fits of a flat level, divided by the true level $b$, for 10 000 simulated histograms of 20 bins at each $b$. Neyman's chi-square is far too high at small $b$ and too low from $b = 2$ on. Pearson's chi-square is too high everywhere. The Poisson likelihood gives $b$ on average.
:::

So fit counts with the Poisson likelihood, and trust a chi-square fit only when every bin expects many counts. Even at 20 counts a bin, Neyman's misses by 5 percent and Pearson's by 2. That is small against the scatter of one bin, but it does not shrink as more bins are added.

## Where it fails

The Poisson likelihood gives the best value of $b$, but it does not say whether a flat level fits at all. The chi-square of @sec:gof-chi-square has its known distribution only when every bin holds many counts. With few counts, the test of a fit needs other tools, which Chapter 7 builds.

The Poisson model itself can fail. If the rate drifts during a run, the counts scatter more than the Poisson distribution allows. The estimate of the mean is still fair, but its uncertainty comes out too small. A plot of the counts against time shows such a drift before any fit is made.

::: check chk:lik-least-squares
1. Readings all have the standard uncertainty 0.5. How is $-2\ln L$ related to the sum $S$ of @eq:lsq-sum?
2. Two bins hold 0 and 2 counts. What flat level does each of the three rules give?
3. Why must Neyman's chi-square leave out the empty bins?
:::

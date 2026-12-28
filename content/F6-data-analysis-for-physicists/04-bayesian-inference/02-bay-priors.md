---
title: Priors
---

Every posterior needs a prior, and @sec:bay-theorem showed that even a flat prior is a choice. Where does a prior come from, and how much does it matter?

## Three priors for a mean

A **prior distribution**, or prior, is the density $p(\theta)$ of @eq:bay-theorem: what you believe about a parameter before the data. Three priors are common for a mean $\mu > 0$ about which you know little. Each turns the Poisson likelihood $\mu^k e^{-\mu}$ of $k$ counts into a gamma density:

| Prior | $p(\mu)$ proportional to | Flat in | Posterior for $k$ counts | Posterior mean |
| --- | --- | --- | --- | --- |
| flat | 1 | $\mu$ | gamma of shape $k + 1$ | $k + 1$ |
| Jeffreys | $\mu^{-1/2}$ | $\sqrt{\mu}$ | gamma of shape $k + \tfrac{1}{2}$ | $k + \tfrac{1}{2}$ |
| flat in the logarithm | $1/\mu$ | $\ln \mu$ | gamma of shape $k$ | $k$ |

The flat prior gives equal probability to equal steps in $\mu$. The prior flat in $\ln \mu$ gives equal probability to each factor of ten. It gives as much to $1 < \mu < 10$ as to $10 < \mu < 100$. It suits a scale of which you do not know even the order of magnitude.

The middle prior is the one of Harold Jeffreys [@jeffreys1946]. He took the prior proportional to the square root of the Fisher information of @sec:lik-intervals. For a Poisson mean that information is $I(\mu) = 1/\mu$, so the prior is $\mu^{-1/2}$. His rule gives the same posterior probabilities whatever you call the parameter: $\mu$, $\tau = 1/\mu$ or $\sqrt{\mu}$ (@exr:bay-jeffreys). That cures the trouble at the end of @sec:bay-theorem, where the prior changed with the variable.

None of the three has a finite area from 0 to infinity. Such a prior is called improper. It is allowed as long as the posterior has a finite area, which needs at least one count for the third prior.

## When the prior matters

@fig:bay-priors shows the three posteriors for 3 counts and for 300. For 3 counts the means are 4, 3.5 and 3, and the standard deviations are 2, 1.87 and 1.73. The extreme means differ by 1, half the width of the posterior. For 300 counts the means are 301, 300.5 and 300, with a standard deviation of 17.3. The extreme means still differ by 1, but that is now a seventeenth of the width, and the curves lie on top of one another.

::: figure fig:bay-priors {fig=f6-04-priors width=1}
The posteriors of a Poisson mean under three priors: flat in $\mu$ (solid), the prior of Jeffreys (dashed) and flat in $\ln \mu$ (dotted). (a) For 3 counts the means are 4, 3.5 and 3, apart by a quarter of the width 2. (b) For 300 counts the means are 301, 300.5 and 300, and the width is 17.3: the three curves cannot be told apart.
:::

The reason is general. Each prior moves the posterior by about one count, while the width of the posterior grows as $\sqrt{k}$. With $n$ readings the likelihood narrows as $1/\sqrt{n}$, and the prior stays as it was. So the prior matters when the data are few, and it fades as they pile up.

## No counts at all

When the data are fewest, the prior matters most. A search for a rare process that sees nothing is the extreme case.

::: example ex:bay-zero (A limit from zero counts)
A search for a rare decay sees no events, and it expects no background. Find the 95 percent upper limit on the mean $\mu$ under each of the three priors: the value below which the posterior holds 95 percent.

*Estimate.* No count at all is likely only when $\mu$ is small. Its probability is $P(0 \mid \mu) = e^{-\mu}$, which is 0.05 at $\mu = 3$. So expect limits near 3, and smaller for a prior that leans toward small $\mu$.

*Solve.* For $k = 0$ the likelihood is $e^{-\mu}$.

- Flat prior. The posterior is $e^{-\mu}$, with the area 1. The probability above $\mu_{95}$ is $e^{-\mu_{95}} = 0.05$, so $\mu_{95} = \ln 20 = 3.00$.
- Jeffreys. The posterior is $\mu^{-1/2} e^{-\mu}/\sqrt{\pi}$, the gamma density of shape $\tfrac{1}{2}$. Put $\mu = z^2/2$. By @eq:prb-density-change, $z$ then has the Gaussian density $e^{-z^2/2}/\sqrt{2\pi}$ on each side of zero. So $\mu < \mu_{95}$ means $|z| < \sqrt{2\mu_{95}}$, which holds 95 percent for $\sqrt{2\mu_{95}} = 1.960$. That gives $\mu_{95} = 1.960^2/2 = 1.92$.
- Flat in the logarithm. The posterior would be proportional to $e^{-\mu}/\mu$, whose area near $\mu = 0$ is infinite. There is no posterior, and no limit.

*Check.* The flat limit 3.00 is the 3 of the rule of three of Chapter 1 (@eq:prb-rule-of-three). That rule comes from the same equation $e^{-\mu} = 0.05$. The Go tests find $\ln 20$ on a grid of 1000 cells, and 1.9207 on the grid in $\sqrt{\mu}$ of @sec:bay-grid.
:::

@fig:bay-zero shows the two posteriors that exist. The two limits differ by a factor of 1.56, and both priors are ones a physicist might choose. With no events, the prior is a large part of the answer, and a report must state it.

::: figure fig:bay-zero {fig=f6-04-zero width=1}
The posterior of a Poisson mean after 0 counts. The flat prior gives $e^{-\mu}$ (solid); the shaded area, 95 percent of it, ends at $\ln 20 = 3.00$. The prior of Jeffreys gives the gamma density of shape $\tfrac{1}{2}$ (dashed), which is infinite at $\mu = 0$ and holds 95 percent below 1.92. The prior flat in $\ln \mu$ gives no posterior: $e^{-\mu}/\mu$ has no finite area.
:::

The third prior is the warning. A program asked for its posterior still returns a number. On a grid from 0 to 20, the 95 percent point is 0.89 for 1000 cells and 0.558 for 100 000. A result that moves when you refine the grid is a result of the grid, not of the data.

## A prior from an earlier measurement

The best prior is what an earlier measurement found. @fig:bay-bayes did this for counts, with the posterior of a first run as the prior of the second. The same works for Gaussian results. An earlier result $x_1 \pm u_1$ gives the prior, a Gaussian of mean $x_1$ and width $u_1$. A new result $x_2 \pm u_2$ gives a Gaussian likelihood. Their product, by @eq:bay-proportional, is
$$ p(\theta \mid x_1, x_2) \propto \exp\!\left[ -\frac{(\theta - x_1)^2}{2u_1^2} - \frac{(\theta - x_2)^2}{2u_2^2} \right] . $$
Complete the square in $\theta$ (@exr:bay-gauss-product). The posterior is a Gaussian with
$$ \hat\theta = \frac{w_1 x_1 + w_2 x_2}{w_1 + w_2} , \qquad \frac{1}{u^2(\hat\theta)} = w_1 + w_2 , \qquad w_i = \frac{1}{u_i^2} . $$ {#eq:bay-gauss-product}
This is the weighted mean of F2, @eq:cmb-wmean with its uncertainty @eq:cmb-u-wmean. So the weighted mean is Bayes' theorem for Gaussian errors, with the first result as the prior of the second.

Counts work the same way. Suppose an earlier run saw 16 counts in 4 intervals. Started from the prior flat in $\ln \mu$, it leaves the gamma density of shape 16 and rate 4. That density has mean 4 and standard deviation 1. Take that as the prior of a new run of $n$ intervals with the counts $k_1, \dots, k_n$. Each interval multiplies the density by $\mu^{k_i} e^{-\mu}$, so the shape grows by the count and the rate by one. For a prior of mean $\mu_\mathrm{p}$ and rate 4 the posterior mean is
$$ \hat\mu = \frac{4\mu_\mathrm{p} + \sum_i k_i}{4 + n} = w\, \mu_\mathrm{p} + (1 - w)\, \bar k , \qquad w = \frac{4}{4 + n} , $$ {#eq:bay-gamma-update}
where $\bar k$ is the mean count. This is again a weighted mean of the prior and the data. The prior counts as 4 intervals, and its weight falls as the new intervals pile up. `GammaUpdate` does the sum:

```go file=examples/F6/posterior/posterior.go region=update
// GammaUpdate returns the posterior of a Poisson mean for a gamma prior of shape a and rate b: the
// prior times the likelihood of the counts is the gamma density of shape a plus the sum of the counts,
// and rate b plus their number. Its mean is a/b, and its standard deviation is sqrt(a)/b.
func GammaUpdate(a, b float64, counts []int) (shape, rate float64) {
    shape, rate = a, b
    for _, k := range counts {
        shape += float64(k)
        rate++
    }
    return shape, rate
}
```

@fig:bay-update draws a simulation with the true mean 6. Its 20 counts add up to 122, a mean count of 6.10. The posterior is the gamma density of shape 138 and rate 24, with mean 5.75 and standard deviation 0.49. The prior still holds one sixth of the weight and pulls the mean down from 6.10 by 0.35. In the moving figure you can change the prior mean and the number of counts.

::: figure fig:bay-update {fig=f6-04-update width=1 interactive=bay-update}
A prior from an earlier run and the posterior after 20 new counts. The prior is the gamma density of shape 16 and rate 4, with mean 4 (dashed). The 20 counts were drawn with the true mean 6 (dotted line) and add up to 122. The posterior is the gamma density of shape 138 and rate 24: $5.75 \pm 0.49$ (accent).
:::

## The prior as a statement you defend

The Hubble constant shows what can go wrong. The Planck satellite found $H_0 = 67.4 \pm 0.5$ km/s/Mpc from the cosmic microwave background [@planck2020]. The SH0ES team found $73.04 \pm 1.04$ from the distance ladder [@riess2022]. Take Planck as the prior and SH0ES as the data. @eq:bay-gauss-product gives $68.46 \pm 0.45$, a narrow posterior that looks precise.

But the two results differ by 5.64 km/s/Mpc, and the uncertainty of the difference is $\sqrt{0.5^2 + 1.04^2} = 1.15$. They disagree by 4.9 standard deviations. Bayes' theorem combined them without complaint, because it assumes that the prior and the data describe the same number. Before you use one result as the prior of another, test that they agree, as in @sec:cmb-consistency. Here they do not, and the value 68.46 describes neither. A1 Chapter 12 returns to this disagreement.

So treat a prior as a statement that you write down and defend. Say what it is and where it comes from. Compute the posterior again with a second prior that is also reasonable. If the two posteriors agree, the data have decided. If they differ, report both: the data have not decided, and the prior should not pretend they have.

## Where it fails

An improper prior can give an improper posterior, as the prior flat in $\ln \mu$ does for 0 counts. A grid hides this by returning a number anyway. A prior can also fail by being too sure. Where $p(\theta) = 0$, the posterior is 0 whatever the data say. A prior that allows only $\mu < 10$ can never find $\mu = 15$, however many counts arrive. So a prior should give some probability to every value that is physically possible.

::: check chk:bay-priors
1. A run gives 10 counts. What are the posterior means under the flat prior, the prior of Jeffreys and the prior flat in $\ln \mu$?
2. A prior is flat in $\ln \mu$ between 1 and 1000. What probability does it give to $1 < \mu < 10$?
3. An earlier result is $10.0 \pm 0.3$ and a new one is $10.6 \pm 0.4$, both Gaussian. What is the posterior when the first is the prior of the second?
:::

---
title: Marginalisation
---

The lab of this chapter asks about $H_0$, and $H_0$ reaches the supernovae only through the offset $\Delta$. The deceleration $q_0$ is in the model because the far supernovae need it, but the lab does not ask for it. Yet the grid of @sec:bay-grid holds a posterior of both. This section reduces it to a posterior of $\Delta$ by itself. It then asks which single number should stand for a posterior.

## Integrating out a parameter

The rule of total probability adds the probability of $B$ over the cases of $A$ (@eq:prb-total). For a parameter the cases form a continuum, and the sum becomes an integral:
$$ p(\Delta \mid D) = \int p(\Delta, q_0 \mid D)\, \mathrm{d}q_0 . $$ {#eq:bay-marginal}
This step is **marginalisation**, and $p(\Delta \mid D)$ is the marginal posterior of $\Delta$. It gives the probability of each value of $\Delta$, whatever the value of $q_0$. Every possible $q_0$ takes part, each with its own posterior weight. On the grid the integral becomes a sum over the cells of $q_0$, times their width. The curves along the edges of @fig:bay-grid2 were computed this way:

```go file=examples/F6/posterior/posterior.go region=marginal
// MarginalX returns the posterior of the first parameter by itself: at each X, the density summed over
// the cells of the second parameter, times their width. The second parameter is integrated out.
func (g Grid2) MarginalX() Grid {
    m := Grid{X: g.X, P: make([]float64, len(g.X)), DX: g.DX}
    for i := range g.P {
        for j := range g.P[i] {
            m.P[i] += g.P[i][j] * g.DY
        }
    }
    return m
}
```

The test `TestMarginal` checks that the marginals have the standard deviations that `Cov` finds on the whole grid. The marginal of $\Delta$ has the mean 0.0317 and the standard deviation 0.0082, and its median is also 0.0317.

## The marginal against the slice

A tempting shortcut fixes $q_0$ at its best value and reads the posterior of $\Delta$ along that line. That is a slice of the grid, not a marginal. At the mode, $q_0 = -0.449$, the slice has the standard deviation 0.0045, a little more than half that of the marginal. The slice acts as if $q_0$ were known exactly. The marginal lets $q_0$ range over its posterior, and the correlation of 0.835 carries that spread into $\Delta$.

For a Gaussian posterior of two parameters the two widths are related by a formula. If the marginal has the standard deviation $\sigma_\Delta$ and the correlation is $r$, the slice through the mode has
$$ \sigma_{\Delta \mid q_0} = \sigma_\Delta \sqrt{1 - r^2} . $$ {#eq:bay-slice}
For $r = 0.835$ the factor is 0.550, and $0.0082 \times 0.550 = 0.0045$, as the grid finds. Two parameters that are not correlated have the same width either way. At $r = 0.99$ the slice is seven times narrower than the marginal.

A slice in the wrong place is worse. The standard model of cosmology, with 30 percent of its energy in matter, has $q_0 = -0.55$. Fix $q_0$ there, and the supernovae give $\Delta = 0.0052 \pm 0.0045$. That lies 3.2 marginal standard deviations below the marginal mean, with an uncertainty that looks smaller. The lab carries this shift into $H_0$. Chapter 2 took the best value of the other parameter at each point (@sec:lik-intervals), and Chapter 8 sets that profile beside the marginal.

::: figure fig:bay-marginal {fig=f6-04-marginal width=1}
Marginals, slices and centres. (a) The posterior of the offset $\Delta$ from the 955 supernovae below $z = 0.5$. The accent curve is the marginal, with $q_0$ integrated out: $0.0317 \pm 0.0082$. The solid thin curve is the slice at the mode, $q_0 = -0.449$: $0.0317 \pm 0.0045$. The dashed curve is the slice at $q_0 = -0.55$: $0.0052 \pm 0.0045$. (b) The posterior of 12 counts with a flat prior, in the mean $\mu$. The vertical lines mark its mode 12 (solid), median 12.67 (dashed) and mean 13 (dotted). (c) The same posterior in $\tau = 1/\mu$, with its mode $1/14$, median $1/12.67$ and mean $1/12$ marked in the same way. Read as rates, the mode 14 now lies above the mean 12.
:::

## Mean, median or mode

A posterior is a whole curve, but a result is often one number with an interval. Which number? The posterior of 12 counts had three centres: the mode 12, the median 12.67 and the mean 13 (@sec:bay-theorem). Each answers a different question. The mode is the peak of the density. The median splits the probability in half. The mean is the centre of mass of the curve. Averaged over the posterior, the mean has the smallest squared error, and the median the smallest absolute error.

The three also behave differently when the parameter is renamed. Write the same posterior in the mean time between counts, $\tau = 1/\mu$. @eq:prb-density-change turns $\mu^{12} e^{-\mu}$ into a density proportional to $\tau^{-14} e^{-1/\tau}$. Its mode is at $\tau = 1/14$ and its mean at $1/12$, while one over the mode and the mean in $\mu$ give $1/12$ and $1/13$. Its median is $1/12.668$, exactly one over the median in $\mu$. A change of variable that keeps the order of the values keeps half of the probability on each side of the same point. So only the median follows the variable. The test `TestCentres` checks the three values on a grid in $\tau$.

With a flat prior the mode is the maximum of the likelihood, the estimate of Chapter 2. But the maximum of the likelihood does not depend on the variable (@sec:lik-function), and the mode of a posterior does. In $\tau$ the likelihood peaks at $1/12$, and the posterior at $1/14$. For a posterior that is symmetric about one peak the three centres agree, as they do for $\Delta$. For a skewed one, say which centre you give. Most physicists give the mode or the median, with an interval from @sec:bay-intervals.

## Where it fails

A marginal integrates over the whole range of the prior of the other parameter. When the data fix that parameter, the range does not matter. When they do not, the range enters the answer. The 197 supernovae below $z = 0.1$ hardly fix $q_0$ (@sec:bay-grid). With a flat prior on $q_0$ from $-2.5$ to 1.5, their marginal gives $\Delta = 0.050 \pm 0.025$. With a flat prior from $-1$ to 0, it gives $0.040 \pm 0.015$. Both are honest marginals, and they differ because the priors differ. The far supernovae remove the problem, since they fix $q_0$ to $\pm 0.027$, far inside any sensible range.

::: check chk:bay-marginal
1. A posterior of two parameters is Gaussian, with the marginal standard deviations 0.3 and 2 and the correlation 0.6. What is the standard deviation of the first parameter on a slice through the mode?
2. Why is the marginal of $\Delta$ wider than the slice at the mode of $q_0$, and when would the two be the same?
3. A posterior in $\mu$ has its median at 4. Where is the median of the same posterior in $\ln \mu$?
:::

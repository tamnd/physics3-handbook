---
title: The standard deviation of the mean
---

The spread of single readings does not shrink as you take more of them, but the mean of many readings lands nearer the centre, because the errors partly cancel. By how much, and under which conditions?

## The $1/\sqrt{n}$ law

The mean is a sum of the readings divided by $n$. The variance of a sum is the sum of all the variances and covariances of its terms (math3:P1, Chapter 4), so
$$ \sigma^2(\bar{q}) = \frac{1}{n^2} \sum_{j=1}^{n} \sum_{k=1}^{n} \operatorname{cov}(q_j, q_k) . $$ {#eq:rep-var-mean-general}
The $n$ terms with $j = k$ are the variances, $\sigma^2$ each. If the readings are independent, every covariance with $j \neq k$ is zero, and
$$ \sigma^2(\bar{q}) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} , \qquad \sigma(\bar{q}) = \frac{\sigma}{\sqrt{n}} . $$ {#eq:rep-var-mean}
You do not know $\sigma$, so put its estimate $s(q_k)$ in its place. The result is the experimental standard deviation of the mean, also called the **standard error** [@jcgm2008gum]:
$$ s(\bar{q}) = \frac{s(q_k)}{\sqrt{n}} . $$ {#eq:rep-standard-error}
For the ten timings of @ex:rep-ten-timings, $s(\bar{q}) = \qty{0.0792}{s}/\sqrt{10} = \qty{0.0250}{s}$. A single timing scatters by 0.079 s; the mean of ten, by 0.025 s.

@eq:rep-standard-error holds under three conditions, and each has its own way to fail:

- The readings are independent: the error of one tells you nothing about the error of the next.
- They come from one distribution: the same centre and the same spread for every reading, as under repeatability conditions.
- The scatter is large against the resolution of the display, so that the readings differ.

Then the spread of the mean falls as $1/\sqrt{n}$. @fig:rep-root-n checks this on simulated timings. To halve $s(\bar{q})$, take four times as many readings; to gain a factor of 10, a hundred times as many.

::: figure fig:rep-root-n {fig=f2-03-root-n width=1 interactive=mean-of-n}
The $1/\sqrt{n}$ law in simulated timings with $\sigma = 0.0707$ s. (a) Histograms of 10 000 means of $n$ timings for $n = 1$, 4 and 16, on one scale: each fourfold increase of $n$ halves the width. (b) The standard deviation of the means against $n$ on logarithmic axes, as dots, and the line $\sigma/\sqrt{n}$ of slope $-1/2$.
:::

::: example ex:rep-how-many (How many timings)
Your timings of one swing have $s(q_k) = 0.0727$ s, from the twenty timings of @fig:rep-opening. How many timings must you average to bring $s(\bar{q})$ below 0.01 s, the resolution of the stopwatch?

*Estimate.* The ratio of 0.07 s to 0.01 s is 7, so you need about $7^2 \approx 50$ timings.

*Solve.* From @eq:rep-standard-error, $s/\sqrt{n} < \qty{0.01}{s}$ needs
$$ n > \left( \frac{\qty{0.0727}{s}}{\qty{0.01}{s}} \right)^2 = 52.9 , $$
so at least 53 timings. (The unrounded $s = 0.072\,712$ s gives the same.)

*Check.* This assumes that $s$ does not change, that your thumb does not tire, and that the timings stay independent. Long before 53 timings, an error that they all share may matter more (@sec:rep-pendulum-timing-lab).
:::

## Where the law stops

Each condition fails in practice, and each failure has a picture (@fig:rep-law-fails).

*The resolution.* If the scatter is much smaller than the resolution, every reading shows the same number. Then $s = 0$, and @eq:rep-standard-error claims a mean with no uncertainty. But the rounding error is the same in every reading, so it does not average away, and the uncertainty of the mean cannot fall below the Type B term $\delta x/\sqrt{12}$ (@sec:ins-rectangular). Panel (a) shows this floor. Only when the scatter exceeds about half the step do the rounding errors become nearly independent. When in doubt, keep both terms.

*A drift.* If the centre moves while you repeat, the readings do not come from one distribution. A stretching thread or a tiring thumb drifts, and the mean of more readings then estimates the average over a longer time. In panel (b) the mean of $n$ readings of a drifting quantity wanders away from the value at the start, and its error stops falling.

*Correlated readings.* Suppose each reading starts from the last one, so that a part of its error carries over. Then the covariances in @eq:rep-var-mean-general are not zero. If every pair of readings has the same correlation coefficient $\rho$,
$$ \sigma^2(\bar{q}) = \frac{\sigma^2}{n} \bigl[ 1 + (n - 1)\rho \bigr] , $$ {#eq:rep-var-mean-rho}
which tends to $\rho\sigma^2$ for large $n$, not to zero. A part of the error that all readings share does not average away. Panel (c) shows a simulation in which each error keeps 80 percent of the last one. With $n = 100$ the spread of the mean is three times larger than $\sigma/\sqrt{n}$, and the value of $s/\sqrt{n}$ from one set of readings does not warn you.

::: figure fig:rep-law-fails {fig=f2-03-law-fails width=1 interactive=law-fails}
Three ways the $1/\sqrt{n}$ law fails. Each panel shows the root-mean-square error of 2000 means of $n$ simulated readings against $n$ on logarithmic axes, with the line $\sigma/\sqrt{n}$ for comparison. In the moving figure, the same error is computed from formulas, not from simulated means. (a) A display with a step of $4\sigma$, and true values spread over one step: the curve levels off at a floor. (b) A centre that drifts by $\sigma/10$ from one reading to the next, with the error taken from the value at the start: the curve turns up. (c) Errors in which each keeps 80 percent of the last: the curve lies above the line by a factor near 3.
:::

Correlation can also help. If the correlation is negative, as when the error of one reading is partly undone in the next, @eq:rep-var-mean-general gives a smaller variance than $\sigma^2/n$. The next example is the most common case.

::: example ex:rep-ten-swings (Ten swings or one swing ten times)
Each click of your thumb has an independent error with the standard deviation $\sigma_\mathrm{c} = 0.05$ s. Compare three ways to find the period $T$. (a) The mean of ten separate timings of one swing. (b) One timing of ten swings, divided by 10. (c) One run of ten swings with a lap button pressed at the end of each swing, and the mean of the ten lap times.

*Estimate.* Two clicks per timing in every case, but (b) divides their error by 10.

*(a).* Each timing has the error $e_\mathrm{stop} - e_\mathrm{start}$, with the standard deviation $\sqrt{2}\,\sigma_\mathrm{c} = 0.0707$ s. The ten timings are independent, so by @eq:rep-var-mean the mean has $\sigma(\bar{T}) = \qty{0.0707}{s}/\sqrt{10} = \qty{0.0224}{s}$.

*(b).* The timing of ten swings has the same two-click error, 0.0707 s, but the period is a tenth of it: $\sigma(T) = \qty{0.0707}{s}/10 = \qty{0.00707}{s}$. This is $\sqrt{10} = 3.16$ times better than (a), with the same effort.

*(c).* The lap $k$ is $T + e_k - e_{k-1}$, where $e_k$ is the error of click $k$. Neighbouring laps share a click with opposite signs, so their covariance is $-\sigma_\mathrm{c}^2$ and their correlation coefficient is $-1/2$. In the mean of the ten laps the inner clicks cancel:
$$ \bar{T} = T + \frac{e_{10} - e_0}{10} , $$
the same as (b). But @eq:rep-standard-error applied to the ten laps would give $\qty{0.0707}{s}/\sqrt{10} = \qty{0.0224}{s}$, too large by $\sqrt{10}$, because it ignores the covariances.

*Check.* Method (b) wins if the period stays the same over ten swings, the swings are counted right, and the click errors do not depend on the length of the timing. A miscount gives an error of 10 percent, which a repeat will show.
:::

::: check chk:rep-standard-error
1. Twenty-five readings have $s = 0.30$ mm. Find $s(\bar{q})$.
2. How many readings bring $s(\bar{q})$ to a third of $s$?
3. Every pair of 100 readings has the correlation coefficient 0.1. By what factor is $\sigma(\bar{q})$ larger than $\sigma/\sqrt{100}$?
:::

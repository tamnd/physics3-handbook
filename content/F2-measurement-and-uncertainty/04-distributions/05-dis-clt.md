---
title: Why so many bells
---

The noise of an accelerometer is the sum of many small effects: the thermal motion of the electrons in its circuits, the jitter of its clock, the rounding of its converter. No one of them is Gaussian. Yet their sum, in @fig:dis-opening, is a bell. The sum of three rounding errors was already close to one (@sec:dis-uniform). This is no accident.

## The central limit theorem

Let a quantity be the sum of $n$ independent errors $e_1, \ldots, e_n$, with means $\mu_i$ and finite variances $\sigma_i^2$. The *central limit theorem* says that as $n$ grows, the distribution of the sum approaches a Gaussian with mean $\sum \mu_i$ and variance $\sum \sigma_i^2$, as long as no one error dominates the variance. The errors may have any shapes, and the shapes may differ. Three conditions carry the theorem:

- the errors are independent;
- each has a finite variance;
- no single error contributes a large part of the total variance, however large $n$ becomes.

The theorem says nothing about how large $n$ must be. That depends on the shapes. Symmetric errors with short tails, such as rounding errors, give a good bell with three or four terms. Skewed errors need many more. @fig:dis-dice-sums shows the sum of the throws of $n$ dice. One die is flat, two give a triangle, and five already give a bell that the Gaussian follows within a few percent of the peak.

::: figure fig:dis-dice-sums {fig=f2-04-dice-sums width=1 interactive=central-limit}
The probabilities of the sum of $n$ fair dice, computed exactly, as bars, for $n = 1$, 2, 5 and 20. The Gaussian of mean $3.5n$ and variance $35n/12$ is drawn over the bars for $n = 2$, 5 and 20.
:::

The theorem also explains why a count of many events is a bell (@fig:dis-poisson-means). Split the time into many short pieces; the count is the sum of the counts in the pieces, which are independent. So a Poisson distribution with a large mean is close to a Gaussian with $\sigma = \sqrt{\mu}$. And it explains Chapter 3: a mean is a sum divided by $n$, so the means of @fig:rep-root-n are close to Gaussian even when single readings are not.

::: example ex:dis-twenty-dice (Twenty dice)
You throw 20 fair dice. Find the probability that their sum is 80 or more, from the Gaussian of the central limit theorem, and compare with the exact value.

*Estimate.* One die has a standard deviation of about 1.7, so the sum has mean 70 and a spread of about $1.7\sqrt{20} \approx 8$. Then 80 is somewhat above one standard deviation out: perhaps 10 percent.

*Solve.* One die has mean 3.5 and variance $35/12 = 2.917$, so the sum has mean 70 and standard deviation $\sqrt{20 \times 2.917} = 7.64$. The sum takes whole values, so take 80 or more as above 79.5: $z = (79.5 - 70)/7.64 = 1.24$. The Gaussian gives $P(z > 1.24) = 0.107$.

*Check.* The exact sum over all throws gives 0.1075. Without the half-step, the Gaussian above $(80 - 70)/7.64 = 1.31$ gives 0.095, 11 percent too low. A sum of whole numbers needs the half-step.
:::

## When the theorem fails

Each condition can fail in a measurement. If one error is much larger than the rest, the sum takes its shape. @fig:dis-no-bell (a) adds ten small rectangular errors to one ten times wider: the histogram keeps a flat top, because the large error carries 91 percent of the variance. This happens when one rounding is far coarser than every other part of a measurement.

If the errors have heavy tails, the variance may not even exist. The Cauchy distribution, the shape of a resonance line and of the ratio of two Gaussian errors, has the density $1/[\pi\gamma(1 + x^2/\gamma^2)]$ for a half-width $\gamma$. Its variance integral of @eq:dis-mean-variance diverges. The mean of $n$ Cauchy readings has the same Cauchy distribution as one reading: averaging does not help at all (@fig:dis-no-bell (b)). Real data are rarely this extreme. But blunders and occasional large errors give tails heavier than a Gaussian, and then a mean is pulled by the far readings more than the theorem suggests.

::: figure fig:dis-no-bell {fig=f2-04-no-bell width=1}
Two sums that do not become a bell, simulated with 100 000 sums each. (a) Ten small rectangular errors of half-width 1 plus one of half-width 10: the histogram of the sum has a flat top and steep sides, beside the dashed Gaussian of the same standard deviation. (b) The means of 1, 10 and 100 Cauchy readings of half-width 1: the three histograms coincide.
:::

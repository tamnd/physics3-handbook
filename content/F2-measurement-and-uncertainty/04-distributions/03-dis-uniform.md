---
title: The rectangular distribution again
---

Chapter 2 gave a rounded reading a rectangular distribution: every value within the half-width $a$ of the reading $r$ is equally likely, and none lies outside (@sec:ins-rectangular). As a density this is
$$ f(x) = \frac{1}{2a} \quad \text{for } r - a < x < r + a , \qquad f(x) = 0 \text{ elsewhere} . $$ {#eq:dis-rectangular}
The height $1/(2a)$ makes the area 1. By @eq:dis-mean-variance the mean is $r$, and the variance is
$$ \sigma^2 = \int_{-a}^{a} \frac{y^2}{2a} \, \mathrm{d}y = \frac{a^2}{3} , $$ {#eq:dis-rectangular-variance}
with $y = x - r$. Its root is the $u = a/\sqrt{3}$ of @eq:ins-rectangular, now derived rather than quoted. The interval $\pm\sigma$ holds 57.7 percent, not 68.3, and $\pm 2\sigma$ holds all of it.

## Sums of rectangular errors

Add two independent rounding errors of the same half-width $a$, and the sum is no longer flat. Both errors near $+a$ is unlikely, while many pairs give a sum near zero. The density of the sum is the triangle of @eq:ins-triangular, with half-width $2a$. Add a third and the triangle rounds into three pieces of parabolas, already close to a bell (@fig:dis-uniform-sums).

For any shapes, the variances of independent errors add (@sec:rep-standard-error). Each rounding error has the variance $a^2/3$, so the sum of $n$ of them has $\sigma^2 = na^2/3$. This is exact. What changes with $n$ is the shape: @sec:dis-clt shows why it tends to a bell.

::: figure fig:dis-uniform-sums {fig=f2-04-uniform-sums width=1}
Sums of rectangular errors, computed from their exact densities. (a) The rectangular density of half-width $a$, with the band $\pm\sigma = \pm a/\sqrt{3}$ shaded: it holds 57.7 percent. (b) The densities of the sum of one, two and three independent rectangular errors of half-width $a$, each against the error in units of $a$. The Gaussian of the same standard deviation is dashed beside the sum of three.
:::

::: example ex:dis-three-rounded (Three rounded lengths)
A shelf is built from three boards, each measured with a ruler that reads to 1 mm and rounds. The rounding errors are independent. Find the standard uncertainty of the total length, the largest possible error, and the probability that the error lies within $\pm\sigma$.

*Estimate.* Each rounding error has $\sigma$ near 0.3 mm, and three add in quadrature to about 0.5 mm.

*Solve.* Each error is rectangular with $a = 0.5$ mm, so by @eq:dis-rectangular-variance its variance is $(0.5~\text{mm})^2/3 = 0.0833$ mm². The sum has $\sigma^2 = 3 \times 0.0833 = 0.25$ mm², so $u = 0.50$ mm. The largest possible error is $3 \times 0.5 = 1.5$ mm, which is $3\sigma$. The density of the sum gives $P(|e| < \sigma) = 2/3 = 0.667$ and $P(|e| < 2\sigma) = 0.958$.

*Check.* A Gaussian of the same $\sigma$ gives 0.683 and 0.954, close to the sum of three. Yet the Gaussian puts 0.27 percent beyond $3\sigma$, and the sum of three puts nothing there. The bell is a good model of the middle, and a poor one of the far tails.
:::

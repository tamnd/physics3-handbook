---
title: Solutions
---

## Check yourself

::: answer chk:lik-ready
1. $P(3 \mid 3) = 3^3 e^{-3}/3! = 4.5\,e^{-3} = 0.224$.
2. The density falls by $e^{-(2/2)^2/2} = e^{-1/2} = 0.607$, so it is 1.65 times lower.
3. Of the squared residuals, the differences between the readings and the model.
4. $x_1 = 1 - (1 - 2)/2 = 1.5$.
:::

::: answer chk:lik-function
1. $L(\mu) = P(0 \mid \mu) = e^{-\mu}$. It falls everywhere, so its largest value is at the edge, $\mu = 0$.
2. $L = 0.2 \times 0.5 = 0.1$ and $\ln L = -2.303$.
3. The factor multiplies $L$ by the same number at every $\theta$. It does not move the maximum, and it cancels in every ratio.
:::

::: answer chk:lik-maximum
1. $\ln L = 12\ln\mu - 3\mu + \text{const}$, so $\hat\mu = 4$, the mean of the counts.
2. The mean of the times, 3 μs.
3. $90.68 - (-1.342)/(-6.181) = 90.68 - 0.217 = 90.463$ GeV.
:::

::: answer chk:lik-least-squares
1. $-2\ln L = S/0.5^2 + \text{const} = 4S + \text{const}$, so both have their minimum at the same parameters.
2. Neyman's: the empty bin is dropped, and the bin of 2 gives 2. Pearson's: $\sqrt{(0 + 4)/2} = 1.41$. Poisson: the mean count, 1.
3. An empty bin would have $u = 0$, and its term $(k - b)^2/k$ would divide by zero.
:::

## The likelihood function

::: answer exr:lik-predict-check
(a) $\mu = 12$. (b) The mean. (c) Too high: the fit gives 2.30 times the true level at $b = 0.5$, and 1.32 times at $b = 1$.
:::

::: solution exr:lik-predict-check
(a) @sec:lik-maximum shows that one count gives $\hat\mu = k$. Most people guess this, and here the guess is right. (b) @eq:lik-lifetime gives the mean. The median of an exponential lies at $\tau\ln 2$, about 30 percent below $\tau$, so it would need a correction. (c) Many people expect a fit to be about right, or a little low because of the low bins. At low levels the empty bins are the bigger effect. Neyman's rule must drop them, and it fits only the bins that happen to hold an event. From $b = 2$ on the error turns: the low bins get large weights and pull the fit down.
:::

::: answer exr:lik-two-bins
(a) $\hat\mu = 10$. (b) $\hat\mu = 20/3 = 6.67$ per run of the first length. (c) The likelihood adds the counts and the times; averaging the rates gives the short run too much weight.
:::

::: solution exr:lik-two-bins
(a) $\ln L = (7\ln\mu - \mu) + (13\ln\mu - \mu) + \text{const} = 20\ln\mu - 2\mu + \text{const}$. The derivative $20/\mu - 2$ is zero at $\mu = 10$. (b) The second factor is now $P(13 \mid 2\mu)$, so $\ln L = 7\ln\mu - \mu + 13\ln(2\mu) - 2\mu + \text{const}$. The term $13\ln 2$ is a constant, and $\ln L = 20\ln\mu - 3\mu + \text{const}$. The derivative is zero at $\hat\mu = 20/3$: all the counts divided by all the time. (c) The second run holds more counts, so its rate is known better. The plain average of the rates weighs the two runs equally, and that throws away part of the information in the long run.
:::

::: answer exr:lik-reparam
(a) $12!/12! = 1$. (b) $10!/12! = 1/132$. (c) The place of the top survives; the area does not.
:::

::: solution exr:lik-reparam
(a) $\int_0^\infty \mu^{12} e^{-\mu}\,\mathrm{d}\mu = 12!$, so the area of $L(\mu)$ is 1. (b) With $\mu = 1/\tau$, the likelihood is $L(\tau) = \tau^{-12} e^{-1/\tau}/12!$. Put $u = 1/\tau$, so that $\mathrm{d}\tau = -\mathrm{d}u/u^2$ and the limits swap. The area becomes $\int_0^\infty u^{12} e^{-u}\,u^{-2}\,\mathrm{d}u/12! = 10!/12! = 1/(12 \times 11) = 1/132$. (c) $\ln L(\tau) = -12\ln\tau - 1/\tau + \text{const}$. The derivative $-12/\tau + 1/\tau^2$ is zero at $\tau = 1/12$, which is $1/\hat\mu$. The place of the maximum moves with the variable, because $L$ takes the same values in the same order. The area changes, because $L$ gains no factor $|\mathrm{d}\mu/\mathrm{d}\tau|$ as a density would. That is why the area of a likelihood means nothing.
:::

::: answer exr:lik-underflow
(a) $-1788$. (b) From about 400 times.
:::

::: solution exr:lik-underflow
(a) As in @ex:lik-muon, $\ln L(\tau) = -n\ln\tau - \sum t_i/\tau$. At $\hat\tau = \bar t$ the second term is $-n\bar t/\bar t = -n$. So $\ln L(\hat\tau) = -n(\ln\hat\tau + 1) = -1000 \times (0.7885 + 1) = -1788$. (b) The product underflows when $\ln L$ falls below $-708.4$. That happens when $n > 708.4/1.7885 = 396$. The sum $\ln L$ has no such limit: $-1788$ is an ordinary `float64`.
:::

## The maximum of the likelihood

::: answer exr:lik-lifetime-hand
(a) $\hat\tau = 1.25$ μs. (b) $-4.893$, $-5.000$ and $-5.273$. (c) 1.11 times and 1.46 times.
:::

::: solution exr:lik-lifetime-hand
(a) The four times add up to 5.0 μs, and their mean is $\hat\tau = 1.25$ μs. (b) $\ln L(\tau) = -4\ln\tau - 5.0/\tau$. At 1.25 μs it is $-0.893 - 4.000 = -4.893$. At 1 μs it is $0 - 5.000 = -5.000$. At 2 μs it is $-2.773 - 2.500 = -5.273$. (c) The ratio of two likelihoods is $e$ to the difference of their logarithms. $e^{0.107} = 1.11$ and $e^{0.380} = 1.46$. Four times do not tell these lifetimes apart well; even under 2 μs, 60 percent above $\hat\tau$, the data are only 1.46 times less probable.
:::

::: answer exr:lik-score-mean
(a) The mean is $\int \partial f/\partial\theta\,\mathrm{d}x = \mathrm{d}(1)/\mathrm{d}\theta = 0$. (b) $-1/\tau + \tau/\tau^2 = 0$. (c) The mean score is $-1/\theta$, because the range of $x$ moves with $\theta$.
:::

::: solution exr:lik-score-mean
(a) The derivative of a logarithm is $\partial\ln f/\partial\theta = (\partial f/\partial\theta)/f$. Multiply by $f$ and integrate over $x$: the mean score is $\int \partial f/\partial\theta\,\mathrm{d}x$. When the limits of $x$ do not depend on $\theta$, the derivative may come out of the integral. That leaves $\mathrm{d}/\mathrm{d}\theta \int f\,\mathrm{d}x$. The integral of a density is 1 for every $\theta$, so its derivative is 0. For $n$ events the score is a sum of $n$ such terms, and its mean is also 0. (b) For $f = e^{-t/\tau}/\tau$, $\ln f = -\ln\tau - t/\tau$ and the score of one event is $-1/\tau + t/\tau^2$. The mean of $t$ is $\tau$, so the mean score is $-1/\tau + 1/\tau = 0$. (c) Here $\ln f = -\ln\theta$ for every $x$ in range, so the score is $-1/\theta$ for every event, and so is its mean. The argument of (a) fails at the step that moves the derivative out of the integral. The upper limit $\theta$ moves too, and the rule for differentiating an integral then adds the term $f(\theta \mid \theta) = 1/\theta$. The likelihood of such a density has its maximum at an edge, the largest $x$, where the score is not zero.
:::

::: hint exr:lik-score-mean
Write the score as $(\partial f/\partial\theta)/f$, so that the factor $f$ of the mean cancels.
:::

::: answer exr:lik-newton-z
(a) From 85 GeV to about $-2250$ GeV; from 90.68 GeV to 90.463 GeV; from 96 GeV to 92.96 GeV. (b) At 90.68 and 96 GeV, where $S' < 0$. (c) Newton's method seeks a zero of $S$ whatever its slope; with $S' > 0$ that zero is a minimum of $\ln L$.
:::

::: solution exr:lik-newton-z
(a) Each step is $M - S/S'$. From 85 GeV: $85 - 16.266/0.00697 = 85 - 2334 \approx -2250$ GeV. From 90.68 GeV: $90.68 - 0.217 = 90.463$ GeV. From 96 GeV: $96 - (-12.572)/(-4.135) = 96 - 3.04 = 92.96$ GeV. (b) $\ln L$ curves downward, like the top of a hill, where its second derivative $S'$ is negative. That holds at 90.68 and at 96 GeV. At 85 GeV $\ln L$ curves upward. (c) At 85 GeV the score is positive, so $\ln L$ rises toward larger $M$, where the maximum is. But the tangent of $S$ rises too, so it meets zero to the left. Newton's method follows the tangent and walks away from the maximum. A zero of $S$ with $S' > 0$ is a minimum of $\ln L$, and that is what the method seeks here. The near-zero slope makes the step huge as well.
:::

## Least squares from the likelihood

::: answer exr:lik-weighted-mean
(a) $\hat\mu = \sum (y_i/u_i^2) / \sum (1/u_i^2)$. (b) Each term of $\chi^2$ has the second derivative $2/u_i^2$. (c) $\hat\mu = 9.86$.
:::

::: solution exr:lik-weighted-mean
(a) With $g = \mu$, @eq:lik-chi2 gives $-2\ln L = \sum (y_i - \mu)^2/u_i^2 + \text{const}$. Its derivative with respect to $\mu$ is $-2\sum (y_i - \mu)/u_i^2$. It is zero when $\mu \sum 1/u_i^2 = \sum y_i/u_i^2$, which is @eq:cmb-wmean. (b) Differentiate once more: the second derivative of $-2\ln L$ is $2\sum 1/u_i^2$, so that of $\ln L$ is $-\sum 1/u_i^2$. The larger the weights, the sharper the top. (c) The weights are $1/0.1^2 = 100$ and $1/0.2^2 = 25$. Then $\hat\mu = (100 \times 9.8 + 25 \times 10.1)/125 = 1232.5/125 = 9.86$. It lies closer to the more precise reading.
:::

::: answer exr:lik-mass-width
(a) 0.577 GeV. (b) It is $\sigma/\sqrt{n} = 2/\sqrt{12}$. (c) It halves, to 0.289 GeV.
:::

::: solution exr:lik-mass-width
(a) Set $n(M - \hat M)^2/(2\sigma^2) = \tfrac{1}{2}$. Then $|M - \hat M| = \sigma/\sqrt{n} = 2/\sqrt{12} = 0.577$ GeV. (b) It is the same number: the standard uncertainty of a mean of $n$ readings, each with the standard deviation $\sigma$. The fall of $\ln L$ by $\tfrac{1}{2}$ will become a general rule for intervals later in this chapter. (c) Four times the events halves the distance, to $2/\sqrt{48} = 0.289$ GeV.
:::

::: answer exr:lik-three-levels
(a) 1.5, 2.24 and 2. (b) 1.5, 1.83 and 1.33. (c) Neyman's, because it drops the empty bin.
:::

::: solution exr:lik-three-levels
(a) Neyman's: two bins, $\sum 1/k_i = 1 + 1/3 = 4/3$, so $\hat b = 2/(4/3) = 1.5$. Pearson's: $\hat b = \sqrt{(1 + 9)/2} = \sqrt 5 = 2.24$. Poisson: the mean count, $(1 + 3)/2 = 2$. (b) Neyman's must drop the empty bin, so $\hat b$ stays 1.5. Pearson's: $\sqrt{10/3} = 1.83$. Poisson: $4/3 = 1.33$. (c) An empty bin is a measurement. It says that the level is probably low there. A rule that ignores it fits only the bins that happened to catch events, and comes out too high when the level is low.
:::

::: answer exr:lik-pearson-bias
(a) $\mathrm{d}\chi^2/\mathrm{d}b = N - \sum k_i^2/b^2 = 0$. (b) $\hat b \approx \sqrt{b + b^2} = b\sqrt{1 + 1/b}$. (c) 1.73, 1.41 and 1.10, against 1.69, 1.39 and 1.09 from the toys.
:::

::: solution exr:lik-pearson-bias
(a) Expand the square: $\chi^2(b) = \sum k_i^2/b - 2\sum k_i + N b$, for $N$ bins. The derivative is $-\sum k_i^2/b^2 + N$. It is zero when $b^2 = \sum k_i^2/N$, the mean of the $k_i^2$. (b) For many bins the mean of the $k_i^2$ is close to its expected value $b + b^2$. Then $\hat b \approx \sqrt{b + b^2}$, and $\hat b/b \approx \sqrt{1 + 1/b}$. (c) $\sqrt 3 = 1.73$, $\sqrt 2 = 1.41$ and $\sqrt{1.2} = 1.10$. The toys give a little less, because each fit takes the square root of its own mean of $k_i^2$. The mean of a square root is smaller than the square root of the mean, since the square root curves downward.
:::

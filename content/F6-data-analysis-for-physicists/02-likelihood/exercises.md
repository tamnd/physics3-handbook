---
title: Exercises
---

## The likelihood function

::: exercise exr:lik-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Which Poisson mean makes 12 counts most probable? (b) Is the best lifetime from decay times their mean or their median? (c) Look up $b = 0.5$ and $b = 1$ in the table of toys in @sec:lik-least-squares. Did the fit with $u = \sqrt{k}$ come out too low or too high? Where your guess was off, say which idea of the chapter you had missed.
:::

::: exercise exr:lik-two-bins {level=1 kind=computation}
A source is counted twice. (a) The two runs have the same length and give 7 and 13 counts. Write $\ln L(\mu)$ for the common mean $\mu$ per run and find $\hat\mu$. (b) Now the second run lasts twice as long, so its mean is $2\mu$. Find $\hat\mu$ again. (c) Someone averages the two rates, 7 and $13/2$, and gets 6.75. Why does the likelihood give a different answer?
:::

::: exercise exr:lik-reparam {level=2 kind=derivation}
One run gives 12 counts. (a) Show that the area under $L(\mu) = \mu^{12} e^{-\mu}/12!$ from 0 to $\infty$ is 1. (b) Write the likelihood as a function of $\tau = 1/\mu$. Show that its area over $\tau$ is $1/132$. Hint: substitute $u = 1/\tau$ and use $\int_0^\infty u^n e^{-u}\,\mathrm{d}u = n!$. (c) Show that its largest value is at $\tau = 1/12$. Which property survives the change of variable, and which does not?
:::

::: exercise exr:lik-underflow {level=1 kind=computation}
A thousand decay times have the mean 2.2 μs. (a) Show that $\ln L$ at its top is $-n(\ln\hat\tau + 1)$, with $\hat\tau$ in μs, and evaluate it. (b) The smallest normal `float64` is about $2.2 \times 10^{-308}$, whose logarithm is $-708.4$. From how many such decay times on does the product $L$ underflow?
:::

## The maximum of the likelihood

::: exercise exr:lik-lifetime-hand {level=1 kind=computation}
Four muons decay after 0.5, 1.2, 2.9 and 0.4 μs. (a) Find $\hat\tau$. (b) Evaluate $\ln L$ at $\hat\tau$, at 1 μs and at 2 μs. (c) How many times more probable are the four times under $\hat\tau$ than under 1 μs, and than under 2 μs?
:::

::: exercise exr:lik-score-mean {level=3 kind=derivation}
Let $f(x \mid \theta)$ be a density whose range of $x$ does not depend on $\theta$. (a) Show that the mean of the score of one event, $\int (\partial \ln f/\partial\theta)\, f\,\mathrm{d}x$, is zero at the true $\theta$. (b) Check the result for the exponential density of the lifetime. (c) Take the uniform density $f(x \mid \theta) = 1/\theta$ on $0 \le x \le \theta$. Compute the mean score and explain why the argument of (a) fails.
:::

::: exercise exr:lik-newton-z {level=2 kind=computation}
The score of the 47 Z events and its slope take these values:

| $M$ (GeV) | 85 | 90.68 | 96 |
| --- | --- | --- | --- |
| $S(M)$ (GeV⁻¹) | 16.266 | $-1.342$ | $-12.572$ |
| $S'(M)$ (GeV⁻²) | 0.00697 | $-6.181$ | $-4.135$ |

(a) Take one Newton step from each value. (b) At which of the three starts is $\ln L$ shaped like a hill? (c) Why does a positive $S'$ send Newton's method the wrong way, even when the step is small?
:::

## Least squares from the likelihood

::: exercise exr:lik-weighted-mean {level=2 kind=derivation}
Readings $y_i$ of one quantity $\mu$ have different standard uncertainties $u_i$. (a) From @eq:lik-chi2, show that $\hat\mu$ is the weighted mean of @eq:cmb-wmean. (b) Show that $\mathrm{d}^2\ln L/\mathrm{d}\mu^2 = -\sum 1/u_i^2$. (c) Find $\hat\mu$ for the readings $9.8 \pm 0.1$ and $10.1 \pm 0.2$.
:::

::: exercise exr:lik-mass-width {level=1 kind=computation}
Use @eq:lik-gauss-parabola for the 12 events of the window, with $\sigma = 2$ GeV. (a) How far from $\hat M$ has $\ln L$ fallen by $\tfrac{1}{2}$? (b) Compare the answer with $\sigma/\sqrt{n}$. (c) How would the distance change with 48 events?
:::

::: exercise exr:lik-three-levels {level=2 kind=computation}
Two bins hold 1 and 3 counts. (a) Find the flat level by Neyman's chi-square, by Pearson's chi-square and by the Poisson likelihood. (b) Add a third bin that holds 0 counts and find the three levels again. (c) Which rule did the empty bin not change, and why is that a fault?
:::

::: exercise exr:lik-pearson-bias {level=2 kind=derivation}
(a) Show that $\chi^2(b) = \sum (k_i - b)^2/b$ is smallest where $b^2$ equals the mean of the $k_i^2$. (b) For Poisson counts with the mean $b$, the mean of $k^2$ is $b + b^2$. Show that $\hat b/b$ is then close to $\sqrt{1 + 1/b}$. (c) Evaluate it at $b = 0.5$, 1 and 5, and compare with the table of toys in @sec:lik-least-squares. Why do the toys come out a little lower?
:::

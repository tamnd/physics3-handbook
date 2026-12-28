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

## Histograms and single events

::: exercise exr:lik-narrow-bins {level=2 kind=derivation}
Start from the binned likelihood @eq:lik-binned with $\nu_j = n f(m_j \mid \theta)\, w$. (a) Let the bins become so narrow that each holds 0 or 1 events. Show that $\ln L$ becomes @eq:lik-unbinned plus terms that do not depend on $\theta$. (b) The empty bins added $-n$ in all. Suppose instead that the expected number of events $\nu$ is itself a parameter, as when a rate is measured. Which term then stays in $\ln L$?
:::

::: exercise exr:lik-cms-window {level=2 kind=computation}
The fit of @ex:lik-cms-peak gave $\hat M = 124.64$ GeV and $\hat s = 0.253$ for 28 events, with $\sigma = 2$ GeV. (a) How many background events does the fit expect in the window of Chapter 1, from 121 to 130 GeV? (b) What fraction of the peak lies in that window? (c) How many events in all does the fit expect there? Chapter 1 counted 12.
:::

::: exercise exr:lik-edge-area {level=1 kind=computation}
The factor $A(M)$ of @eq:lik-peak-bg is the area of a Gaussian of width 2 GeV between 110 and 150 GeV. (a) Find $A$ for $M$ = 110, 111 and 112 GeV. (b) A program leaves out $A(M)$. For a peak at 111 GeV with $s = 0.5$, what is the area of its density? Which values of $M$ will such a program avoid?
:::

## Intervals from the likelihood

::: exercise exr:lik-poisson-four {level=1 kind=computation}
A bin holds 4 counts. (a) Give the interval $\hat\mu \pm \hat\sigma$ from the curvature. (b) Find the likelihood interval from @eq:lik-half. Check one end by putting it back into $\ln L$. (c) Which side is longer, and why?
:::

::: exercise exr:lik-lifetime-expand {level=2 kind=derivation}
For $n$ decay times with mean $\hat\tau$, write $x = \tau/\hat\tau$. (a) Show that $\ln L(\tau) - \ln L(\hat\tau) = -n(\ln x + 1/x - 1)$. (b) Expand $\ln x + 1/x - 1$ to the third power of $x - 1$. Show that the ends of the likelihood interval lie near $\hat\tau (1 \pm 1/\sqrt{n} + 2/3n)$. (c) Evaluate for the 20 times of @ex:lik-muon, and compare with 1.81 and 2.84 μs.
:::

::: exercise exr:lik-rate-interval {level=2 kind=derivation}
Use the 20 decay times of @ex:lik-muon, with $\hat\tau = 2.25$ μs. (a) Write $\ln L$ as a function of the rate $\lambda = 1/\tau$ and find $\hat\lambda$. (b) Show that $\ln L(\lambda) - \ln L(\hat\lambda)$ at $\lambda = 1/\tau$ equals $\ln L(\tau) - \ln L(\hat\tau)$. What is the likelihood interval of $\lambda$? (c) Find the interval of $\lambda$ from the curvature in $\lambda$. Then find it from the curvature in $\tau$, $\hat\tau \pm \hat\tau/\sqrt{20}$, turned upside down. Why do the two disagree, while the likelihood interval is the same either way?
:::

::: exercise exr:lik-z-gap {level=1 kind=computation}
Use the table of @ex:lik-z-gap. (a) For $\sigma_\mathrm{det}$ = 0.9 and 2.1 GeV, find $z = \sqrt{2\Delta}$ from the fall $\Delta$ at the mass of the Z. Find the probability that a Gaussian lands that far from its mean or farther, on either side. (b) The largest resolution makes the gap least surprising. Why may we not pick the resolution for that reason?
:::

::: exercise exr:lik-cramer-rao {level=3 kind=derivation}
(a) For $n$ decay times, show that the mean of $-\mathrm{d}^2\ln L/\mathrm{d}\tau^2$ over many data sets is $I = n/\tau^2$. Show that the variance of $\hat\tau = \bar t$ equals the bound $1/I$. (b) Another estimate is $\tilde\tau = (\text{median of the times})/\ln 2$. For large $n$, the median of a density $f$ scatters with the variance $1/(4n f(m_0)^2)$, where $m_0$ is the true median. Show that the variance of $\tilde\tau$ is about $2.08\,\tau^2/n$. (c) How many more muons does $\tilde\tau$ need to reach the precision of $\hat\tau$?
:::

## Testing an estimate with toys

::: exercise exr:lik-pull-meaning {level=1 kind=context}
Three fits are tested with 1000 toys each. Say what each result tells about the fit. (a) The pulls have the mean 0.5 and the standard deviation 1.0. (b) They have the mean 0 and the standard deviation 0.5. (c) They have the mean 0 and the standard deviation 1.0 in the middle, but 3 percent of them lie beyond 5.
:::

::: exercise exr:lik-coverage-one {level=2 kind=computation}
The likelihood intervals of the counts 0 to 4 are 0 to 0.5, 0.302 to 2.358, 0.898 to 3.765, 1.584 to 5.080 and 2.318 to 6.346. (a) Which of them hold $\mu = 2$? (b) Compute the coverage at $\mu = 2$, and compare with @fig:lik-coverage. (c) Why does no count from 4 up cover $\mu = 2$?
:::

::: exercise exr:lik-rate-bias {level=2 kind=derivation}
The sum $T$ of $n$ decay times has the density $T^{n-1} e^{-T/\tau}/((n-1)!\,\tau^n)$. (a) Show that the mean of $\hat\lambda = n/T$ is $n/((n-1)\tau)$. Use $\int_0^\infty T^{k} e^{-T/\tau}\,\mathrm{d}T = k!\,\tau^{k+1}$. (b) Compare with `TestRateBias` for $n = 5$. (c) How many decay times keep the bias of the rate at 1 percent or less?
:::

## Lab: the mass of the peak

::: exercise exr:lik-lab-width {level=2 kind=context}
In the lab, the width of the peak moved $\hat M$ from 125.41 GeV ($\sigma = 1.5$ GeV) to 124.25 GeV ($\sigma = 2.5$ GeV). (a) Take half that spread as a systematic uncertainty. (b) Take the statistical uncertainty as the mean of the two sides of the interval of the main fit, $+1.41$ and $-1.33$ GeV. Add the two in quadrature. (c) Compare with the total of the CMS paper of 2012, $\pm 0.4$ (stat) and $\pm 0.5$ (syst) GeV. Does your result agree with 125.20 GeV?
:::

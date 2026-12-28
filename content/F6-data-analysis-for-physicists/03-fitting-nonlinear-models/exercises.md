---
title: Exercises
---

## Models that are not lines

::: exercise exr:nlf-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Look up the table of toys in @sec:nlf-models. Did the line through $(t, \ln y)$ do as well as the fit of the curve? (b) What does it mean that a fit has converged, by the rule of @sec:nlf-gauss-newton? (c) What is the sign of the correlation of the height and the width in @sec:nlf-covariance? Where your guess was off, say which idea of the chapter you had missed.
:::

::: exercise exr:nlf-linear-or-not {level=1 kind=derivation}
Which of these models are linear in their parameters? (a) $y = a \sin \omega t + b \cos \omega t$, with $\omega$ known and the parameters $a$ and $b$. (b) $y = C \sin(\omega t + \varphi)$, with $\omega$ known and the parameters $C$ and $\varphi$. (c) $y = a/(1 + bx)$. (d) $y = a x^b$. For each model that is not linear, say whether a change of the parameters or a transformation of $y$ makes it linear, and what that costs.
:::

::: exercise exr:nlf-weighted-log {level=2 kind=computation}
A line is fitted through the points $(t_i, \ln y_i)$ of a decay, with the weights of F2. (a) Use @eq:lsq-u-ln to show that the weight of a point is $y_i^2/u_i^2$. (b) In the simulated decay the first reading is 0.989 and the reading at 2.2 s is 0.039, both with $u = 0.02$. How many times larger is the weight of the first? (c) The weights use the readings $y_i$, not the true values. Explain why a reading that came out low then gets too small a weight, and which way that pushes the fitted decay time.
:::

::: exercise exr:nlf-slices-limits {level=2 kind=derivation}
Hold $A$ fixed in the decay model and let $\tau$ vary. (a) Show that as $\tau \to 0$ the chi-square tends to $(y_1 - A)^2/u^2 + \sum_{i \ge 2} y_i^2/u^2$, where reading 1 is the one at $t = 0$. (b) Show that as $\tau \to \infty$ it tends to $\sum_i (y_i - A)^2/u^2$. (c) Explain why these limits make the slice of @fig:nlf-slices level off on both sides, and why a curve that levels off has no single formula for its minimum.
:::

## Gauss-Newton and Levenberg-Marquardt

::: exercise exr:nlf-gn-hand {level=1 kind=computation}
A decay $y = e^{-t/\tau}$ with $A = 1$ known is read at $t = 0.5$, 1 and 1.5 s, giving $y = 0.54$, 0.30 and 0.15, each with the same $u$. (a) Take one step of Gauss-Newton from $\tau = 1$ s with @eq:nlf-gn. Keep five digits. (b) Take two more steps. By what factor does each step shrink the distance to the minimum? (c) Take one step from $\tau = 4$ s instead. Where does it land, and why?
:::

::: exercise exr:nlf-lm-limit {level=3 kind=derivation}
Write $\mathsf{A} = \mathsf{J}^\mathsf{T}\mathsf{J}$, $\mathsf{D} = \mathrm{diag}\,\mathsf{A}$ and $\mathbf{g} = \mathsf{J}^\mathsf{T}\mathbf{r}$, so that @eq:nlf-lm reads $(\mathsf{A} + \lambda \mathsf{D})\delta = \mathbf{g}$. (a) Show that for large $\lambda$ the step is $\delta = \mathsf{D}^{-1}\mathbf{g}/\lambda$ plus terms of order $1/\lambda^2$. (b) Show that then $\chi^2(\theta + \delta) - \chi^2(\theta) = -2\,\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g}/\lambda$ plus terms of order $1/\lambda^2$, so a large enough $\lambda$ lowers $\chi^2$ unless $\mathbf{g} = 0$. (c) A parameter is given in other units, $\theta_j \to c\,\theta_j$. Show that the step of LM changes in the same way, so it does not depend on the units. Would that hold with $\lambda$ times the unit matrix in place of $\mathsf{D}$?
:::

::: exercise exr:nlf-eckerle-start {level=2 kind=computation}
Find starting values for Eckerle4 from a look at @fig:nlf-opening. The largest reading is 0.3698 at 451.5 nm, and the readings fall to half of it at about 446.6 and 456.4 nm. (a) Show that the full width at half maximum of the line of @eq:nlf-eckerle is $2\sqrt{2\ln 2}\, b_2$. (b) Estimate $b_3$, $b_2$ and $b_1$, and compare them with the certified values 451.54, 4.0888 and 1.5544. (c) From the first start of NIST, $b_2 = 10$ and $b_3 = 500$, how large is the model at 451.5 nm compared with its top? And from the second start, $b_2 = 5$ and $b_3 = 450$?
:::

## The covariance from the curvature

::: exercise exr:nlf-line-cov {level=2 kind=derivation}
Fit the line $g = A + Bx$ with the weights $w_i = 1/u_i^2$. (a) Show that $\mathsf{J}^\mathsf{T}\mathsf{J}$ has the entries $W = \sum w_i$, $\sum w_i x_i$ and $\sum w_i x_i^2$, and that the second sum of @eq:nlf-curvature is zero. (b) Invert it and show that the result is @eq:lsq-u-a, @eq:lsq-u-b and @eq:lsq-u-ab. Use $\sum w_i x_i^2 = S_{xx} + W\bar{x}_\mathrm{w}^2$. (c) Why is the covariance from the curvature exact for a line, and only close for a decay?
:::

::: exercise exr:nlf-hand-cov {level=1 kind=computation}
Return to the three readings of @exr:nlf-gn-hand, now with $u = 0.02$ on each. The minimum is at $\tau = 0.8136$ s. (a) Compute the column $\mathsf{J}$ there, with the factor $1/u$. (b) Find $u(\tau)$ by @eq:nlf-cov. (c) The chi-square at the minimum is 0.31 for one degree of freedom less than the readings. Should $u(\tau)$ be scaled?
:::

::: exercise exr:nlf-area {level=2 kind=computation}
The area under the resonance curve of @eq:nlf-lorentz is $\tfrac{\pi}{2} H\Gamma$. (a) Show this by integrating over all $f$. (b) From the fit of @sec:nlf-covariance, $H = 0.99909$, $\Gamma = 3.99061$ Hz, $u(H) = 0.015944$, $u(\Gamma) = 0.090075$ Hz and $r(H, \Gamma) = -0.7056$. Find the area and its uncertainty with @eq:cov-law. (c) Find the uncertainty again with the correlation left out. By what factor does the correlation shrink it?
:::

::: exercise exr:nlf-glass-decay {level=2 kind=context}
When a glass rings freely, its sound dies as $e^{-t/\tau}$. The power spectrum of such a sound is the resonance curve of @eq:nlf-lorentz with $\Gamma = 1/(\pi\tau)$. (a) For the fit of @sec:nlf-covariance, find $\tau$ and the number of cycles $f_0\tau$ in that time. Show that it is $Q/\pi$. (b) A good wine glass rings for about a second. Take $\tau = 1$ s at 880 Hz and find $\Gamma$ and $Q$. (c) A scan in steps of 1 Hz, as in the simulated resonance, would put how many readings within that width? What step would you choose?
:::

::: exercise exr:nlf-scale {level=1 kind=computation}
Someone fits Eckerle4 with the uncertainty $u = 0.001$ on every reading. The sum of squared residuals is $1.4636 \times 10^{-3}$, for 35 readings and 3 parameters. (a) Find $\chi^2$ and $\chi^2/\nu$. (b) What uncertainty of a reading would make $\chi^2/\nu = 1$? (c) Give two different explanations of the large $\chi^2/\nu$. Which one do the residuals of @fig:nlf-residuals support?
:::

::: exercise exr:nlf-runs {level=3 kind=computation}
Of the 35 residuals of Eckerle4, 28 are positive and 7 negative, and they form 7 runs. (a) Find the expected number of runs with @eq:gof-runs. (b) For signs in random order the variance of the number of runs is $2n_+n_-(2n_+n_- - n)/[n^2(n-1)]$, with $n = n_+ + n_-$. How many standard deviations below its expected value is the number of runs? (c) The first 14 residuals, from 400 to 444 nm, are all positive. What does that say about the shape of the line, compared with a Gaussian?
:::

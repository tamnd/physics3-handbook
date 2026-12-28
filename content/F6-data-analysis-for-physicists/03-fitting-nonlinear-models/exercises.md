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

## Local minima and flat valleys

::: exercise exr:nlf-profile {level=2 kind=derivation}
Hold $f$ fixed in the damped sine of @eq:nlf-ring and write $g_i = e^{-t_i}\cos(2\pi f t_i)$, so that the model is $A g_i$. All readings have the same $u$. (a) Show that the best $A$ is $\hat A(f) = \sum_i y_i g_i / \sum_i g_i^2$. (b) Show that the profile is
$$ \chi^2(f) = \frac{1}{u^2} \left[ \sum_i y_i^2 - \frac{\left( \sum_i y_i g_i \right)^2}{\sum_i g_i^2} \right] . $$
(c) The first term is $\chi^2$ with $A = 0$, 2455.2 for the simulated ring. Explain why the profile stays a little below that value far from 2 Hz, and why its dips there cannot fall much lower.
:::

::: exercise exr:nlf-sign-count {level=1 kind=computation}
The readings of the simulated ring change sign 8 times in the first 2 s, and 16 times in all 3 s. (a) What frequency does each count give, if a cosine at $f$ changes sign $2f$ times each second? (b) The true wave changes sign 12 times in 3 s. Where do the 4 extra changes come from? Compare $e^{-t}$ with $u = 0.05$ near $t = 3$ s. (c) Into which valley of @sec:nlf-traps does each estimate lead LM?
:::

::: exercise exr:nlf-mgh09-pole {level=2 kind=computation}
The false minimum of MGH09 is $\mathbf{b} = (0.2254, -0.4148, -0.0245, -0.1780)$, and the readings at $x = 0.25$ and 0.5 are 0.0844 and 0.1600. (a) Find where the curve of @eq:nlf-mgh09 is zero and where it has a pole, for $x > 0$. (b) Evaluate the false curve at $x = 0.25$, 0.43 and 0.5. Compare with the readings and with the certified curve, which gives 0.0928 and 0.1489 at 0.25 and 0.5. (c) Which of the rules of @sec:nlf-traps would have caught this fit?
:::

## Certified answers

::: exercise exr:nlf-misra-start {level=1 kind=context}
Choose a start for Misra1a from the readings, as in @ex:nlf-misra. (a) The first reading is $y = 10.07$ at $x = 77.6$. Use $1 - e^{-b_2 x} \approx b_2 x$ to estimate $b_1 b_2$. (b) The readings still rise at $x = 760$, where $y = 81.78$. Take $b_1 = 250$ and find $b_2$ from (a). Compare with the second start of NIST, $(250, 5 \times 10^{-4})$. (c) LM needs 5 steps from the second start and 37 from the first. What does that say about a start taken from the readings?
:::

::: exercise exr:nlf-half-digits {level=3 kind=derivation}
Near its minimum, the sum of squares of Misra1a, with $b_2$ at its best for each $b_1$, is $S(b_1) = S_\mathrm{min} + (b_1 - \hat b_1)^2/\sigma_1^2$, where $\sigma_1$ is the standard deviation of $b_1$ for $u = 1$. Here $S_\mathrm{min} = 0.12455$. (a) The certified standard deviation of $b_1$, 2.707, is scaled by $s = 0.1019$. Find $\sigma_1$. (b) The computer rounds $S$ to about $10^{-16}$ of its size. How far can $b_1$ move before $S$ changes by more than that? How many digits of $b_1 = 238.94$ is that? (c) Compare with the 9.6 digits of LM, and explain why Gauss-Newton, which solves $\mathsf{J}^\mathsf{T}\mathsf{J}\,\delta = \mathsf{J}^\mathsf{T}\mathbf{r}$ without comparing sums, can do better.
:::

## Lab: the ring of a glass

::: exercise exr:nlf-glass-q {level=1 kind=computation}
The fit of the held glass gives $f_0 = 783.85 \pm 0.049$ Hz and $\Gamma = 12.20 \pm 0.105$ Hz, with a correlation close to 0. (a) Find $Q$ and $u(Q)$ with @eq:cov-law. (b) Find $\tau = 1/(\pi\Gamma)$ and $u(\tau)$. (c) The simulation used $Q = 65.3$ and $\tau = 26.5$ ms. How many standard uncertainties away are the fitted values?
:::

::: exercise exr:nlf-block {level=2 kind=context}
A phone takes a block of $N$ samples at 48 000 samples per second. The block lasts $N/48\,000$ s, and its bins lie $48\,000/N$ Hz apart. (a) The glass on its stem has $\Gamma = 0.80$ Hz. How long a block puts five bins within $\Gamma$, and how many samples is that? (b) The ring of that glass has $\tau = 0.398$ s. By what factor has its amplitude fallen at the end of such a block, and what fills most of the block? (c) Explain why a fit of the ring in time suits this glass better than a fit of its spectrum.
:::

::: exercise exr:nlf-exact-line {level=3 kind=derivation}
The spectrum of the whole ring is $a(f) = a_0\Gamma f_0/\sqrt{D}$ with $D = (f_0^2 + \Gamma^2/4 - f^2)^2 + \Gamma^2 f^2$ (@sec:nlf-resonance-lab). (a) For $f$ close to $f_0$ and $\Gamma \ll f_0$, write $f_0^2 - f^2 \approx 2f_0(f_0 - f)$ and $\Gamma^2 f^2 \approx \Gamma^2 f_0^2$. Show that $a(f)$ becomes @eq:nlf-line. (b) Show that the top of the exact form lies at $f = \sqrt{f_0^2 - \Gamma^2/4}$. How far below $f_0$ is that for the held glass, $f_0 = 784$ Hz and $\Gamma = 12$ Hz? (c) The fit of @eq:nlf-line to the noiseless spectrum puts the centre 0.08 Hz low. Is the shift of the top enough to explain that?
:::

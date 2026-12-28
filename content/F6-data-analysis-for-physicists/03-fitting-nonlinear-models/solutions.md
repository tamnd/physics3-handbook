---
title: Solutions
---

## Check yourself

::: answer chk:nlf-ready
1. The means are $\bar{x} = 1$ and $\bar{y} = 8/3$. Then $B = 3/2 = 1.5$ and $A = 8/3 - 1.5 = 7/6 \approx 1.17$.
2. $u(\ln y) = u(y)/y = 0.02/0.05 = 0.4$.
3. $-2\ln L = \chi^2 + \text{const}$, so the smallest $\chi^2$ is the largest likelihood.
4. $r = -0.01/(0.1 \times 0.2) = -0.5$.
:::

::: answer chk:nlf-models
1. The first two are linear: $a + bx^2$ has the functions 1 and $x^2$, and $a e^{-x} + b$ has $e^{-x}$ and 1. The third, $a e^{-bx}$, is not, since $b$ sits in the exponent.
2. The logarithm of a number at or below zero does not exist.
3. The weight of $\ln y$ is $y^2/u^2$, so the ratio is $(1/0.04)^2 = 625$.
:::

::: answer chk:nlf-gauss-newton
1. The model is linear in $\theta$, so one step lands on the least-squares answer from any start: $\theta = \sum x_i^2 y_i / \sum x_i^4 = (1.2 + 14.4)/(1 + 16) = 15.6/17 = 0.918$.
2. The step is refused, and the parameters stay where they were. $\lambda$ is multiplied by 10, and a shorter step is tried from the same point.
3. Near its minimum $\chi^2$ changes with the square of a step. So it cannot tell apart two points closer than the square root of the rounding error, about $10^{-8}$. Steps below that wander in the rounding noise, and a fit that waits for $10^{-12}$ may never stop.
:::

::: answer chk:nlf-covariance
1. $\mathsf{H} = \tfrac{1}{2} \times 800 = 400$, so $u(\theta) = 1/\sqrt{400} = 0.05$.
2. $u^2(a + b) = 0.01 + 0.04 + 2(-0.5)(0.1)(0.2) = 0.03$, so $u(a + b) = 0.17$.
3. No. $\chi^2/\nu = 1.1$, and for $\nu = 40$ it scatters by $\sqrt{2/40} = 0.22$ about 1. The uncertainties are known, and the value agrees with them.
:::

::: answer chk:nlf-traps
1. $\chi^2/\nu = 22.5$, so the fit is probably at a false minimum, or the model is wrong. Plot the curve over the readings, and fit again from several starts, one of them from a count of the sign changes.
2. A cosine at $f$ changes sign $2f$ times each second, so $f \approx 20/(2 \times 4) = 2.5$ Hz.
3. The readings carry no uncertainties, so there is no $\nu$ to compare the sum of squares with. A sum 38% too large looks like any other fit.
:::

::: answer chk:nlf-nist
1. $|v - c|/|c| = 0.00002918/238.94 = 1.22 \times 10^{-7}$, so 6.9 digits.
2. At the bottom of the valley the sum of squares changes with the square of a change of the parameters. An error of $10^{-7}$ in a parameter moves the sum by only about $10^{-14}$ of itself.
3. Not in general. It gets more digits when it converges, because it takes the last small step. But it failed from three of the six starts, and it converged to a false minimum without warning.
:::

::: answer chk:nlf-glass
1. $Q = 880/8 = 110$ and $\tau = 1/(8\pi) = 39.8$ ms.
2. The bins lie $48\,000/8192 = 5.86$ Hz apart, so the width of 8 Hz spans less than two bins. The fit would rest on two or three bins and could not fix the width well.
3. The amplitudes of the phone carry no stated uncertainty, so the scatter about the fit is the only estimate of it. The simulated resonance had a known $u = 0.02$.
:::

## Models that are not lines

::: answer exr:nlf-predict-check
(a) Worse: biased low and four times as wide. (b) Only that the last step was smaller than $10^{-8}$ of each parameter. (c) Negative: a taller peak goes with a narrower one.
:::

::: solution exr:nlf-predict-check
(a) In 2000 toys the line through $(t, \ln y)$ gives the mean 0.776 s and the spread 0.059 s. The fit of the curve gives 0.8001 s and 0.0152 s. The line is biased low and scatters four times as much. (b) By @sec:nlf-gauss-newton, converged means that the steps became small, nothing more. From the first start of NIST the steps of Eckerle4 never became small; from other starts a fit could stop on a false minimum. (c) $r(H, \Gamma) = -0.71$. The readings fix the area $\tfrac{\pi}{2}H\Gamma$ well, so a height that comes out too large goes with a width that comes out too small.
:::

::: answer exr:nlf-linear-or-not
(a) Linear. (b) Not linear, but $a = C\cos\varphi$ and $b = C\sin\varphi$ turn it into (a). (c) Not linear; $1/y$ is linear in $x$. (d) Not linear; $\ln y$ is linear in $\ln x$.
:::

::: solution exr:nlf-linear-or-not
(a) It is a sum of $a$ times $\sin\omega t$ and $b$ times $\cos\omega t$, both fixed functions of $t$. (b) The phase $\varphi$ sits inside the sine. Expand: $C\sin(\omega t + \varphi) = C\cos\varphi \sin\omega t + C\sin\varphi \cos\omega t$. With $a = C\cos\varphi$ and $b = C\sin\varphi$ this is (a), and the change of parameters costs nothing: the fit is exact, and $C = \sqrt{a^2 + b^2}$ and $\varphi$ follow from $a$ and $b$, with their uncertainties by @eq:cov-law. (c) $1/y = 1/a + (b/a)x$ is a line in $x$, and (d) $\ln y = \ln a + b \ln x$ is a line in $\ln x$. Both transform $y$, and so they bend its errors, as the logarithm does in @sec:nlf-models. The weights must follow the transformation, and readings near zero spoil them.
:::

::: answer exr:nlf-weighted-log
(a) $y_i^2/u_i^2$. (b) About 643 times. (c) A low reading gets too small a weight. The fit leans on readings that came out high, and the fitted decay time comes out too long.
:::

::: solution exr:nlf-weighted-log
(a) By @eq:lsq-u-ln, $u(\ln y_i) = u_i/y_i$. The weight of F2 is one over the variance, $y_i^2/u_i^2$. (b) The ratio is $(0.989/0.039)^2 = 643$. (c) The weight uses $y_i$ in place of the true value. A reading that came out below the curve gets a smaller weight than it should, and one above it a larger weight. At late times the line is then pulled toward the high readings, and it falls too slowly. Its slope $-1/\tau$ is too small in size, so $\tau$ comes out too long. The fit of the curve weights each reading by $1/u_i^2$, which does not depend on the reading.
:::

::: answer exr:nlf-slices-limits
(a) and (b) follow from the limits of $e^{-t/\tau}$. (c) The chi-square tends to a constant on each side, so it does not grow like a parabola.
:::

::: solution exr:nlf-slices-limits
(a) As $\tau \to 0$, $e^{-t/\tau} \to 0$ for every $t > 0$, while at $t = 0$ it is 1. The model is $A$ at the first reading and zero at the others, which gives the limit. (b) As $\tau \to \infty$, $e^{-t/\tau} \to 1$ for every $t$, and the model is the flat line $A$. (c) Both limits are finite numbers, so the slice tends to a constant on each side: about 8900 on the left and 46 800 on the right for the simulated decay. A curve that levels off is not a parabola, and the condition that its slope is zero holds $\tau$ inside exponentials (@eq:nlf-normal). No formula solves such an equation, and far from the minimum the slope is close to zero and says little about where the minimum is.
:::

## Gauss-Newton and Levenberg-Marquardt

::: answer exr:nlf-gn-hand
(a) 0.79482 s. (b) 0.81345 s, then 0.81355 s; each step shrinks the distance by a factor of about 200. (c) It lands at $-5.25$ s.
:::

::: solution exr:nlf-gn-hand
(a) Here $J_i = (t_i/\tau^2) e^{-t_i/\tau}$ and $r_i = y_i - e^{-t_i/\tau}$; the common $u$ cancels from the step. At $\tau = 1$ s the model is $(0.60653, 0.36788, 0.22313)$, so $r = (-0.06653, -0.06788, -0.07313)$ and $J = (0.30327, 0.36788, 0.33470)$. Then $\sum J_i r_i = -0.069624$ and $\sum J_i^2 = 0.339326$. The step is $\delta = -0.069624/0.339326 = -0.20518$, and $\tau_1 = 0.79482$ s.

(b) The next steps give $\tau_2 = 0.81345$ s and $\tau_3 = 0.81355$ s. The distances from the minimum, 0.81355 s, are 0.019, 0.0001 and 0.0000004. Each step shrinks the distance by a factor of about 200, so it adds about two digits. Newton's method would square the distance at each step. Gauss-Newton leaves out a part of the curvature, so it shrinks the distance by a steady factor instead. That factor is small when the residuals at the minimum are small, as here.

(c) At $\tau = 4$ s the model is near 1 at all three times. The derivatives are small: $J = (0.02758, 0.04868, 0.06443)$. Then $\sum J_i r_i = -0.06737$ and $\sum J_i^2 = 0.007281$, and the step is $-9.25$ s. The step lands at $-5.25$ s, where the model grows with $t$. The tangent at 4 s is nearly flat, so the method trusts it much too far.
:::

::: answer exr:nlf-lm-limit
(a) $\delta = \mathsf{D}^{-1}\mathbf{g}/\lambda + O(1/\lambda^2)$. (b) The change of $\chi^2$ is $-2\,\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g}/\lambda + O(1/\lambda^2)$, which is negative. (c) $\delta_j \to c\,\delta_j$; with the unit matrix it does not hold.
:::

::: hint exr:nlf-lm-limit
Divide the equation by $\lambda$: $(\mathsf{D} + \mathsf{A}/\lambda)\delta = \mathbf{g}/\lambda$. For (b), expand the chi-square of the tangent model, $\sum_i (r_i - \sum_j J_{ij}\delta_j)^2$, to second order in $\delta$. For (c), write the change of units as a diagonal matrix $\mathsf{C}$ with the entries $1/c_j$, and find how $\mathsf{J}$, $\mathsf{A}$, $\mathsf{D}$ and $\mathbf{g}$ change.
:::

::: solution exr:nlf-lm-limit
(a) Divide by $\lambda$: $(\mathsf{D} + \mathsf{A}/\lambda)\delta = \mathbf{g}/\lambda$. For large $\lambda$ the term $\mathsf{A}/\lambda$ is small next to $\mathsf{D}$, so $\delta = \mathsf{D}^{-1}\mathbf{g}/\lambda - \mathsf{D}^{-1}\mathsf{A}\mathsf{D}^{-1}\mathbf{g}/\lambda^2 + \dots$

(b) Near $\theta$, $\chi^2(\theta + \delta) = \chi^2(\theta) - 2\,\mathbf{g}^\mathsf{T}\delta + \delta^\mathsf{T}\mathsf{A}\,\delta$ plus terms of higher order in $\delta$. Put in $\delta$ from (a). The term $-2\,\mathbf{g}^\mathsf{T}\delta$ is $-2\,\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g}/\lambda$ plus order $1/\lambda^2$, and the term $\delta^\mathsf{T}\mathsf{A}\,\delta$ is of order $1/\lambda^2$. The diagonal entries of $\mathsf{D}$ are sums of squares and positive, so $\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g} = \sum_j g_j^2/D_{jj} > 0$ unless $\mathbf{g} = 0$. For large enough $\lambda$ the first term wins, and $\chi^2$ falls. Since $-2\mathbf{g}$ is the gradient of $\chi^2$, $\mathbf{g} = 0$ only at a point where the gradient is zero.

(c) With $\theta_j' = c_j\theta_j$, the derivative with respect to $\theta_j'$ is that with respect to $\theta_j$ divided by $c_j$. So $\mathsf{J}' = \mathsf{J}\mathsf{C}$, $\mathsf{A}' = \mathsf{C}\mathsf{A}\mathsf{C}$, $\mathsf{D}' = \mathsf{C}\mathsf{D}\mathsf{C}$ and $\mathbf{g}' = \mathsf{C}\mathbf{g}$. The new equation is $\mathsf{C}(\mathsf{A} + \lambda\mathsf{D})\mathsf{C}\delta' = \mathsf{C}\mathbf{g}$, so $\mathsf{C}\delta' = \delta$ and $\delta_j' = c_j\delta_j$. The step changes as the parameter does, and the path does not depend on the units. With $\lambda$ times the unit matrix the new matrix is $\mathsf{C}\mathsf{A}\mathsf{C} + \lambda\,\mathsf{1}$, which is not $\mathsf{C}(\mathsf{A} + \lambda\,\mathsf{1})\mathsf{C}$. Then a change of units changes the path. That is why Marquardt scaled the damping by the diagonal.
:::

::: answer exr:nlf-eckerle-start
(b) $b_3 \approx 451.5$, $b_2 \approx 4.16$, $b_1 \approx 1.54$. (c) $8 \times 10^{-6}$ of its top from the first start, 0.96 from the second.
:::

::: solution exr:nlf-eckerle-start
(a) The line falls to half its top where $(x - b_3)^2/(2b_2^2) = \ln 2$, so at $x = b_3 \pm b_2\sqrt{2\ln 2}$. The full width is $2\sqrt{2\ln 2}\,b_2 = 2.355\,b_2$.

(b) The centre lies midway between the two half points, $(446.6 + 456.4)/2 = 451.5$ nm. The width is $456.4 - 446.6 = 9.8$ nm, so $b_2 = 9.8/2.355 = 4.16$ nm. The top of the line is $b_1/b_2$, so $b_1 = 0.3698 \times 4.16 = 1.54$. All three lie within 2% of the certified values, and from them the fit converges to the certified minimum.

(c) From the first start the exponent at 451.5 nm is $48.5^2/(2 \times 10^2) = 11.76$, and $e^{-11.76} = 7.8 \times 10^{-6}$. From the second start it is $1.5^2/(2 \times 5^2) = 0.045$, and $e^{-0.045} = 0.956$. The first start puts almost nothing where the readings are large.
:::

## The covariance from the curvature

::: answer exr:nlf-line-cov
(b) The inverse has $1/S_{xx}$, $1/W + \bar{x}_\mathrm{w}^2/S_{xx}$ and $-\bar{x}_\mathrm{w}/S_{xx}$. (c) The second derivatives of a line are zero.
:::

::: solution exr:nlf-line-cov
(a) The derivatives of $g$ are 1 and $x_i$, so $J_{i1} = 1/u_i$ and $J_{i2} = x_i/u_i$. Then $(\mathsf{J}^\mathsf{T}\mathsf{J})_{11} = \sum w_i = W$, $(\mathsf{J}^\mathsf{T}\mathsf{J})_{12} = \sum w_i x_i = W\bar{x}_\mathrm{w}$ and $(\mathsf{J}^\mathsf{T}\mathsf{J})_{22} = \sum w_i x_i^2$. All second derivatives of $A + Bx$ are zero, so the second sum of @eq:nlf-curvature vanishes.

(b) The determinant is $W\sum w_i x_i^2 - W^2\bar{x}_\mathrm{w}^2 = W S_{xx}$. The inverse of a $2 \times 2$ matrix swaps the diagonal, changes the sign of the rest and divides by the determinant. So $u^2(B) = W/(W S_{xx}) = 1/S_{xx}$, which is @eq:lsq-u-b. $u(A, B) = -W\bar{x}_\mathrm{w}/(W S_{xx}) = -\bar{x}_\mathrm{w}/S_{xx}$, which is @eq:lsq-u-ab. And $u^2(A) = (S_{xx} + W\bar{x}_\mathrm{w}^2)/(W S_{xx}) = 1/W + \bar{x}_\mathrm{w}^2/S_{xx}$, which is @eq:lsq-u-a.

(c) For a line the chi-square is an exact paraboloid, and the second sum of @eq:nlf-curvature is zero. For a decay that sum is not zero, and the chi-square is a paraboloid only near the minimum (@fig:nlf-slices).
:::

::: answer exr:nlf-hand-cov
(a) $\mathsf{J} = (20.43, 22.10, 17.93)$ in s$^{-1}$. (b) $u(\tau) = 0.0285$ s. (c) No.
:::

::: solution exr:nlf-hand-cov
(a) At $\tau = 0.8136$ s the derivatives $(t_i/\tau^2) e^{-t_i/\tau}$ are $(0.4086, 0.4420, 0.3586)$. Divided by $u = 0.02$ they are $(20.43, 22.10, 17.93)$. (b) $\mathsf{J}^\mathsf{T}\mathsf{J} = \sum J_i^2 = 1227$, so $u(\tau) = 1/\sqrt{1227} = 0.0285$ s. (c) The uncertainty of the readings is known, and $\chi^2 = 0.31$ for $\nu = 2$ is not unusual: $\chi^2/\nu$ scatters by $\sqrt{2/2} = 1$ for so few degrees of freedom. Do not scale.
:::

::: answer exr:nlf-area
(b) $6.26 \pm 0.10$ Hz. (c) $\pm 0.17$ Hz, so the correlation shrinks it by a factor of 0.58.
:::

::: solution exr:nlf-area
(a) Put $z = 2(f - f_0)/\Gamma$, so $\mathrm{d}f = (\Gamma/2)\,\mathrm{d}z$. The integral is $H(\Gamma/2)\int_{-\infty}^{\infty} \mathrm{d}z/(1 + z^2) = H(\Gamma/2)\pi$.

(b) The area is $\tfrac{\pi}{2} \times 0.99909 \times 3.99061 = 6.263$ Hz. For a product the relative uncertainties add, with the cross term of @eq:cov-law. The relative uncertainties are $0.015944/0.99909 = 0.01596$ and $0.090075/3.99061 = 0.02257$. The sum of their squares is $7.642 \times 10^{-4}$, and the cross term is $2(-0.7056)(0.01596)(0.02257) = -5.083 \times 10^{-4}$. So the relative variance is $2.558 \times 10^{-4}$, the relative uncertainty 1.60%, and the area is $6.26 \pm 0.10$ Hz.

(c) Without the cross term the relative uncertainty is $\sqrt{7.642 \times 10^{-4}} = 2.76\%$, or $\pm 0.17$ Hz. The correlation shrinks the uncertainty by the factor $1.60/2.76 = 0.58$. The area is known as well as the height, and better than the width.
:::

::: answer exr:nlf-glass-decay
(a) $\tau = 0.0798$ s and 70.2 cycles. (b) $\Gamma = 0.318$ Hz and $Q = 2765$. (c) None or one; a step of about 0.05 Hz.
:::

::: solution exr:nlf-glass-decay
(a) $\tau = 1/(\pi \times 3.991) = 0.0798$ s. In that time the glass makes $880.018 \times 0.0798 = 70.2$ cycles. Since $\tau = 1/(\pi\Gamma)$, $f_0\tau = f_0/(\pi\Gamma) = Q/\pi = 220.5/\pi = 70.2$. (b) $\Gamma = 1/\pi = 0.318$ Hz, and $Q = f_0/\Gamma = 880\pi = 2765$. (c) A scan in steps of 1 Hz would put one reading within the width, or none, and the fit could not find $\Gamma$. Several readings within the width need a step of about 0.05 Hz, which gives six. A drive that holds its frequency that well is hard to build. For such a glass it is easier to record the ringing and fit its decay.
:::

::: answer exr:nlf-scale
(a) $\chi^2 = 1464$ and $\chi^2/\nu = 45.7$ for $\nu = 32$. (b) $u = 0.0068$. (c) The readings are less precise than claimed, or the model does not describe them; the residuals point to the model.
:::

::: solution exr:nlf-scale
(a) $\chi^2 = 1.4636 \times 10^{-3}/(0.001)^2 = 1463.6$, and $\nu = 35 - 3 = 32$, so $\chi^2/\nu = 45.7$. (b) $u^2 = 1.4636 \times 10^{-3}/32$, so $u = 0.0068$, the residual standard deviation $s$ of @sec:nlf-covariance. (c) Either each reading is uncertain by about 0.0068, not 0.001, or the Gaussian line is the wrong shape, and the scatter about it is misfit, not noise. Noise would give residuals of random sign. The long runs of one sign in @fig:nlf-residuals show a misfit.
:::

::: answer exr:nlf-runs
(a) 12.2. (b) 2.8 standard deviations below. (c) The wings of the line lie above a Gaussian.
:::

::: hint exr:nlf-runs
In (b) the variance is $2 \cdot 28 \cdot 7\,(2 \cdot 28 \cdot 7 - 35)/(35^2 \cdot 34)$. For (c), ask where the readings must lie for all residuals on the short-wave side to be positive, and what a fit then does at the peak.
:::

::: solution exr:nlf-runs
(a) $\langle R \rangle = 1 + 2 \cdot 28 \cdot 7/35 = 1 + 11.2 = 12.2$. (b) $2n_+n_- = 392$, so the variance is $392 \times 357/(1225 \times 34) = 139\,944/41\,650 = 3.36$. The standard deviation is 1.83, and $(7 - 12.2)/1.83 = -2.84$. For random signs so few runs are rare. (c) The readings from 400 to 444 nm all lie above the fitted line, in the wing on the short side. @fig:nlf-residuals shows the same in the wing on the long side, while the middle swings about the line. A Gaussian falls off faster than the readings do. The filter passes a line with wider wings than a Gaussian.
:::

## Local minima and flat valleys

::: answer exr:nlf-profile
(a) and (b) follow from $\partial\chi^2/\partial A = 0$. (c) The second term is never negative. It is small wherever the wave is out of step with the readings: 36 at 3.469 Hz and 51 at 4.183 Hz, against 2391 at 2.007 Hz.
:::

::: solution exr:nlf-profile
(a) $\chi^2 = \sum_i (y_i - A g_i)^2/u^2$. Its derivative in $A$ is $-2\sum_i (y_i - A g_i) g_i/u^2$, which is zero at $\hat A = \sum_i y_i g_i/\sum_i g_i^2$. (b) Expand the square: $\chi^2 = \left[\sum y_i^2 - 2A\sum y_i g_i + A^2 \sum g_i^2\right]/u^2$. At $A = \hat A$ the last two terms add up to $-(\sum y_i g_i)^2/\sum g_i^2$. (c) The second term is a square divided by a positive sum, so the profile never rises above 2455.2. It is large only when $g_i$ follows the readings. A wave of the wrong frequency is in step for a while and then out of step, and the two parts of $\sum y_i g_i$ almost cancel. At 3.469 Hz the term is $2455.2 - 2419.2 = 36$, and at 4.183 Hz it is 51. At the true frequency it is $2455.2 - 64.1 = 2391$. The dips far from 2 Hz are only the places where the cancellation is a little less complete.
:::

::: answer exr:nlf-sign-count
(a) 2 Hz and 2.67 Hz. (b) From the noise: near 3 s the wave has fallen to $e^{-3} = 0.05$, the size of $u$. (c) Both lie below 3.1 Hz, in the valley of the true minimum.
:::

::: solution exr:nlf-sign-count
(a) $8/(2 \times 2) = 2$ Hz, and $16/(2 \times 3) = 2.67$ Hz. (b) The wave $e^{-t}\cos(4\pi t)$ has the size $e^{-2.5} = 0.08$ at 2.5 s and $e^{-3} = 0.05$ at 3 s, no larger than the scatter of a reading. There the sign of a reading is set as much by the noise as by the wave. The extra changes come at 2.5 to 2.6 s and 2.85 to 2.95 s. The count of the first 2 s, where the wave stands well above the noise, is the better one. (c) Starts with $f \le 3.1$ Hz reach the true minimum, so both do. The rough count still works, because the valley of the true minimum is wide.
:::

::: answer exr:nlf-mgh09-pole
(a) A zero at $x = 0.4148$ and a pole at $x = 0.4343$. (b) 0.0764, $-0.41$ and 0.1607. (c) Drawing the curve on a fine grid, or fitting from a second start.
:::

::: solution exr:nlf-mgh09-pole
(a) The numerator $x(x + b_2)$ is zero at $x = -b_2 = 0.4148$. The denominator $x^2 - 0.0245x - 0.1780$ is zero at $x = [0.0245 + \sqrt{0.0245^2 + 4 \times 0.1780}\,]/2 = 0.4343$. (b) At 0.25 the false curve gives 0.0764, against the reading 0.0844 and the certified 0.0928. At 0.5 it gives 0.1607, against 0.1600 and 0.1489. At both readings it is as close as the certified curve, or closer. At 0.43, between them, it gives $-0.41$, a negative value where every reading is positive. (c) The fine grid of rule 4 shows the pole at once. Rule 2 also works: LM from the same start reaches the certified answer with a smaller sum of squares. Rule 3 does not help, since the readings carry no uncertainties.
:::

## Certified answers

::: answer exr:nlf-misra-start
(a) $b_1 b_2 \approx 0.13$. (b) $b_2 \approx 5.2 \times 10^{-4}$, close to the second start. (c) A start from the readings lies near the answer and saves most of the steps.
:::

::: solution exr:nlf-misra-start
(a) $b_1 b_2 \approx 10.07/77.6 = 0.130$. (b) $b_2 = 0.130/250 = 5.2 \times 10^{-4}$. The second start of NIST is $(250, 5 \times 10^{-4})$, nearly the same point. (c) The first start has $b_1 b_2 = 0.05$, so its curve rises far too slowly, and LM spends 37 steps finding the valley along which $b_1 b_2$ is right. A start built from two readings and a rough level is already in that valley. It also keeps the fit away from false minima, if the model has any.
:::

::: answer exr:nlf-half-digits
(a) $\sigma_1 = 26.6$. (b) About $9 \times 10^{-8}$, so 9.4 digits. (c) LM, which compares sums, gets 9.6; Gauss-Newton finds the zero of the gradient, which changes linearly, and reaches 11.
:::

::: hint exr:nlf-half-digits
In (b), set $(b_1 - \hat b_1)^2/\sigma_1^2 = 10^{-16} S_\mathrm{min}$ and solve for $b_1 - \hat b_1$.
:::

::: solution exr:nlf-half-digits
(a) The scaled deviation is $s$ times the unscaled one, so $\sigma_1 = 2.707/0.1019 = 26.57$. (b) $S$ changes visibly when $(b_1 - \hat b_1)^2/\sigma_1^2 > 10^{-16} \times 0.12455$, that is when $|b_1 - \hat b_1| > 26.57 \times \sqrt{1.2455 \times 10^{-17}} = 26.57 \times 3.53 \times 10^{-9} = 9.4 \times 10^{-8}$. Relative to 238.94 that is $3.9 \times 10^{-10}$, or 9.4 digits. (c) LM decides by comparing sums of squares, and its 9.6 digits lie at this limit. Gauss-Newton never compares sums. Its step comes from $\mathsf{J}^\mathsf{T}\mathbf{r}$, which is proportional to the slope of $S$, and the slope crosses zero linearly. So the step can place the minimum to nearly the precision of the arithmetic, as F5 found for Newton's method on the slope of a potential (@sec:rts-minima).
:::

## Lab: the ring of a glass

::: answer exr:nlf-glass-q
(a) $Q = 64.25 \pm 0.55$. (b) $\tau = 26.09 \pm 0.22$ ms. (c) Both about 1.9 standard uncertainties.
:::

::: solution exr:nlf-glass-q
(a) $Q = 783.85/12.20 = 64.25$. With no correlation, $u(Q)/Q = \sqrt{(0.049/783.85)^2 + (0.105/12.20)^2} = \sqrt{3.9 \times 10^{-9} + 7.41 \times 10^{-5}} = 0.0086$. So $u(Q) = 0.55$, nearly all from the width. (b) $\tau = 1/(\pi \times 12.20) = 26.09$ ms, and $u(\tau)/\tau = u(\Gamma)/\Gamma = 0.0086$, so $u(\tau) = 0.22$ ms. (c) $(65.3 - 64.25)/0.55 = 1.9$ and $(26.5 - 26.09)/0.22 = 1.9$. Both come from the width, which lies 1.9 standard uncertainties above 12.0 Hz. A deviation of that size turns up in about one fit in 17.
:::

::: answer exr:nlf-block
(a) 6.25 s, or 300 000 samples. (b) By $e^{-15.7} = 1.5 \times 10^{-7}$; the noise of the room fills most of the block. (c) In time, every sample of the ring counts, and the fit stops where the ring meets the noise.
:::

::: solution exr:nlf-block
(a) Five bins within 0.80 Hz need bins 0.16 Hz apart, so the block lasts $1/0.16 = 6.25$ s, and $N = 6.25 \times 48\,000 = 300\,000$ samples. (b) $e^{-6.25/0.398} = e^{-15.7} = 1.5 \times 10^{-7}$. After about 2 s the ring has fallen to $e^{-5}$ of its start, and the rest of the block holds only the noise of the room. That noise spreads over every bin and buries the wings of the peak. (c) In time, the ring is a decay of known form that a fit follows from the tap until it reaches the noise, about a second later. The decay time comes out directly, as in the lab of F2 (@lab:gof-ringing-glass). The spectrum needs the whole ring inside one block, and much more noise along with it.
:::

::: answer exr:nlf-exact-line
(a) $D \approx f_0^2 [4(f - f_0)^2 + \Gamma^2]$, which gives @eq:nlf-line. (b) 0.023 Hz below $f_0$. (c) No; the rest comes from the lopsided wings.
:::

::: hint exr:nlf-exact-line
In (b), $D$ depends on $f$ only through $f^2$. Set the derivative of $D$ with respect to $f^2$ to zero.
:::

::: solution exr:nlf-exact-line
(a) Near $f_0$, $f_0^2 + \Gamma^2/4 - f^2 \approx 2f_0(f_0 - f)$, since $\Gamma^2/4$ is small next to $f_0^2$. Then $D \approx 4f_0^2(f - f_0)^2 + \Gamma^2 f_0^2$, and
$$ a(f) \approx \frac{a_0\Gamma f_0}{f_0\sqrt{4(f - f_0)^2 + \Gamma^2}} = \frac{a_0}{\sqrt{1 + [2(f - f_0)/\Gamma]^2}} . $$
(b) With $z = f^2$, $dD/dz = -2(f_0^2 + \Gamma^2/4 - z) + \Gamma^2$, which is zero at $z = f_0^2 - \Gamma^2/4$. The top lies at $\sqrt{784^2 - 36} = 784 - 36/1568 = 783.977$ Hz, 0.023 Hz below $f_0$. (c) No. The top accounts for less than a third of the 0.08 Hz. The rest comes from the wings. $D$ is smaller at $f_0 - \Delta$ than at $f_0 + \Delta$, so the exact form lies higher in the wing below the peak. A symmetric line fitted over the window of 120 Hz moves its centre down to follow that wing.
:::

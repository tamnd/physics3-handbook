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

## Models that are not lines

::: answer exr:nlf-predict-check
(a) Worse: biased low and four times as wide. (b) Only that the last step was smaller than $10^{-8}$ of each parameter. (c) Negative: a taller peak goes with a narrower one.
:::

::: solution exr:nlf-predict-check
(a) In 2000 toys the line through $(t, \ln y)$ gives the mean 0.776 s and the spread 0.059 s. The fit of the curve gives 0.8001 s and 0.0152 s. The line is biased low and scatters four times as much. (b) By @sec:nlf-gauss-newton, converged means that the steps became small, nothing more. From the first start of NIST the steps of Eckerle4 never became small; from other starts a fit could stop on a false minimum. (c) $r(H, \Gamma) = -0.71$. The readings fix the area $\tfrac{\pi}{2}H\Gamma$ best, so a height that comes out too large goes with a width that comes out too small.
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

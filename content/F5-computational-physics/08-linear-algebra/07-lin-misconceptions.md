---
title: Misconceptions
---

Five wrong ideas about linear systems, fits and eigenvalues, each with the evidence against it.

::: misconception mis:lin-inverse (To solve a system, compute the inverse)
The inverse gives every solution as $\mathsf{A}^{-1}\mathbf{b}$. But it costs about three times as much as the LU factors, and the answer is no better (@sec:lin-lu). Each new right side then costs $2N^2$ operations with the factors, the same as with the inverse. The rule "never invert a matrix" is not a law either. Sometimes the entries of the inverse are the answer you want. Take the matrix $\mathsf{A}$ of a fit, with each row divided by the $\sigma$ of its point. The covariance matrix of the coefficients is $(\mathsf{A}^\mathsf{T}\mathsf{A})^{-1}$ (@sec:lsq-parameter-uncertainty). Compute it from the factor $\mathsf{R}$ of QR, as $\mathsf{R}^{-1}\mathsf{R}^{-\mathsf{T}}$, not by forming $\mathsf{A}^\mathsf{T}\mathsf{A}$.
:::

::: misconception mis:lin-residual (A small residual means a small error)
For the Hilbert matrices of @sec:lin-condition the relative residual stays near $10^{-16}$ at every size. Yet at $N = 12$ the answer has lost 15.6 of its 16 digits, and at $N = 13$ its error is larger than the answer. Pivoting promises only that the computed answer solves a nearby system. How far that answer lies from the true one depends on $\kappa(\mathsf{A})$. The residual by itself cannot tell.
:::

::: misconception mis:lin-singular (A singular matrix means a broken model)
The matrix of the 14-bus grid is singular, because each of its rows sums to zero (@fig:lin-opening). That is physics, not a fault. Only the differences of the angles drive power, as only differences of potential drive current. Fix one angle, as you fix a ground, and the 13 equations left have one solution. The network of the lab is solved the same way, with g at 0 V (@sec:lin-network-lab).
:::

::: misconception mis:lin-normal (The normal equations are as good as QR)
They square the condition number (@sec:lin-least-squares). In the powers of $\nu$, the fit of degree 12 to the FIRAS spectrum has $\kappa(\mathsf{R}) = 2.6 \times 10^{18}$. QR finds the exact $\chi^2 = 39.87$, and the normal equations give 44.05. The gap is larger than the 3.84 that would decide whether a term belongs (@sec:gof-model-choice). Even where the two give the same $\chi^2$, the coefficients differ. At degree 6 the normal equations lose 7.8 digits of the coefficients and QR 1.9. A better basis, $x$ from -1 to 1, helps both, but the normal equations still lose about twice as many digits.
:::

::: misconception mis:lin-stop (A small change from one step to the next means the answer has converged)
On the pure chain the power method took 13 839 steps (@sec:lin-eigen). It stopped when the change of the estimate fell below $10^{-14}$ of it. The error at that moment was about 700 times larger, $3.0 \times 10^{-11}$. The error shrank by a factor of 0.9986 per step, so each step changed the estimate by only 0.14 percent of the error. A slow method makes small steps, close to the answer or not. A test of the residual $\lVert\mathsf{A}\mathbf{x} - \rho\mathbf{x}\rVert$ does not depend on the speed.
:::

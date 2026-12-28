---
title: Summary
---

- A model is linear in its parameters when it is a sum of parameters times fixed functions of $x$. A decay time, the width or centre of a peak and a frequency enter otherwise, and the normal equations of F2 then have no formula.
- The old trick of fitting a line through $(t, \ln y)$ bends the errors. It drops readings at or below zero and gives noisy points too much weight. On the simulated decay it is biased low and scatters four times as much as the fit of the curve.
- Gauss-Newton replaces the model by its tangent and solves $\mathsf{J}^\mathsf{T}\mathsf{J}\,\delta = \mathsf{J}^\mathsf{T}\mathbf{r}$. A line lands in one step. Near the minimum it converges fast; far from it the step can run away.
- Levenberg-Marquardt adds $\lambda$ times the diagonal of $\mathsf{J}^\mathsf{T}\mathsf{J}$. A step that raises $\chi^2$ is refused and $\lambda$ grows tenfold; a step that lowers it is taken and $\lambda$ falls tenfold. A large $\lambda$ gives a short step downhill.
- A fit stops when its steps fall below about $10^{-8}$ of each parameter, the square root of the rounding error. Converged means only that the steps became small. From a poor start, such as the first start of NIST for Eckerle4, a fit can end on a nearly flat line. Starting values come from the physics and from a look at the data.
- The uncertainty matrix of the fitted parameters is the inverse of the curvature of $-\ln L$ at the minimum, $\mathsf{V} \approx \mathsf{H}^{-1} \approx (\mathsf{J}^\mathsf{T}\mathsf{J})^{-1}$. It is exact for a line, and toys confirm it for the decay and the resonance.
- Fitted parameters are correlated. The height and the width of a peak have $r = -0.71$, because the readings fix the area well. Any result that uses two parameters needs the covariance.
- When the readings have no stated uncertainty, scale $\mathsf{V}$ by $\chi^2/(n - m)$. That assumes the model is right. When the uncertainties are known, do not scale. The residuals of Eckerle4 run in long stretches of one sign, so its scaled uncertainties measure the misfit of the model.
- A fit goes downhill from where it starts and stops in the first valley. The damped sine from 3.5 Hz converged to a false minimum with a chi-square 38 times too large. Start from the physics, fit from several starts, compare $\chi^2$ with $\nu$, and draw the curve between the readings.
- In a long flat valley LM crawls, as on MGH09 for 192 steps. A false minimum can fit the readings well, as the curve of MGH09 with a pole between two readings did.
- The problems of NIST test a program against certified answers. LM reached all three from both starts, with 7.3 to 9.6 digits of every parameter and more than 10 of the sum of squares. A method that compares sums of squares places a minimum to only about half the digits of the arithmetic.
- The spectrum of a ringing glass is a peak of width $\Gamma = 1/(\pi\tau)$, and $Q = f_0/\Gamma$. A fit of the peak gives $Q$ to about 1%, but the model of the peak can shift $f_0$ by more than its uncertainty. A peak narrower than a bin cannot be fitted at all.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $g(x; \theta)$ | the model, with the parameters $\theta$ | @sec:nlf-models |
| $r_i$ | the scaled residual $(y_i - g(x_i; \theta))/u_i$ | @sec:nlf-models |
| $f$ | the frequency of the drive | @sec:nlf-models |
| $f_0$ | the centre of a resonance | @sec:nlf-models |
| $H$ | the height of a resonance | @sec:nlf-models |
| $\mathsf{J}$ | the Jacobian, $J_{ij} = (1/u_i)\, \partial g(x_i; \theta)/\partial \theta_j$ | @sec:nlf-gauss-newton |
| $\delta$ | the step of the parameters | @sec:nlf-gauss-newton |
| $\lambda$ | the damping of the Levenberg-Marquardt method | @sec:nlf-gauss-newton |
| $\mathsf{H}$ | the matrix of second derivatives of $-\ln L$ at its minimum | @sec:nlf-covariance |
| $\mathsf{V}$ | the uncertainty matrix of the fitted parameters | @sec:nlf-covariance |
| $Q$ | the quality factor $f_0/\Gamma$ | @sec:nlf-covariance |
| $A$ | the amplitude of the damped sine | @sec:nlf-traps |
| $a_0$ | the height of the amplitude spectrum of a ring | @sec:nlf-resonance-lab |

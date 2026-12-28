---
title: Misconceptions
---

Three wrong ideas about nonlinear fits, each with the evidence of this chapter against it.

::: misconception mis:nlf-converged (The fit converged, so it found the best parameters)
Convergence means that the steps have become tiny, nothing more (@sec:nlf-traps). LM converged from $f = 3.5$ Hz on the damped sine and reported no fault, with a chi-square 38 times too large. Gauss-Newton converged on MGH09 to a false minimum with a pole between two readings. Its sum of squares was only 38% above the certified one (@sec:nlf-nist). Start from the physics, fit from several starts, and draw the curve between the readings.
:::

::: misconception mis:nlf-printed-error (The uncertainty printed by the program is right for any model)
The program prints the square roots of the diagonal of $(\mathsf{J}^\mathsf{T}\mathsf{J})^{-1}$, scaled or not. That is the uncertainty of the parameters if the model is right and the bowl of $\chi^2$ is a paraboloid (@sec:nlf-covariance). For Eckerle4 the residuals form 7 runs where 12 are expected, so the scaled uncertainties measure the misfit of a Gaussian line. In the glass lab the model of the peak puts $f_0$ 0.08 Hz low, more than its printed uncertainty of 0.05 Hz (@sec:nlf-resonance-lab). Even the false minimum of the damped sine comes with an uncertainty, $f = 3.469 \pm 0.041$ Hz (@sec:nlf-traps).
:::

::: misconception mis:nlf-more-parameters (More parameters always give a better model)
One more parameter never raises the smallest $\chi^2$ when the old model is a special case of the new one. But a lower $\chi^2$ can come from fitting the noise. MGH09 has four parameters for 11 readings, and the data fix only $b_1$ well. The standard deviation of $b_2 = 0.191$ is 0.196, and its correlation with $b_4$ is 0.989. A flexible model can also find false minima, such as the pole of @sec:nlf-traps. F2 tested one more parameter with $\Delta\chi^2$ (@sec:gof-model-choice), and Chapter 10 compares models with Wilks's theorem, Bayes factors and information criteria.
:::

---
title: Fitting nonlinear models
---

::: figure fig:nlf-opening {fig=f6-03-opening width=1}
The 35 transmittances of the NIST problem Eckerle4: the fraction of light that passes a circular interference filter, at wavelengths from 400 to 500 nm. The solid curve is a Gaussian line fitted from the second starting point of NIST, with its centre at 451.54 nm. The dashed curve is where the same program stands after 1000 steps from the first starting point: a line 5265 nm wide, nearly flat. Both runs fit the same model to the same points. Why do they end so far apart?
:::

An interference filter passes a narrow band of colours and stops the rest. NIST measured the light that passes one such filter at 35 wavelengths, and @fig:nlf-opening shows the readings. They rise from almost nothing to a peak of 0.37 near 451 nm and fall again. A Gaussian line with three parameters describes them:
$$ y = \frac{b_1}{b_2} \exp\!\left[ -\frac{(x - b_3)^2}{2 b_2^2} \right] . $$ {#eq:nlf-eckerle}
Here $x$ is the wavelength, $b_3$ is the centre of the line and $b_2$ its width. The area under the line is $b_1\sqrt{2\pi}$.

NIST keeps these readings as a test for fitting programs, under the name Eckerle4 [@nist-strd-nonlinear]. It gives two starting points and the certified answer, computed to 11 digits. The program of this chapter starts from $(b_1, b_2, b_3) = (1.5, 5, 450)$ and finds the certified values to 8 digits. From $(1, 10, 500)$ the same program runs for 1000 steps and stops near a flat line. Its sum of squared residuals is 0.4982, about 340 times the certified 0.0014636.

So the question of this chapter has two parts. How do you fit a curve such as a peak, whose parameters do not enter as in a straight line? And how do you know that the fit found the best answer?

You have met three pieces of the answer. F2 fitted straight lines by least squares, and the best line came from two linear equations (@sec:lsq-least-squares). Chapter 2 showed that least squares is the maximum likelihood for Gaussian errors, and read an uncertainty from the curvature of $\ln L$ (@sec:lik-least-squares, @sec:lik-intervals). F5 found the minimum of a function and showed that its position is known to only half the digits of the arithmetic (@sec:rts-minima). This chapter joins the three.

@sec:nlf-models shows why the equations of F2 have no formula for a curve like the one above. @sec:nlf-gauss-newton improves a guess step by step and adds a damping that keeps the steps safe. @sec:nlf-covariance reads the uncertainties and the correlations of the fitted parameters from the shape of the chi-square at its minimum. @sec:nlf-traps looks for false minima and long flat valleys. @sec:nlf-nist tests the program on three more problems of NIST. The lab of @sec:nlf-resonance-lab fits the peak in the spectrum of a ringing glass, from simulated readings that your own phone can replace. The code is the Go package `examples/F6/nlfit`, which uses only the standard library. It is tested on simulated data with a known answer first, and then on Eckerle4 against the certified values.

## Goals

After this chapter you can:

- say when a model is linear in its parameters, and why a decay or a peak is not;
- take a step of the Gauss-Newton method by hand, and say when it lands near the minimum;
- fit a model by the Levenberg-Marquardt method, and say when the fit should stop;
- give the uncertainties and the correlations of the fitted parameters from the curvature of the chi-square;
- decide whether to scale those uncertainties by the chi-square per degree of freedom;
- recognise a false minimum, and guard against it with starts from the physics and several starts;
- test a fitting program against the certified answers of NIST, and count the digits it reaches;
- find the quality factor of a resonance from the peak of its spectrum, and say when the spectrum cannot resolve it.

## Are you ready?

This chapter uses the straight-line fit (@sec:lsq-least-squares), the uncertainty of a logarithm (@sec:lsq-linear-laws), least squares as a likelihood (@sec:lik-least-squares) and the correlation coefficient (@sec:cov-covariance). Try the questions.

::: check chk:nlf-ready
1. A line $y = A + Bx$ is fitted with equal weights to the points $(0, 1)$, $(1, 3)$ and $(2, 4)$. What are $A$ and $B$? (@sec:lsq-least-squares)
2. A reading is $y = 0.05$ with $u(y) = 0.02$. What is $u(\ln y)$ by the first-order rule? (@sec:lsq-linear-laws)
3. For readings with Gaussian errors, how is $-2\ln L$ related to $\chi^2$? (@sec:lik-least-squares)
4. Two estimates have $u(x_1) = 0.1$, $u(x_2) = 0.2$ and the covariance $u(x_1, x_2) = -0.01$. What is their correlation coefficient? (@sec:cov-covariance)
:::

## Predict

Before you read on, write down your answers. (1) The readings of a decay are fitted by a straight line through the points $(t, \ln y)$. Does the decay time come out as well as from a fit of the curve itself, better, or worse? (2) A fitting program stops and reports that it has converged. Has it found the smallest chi-square? (3) A resonance peak is fitted, and the fitted height comes out a little above the truth. Does the fitted width then tend to come out too large, too small, or neither? @sec:nlf-models, @sec:nlf-gauss-newton and @sec:nlf-covariance give the answers, and @exr:nlf-predict-check asks you to check yours.

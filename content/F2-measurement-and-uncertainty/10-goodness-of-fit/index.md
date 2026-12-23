---
title: Goodness of fit
---

::: figure fig:gof-opening {fig=f2-10-opening width=1}
Two sets of ten lengths under ten loads, from simulated readings, each length with the standard uncertainty 1.0 mm. (a) The lengths $L$ of a steel spring (circles) and of a rubber cord (squares) against the load $m$. The two sets were made to give the same weighted least-squares line, $L = \qty{200.0}{mm} + (\qty{401.7}{mm/kg})\,m$, which runs through both. (b) The residuals of the two sets in units of their $u$, with a grey band from $-1$ to $+1$. The spring scatters about zero between $-1.5$ and $+1.3$. The cord forms an arch, from $-4.3$ at the lightest load up to $+2.6$ and down to $-3.8$ at the heaviest.
:::

You hang ten loads on a steel spring and read its length each time. A friend does the same with a rubber cord. Both of you fit a line, and the two lines are the same to a tenth of a millimetre (@fig:gof-opening). On the plot of the lengths, both sets look straight. Yet everyone who has stretched a rubber band knows that it does not obey Hooke's law.

The residuals tell the two sets apart. Those of the spring scatter about zero within their uncertainties. Those of the cord form an arch, up to four times their $u$. So a fit always returns a line, and the line by itself cannot say whether the model is right. This chapter asks how the data themselves can say it.

The answer has two parts. The first is a number: the chi-square of the fit, which compares the residuals with their uncertainties. For the spring it is 11.6 with 8 degrees of freedom, and for the cord 50.2. The second part is a picture, the residual plot, which shows what kind of failure the number found. Neither part is enough without the other, and both rest on uncertainties that are right.

We start with the chi-square and its distribution when all is well. Then we count the degrees of freedom and learn to read a chi-square that is too large or too small. Next come the patterns of a residual plot, and the choice between a line and a curve. A NIST data set from a load cell needs a curve, and the lab fits the fading sound of a struck glass.

## Goals

After this chapter you can:

- compute the chi-square of a fit from its residuals and their uncertainties, and give its expected value and spread when the model and the uncertainties are right;
- count the degrees of freedom of a fit, and use the reduced chi-square with its conditions;
- find the probability of a larger chi-square, and name the causes of a chi-square that is too large or too small;
- read the patterns of a residual plot: a curve, a funnel, a step, a lone point and a run of signs;
- decide between a line and a curve by the change of the chi-square and by the physics, and fit the decay of a ringing glass.

## Are you ready?

This chapter uses the chi-square of a weighted mean and the Birge ratio (@sec:cmb-consistency), the weighted least-squares line (@sec:lsq-weighted) and the residual plot (@sec:lsq-residuals). It also uses the Gaussian distribution (@sec:dis-gaussian). Try the questions.

::: check chk:gof-ready
1. Three results have the deviations $+1.0$, $-2.0$ and $+0.5$ from their weighted mean, each in units of its own $u$. Find $\chi^2$ and the Birge ratio. (@sec:cmb-consistency)
2. A weighted line has the residuals $d_i = 0.02$, $-0.03$ and $0.01$, each with $u(y_i) = 0.02$. Find $\sum_i w_i d_i^2$. (@sec:lsq-weighted)
3. A Gaussian variable has $\mu = 0$ and $\sigma = 1$. What fraction of its values lie beyond $\pm 2$? (@sec:dis-gaussian)
4. The residuals of a line in units of their $u$ march from $+40$ down to $-20$. What does that say about the model? (@sec:lsq-residuals)
:::

## Predict

Before you read on, write down your answers. (1) A line fits ten points, each with the right $u$. About how large do you expect the sum of the squared residuals in units of $u$ to be: 1, 8, 10 or 100? (2) A friend's fit gives a reduced chi-square of 0.2. Is that good news? (3) You add a quadratic term to a line fit, and the chi-square falls. Does that show that the curve is the better model? @sec:gof-degrees-of-freedom, @sec:gof-reading and @sec:gof-model-choice give the answers, and @exr:gof-predict-check asks you to check yours.

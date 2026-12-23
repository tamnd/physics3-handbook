---
title: Monte Carlo propagation
---

::: figure fig:mcp-opening {fig=f2-11-opening width=1}
The height $h = d \tan\theta$ of a tower from $10^6$ simulated pairs of inputs: the distance $d$ normal about 10.00 m with $u = \qty{0.02}{m}$, and the angle of sight $\theta$ normal about 80.0 degrees with $u = 1.0$ degree. The histogram of the heights is drawn as a density from 30 m to 100 m. It rises steeply on the left and has a long tail to the right. The normal density of the law, with the mean 56.71 m and the standard deviation 5.79 m, is drawn over it as a curve. Two bars under the histogram mark the 95 percent coverage intervals. The law's runs from 45.37 m to 68.06 m, and the simulation's from 47.22 m to 70.74 m.
:::

Chapter 6 sighted a tower at 85 degrees and found that the law of propagation missed the shape of the result (@sec:prp-nonlinear). Take a milder case. You stand $d = \qty{10.00}{m}$ from the foot of a tower. A phone reads the angle of sight to the top as $\theta = 80.0^\circ$. The tape gives $u(d) = \qty{0.02}{m}$ and the phone $u(\theta) = 1.0^\circ$, both normal. The height is $h = d \tan\theta = \qty{56.71}{m}$, and the law gives $u(h) = \qty{5.79}{m}$. With the coverage factor 1.96 of a normal output, its 95 percent interval runs from 45.37 m to 68.06 m.

A computer can check this without any derivative. It draws a distance and an angle from their distributions, computes the height, and does that a million times. @fig:mcp-opening shows the million heights as a histogram, and it is not the bell of the law. It rises steeply on the left and trails off to the right, because the tangent grows faster and faster towards 90 degrees. The mean of the heights is 57.31 m and their standard deviation 6.03 m. Of the heights, 95 percent lie between 47.22 m and 70.74 m. Both ends lie above the law's, the lower by 1.85 m and the upper by 2.68 m.

Which interval should you report? The million heights follow from the stated distributions of $d$ and $\theta$, and the only approximation is their finite number. The law keeps only the tangent line of $h(\theta)$. When the two disagree and the simulation ran long enough, the simulation is the better guide. This is Monte Carlo propagation. The JCGM, which publishes the GUM, gives its rules in a supplement to it, JCGM 101 [@jcgm2008mc].

We start with the idea and the law of large numbers behind it. Then we follow the steps of JCGM 101: random numbers for each distribution, the number of trials, and the coverage interval of the output. Next come the models where the law of propagation fails, inputs that are correlated, and the test that says when the law can be trusted. The lab runs the pendulum budget of Chapter 5 through a million simulated sets of inputs.

## Goals

After this chapter you can:

- propagate the distributions of the inputs through a model by drawing random values, and find the estimate, the standard uncertainty and a coverage interval of the output;
- turn uniform random numbers into rectangular, triangular and normal draws, and choose the number of trials by the numerical tolerance of JCGM 101;
- find the probabilistically symmetric and the shortest coverage intervals from the sorted outputs, and say which one you report;
- recognize the models where the law of propagation fails, and say what the simulated output looks like in each;
- draw inputs with a given correlation, either from a shared error or from the correlation coefficient;
- validate the law of propagation against a Monte Carlo result, and check the budget of the phone pendulum by Monte Carlo.

## Are you ready?

This chapter uses the law of propagation (@sec:prp-law) and its failures (@sec:prp-nonlinear), the rectangular distribution (@sec:ins-rectangular) and the Gaussian (@sec:dis-gaussian). It also uses histograms as densities (@sec:dis-histograms) and the covariance of a shared error (@sec:cov-covariance). Try the questions.

::: check chk:mcp-ready
1. Two resistors in series, $R = R_1 + R_2$, each lie between 99 Ω and 101 Ω with a rectangular distribution. Find $u(R)$ by the law of propagation. (@sec:prp-law)
2. What fraction of a Gaussian distribution lies within $\pm 1.96\sigma$ of its mean? (@sec:dis-gaussian)
3. A histogram of 1000 values has a bin of width 0.5 that holds 120 of them. What density does that bin show? (@sec:dis-histograms)
4. Two lengths read with one tape share an error with a rectangular distribution of half-width 0.5 mm. Find their covariance. (@sec:cov-covariance)
:::

## Predict

Before you read on, write down your answers. (1) A computer draws two resistors anywhere between 99 Ω and 101 Ω with equal chance and adds them, a million times. Is the histogram of the sums flat, triangular or a bell? (2) You run the tower with $10^4$ trials and then with $10^6$. Is the standard deviation of the heights ten times smaller the second time? (3) Is a Monte Carlo coverage interval always wider than the interval of the law? @sec:mcp-idea, @sec:mcp-method, @sec:mcp-nonlinear and @sec:mcp-validation give the answers, and @exr:mcp-predict-check asks you to check yours.

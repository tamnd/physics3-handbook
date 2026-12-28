---
title: Likelihood
---

::: figure fig:lik-opening {fig=f6-02-opening width=1}
The 28 events of four leptons in the CMS open data with a mass from 110 to 150 GeV. Each short line is one event, and the bars count them in bins of 2 GeV. The 13 events from 120 to 130 GeV are drawn in the accent. Where is the peak, and how well do these events fix it?
:::

Chapter 1 asked whether the 12 events near 125 GeV could be chance. A flat background gives 12 or more only about once in 730 tries. So something is probably there, and the next questions are the ones a physicist asks of any peak. Where is it, and how sure are we of that place?

@fig:lik-opening shows the events from 110 to 150 GeV, one by one and in bins. Most of the events near 125 GeV lie within a few GeV of each other. A few lie farther out, and some of those are background. The question of this chapter is this: which mass of the new particle makes the CMS events most probable, and how sure is that mass?

The tool is the likelihood, which you met once in @sec:pwl-likelihood, where it gave the exponent of a power law. Here it becomes the main tool of the volume, and its idea fits in one line. Write the probability of the data you have as a function of the unknown, then find the value of the unknown that makes it largest.

The first three sections build the idea on small cases with known answers. They read a Poisson count backwards and find the lifetime of a muon from 20 decay times. They find the centre of the Z peak by Newton's method. They show where least squares comes from, and why it fails for sparse bins. Later sections fit a peak on a background without bins and give an interval from the shape of the likelihood. They also test the method on simulated experiments, and a lab fits the mass of the new particle from the CMS events. The code is the Go package `examples/F6/likelihood`, with the fit of the peak in `examples/F6/higgs4l`. Both are tested on simulated data with a known answer first.

## Goals

After this chapter you can:

- write the likelihood of a data set as a function of a parameter, and say why it is not a probability of the parameter;
- find the maximum of a likelihood by hand where a derivative gives it, and by Newton's method where it does not;
- derive least squares from Gaussian errors, and fit counts with few events in each bin by the Poisson likelihood instead;
- fit a peak on a background from the events themselves, without bins;
- give an interval for a parameter from the shape of the likelihood near its maximum;
- check a fit on simulated experiments, from the spread of its results and their pulls.

## Are you ready?

This chapter uses the Poisson and Gaussian distributions (@sec:dis-poisson, @sec:dis-gaussian), the least-squares fit (@sec:lsq-least-squares) and Newton's method (@sec:rts-newton). Try the questions.

::: check chk:lik-ready
1. Counts follow the Poisson distribution with the mean 3. What is the probability of exactly 3 counts? (@sec:dis-poisson)
2. A Gaussian has the mean 10 and the standard deviation 2. By what factor is its density at 12 lower than at 10? (@sec:dis-gaussian)
3. A least-squares fit minimizes a sum. Of what? (@sec:lsq-least-squares)
4. Newton's method seeks a zero of $f(x) = x^2 - 2$ from $x_0 = 1$. What is $x_1$? (@sec:rts-newton)
:::

## Predict

Before you read on, write down your answers. (1) A bin holds 12 counts. Which Poisson mean makes 12 most probable? (2) Twenty muons decay at measured times. Is the best estimate of the lifetime their mean, their median or something else? (3) A flat level is fitted by least squares to bins that hold 0, 1 or 2 counts, each with the uncertainty $\sqrt{k}$ of F2. Does the fit come out too low, about right or too high? @sec:lik-maximum and @sec:lik-least-squares give the answers, and @exr:lik-predict-check asks you to check yours.

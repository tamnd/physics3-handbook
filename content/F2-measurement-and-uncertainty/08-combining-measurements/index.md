---
title: Combining measurements
---

::: figure fig:cmb-opening {fig=f2-08-opening width=1}
Sixteen measurements of the Newtonian constant of gravitation $G$, from 1982 to 2018, against the year of publication. Each dot carries a bar of one standard uncertainty, and the values are in units of $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$. The grey band is the CODATA 2022 value, $6.67430 \pm 0.00015$. Many bars miss the band and miss each other. The values spread over 5.5 parts in $10^4$, while the best of them claim about 1.2 parts in $10^5$.
:::

A pendulum gives one value of $g$, and a ball dropped onto the floor gives another. Which should you report? You could pick the better one, or take the plain mean of the two. Both choices waste something. The better result ignores what the other one knows, and the plain mean gives a poor result as much say as a good one. And before you combine them at all, there is a prior question: do the two agree?

@fig:cmb-opening shows the same problem at the top of physics. Twelve laboratories made these sixteen measurements of $G$, the constant of Newton's law of gravitation, with torsion balances, falling atoms and hanging masses. If every laboratory had found all the errors in its experiments, the bars would overlap. Many do not. Yet CODATA, the committee that publishes the constants, still had to give one value. How it did so, and what it did with results that disagree, is the story of this chapter.

The chapter starts with two results and the uncertainty of their difference, which gives a test of agreement. When both share an instrument, the test needs a covariance. Next come the weights that give the combination with the smallest uncertainty, in which each result counts in proportion to $1/u^2$. This weighted mean holds only under conditions, and the chi-square of its residuals tests one of them. When that test fails, the Birge ratio says by how much. Results that share an error need the covariance again, and their mean can even fall outside both values. Two real cases follow: the constant $G$, and the Planck constant before it was fixed in 2019. Last, the lab drops a ball, times its fall by the sound it makes, and sets the result beside the pendulum of Chapter 5.

## Goals

After this chapter you can:

- test whether two results are metrologically compatible, from their difference and its standard uncertainty, with the covariance when they share an input;
- derive the weighted mean with the weights $1/u^2(x_i)$ and its standard uncertainty, and state its conditions;
- compute the chi-square of a weighted mean and the Birge ratio, and say what to do when the ratio is large;
- combine correlated results without counting a shared error twice;
- read how CODATA combined the measurements of $G$ and of $h$, and what it did when they disagreed.

## Are you ready?

This chapter uses the difference of two results and the rule of compatibility (@sec:msr-measurement), and the law of propagation (@sec:prp-law). It also uses the mean as the least-squares estimate (@sec:rep-mean) and the law with a covariance (@sec:cov-law). Try the questions.

::: check chk:cmb-ready
1. Two independent results are $\qty{9.80}{m/s^2}$ and $\qty{9.74}{m/s^2}$, with the standard uncertainties $\qty{0.03}{m/s^2}$ and $\qty{0.04}{m/s^2}$. Find their difference and its standard uncertainty. Are they compatible? (@sec:msr-measurement)
2. Two independent estimates have $u(x_1)$ and $u(x_2)$. Write the variance of $a x_1 + (1 - a) x_2$, where $a$ is a fixed number. (@sec:prp-law)
3. Which value of $c$ makes $\sum_k (q_k - c)^2$ smallest? (@sec:rep-mean)
4. Two estimates have $u(x_1) = u(x_2) = 1$ and $u(x_1, x_2) = 0.5$. Find the standard uncertainty of $x_1 - x_2$. (@sec:cov-law)
:::

## Predict

Before you read on, write down your answers. (1) A pendulum gives $\qty{9.81}{m/s^2}$ with $u = \qty{0.02}{m/s^2}$, and a phone at rest gives $\qty{9.78}{m/s^2}$ with $u = \qty{0.04}{m/s^2}$. Is the best combined value 9.795, nearer 9.81, or nearer 9.78? (2) Two results have bars of $\pm u$ whose ends touch. Do they agree, disagree, or can you not tell? (3) Can a third result with a large uncertainty make the combined uncertainty larger? @sec:cmb-weighted-mean and @sec:cmb-misconceptions give the answers, and @exr:cmb-predict-check asks you to check yours.

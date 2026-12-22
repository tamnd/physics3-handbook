---
title: Fitting a straight line
---

::: figure fig:lsq-opening {fig=f2-09-opening width=1}
A phone pendulum at six lengths, from simulated readings. (a) The square of the period, $T^2$, against the length $L$ from the pivot to the top of the bag. The bars show one standard uncertainty. The bars are smaller than the dots. The weighted least-squares line runs through the points, and a grey band of one standard uncertainty of the line, drawn at its true width, is thinner than the line itself. The line meets the axis $L = 0$ above zero. (b) The residuals of the six points, in units of their standard uncertainties. They scatter about zero, and none is larger than 1.
:::

You hang your phone on a thread and let it swing. It times its own period, and you change the length six times. A plot of the period against the length bends. A plot of the square of the period against the length is a straight line, as @fig:lsq-opening shows. The slope of that line is $4\pi^2/g$, so the line holds a value of $g$.

But which line? Six points with scatter never lie on one line. A ruler laid by eye gives a slope, and a classmate's ruler gives another. Each point has its own uncertainty, and the longest swings are the most uncertain. And the line does not pass through zero, because the phone hangs below the thread. So the chapter asks: what is the best slope, how well do you know it, and what does it say about $g$?

The answer is the method of least squares, which chooses the line with the smallest sum of squared residuals. Chapter 8 used the same rule for a single value: the weighted mean is the simplest weighted least-squares fit. Here the rule gives two parameters at once, a slope and an intercept. Their uncertainties come from the uncertainties of the points by the law of propagation. And the two parameters share their errors, so they have a covariance, and every result that uses both needs it.

The chapter starts with laws that become lines when you choose the axes. Next come the normal equations and their solution, first with equal weights and then with the weights $1/u^2$. Then come the uncertainties of the slope and the intercept, their covariance, and the band of the line. The residuals test the fit and show when a line through the origin is wrong. Two real cases follow: Planck's constant from Millikan's readings of 1916, and a data set of NIST with certified answers. The lab fits your own pendulum and finds both $g$ and the position of the phone.

## Goals

After this chapter you can:

- turn a law into a straight line by the choice of axes, and propagate the uncertainties to the new variables, as $u(T^2) = 2T\,u(T)$;
- derive the least-squares line from the normal equations, and check that it passes through the centroid of the points;
- fit a line with the weights $1/u^2(y_i)$, and state the conditions under which the fit holds;
- give the standard uncertainties of the slope and the intercept and their covariance, and use them for a predicted value;
- read a residual plot, and check your program against the certified values of a NIST data set to 13 significant digits.

## Are you ready?

This chapter uses the law of propagation (@sec:prp-law) and the law with a covariance (@sec:cov-law). It also uses the mean as the value with the least sum of squares (@sec:rep-mean) and the weighted mean (@sec:cmb-weighted-mean). Try the questions.

::: check chk:lsq-ready
1. A period has $T = \qty{2.00}{s}$ with $u(T) = \qty{0.01}{s}$. Find $u(T^2)$. (@sec:prp-one-input)
2. Which value of $c$ makes $\sum_k (q_k - c)^2$ smallest, and how large is that sum for $q_k = 1, 2, 6$? (@sec:rep-mean)
3. Two results are $x_1 = 4.0$ with $u = 0.5$ and $x_2 = 5.0$ with $u = 1.0$. Find their weighted mean and its $u$. (@sec:cmb-weighted-mean)
4. Two estimates have $u(x_1) = 2$, $u(x_2) = 3$ and the covariance $u(x_1, x_2) = -5$. Find $u(x_1 + x_2)$. (@sec:cov-law)
:::

## Predict

Before you read on, write down your answers. (1) You fit a line through points that span $L = \qty{0.3}{m}$ to $\qty{1.5}{m}$. Where is the uncertainty of the line smallest: at $L = 0$, near the middle of the points, or at the longest length? (2) You add twelve more points, all between $\qty{0.8}{m}$ and $\qty{1.0}{m}$. Does the uncertainty of the slope fall by much, by little, or not at all? (3) The pendulum line misses the origin by a little. Is it better to force it through zero? @sec:lsq-parameter-uncertainty, @sec:lsq-residuals and @sec:lsq-misconceptions give the answers, and @exr:lsq-predict-check asks you to check yours.

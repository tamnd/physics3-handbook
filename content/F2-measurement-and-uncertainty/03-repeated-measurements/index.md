---
title: Repeated measurements
---

::: figure fig:rep-opening {fig=f2-03-opening width=1 interactive=more-readings}
Twenty hand timings of one swing of a pendulum, and the means of groups of ten; all are simulated readings. (a) The twenty timings as a dot plot, spread from 1.59 s to 1.91 s. (b) Twenty means, each of ten timings, on the same scale: they spread over a range about three times narrower. The dashed line marks the period from the phone, 1.795 s.
:::

Hang a phone in a zip bag from a thread, let it swing, and time one swing with a stopwatch. You get 1.76 s. Time it again: 1.74 s, then 1.75 s, then 1.81 s. Nothing in the pendulum changed between the timings. Your thumb did: it pressed a little early or a little late at the start and at the stop. @fig:rep-opening shows twenty such timings, simulated with the scatter of a human thumb, and they spread over a third of a second.

Chapter 2 found the uncertainty of one reading from what you know about the instrument. The resolution of the stopwatch, 0.01 s, tells you almost nothing here: the scatter is far larger, and it comes from you. To learn its size you must repeat the reading and look at the spread.

So we take the mean as the result and describe the spread with the experimental standard deviation. When is the mean of $n$ readings better than one reading by $\sqrt{n}$, as in panel (b) of @fig:rep-opening? We find the conditions, and with them the Type A evaluation of uncertainty. At the end come Cavendish's 29 values of the density of the Earth. In the lab you time a pendulum by hand and check it against the phone.

## Goals

After this chapter you can:

- plot repeated readings as a dot plot and a histogram, and state the repeatability and reproducibility conditions;
- take the mean as the estimate, and show that it makes the sum of squared deviations smallest;
- compute the experimental standard deviation $s$ with the divisor $n - 1$, and say what it estimates;
- compute the standard deviation of the mean $s/\sqrt{n}$, state its conditions, and find where the $1/\sqrt{n}$ law stops: at the resolution, with a drift, with correlated readings;
- do a Type A evaluation with its degrees of freedom, and say how well $s$ itself is known;
- apply these to Cavendish's 29 densities of the Earth and to your own timings of a pendulum.

## Are you ready?

This chapter uses Chapter 2: the standard uncertainty, the resolution of a display and its rectangular distribution, and the degrees of freedom of an uncertainty (@sec:ins-type-b). It also uses sums written with $\sum$, the derivative of a quadratic, and the variance of a sum of independent quantities (math3:P1, Chapter 4). Try the questions.

::: check chk:rep-ready
1. A stopwatch shows hundredths of a second and rounds. Find the standard uncertainty of a reading from its resolution. (@sec:ins-rectangular)
2. Write $\sum_{k=1}^{4} (q_k - 2)$ for $q_k = 1, 3, 2, 4$, and find its value. (math3:S22, Chapter 2)
3. Find the value of $c$ where $(3 - c)^2 + (5 - c)^2$ is smallest. (math3:N1, Chapter 7)
4. Two independent quantities have variances $\sigma_1^2$ and $\sigma_2^2$. What is the variance of their sum? Of half their sum, if $\sigma_1 = \sigma_2 = \sigma$? (math3:P1, Chapter 4)
5. A Type B uncertainty is trusted to 25 percent. About how many degrees of freedom does it have? (@sec:ins-type-b)
:::

## Predict

Before you read on, write down your answers. You time one swing of a pendulum ten times, and the timings scatter by about 0.07 s. (1) If you time it a hundred times instead, will the scatter of the timings get smaller? (2) Will the mean get closer to the true period, and by how much? (3) Can you make the uncertainty of the mean as small as you like by timing more swings? (4) Is it better to time one swing ten times, or ten swings once? @sec:rep-standard-deviation, @sec:rep-standard-error and @sec:rep-pendulum-timing-lab give the answers, and @exr:rep-predict-check asks you to check yours.

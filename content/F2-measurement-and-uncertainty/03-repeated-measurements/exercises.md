---
title: Exercises
---

## Scatter and the mean

::: exercise exr:rep-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Does the scatter of the timings shrink with a hundred timings? (b) By what factor does the mean of a hundred timings beat the mean of ten? (c) Name three things that stop the uncertainty of the mean from falling for ever. (d) Is it better to time one swing ten times or ten swings once, and under which conditions?
:::

::: exercise exr:rep-desk {level=1 kind=computation}
Twelve students measure the width of one desk with one tape, and @fig:rep-exr-desk shows their readings in millimetres: 602, 600, 603, 601, 598, 602, 604, 601, 600, 602, 615 and 601. (a) Are these readings made under repeatability or reproducibility conditions? (b) Find the mean, the median, $s$ and $s(\bar{q})$. (c) The student who wrote 615 finds that she read the tape at the wrong end of the desk's rounded edge, and measures again: 605. Repeat (b) and compare.
:::

::: figure fig:rep-exr-desk {fig=f2-03-exr-desk width=0.8}
A dot plot of twelve readings of the width of one desk, from 598 mm to 615 mm, with one dot for each reading. Eleven readings lie between 598 mm and 604 mm; one lies at 615 mm.
:::

::: exercise exr:rep-weights {level=2 kind=derivation}
Readings $q_1, \ldots, q_n$ have independent errors with one variance $\sigma^2$. An average with weights is $\sum_k w_k q_k$ with $\sum_k w_k = 1$. (a) Show that its variance is $\sigma^2 \sum_k w_k^2$. (b) Write $w_k = 1/n + d_k$, where the $d_k$ add to zero, and show that $\sum_k w_k^2 = 1/n + \sum_k d_k^2$. (c) Conclude that the mean has the smallest variance of all such averages. (d) Which assumption fails if one reading is known to be more precise than the others, and what should you do then? (Chapter 8 answers it.)
:::

## Standard deviation and standard error

::: exercise exr:rep-two-readings {level=1 kind=derivation}
You take two readings, $q_1$ and $q_2$. (a) Show that $s(q_k) = |q_1 - q_2|/\sqrt{2}$ and $s(\bar{q}) = |q_1 - q_2|/2$. (b) Two timings of a swing are 1.76 s and 1.74 s. Find both, and say how well $s$ is known (@eq:rep-rel-s). (c) Why is a result from two readings risky?
:::

::: exercise exr:rep-correlated {level=2 kind=derivation}
Every pair of $n$ readings has the correlation coefficient $\rho$, and each reading has the variance $\sigma^2$. (a) From @eq:rep-var-mean-general, derive @eq:rep-var-mean-rho. (b) Find the limit as $n \to \infty$. (c) For $\rho = 0.05$, find the $n$ beyond which $\sigma(\bar{q})$ lies within 10 percent of its limit. (d) Can $\rho$ be negative for every pair when $n$ is large? Use the fact that a variance cannot be negative.
:::

::: exercise exr:rep-program {level=3 kind=computation}
Write a short program that draws $n$ normal readings with $\sigma = 1$, takes the mean, and repeats 2000 times. (a) Plot the standard deviation of the 2000 means against $n$ for $n = 1$ to 1000 on logarithmic axes, and check the slope $-1/2$. (b) Add a drift: reading $k$ has the centre $0.01k$. Plot the root-mean-square error of the mean from the value at the start, and find the $n$ where the law fails. (c) Replace the drift by errors $e_k = 0.8 e_{k-1} + \sqrt{0.36}\, z_k$, with $z_k$ standard normal, and compare the spread of the mean with $1/\sqrt{n}$ and with $3/\sqrt{n}$.
:::

::: exercise exr:rep-resolution-floor {level=2 kind=context}
A kitchen scale shows whole grams. You weigh one coin ten times and read 8 g every time. (a) What are $s$ and $s/\sqrt{10}$? (b) Give a better standard uncertainty for the mass, and say where it comes from. (c) A friend weighs a different small object each time, such as a few grains of rice, first without the coin and then with it, and takes the difference. Why can these differences vary, and can the mean of many of them beat the resolution? State the conditions.
:::

## Type A evaluation

::: exercise exr:rep-spring-runs {level=2 kind=data}
Chapter 2 timed a phone on a spring at 50 Hz and found a Type B uncertainty of 0.41 ms for a period from 20 periods (@sec:ins-clock-sampling). Ten repeats of that run give, in seconds, 0.81103, 0.81064, 0.81062, 0.81067, 0.81136, 0.81143, 0.81113, 0.81103, 0.81203 and 0.81136 (simulated readings). (a) Find the Type A standard uncertainty of a single run, and compare it with the Type B value. (b) What does the agreement show? (c) Find the period from the ten runs, with its standard uncertainty and $\nu$.
:::

::: exercise exr:rep-cavendish-order {level=2 kind=data}
Use the 23 values of Cavendish made with the second wire (@sec:rep-cavendish, data set `cavendish-1798`). (a) Find the mean and $s(\bar{q})$ of the first 11 and of the last 12. (b) Is their difference large compared with its standard uncertainty? (c) What would a large difference have suggested about the conditions?
:::

::: exercise exr:rep-lab-bias {level=2 kind=data}
Use the lab result (@sec:rep-pendulum-timing-lab). The period from twenty timings of ten swings is 1.79735 s with $u = 0.00141$ s, and the phone gives 1.7952 s with $u = 0.0002$ s. (a) Suppose every timing of ten swings has the same shared error $b$, from stopping late more than starting late. Find the estimate of $b$ and its standard uncertainty. (b) Which values of $b$ lie within two standard uncertainties of the estimate? (c) Repeat (a) and (b) for the timings of one swing, with 1.7965 s and $u = 0.0163$ s. Compare the two tests of $b$, and explain why they are so close, when the periods differ in precision by a factor of 11.
:::

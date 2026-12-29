---
title: Exercises
---

## Tests and statistics

::: exercise exr:hyp-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) How many standard deviations is the p-value 0.00137 of 12 counts on 4.2? (b) If there is no signal, how often does the p-value of a count on 4.2 fall below 0.05? Why not exactly 5 times in 100? (c) How often does a test at five sigma find a signal of 8 events on the background 4.2?
:::

::: exercise exr:hyp-ratio-twelve {level=1 kind=computation}
The window holds 12 counts on the background 4.2. (a) Compute $\ln\lambda$ of @eq:hyp-ln-ratio for the signals $s = 2$, 8 and 20. (b) Find the signal that makes $\ln\lambda$ largest for $n = 12$, and the largest value. (c) Why does the test not use this largest value as its statistic, for a single window?
:::

::: exercise exr:hyp-np-gauss {level=2 kind=derivation}
A quantity is measured $N$ times, each time with a Gaussian error of width $\sigma$. Under $H_0$ its true value is 0, and under $H_1$ it is $\mu_1$. (a) Show that $\ln\lambda$ is a linear function of the mean $\bar x$ of the measurements. (b) Show that for every $\mu_1 > 0$ the best test rejects when $\bar x \ge c$, with the same $c$ for a given level. (c) What is the best test when $\mu_1 < 0$? Is there a test with the highest power against every $\mu_1 \ne 0$ at once?
:::

::: exercise exr:hyp-two-windows {level=2 kind=derivation}
A search uses two windows, each with the background 4.2. A particle would add 8 events to the first and 2 to the second. (a) Write $\ln\lambda$ for the counts $n_1$ and $n_2$. (b) Compute it for $(n_1, n_2) = (9, 6)$ and for $(6, 9)$. (c) Both outcomes have 15 counts in all. Is the total count the best statistic here? When would it be?
:::

::: exercise exr:hyp-masses {level=2 kind=computation}
In the window from 121 to 130 GeV, take the background flat, with the density $1/9$ per GeV. Take the signal as a Gaussian at 125 GeV with the width 1.5 GeV, and ignore the small part of it outside the window. Let $s = 8$ and $b = 4.2$. (a) Compute the term that an event adds to $\ln\lambda$ in @eq:hyp-ln-ratio-masses, at the masses 125, 127 and 129 GeV. (b) Compare each with $\ln(1 + s/b) = 1.066$, the term of every event in the count. (c) Which events does the count weigh too much, and which too little?
:::

## The p-value

::: exercise exr:hyp-p-uniform {level=2 kind=derivation}
(a) Let $t$ have a continuous distribution under $H_0$, and let $p(t) = P(T \ge t \mid H_0)$. Show that $P(p \le \alpha \mid H_0) = \alpha$ for every $\alpha$ between 0 and 1. (b) For a count, show that $P(p \le \alpha \mid H_0) \le \alpha$. (c) Compute that probability for the count on 4.2 and $\alpha = 0.05$ and $0.01$.
:::

::: exercise exr:hyp-toys-cost {level=1 kind=computation}
A program draws a million toys per second. (a) How many toys give the p-value of three sigma with a relative error of 5 percent? How long do they take? (b) The same for five sigma. (c) Suggest a way to find a p-value of five sigma without that many toys.
:::

::: exercise exr:hyp-z-table {level=1 kind=computation}
(a) Turn the one-sided p-values 0.05, 0.01 and 0.001 into significances. (b) ATLAS gave $p = 1.7 \times 10^{-9}$. Check that it is 5.9 sigma. (c) Turn $Z = 2.5$ and $Z = 4$ into one-sided and two-sided p-values.
:::

::: exercise exr:hyp-naive-z {level=2 kind=computation}
The naive significance of $n$ counts on the background $b$ is $(n - b)/\sqrt{b}$. (a) For $b = 4.2$, compare it with the exact $Z$ for $n = 8$, 12 and 16. The exact values are 1.52, 2.99 and 4.29. (b) For $b = 100$ and $n = 130$ the naive value is 3.0. The exact $Z$ is 2.84. Why does the naive value improve as $b$ grows? (c) Which way does the naive value err, and why is that the dangerous way for a search?
:::

::: exercise exr:hyp-two-sided {level=1 kind=context}
(a) A measurement of the gravitational acceleration lies 2.2 standard deviations from the accepted value. The experimenter had no reason to expect it high rather than low. Which p-value applies, and what is it? (b) A window with the background 3 holds no events. Compute $P(n \le 0 \mid 3)$. Is this evidence for a new particle? What p-value does a search for an excess give it?
:::

## Errors and power

::: exercise exr:hyp-critical {level=1 kind=computation}
For the background 4.2, use `Critical` and `Power` or the Poisson tail. (a) Find the critical counts at the levels 0.05, 0.01 and 0.001, and the size of each test. (b) Compute the power of each against the signal $s = 8$. (c) What does each tenfold cut in the level cost in power?
:::

::: exercise exr:hyp-gauss-mu6 {level=1 kind=computation}
A Gaussian statistic has the expected significance 6. (a) Compute the power of the tests at three and at five sigma. (b) In what fraction of the experiments does the observed significance fall below 5? (c) Which expected significance gives the power 0.9 at five sigma?
:::

::: exercise exr:hyp-luminosity {level=2 kind=computation}
A search expects the significance 3.2 from the data it has. (a) How much more data does it need to expect 5? (b) How much more does it need for the power 0.9 at five sigma? (c) The background is twice as large as the search assumed. How does the expected significance change, for the same signal and data?
:::

::: exercise exr:hyp-design {level=3 kind=computation}
An experiment counts in the window with the background 4.2 and plans its test before it runs. (a) Find the smallest signal that a test at three sigma finds with the power 0.9. (b) The same for five sigma. (c) A theory predicts 12 signal events. Which of the two tests should the experiment plan, and what would a result below the cut tell it?
:::

::: exercise exr:hyp-not-significant {level=2 kind=context}
A model predicts a signal of 2 events in the window with the background 4.2. The window holds 5 events, with the p-value 0.41. A report concludes that the model is ruled out. (a) Compute the power of the test at the level 0.05 against $s = 2$. (b) Is the conclusion of the report sound? (c) What should the report have given instead?
:::

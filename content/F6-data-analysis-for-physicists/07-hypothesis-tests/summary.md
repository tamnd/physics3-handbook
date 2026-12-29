---
title: Summary
---

- A hypothesis test is a rule, fixed before the data are seen, that rejects the null hypothesis $H_0$ or keeps it. It computes a test statistic $t$ from the data and rejects when $t$ falls in the critical region, here $t \ge c$.
- For the window from 121 to 130 GeV, $H_0$ is a Poisson count with the mean $b = 4.2$, and $H_1$ adds a signal of mean $s$. Under $H_0$ the count of 12 has the probability 0.00094, and under $H_1$ with $s = 8$ it has 0.114.
- For two simple hypotheses the likelihood ratio $\lambda = L(H_1)/L(H_0)$ is the best statistic (Neyman and Pearson, 1933). No other test with the same chance of a false rejection finds a true signal more often.
- For a count, $\ln\lambda = n\ln(1 + s/b) - s$ rises with $n$ for every $s > 0$, so the count itself is the best statistic for every signal. With the masses of the events, each event adds $\ln(1 + s f_s/(b f_b))$, and no single test is best for every signal.
- The p-value is the probability under $H_0$ of a statistic at least as extreme as the observed one. For a continuous statistic it is uniform under $H_0$, so $p \le \alpha$ happens with the probability $\alpha$. For a count it happens at most that often.
- The p-value of 12 counts on 4.2 is 0.001374. A million toys give $0.001341 \pm 0.000037$. A p-value $p$ from $N$ toys has the error $\sqrt{p(1 - p)/N}$, so five sigma needs some hundred million toys.
- The significance is $Z = \Phi^{-1}(1 - p)$. The count of 12 has $Z = 2.99$. The naive $(n - b)/\sqrt{b} = 3.81$ is too high, because the Poisson tail is longer than the Gaussian one. Each sigma lowers the p-value by a factor of 7 near one sigma and of 110 near five.
- Five sigma is the one-sided $p = 2.87 \times 10^{-7}$. A search for an excess uses the one-sided p-value. A two-sided p-value is twice as large for the same $Z$.
- A test makes errors of two kinds. The first rejects a true $H_0$, with the probability of the size of the test. The second keeps $H_0$ when $H_1$ is true, with the probability $\beta$. The power is $1 - \beta$.
- On the background 4.2, the test at the level 0.05 rejects from 9 counts, with the size 0.028. Against $s = 8$ its power is 0.858. The test at three sigma rejects from 13 counts, with the power 0.447. The test at five sigma rejects from 19 counts, with the power 0.043.
- For a Gaussian statistic the power is $1 - \Phi(z_\alpha - \mu)$, one half when the expected significance $\mu$ equals the cut. The expected significance grows as the square root of the data. A result that is not significant from a test of low power says little.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_0$ | the null hypothesis | @sec:hyp-tests |
| $H_1$ | the alternative hypothesis | @sec:hyp-tests |
| $b$ | the mean background in the window | @sec:hyp-tests |
| $s$ | the mean signal in the window | @sec:hyp-tests |
| $t$ | a test statistic | @sec:hyp-tests |
| $c$ | the critical value: the test rejects $H_0$ when $t \ge c$ | @sec:hyp-tests |
| $\lambda$ | the likelihood ratio $L(H_1)/L(H_0)$ | @sec:hyp-tests |
| $k$ | the cut on $\lambda$ of the test of Neyman and Pearson | @sec:hyp-tests |
| $f_s$ | the density of the signal in the mass | @sec:hyp-tests |
| $f_b$ | the density of the background in the mass | @sec:hyp-tests |
| $p$ | the p-value | @sec:hyp-p-values |
| $Z$ | the significance, in standard deviations | @sec:hyp-p-values |
| $\Phi$ | the distribution function of the standard Gaussian | @sec:hyp-p-values |
| $\alpha$ | the level of a test, a bound on its size | @sec:hyp-errors |
| $\beta$ | the probability of an error of the second kind; the power is $1 - \beta$ | @sec:hyp-errors |
| $z_\alpha$ | the cut of a Gaussian test at the level $\alpha$, $\Phi^{-1}(1 - \alpha)$ | @sec:hyp-errors |
| $\mu$ | the mean of a Gaussian statistic of width 1, the expected significance | @sec:hyp-errors |

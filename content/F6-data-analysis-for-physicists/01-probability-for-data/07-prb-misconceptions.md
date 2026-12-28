---
title: Misconceptions
---

Six wrong ideas about probability and counts turn up in analyses of data, each with the evidence against it.

::: misconception mis:prb-property (A probability is a property of the event, not of what we know)
A candidate that passes the identification is real with the probability 0.913 when one candidate in ten is real. In a sample where one in a hundred is real, the same candidate is real with 0.49 (@sec:prb-rules). The track and the test are the same; only what we know about the sample has changed. And the mass of the Higgs boson has one true value, yet we give it a probability of lying between 124 and 126 GeV.
:::

::: misconception mis:prb-four-efficiency (If one lepton is found with 95 percent, four leptons are found with 95 percent too)
Four leptons found independently are all found with the product of their efficiencies, $0.95^4 = 0.81$ (@eq:prb-four of @sec:prb-binomial). One event in five is lost, though each lepton is lost only one time in twenty. At 0.90 for one lepton the event keeps only 0.66.
:::

::: misconception mis:prb-all-pass (Twenty passes of twenty mean an efficiency of 1 with no uncertainty)
A trigger that fails one time in fifty passes 20 events in a row with the probability $0.98^{20} = 0.67$. So 20 of 20 cannot rule it out. What 20 of 20 can rule out, at 95 percent, is an inefficiency above 0.139, or $3/n = 0.15$ by the rule of three (@eq:prb-rule-of-three of @sec:prb-binomial).
:::

::: misconception mis:prb-excess (Twelve events on a background of 4.2 are an excess of 7.8 with the uncertainty $\sqrt{7.8}$)
The square root belongs to the mean of a count, and the count is the 12 events, background included. The excess has the uncertainty $\sqrt{12 + 1.12^2} = 3.6$, from the count and from $u(b)$. To ask whether the background could give 12 by itself, compare with its scatter $\sqrt{4.2}$, or better, use the Poisson tail 0.00137 (@ex:prb-tail of @sec:prb-poisson).
:::

::: misconception mis:prb-gaussian-sigma (A significance in sigma tells the chance, whatever the noise)
A distance in standard deviations becomes a chance only through a distribution. For 12 events on 4.2, the Gaussian of the same mean and variance gives a tail 7.5 times too small (@ex:prb-gauss-tail). The noise of LIGO is Gaussian out to 5 standard deviations, yet one glitch put three samples beyond 8 (@sec:prb-gaussian). The tail must be measured on the data, as the time slides of LIGO do.
:::

::: misconception mis:prb-transposed (The probability of the data with no signal is the probability that there is no signal)
The tail 0.00137 is $P(k \ge 12 \mid b = 4.2)$: the chance of so many events if there is no signal. The probability that there is no signal is the other conditional, given the 12 events. The two differ as 0.95 differs from 0.913 or 0.49 in @sec:prb-rules. To find the second, Bayes' theorem needs what we knew before the data, and Chapter 4 takes that up.
:::

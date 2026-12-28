---
title: Exercises
---

## What a probability is

::: exercise exr:prb-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) A bin expects 1.4 events and holds 7. How often does chance give 7 or more? (b) What fraction of events with four leptons does a detector with $\varepsilon = 0.95$ per lepton find whole? (c) What do twenty passes in twenty tests say about the efficiency? Where your guess was off, say which idea of the chapter you had missed.
:::

::: exercise exr:prb-dice {level=1 kind=computation}
Two fair dice are thrown. (a) Use the sum rule with its overlap to find the probability of at least one six. (b) Find it again as 1 minus the probability of no six. (c) Why is $1/6 + 1/6$ wrong?
:::

::: exercise exr:prb-base-rate {level=1 kind=computation}
The identification of @ex:prb-lepton-id is used on a sample where one candidate in a thousand is a real electron. (a) What is $P(\text{real} \mid \text{pass})$? (b) What fake rate would the identification need for half the passing candidates to be real?
:::

::: exercise exr:prb-two-tags {level=2 kind=computation}
A candidate must pass two identifications. Each accepts a real electron with the probability 0.95 and a fake with 0.01, and they are independent. One candidate in ten is real. (a) What is the probability that a candidate that passes both is real? (b) The two identifications use the same calorimeter. Which of the numbers is then most in doubt, and in which direction would it move?
:::

## Efficiency and the binomial distribution

::: exercise exr:prb-binomial-moments {level=2 kind=derivation}
(a) Show that $k \binom{n}{k} = n \binom{n-1}{k-1}$. (b) Use it to show from @eq:prb-binomial that $\sum_k k\,P(k \mid n, \varepsilon) = n\varepsilon$, without the trick of the sum of trials. (c) Check the result for $n = 2$ by listing the three values of $k$.
:::

::: exercise exr:prb-two-of-four {level=2 kind=computation}
Each of four leptons is found with $\varepsilon = 0.95$, independently. (a) What is the probability that at least two are found? (b) A trigger fires if at least one of the four passes a test with the efficiency 0.9. What is its efficiency for the event? (c) Why are selections that need all four leptons more fragile than triggers that need one?
:::

::: exercise exr:prb-tag-probe-size {level=2 kind=computation}
A muon identification has an efficiency near 0.94. (a) How many probes does a tag and probe need for $u(\hat\varepsilon) = 0.001$? (b) The efficiency is wanted in 10 bins of momentum, each to 0.001. How many probes then? (c) What sets a floor under the uncertainty that more probes cannot lower?
:::

::: exercise exr:prb-rule-three {level=1 kind=computation}
A trigger is tested on 300 events, and none fails. (a) What upper bound on its inefficiency does the rule of three give? (b) Find the exact bound from $\varepsilon^n = 0.05$. (c) How many events would bring the bound below 0.001?
:::

## Counts on a background

::: exercise exr:prb-poisson-limit {level=2 kind=derivation}
(a) Show that $(1 - \mu/n)^n$ tends to $e^{-\mu}$ as $n$ grows, by taking its logarithm and using $\ln(1 - x) = -x - x^2/2 - \cdots$. (b) Evaluate $(1 - \mu/n)^n$ for $\mu = 2$ with $n = 10$ and $n = 1000$, and compare with $e^{-2}$. (c) Panel (b) of @fig:prb-poisson-limit shows the binomial bar at $k = 0$ well below its dot. Which of your numbers is that bar?
:::

::: exercise exr:prb-single-bin {level=1 kind=computation}
The bin from 124 to 127 GeV holds 7 events, and the flat background is 1.4 per bin. (a) Find $P(7 \mid 1.4)$ and $P(k \ge 7 \mid 1.4)$. (b) Why is the second the number to quote? (c) @fig:prb-opening has 37 bins. Find the probability that at least one of them, on the background by itself, reaches a tail this small.
:::

::: exercise exr:prb-sum-poisson {level=2 kind=computation}
Suppose the background of 4.2 events in the window were shared equally by the six counts of @fig:prb-channels, 0.7 each. (a) By @eq:prb-poisson-sum, what is the probability of 12 or more in the six together? (b) What is the probability that one given count has 6 or more, and that at least one of the six does? (c) Give two reasons why an equal share is not right for these data.
:::

::: exercise exr:prb-excess {level=2 kind=computation}
A student writes the excess of the window as $12 - 4.2 = 7.8$ events with the uncertainty $\sqrt{7.8}$. (a) What is wrong with $\sqrt{7.8}$? (b) Give the standard uncertainty of the excess from the count of 12 and the uncertainty 1.12 of $b$, as in @eq:dis-net-rate. (c) Which of the two terms dominates, and what would reduce it?
:::

::: exercise exr:prb-sideband-choice {level=3 kind=context}
Three choices of sidebands give $b = 2.25$, 4.2 and 4.5, and tails from $4.5 \times 10^{-6}$ to 0.0024. (a) List what a good sideband needs: distance from the window, width, symmetry, and freedom from signal. (b) Argue for one of the three choices, with the spectrum of @fig:prb-sidebands in view. (c) Write the rule you would fix before seeing the window, and say why it must be fixed first.
:::

## Gaussian noise and heavy tails

::: exercise exr:prb-gauss-nine {level=1 kind=computation}
A window expects 9 background events and holds 18. (a) Find the Gaussian tail with @eq:prb-gauss-tail, with and without the half count. (b) The Poisson tail $P(k \ge 18 \mid 9)$ is 0.0053. By what factor is each Gaussian answer too small? (c) Compare with the factor 7.5 for 12 on 4.2, and say why it is smaller here.
:::

::: exercise exr:prb-largest-sample {level=3 kind=computation}
The LIGO data of @sec:prb-gaussian hold 16 711 680 samples. (a) If they were independent Gaussian samples, beyond what $|z|$ would you expect one sample on average? (b) Compare with the largest samples of @fig:prb-ligo-noise outside the glitch, 5.47 and 5.32. (c) Neighbouring samples are correlated, so there are fewer independent ones. Does that raise or lower your answer to (a)?
:::

## Quantities made from data

::: exercise exr:prb-two-photons {level=2 kind=derivation}
A particle decays to two photons, of the energies $E_1$ and $E_2$, at the angle $\theta$ between their directions. A photon has $|\mathbf{p}| = E$. (a) Show from @eq:prb-mass, written for two particles, that $m^2 = 2E_1E_2(1 - \cos\theta)$. (b) For $m = 125$ GeV, $E_1 = 100$ GeV and $E_2 = 50$ GeV, find $\theta$. (c) What is the smallest angle at which two photons of 62.5 GeV each can come from this particle?
:::

::: exercise exr:prb-z-width {level=2 kind=data}
Read the events from 80 to 100 GeV with the package `fourlep`. (a) Compute their standard deviation and `RobustSigma`. (b) Drop the two events farthest from the median and compute both again. (c) Which of the two measures moved more, and why is that the one to avoid for a Breit-Wigner peak?
:::

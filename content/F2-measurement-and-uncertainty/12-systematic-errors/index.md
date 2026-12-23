---
title: Systematic errors and the history of constants
---

::: figure fig:sys-opening {fig=f2-12-opening width=1}
The elementary charge $e$ as it was measured and recommended from 1913 to 2014, from `codata-history`. (a) Single values and reviews to 1941, in units of $10^{-19}$ C. They are Millikan's oil drops of 1913 and 1917, Bäcklin's X rays of 1928 and Birge's review of 1929. Then come Bearden's X rays of 1931 and Birge's review of 1941. Each bar is the uncertainty that the source printed, Millikan's as limits and Birge's probable errors as standard uncertainties. (b) The reviews of 1952 to 1963 and the adjustments of 1969 to 2014, with standard uncertainties. They are in parts per million of the exact value of 2019. The dashed lines mark the exact value. Several bars end short of it.
:::

In 1917 Millikan gave the charge of the electron with an uncertainty of one part in a thousand [@millikan1917, p. 235]. The value we now hold to be right lies almost six of those uncertainties away. @fig:sys-opening shows that he was not the only one. The reviews of 1955 and 1963 missed by almost four of their standard uncertainties, and the value of 1969 jumped by more than four. Each of these results was the work of careful people, and each passed every test of repeatability that Chapters 3 to 10 describe.

Repeated readings average away the random part of an error, and only that part. An error that is the same in every reading stays in the mean, however many readings there are. The GUM asks for a correction of each such effect that is known. Its uncertainty goes into the budget. The danger is the effect that nobody knows about, which has no line in the budget. Michelson's speed of light of 1879, Millikan's charge and the recommended values of the constants all carried such effects. Their histories show how often it happens and how the errors were found. One guard is a **blind analysis**, in which the analysts do not see the result until every correction is fixed.

We start with what a systematic error is and what a correction does to the uncertainty. Then come the ways to find one: change a condition, use a second method, measure a known value, plot against time. Michelson's 100 values of 1879 are the first case study, and the constants that moved since 1929 the second. The neutron lifetime is the third: two methods disagree today, and nobody knows why. Then comes the blind analysis, and a lab that measures the two corrections of Chapters 5 and 8.

## Goals

After this chapter you can:

- tell a systematic error from a random one, and a correction from the uncertainty of that correction;
- find a systematic error by changing a condition, by a second method, by measuring a known value, and by plotting the readings against time;
- analyse Michelson's 100 values of 1879, find the mean and its uncertainty, and say why the modern value lies outside his interval;
- measure the shift of a recommended value in units of its old uncertainty, and read the history of the constants as evidence of unknown systematic effects;
- test two methods for the neutron lifetime against each other, and say why a gap between methods is not settled by an average;
- say what a blind analysis protects against and what it does not;
- measure a correction by changing one condition, and test two corrected values of $g$ against each other with their covariance.

## Are you ready?

This chapter uses the standard uncertainty of a mean (@sec:rep-standard-error), the rectangular distribution (@sec:ins-rectangular), the law of propagation (@sec:prp-law) and the compatibility of two results (@sec:cmb-two-results). It also uses the Birge ratio (@sec:cmb-consistency). Try the questions.

::: check chk:sys-ready
1. Ten readings have $s = \qty{1.5}{mm}$. Find the standard uncertainty of their mean. (@sec:rep-standard-error)
2. A correction lies anywhere between 0 and 0.6 ms with equal chance. Give its estimate and its standard uncertainty. (@sec:ins-rectangular)
3. Two results of one length are $\qty{10.12}{m}$ with $u = \qty{0.03}{m}$ and $\qty{10.00}{m}$ with $u = \qty{0.04}{m}$, and they share no input. Are they compatible? (@sec:cmb-two-results)
4. Five results of one quantity have $\chi^2 = 20$ about their weighted mean. Find the Birge ratio. (@sec:cmb-consistency)
:::

## Predict

Before you read on, write down your answers. (1) A scale reads 0.25 g too high. Does the mean of a thousand readings remove that error? (2) Michelson gave the speed of light with a limiting error of 51 km/s. Did his interval cover the modern value? (3) The recommended values of the constants each carry a standard uncertainty. Did the later values stay within one of those uncertainties about two times in three, as a normal law would have it? (4) A careful result agrees with the accepted value. Does that show it has no systematic error? @sec:sys-what, @sec:sys-michelson, @sec:sys-history and @sec:sys-blind give the answers, @sec:sys-misconceptions collects them, and @exr:sys-predict-check asks you to check yours.

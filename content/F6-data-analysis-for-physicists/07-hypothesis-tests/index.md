---
title: Hypothesis tests
---

::: figure fig:hyp-opening {fig=f6-07-opening width=1}
The local p-value of the four-lepton events of the CMS open data, for a window 9 GeV wide slid from 110 to 160 GeV. The window moves in steps of 0.5 GeV. Each window is tested on the background from its two sidebands, 7.5 to 22.5 GeV from its centre, as in @sec:prb-poisson. The scale runs from 1 down to $10^{-10}$, and the dashed lines are the levels of one to five sigma. The dot is the window from 121 to 130 GeV, with 12 events on 4.2. The two crosses are the smallest local p-values that the experiments published in July 2012, from all their channels [@aad2012; @chatrchyan2012].
:::

On 4 July 2012 the ATLAS and CMS experiments reported a new particle at a seminar at CERN. Both had seen an excess of events near 125 GeV, in the masses of two photons and of four leptons. Their papers followed within the month. ATLAS gave the significance 5.9 standard deviations. The background by itself, they wrote, fluctuates that far with the probability $1.7 \times 10^{-9}$ [@aad2012]. CMS gave 5.0 standard deviations near 125 GeV [@chatrchyan2012]. Each had reached the level that particle physics asks of a discovery, five sigma.

What does that number say? The curve of @fig:hyp-opening comes from the 278 events of four leptons of Chapter 1 [@mccauley2019]. It slides a window across the masses. For each window it asks how probable a count as large as the one seen would be with no particle at all. Far from 125 GeV the answer is near 1. Near 125 GeV the curve dips to $2.2 \times 10^{-4}$, between three and four sigma. The window of Chapter 1, from 121 to 130 GeV, gives 0.00137, or three sigma. One channel of one experiment falls short of five sigma, and the published crosses combine several channels.

Five sigma is a p-value: the probability, if there is no signal, of data at least as extreme as those seen. For five sigma it is $2.9 \times 10^{-7}$, about once in 3.5 million experiments. It is not the probability that the particle is a fluke (@mis:prb-transposed).

This chapter builds the test behind the number. @sec:hyp-tests sets up the two hypotheses and chooses a statistic, the count in the window. The likelihood ratio of Neyman and Pearson shows that no other statistic does better here. @sec:hyp-p-values turns the count into a p-value, by the sum of Chapter 1 and by toys, and the p-value into a significance $Z$. @sec:hyp-errors names the two errors that a test can make, and the power of a test to see a signal that is there. The code is the Go package `examples/F6/hyptest`, and the simulation `higgs4l` writes the data of the figures.

## Goals

After this chapter you can:

- state a hypothesis of no signal and an alternative, and choose a test statistic for them;
- explain why the likelihood ratio is the best statistic for two simple hypotheses;
- compute a p-value from a sum and from toys, with the error of the toys;
- turn a p-value into a significance and back, one-sided or two-sided;
- name the errors of the first and the second kind, and compute the size and the power of a test;
- say how large a signal must be for a test at five sigma to find it.

## Are you ready?

This chapter uses the tail of the Poisson distribution (@sec:prb-poisson), the Gaussian and its function $\Phi$ (@sec:prb-gaussian), the likelihood (@sec:lik-function) and toy experiments (@sec:lik-toys). Try the questions.

::: check chk:hyp-ready
1. A count has the Poisson mean 3. What is the probability of 0 counts? Of 6 or more? (@sec:prb-poisson)
2. What is the probability that a Gaussian variable lies more than two standard deviations above its mean? (@sec:prb-gaussian)
3. Write the likelihood of a count $n$ with the Poisson mean $\mu$, and its logarithm. (@sec:lik-function)
4. Ten thousand toys give 50 hits. What are the fraction of hits and its standard error? (@sec:lik-toys)
:::

## Predict

Before you read on, write down your answers. (1) A count of 12 on the background 4.2 has the p-value 0.00137. How many standard deviations is that: about 2, about 3 or about 4? (2) With no signal, how often does a p-value fall below 0.05: more than 5 times in 100, exactly 5, or at most 5? (3) A test at five sigma looks for a signal of 8 events on the background 4.2. How often does it find the signal: in most experiments, in about half, or in fewer than one in ten? @sec:hyp-p-values and @sec:hyp-errors give the answers, and @exr:hyp-predict-check asks you to check yours.

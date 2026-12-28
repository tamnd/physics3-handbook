---
title: Probability for data
---

::: figure fig:prb-opening {fig=f6-01-opening width=1}
The 102 events of four leptons in the CMS open data of 2011 and 2012 with a mass from 70 to 181 GeV, in bins of 3 GeV. The mass is given as the rest energy of the four leptons together. The tall peak near 91 GeV is the Z boson, which sometimes decays to four leptons. The bin from 124 to 127 GeV holds 7 events, and the bins around it hold 0 to 3.
:::

On 4 July 2012 two teams at CERN announced a new particle with a mass near 125 GeV. The CMS and ATLAS experiments had each found it in the collisions of protons at the Large Hadron Collider [@chatrchyan2012; @aad2012]. It was the Higgs boson, sought for nearly fifty years. One of the ways it showed itself was a decay to four leptons, that is, to electrons and muons. An event of this kind is rare and clean: the four tracks stand out in the detector, and their energies and momenta are measured well.

CMS has since made part of its data open to anyone [@mccauley2019]. The files hold 278 events with four leptons from 2011 and 2012. For each event they give the energy, the momentum and the charge of each lepton, and the mass of the four together. In this book a mass in particle physics is given as its rest energy $mc^2$, in GeV. @fig:prb-opening shows the masses from 70 to 181 GeV. The peak near 91 GeV is the Z boson. Near 125 GeV a single bin holds 7 events, where the bins around it hold 0 to 3.

Is that bin a particle, or is it chance? Counts scatter. A bin that expects one or two events will now and then get five, or seven. The question of this chapter is how often chance by itself would do what the data did. To answer it we need four things. We need to say what a probability means for a measurement. We need the efficiency of the selection, since a detector misses some leptons. We need the distribution of a count on a background, and an estimate of that background from the data. With these, the first half of the chapter gives a number for the bin of 7.

The second half compares the Poisson tail with the Gaussian one and looks at the noise of a real detector. It builds the mass of four leptons from their momenta and reads the CMS files in a lab. The numbers come from two short Go packages, `examples/F6/counts` and `examples/F6/fourlep`. Each is tested on simulated data with a known answer before it touches the real events.

## Goals

After this chapter you can:

- say what a probability means in the two readings of frequency and of degree of belief, and use the sum rule, the product rule and Bayes' theorem on a detector that identifies leptons;
- estimate the efficiency of a selection from passes and trials, give its uncertainty from the binomial distribution, and say what to report when every trial passes;
- add the counts of channels and years, write the mean count as signal plus background, and estimate the background from sidebands;
- compute the probability of a count as large as the one seen, and see how it changes with the background;
- compare the Poisson tail with the Gaussian one, and recognise the heavy tails of real noise;
- read the CMS events in Go, rebuild the mass of four leptons from their energies and momenta, and count a window and its sidebands.

## Are you ready?

This chapter uses the Poisson distribution and the uncertainty of a count (@sec:dis-poisson), the Gaussian and its tails (@sec:dis-gaussian), and tests of Go code (@sec:gop-tests). Try the questions.

::: check chk:prb-ready
1. A counter records 400 events in a run. What is the standard uncertainty of the count? (@sec:dis-poisson)
2. Counts follow the Poisson distribution with the mean $\mu = 2$. What is the probability of no count at all? (@sec:dis-poisson)
3. A reading is Gaussian with the mean 10 and the standard deviation 2. About what fraction of readings lie above 14? (@sec:dis-gaussian)
4. A Go test runs a random simulation 1000 times and compares the mean of the runs with the exact mean. Why must its tolerance depend on the number of runs? (@sec:gop-tests)
:::

## Predict

Before you read on, write down your answers. (1) A bin expects 1.4 events of background and holds 7. Is the chance of 7 or more about one in ten, one in a hundred or one in a thousand? (2) A detector finds each lepton with the probability 0.95. What fraction of events with four leptons does it find whole? (3) Twenty tests of a selection all pass. Is its efficiency 1? @sec:prb-binomial and @sec:prb-poisson give the answers, and @exr:prb-predict-check asks you to check yours.

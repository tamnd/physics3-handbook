---
title: Notes
---

## History

::: note {for=history}
Stanislaw Ulam had the idea in 1946, while he played solitaire during an illness. Instead of counting the ways a game could come out, deal many games and count the wins. With John von Neumann he used it on the ENIAC computer for the paths of neutrons through matter. Nicholas Metropolis named it after the casino of Monte Carlo. Metropolis and Ulam described the method to statisticians in 1949 [@metropolis1949]. Box and Muller gave their rule for normal draws in 1958 [@box1958]. Marsaglia showed in 1968 that the generators of the day put their numbers on planes [@marsaglia1968]. The method came to metrology much later. JCGM 101, the first supplement to the GUM, made it a standard way to evaluate uncertainty in 2008 [@jcgm2008mc].
:::

## Where it goes

Chapter 12 turns to the errors that a simulation of the stated inputs cannot show, the systematic errors that a budget leaves out. Chapter 13 reports the coverage intervals of this chapter with their names and their coverage probabilities. A Monte Carlo propagation needs nothing new for many outputs at once. Each trial gives a vector of outputs, and their covariance comes from the same trials, as in the second supplement to the GUM [@jcgm2011gum2]. Random numbers and simulation are treated in math3:P1, Chapter 13, and the laws of large numbers in math3:P1, Chapter 10. Monte Carlo integration and its error are in math3:C13, Chapter 1, planned. The bootstrap, which draws new samples from the data, is in math3:P2, Chapter 9.

## Other books

Taylor [@taylor1997] gives the rules for the propagation of uncertainties in his Chapter 3. They are the law that this chapter tests, and he does not treat Monte Carlo propagation. JCGM 101 [@jcgm2008mc] is the reference for the method, free from the BIPM, with worked examples and their intervals. The NIST Uncertainty Machine [@lafarge2015] runs both methods on a model of your own, and its paper works several examples.

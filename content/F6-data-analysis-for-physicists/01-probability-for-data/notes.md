---
title: Notes
---

## History

::: note {for=history}
Thomas Bayes, an English minister, worked out how to reason from observed passes and fails back to an unknown probability. He did not publish it. His friend Richard Price sent the essay to the Royal Society after Bayes died, and it appeared in 1763 [@stigler1986]. Pierre-Simon Laplace found the same rule on his own in 1774 and used it far more widely, on the births of boys and girls in Paris and on the masses of planets. What is now called Bayes' theorem is closer to Laplace's form.
:::

::: note {for=history}
Siméon Denis Poisson published the limit of the binomial distribution in 1837, in a book on the probability of the verdicts of juries [@stigler1986]. For sixty years it drew little notice. In 1898 Ladislaus Bortkiewicz showed that it fits rare events counted over many units, such as the deaths of Prussian soldiers kicked by horses. Physicists met it again in 1910, when Rutherford and Geiger counted alpha particles, as @sec:dis-rutherford tells.
:::

::: note {for=history}
The papers of the discovery in 2012 [@chatrchyan2012; @aad2012] used the tools of this chapter on a larger scale. Each combined several decay channels, as @eq:prb-poisson-sum pools counts. Each modelled its background and quoted the tail probability in Gaussian standard deviations. The field had agreed to call a result a discovery only at five standard deviations, a tail of about $3 \times 10^{-7}$. Both experiments reached it by combining channels, though no single channel did.
:::

::: note {for=history}
GW150914 arrived on 14 September 2015 at 09:50:45 UTC [@abbott2016], days before the first observing run of Advanced LIGO was due to begin. It reached Livingston about 7 ms before Hanford. A search for short bursts flagged it within three minutes. The teams then spent five months checking it, and much of that work was the study of the noise and its glitches that @sec:prb-gaussian began.
:::

## Where it goes

Chapter 2 replaces the flat background by a shape fitted to the whole spectrum, through the likelihood. Chapter 4 takes the degree of belief seriously and answers the question that the tail probability does not: how probable a signal is, given the data. Chapter 7 makes the tail probability a test with a stated level. Chapter 8 carries the uncertainty of $b$ into the result instead of showing it beside the result, as @fig:prb-tail-vs-b does. Chapter 9 counts the price of looking at many bins and choosing the window afterwards. Chapter 11 builds the matched filter that finds GW150914 in the noise of @fig:prb-ligo-noise. Chapter 12 undoes the smearing of a detector resolution, the step from the natural line to the measured one in @fig:prb-z-peak.

The rules of probability, the binomial and Poisson distributions and Bayes' theorem are treated as mathematics in math3:P1. The estimate of a proportion and its intervals are in math3:P2. The central limit theorem and the density of a function of a variable are in math3:P1.

## Other books

In a short and friendly book, Sivia and Skilling [@sivia2006] teach probability as a degree of belief. They go from the rules of this chapter to the analysis of data. Gregory [@gregory2005] covers the same ground at more length for physicists and astronomers. Cowan [@cowan1998] is the standard text of statistics for particle physicists; his Chapter 2 treats the binomial and Poisson distributions. Behnke and his coauthors [@behnke2013] explain efficiencies, tag and probe, and the methods of discovery as they are used at colliders. The statistics reviews of the Particle Data Group [@navas2024] summarise the methods in a few dense pages, revised every two years.

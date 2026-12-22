---
title: Notes
---

## History

::: note {for=history}
Abraham de Moivre found the bell in 1733, as the limit of the binomial probabilities of many coin tosses [@stigler1986]. Carl Friedrich Gauss in 1809 took it as the law of errors of observation, and showed that it makes the mean, and least squares, the best estimate. Pierre-Simon Laplace in 1810 proved the first general form of the central limit theorem: a sum of many small independent errors tends to the bell, whatever their shapes. That gave Gauss's law a reason. Siméon Denis Poisson published his law in 1837, in a book on the probability of verdicts in courts. It stayed a curiosity until Ladislaus von Bortkiewicz in 1898 fitted it to rare events, among them the soldiers of the Prussian army killed by the kicks of horses. In 1908 William Sealy Gosset, a chemist at the Guinness brewery who wrote as "Student", found the distribution of the mean of a few readings with an estimated standard deviation. The alpha counts of Rutherford and Geiger in 1910, with Bateman's note, were among the first tests of the Poisson law in physics [@rutherford1910], and they showed that radioactive decays are independent events.
:::

## Where it goes

Chapter 5 gives each input of a budget a distribution: a Gaussian for a Type A mean, a rectangle for a rounded reading or a data-sheet limit, and the Poisson law for a count. Chapter 6 propagates the standard deviations through a model, and Chapter 7 adds the covariances. Chapter 10 tests the Rutherford counts against the Poisson law with one number for all classes, the chi-squared of a table. Chapter 11 propagates whole distributions by simulation, where the central limit theorem may fail. Chapter 13 uses the Gaussian and the $t$ distribution of @eq:dis-student-t to turn a standard uncertainty into a coverage interval.

## Other books

The GUM [@jcgm2008gum] gives the rectangular distribution in its section 4.3.7, and the central limit theorem and the $t$ distribution in its Annex G. The VIM [@jcgm2012vim; @tcvn2009vim] defines the random error. Taylor [@taylor1997] treats the normal distribution in his Chapter 5 and the Poisson distribution in his Chapter 11. Hughes and Hase [@hughes2010] give the Gaussian, the Poisson law and the central limit theorem in their Chapter 3. Knoll [@knoll2000] treats counting statistics, with background and dead time, for radiation detectors. Stigler [@stigler1986] tells the story of the normal law from de Moivre to Laplace.

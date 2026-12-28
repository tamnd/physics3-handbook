---
title: Bayesian inference
---

::: figure fig:bay-opening {fig=f6-04-opening width=1}
The Hubble diagram of the 197 type Ia supernovae of DES-SN5YR below the redshift 0.1 [@sanchez2024; @des2024]. (a) The peak magnitude $m$ of each supernova, corrected for the width and the colour of its light curve, against its redshift $z$, with its uncertainty. The three lines are the magnitudes expected for $H_0 = 65$, 70 and 75 km/s/Mpc, all with the absolute magnitude $M = -19.253$ of the Cepheid ladder [@riess2022]. (b) The same points less the line of 70, with their weighted means in six bins of $\log z$. The lines of 65 and 75 lie 0.161 above and 0.150 below. A brighter $M$ would move all three lines down together. What can the points say about $H_0$, and how sure can you be?
:::

A type Ia supernova is the explosion of a white dwarf, and at its peak it shines with nearly the same power every time. Corrected for the width of its light curve [@phillips1993] and for its colour, the peak magnitude varies by only about 0.1 between supernovae [@des2024]. So its apparent magnitude $m$ gives its distance, through the distance modulus of A1 (@eq:dst-distance-modulus). With the distance $d$ in megaparsecs, that reads
$$ m - M = 5 \log_{10} d + 25 . $$ {#eq:bay-modulus}

The Hubble diagram of DES-SN5YR, released in 2024, holds 1829 such supernovae [@sanchez2024; @des2024]. The Dark Energy Survey found 1635 of them, and 194 nearby ones come from earlier surveys. @fig:bay-opening shows the 197 nearest, below $z = 0.1$, nearly all from the earlier surveys. There the law of Hubble, $d = cz/H_0$, is off by less than 8 percent (@sec:hub-hubble-law). @sec:bay-grid adds the correction, and the lines of the figure include it. Put the law into @eq:bay-modulus:
$$ m \approx M - 5 \log_{10} H_0 + 5 \log_{10} cz + 25 , $$ {#eq:bay-hubble-line}
with $H_0$ in km/s/Mpc and $cz$ in km/s. The points rise along a line of slope 5 per factor of ten in $z$, as they should. Their height fixes only the sum $M - 5\log_{10} H_0$.

That is the trap of this diagram. A value of $H_0$ larger by 7 percent lowers every line by $5\log_{10} 1.07 = 0.15$. A value of $M$ brighter by 0.15 does the same. So $H_0$ cannot come from this Hubble diagram without a calibrated absolute magnitude. The lab of this chapter takes $M$ from the SH0ES team [@riess2022]. They measured Cepheids in nearby galaxies that also hosted a type Ia supernova, the ladder that A1 climbs in @sec:hub-distance-ladder. DES computes each distance modulus as the corrected peak magnitude less one fixed absolute magnitude, and says that its moduli assume $H_0 = 70$ [@des2024]. Its file gives both magnitudes, and their difference is $-19.3232$ for every supernova. With the $M = -19.253$ of SH0ES, the points of @fig:bay-opening lie a little below the line of 70.

So what should you believe about $H_0$ after you have seen the supernovae? The likelihood of Chapter 2 cannot answer that question. It gives the probability of the data for each value of a parameter, not the probability of a value (@sec:lik-function). For that you need Bayes' theorem of @sec:prb-rules, and a statement of what you believed before the data.

@sec:bay-theorem turns a likelihood and a prior into a posterior, first on a Poisson mean with 12 counts. @sec:bay-priors asks where priors come from, and how much they matter for 3 counts, for 300 and for none. @sec:bay-grid computes posteriors on a grid in Go, for one parameter and for two. Its example finds the offset of the moduli and the deceleration of the expansion from 955 supernovae. @sec:bay-marginal integrates out a parameter that the question does not ask about, and asks which centre should stand for a posterior. @sec:bay-intervals reports credible intervals and sets them beside the confidence intervals of Chapter 2. The lab of @sec:bay-hubble-lab then finds $H_0$. The code is the Go package `examples/F6/posterior`. It is tested on posteriors whose formula is known, then on simulated supernovae, and last on the numbers of DES-SN5YR that the text prints.

## Goals

After this chapter you can:

- write Bayes' theorem for a parameter, and say what the prior, the likelihood, the posterior and the evidence each are;
- find the posterior of a Poisson mean under a flat prior, and update it with the counts of a second run;
- choose between a flat prior, a prior flat in the logarithm and the prior of Jeffreys, and say when the choice matters;
- turn an earlier measurement into a prior, and say when two results should not be combined;
- compute a posterior on a grid for one and two parameters, and check that the grid covers it;
- integrate out a parameter, and report the mean, the median or the mode of a posterior;
- give a credible interval, and say how it differs from a confidence interval;
- find $H_0$ from the supernovae with a calibrated absolute magnitude.

## Are you ready?

This chapter uses Bayes' theorem (@sec:prb-rules), the Poisson distribution (@sec:prb-poisson), the likelihood interval (@sec:lik-intervals) and the weighted mean (@sec:cmb-weighted-mean). Try the questions.

::: check chk:bay-ready
1. A test passes 95 percent of electrons and 1 percent of pions. Among the candidates, 20 percent are electrons. What fraction of the candidates that pass are electrons? (@sec:prb-rules)
2. A counter has the mean 10 counts per run. What is the probability of exactly 12 counts in a run? (@sec:prb-poisson)
3. A run gives 12 counts. Where does the Poisson likelihood $L(\mu)$ reach its maximum, and which rule gives its interval of one standard deviation? (@sec:lik-intervals)
4. Two results are $5.0 \pm 0.2$ and $5.6 \pm 0.2$. What are their weighted mean and its uncertainty? (@sec:cmb-weighted-mean)
:::

## Predict

Before you read on, write down your answers. (1) One experiment sees 3 counts and another sees 300. In which of the two does the choice of the prior change the answer more, compared with the width of the posterior? (2) A prior is flat in the mean rate $\mu$. Is it also flat in the mean time between counts, $\tau = 1/\mu$? (3) A posterior of two parameters is computed on a grid of 100 cells along each axis. How many cells would the same grid need for 20 parameters? @sec:bay-theorem, @sec:bay-priors and @sec:bay-grid give the answers, and @exr:bay-predict-check asks you to check yours.

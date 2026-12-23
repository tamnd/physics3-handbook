---
title: Summary
---

- Alpha, beta and gamma. Alpha rays stop in a few centimetres of air or in paper, beta rays in a few millimetres of aluminium. Gamma rays fall off as $I = I_0e^{-\mu x}$ (@eq:dcy-attenuation); for cobalt-60 in lead $\mu = \qty{0.6669}{cm^{-1}}$, so $\qty{1.04}{cm}$ halves them. A magnet bends a ray on a circle of radius $r = p/(|q|B)$. An alpha particle of $\qty{5}{MeV}$ has 136 times the momentum of an electron of $\qty{1}{MeV}$. In 1908 Rutherford and Geiger found the charge $2e$ of the alpha particle. In 1909 Rutherford and Royds showed that alpha particles become helium (@xp:dcy-royds). In alpha decay $A$ falls by 4 and $Z$ by 2 (@eq:dcy-radium-alpha). In beta decay $Z$ changes by 1 and $A$ stays (@eq:dcy-carbon-beta). Gamma decay changes neither (@eq:dcy-cobalt).
- The decay law. If each nucleus has the same chance $\lambda\,\mathrm{d}t$ to decay in each $\mathrm{d}t$, whatever its age and its surroundings (@law:dcy-constant-chance), then $N(t) = N_0e^{-\lambda t}$ (@thm:dcy-decay-law). The half-life is $t_{1/2} = \ln 2/\lambda$ (@eq:dcy-half-life) and the mean life $\tau = 1/\lambda = 1.443\,t_{1/2}$ (@eq:dcy-mean-life). The activity $A = \lambda N$ (@eq:dcy-activity) is counted in becquerels; a gram of radium has $\qty{3.658e10}{Bq}$, about one curie. Rutherford's thoron currents of 1900 lie on a line in $\ln I$ with $t_{1/2} = \qty{60.6(22)}{s}$ (@xp:dcy-thoron), 2.2 standard uncertainties above the modern $\qty{55.6}{s}$.
- Random decays and Poisson counts. For $n$ independent nuclei that each decay with a small probability $p$, the number $k$ of decays follows the Poisson law $P(k) = \mu^ke^{-\mu}/k!$ with $\mu = np$ (@thm:dcy-poisson). Its mean and variance are both $\mu$, so a count $N$ is uncertain by about $\sqrt{N}$. The 2608 counts of 1910 give $\chi^2 = 12.96$ for 10 degrees of freedom against the Poisson law with $\mu = 3.87$ (@eq:dcy-chi2), with $p = 0.23$. Their four parts scatter a little more than the counts allow, with $\chi^2 = 8.56$ for 3 degrees of freedom. For large $\mu$ the Poisson law tends to a Gaussian with the standard deviation $\sqrt{\mu}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I$ | intensity of a beam of gamma rays | @sec:dcy-three-rays |
| $I_0$ | intensity of the beam before the absorber | @sec:dcy-three-rays |
| $x$ | thickness of the absorber | @sec:dcy-three-rays |
| $\mu$ | attenuation coefficient | @sec:dcy-three-rays |
| $\rho$ | density | @sec:dcy-three-rays |
| $r$ | radius of the circle of a charged particle in a magnetic field | @sec:dcy-three-rays |
| $p$ | momentum of the particle | @sec:dcy-three-rays |
| $q$ | charge of the particle | @sec:dcy-three-rays |
| $B$ | magnetic field | @sec:dcy-three-rays |
| $Z$ | charge number, the number of protons | @sec:dcy-three-rays |
| $A$ | mass number, the number of nucleons | @sec:dcy-three-rays |
| $N$ | neutron number, $A - Z$ | @sec:dcy-three-rays |
| $\bar{\nu}$, $\nu$ | antineutrino and neutrino | @sec:dcy-three-rays |
| $\gamma$ | photon of a gamma ray | @sec:dcy-three-rays |
| $\lambda$ | decay constant | @sec:dcy-decay-law |
| $N(t)$ | number of nuclei left at the time $t$ | @sec:dcy-decay-law |
| $N_0$ | number of nuclei at $t = 0$ | @sec:dcy-decay-law |
| $n$ | number of throws in the dice game | @sec:dcy-decay-law |
| $t_{1/2}$ | half-life | @sec:dcy-decay-law |
| $\tau$ | mean life | @sec:dcy-decay-law |
| $A$ | activity, the number of decays per unit time | @sec:dcy-decay-law |
| $I$ | current in the thoron chamber | @sec:dcy-decay-law |
| $n$ | number of nuclei watched | @sec:dcy-poisson |
| $p$ | probability that one nucleus decays in $\Delta t$ | @sec:dcy-poisson |
| $\Delta t$ | time of one count | @sec:dcy-poisson |
| $k$ | number of decays or counts in one interval | @sec:dcy-poisson |
| $\mu$ | mean number of counts in one interval | @sec:dcy-poisson |
| $P(k)$ | probability of $k$ counts | @sec:dcy-poisson |
| $O_k$, $E_k$ | observed and expected numbers of intervals in the class $k$ | @sec:dcy-poisson |
| $\chi^2$ | the sum of $(O_k - E_k)^2/E_k$ over the classes of a table of counts | @sec:dcy-poisson |
| $N$ | number of counts | @sec:dcy-poisson |

---
title: Summary
---

- Alpha, beta and gamma. Alpha rays stop in a few centimetres of air or in paper, beta rays in a few millimetres of aluminium. Gamma rays fall off as $I = I_0e^{-\mu x}$ (@eq:dcy-attenuation); for cobalt-60 in lead $\mu = \qty{0.6669}{cm^{-1}}$, so $\qty{1.04}{cm}$ halves them. A magnet bends a ray on a circle of radius $r = p/(|q|B)$. An alpha particle of $\qty{5}{MeV}$ has 136 times the momentum of an electron of $\qty{1}{MeV}$. In 1908 Rutherford and Geiger found the charge $2e$ of the alpha particle. In 1909 Rutherford and Royds showed that alpha particles become helium (@xp:dcy-royds). In alpha decay $A$ falls by 4 and $Z$ by 2 (@eq:dcy-radium-alpha). In beta decay $Z$ changes by 1 and $A$ stays (@eq:dcy-carbon-beta). Gamma decay changes neither (@eq:dcy-cobalt).
- The decay law. If each nucleus has the same chance $\lambda\,\mathrm{d}t$ to decay in each $\mathrm{d}t$, whatever its age and its surroundings (@law:dcy-constant-chance), then $N(t) = N_0e^{-\lambda t}$ (@thm:dcy-decay-law). The half-life is $t_{1/2} = \ln 2/\lambda$ (@eq:dcy-half-life) and the mean life $\tau = 1/\lambda = 1.443\,t_{1/2}$ (@eq:dcy-mean-life). The activity $A = \lambda N$ (@eq:dcy-activity) is counted in becquerels; a gram of radium has $\qty{3.658e10}{Bq}$, about one curie. Rutherford's thoron currents of 1900 lie on a line in $\ln I$ with $t_{1/2} = \qty{60.6(22)}{s}$ (@xp:dcy-thoron), 2.2 standard uncertainties above the modern $\qty{55.6}{s}$.
- Random decays and Poisson counts. For $n$ independent nuclei that each decay with a small probability $p$, the number $k$ of decays follows the Poisson law $P(k) = \mu^ke^{-\mu}/k!$ with $\mu = np$ (@thm:dcy-poisson). Its mean and variance are both $\mu$, so a count $N$ is uncertain by about $\sqrt{N}$. The 2608 counts of 1910 give $\chi^2 = 12.96$ for 10 degrees of freedom against the Poisson law with $\mu = 3.87$ (@eq:dcy-chi2), with $p = 0.23$. Their four parts scatter a little more than the counts allow, with $\chi^2 = 8.56$ for 3 degrees of freedom. For large $\mu$ the Poisson law tends to a Gaussian with the standard deviation $\sqrt{\mu}$.
- Decay chains. A parent with the decay constant $\lambda_1$ that feeds a radioactive daughter with $\lambda_2$ gives the Bateman solution @eq:dcy-bateman and the activity ratio @eq:dcy-activity-ratio. If $\lambda_1 \ll \lambda_2$, the daughter activity grows as $1 - e^{-\lambda_2 t}$ up to the parent activity. This is secular equilibrium, with $N_2/N_1 = t_{1/2,2}/t_{1/2,1}$. The radon in a sealed radium source reaches 0.9957 of the radium activity in 30 days. A tonne of uranium-238 in an old ore holds $\qty{0.340}{g}$ of radium. If the parent lives only some ten times longer than the daughter, the ratio settles at $\lambda_2/(\lambda_2 - \lambda_1)$, 1.105 for lead-212 and bismuth-212. The daughter has the most nuclei at $t_{\max}$ (@eq:dcy-tmax). Uranium-238 reaches lead-206 by 8 alpha and 6 beta decays. Its radon seeps into houses, where the WHO sets a reference level of $\qty{100}{Bq/m^3}$.
- The energy of a decay. The Q value follows from the masses of the neutral atoms (@eq:dcy-q-alpha, @eq:dcy-q-beta). Polonium-210 has $Q_\alpha = \qty{5407.5}{keV}$, and its alpha particle takes $\qty{5304}{keV}$ of it. Among the even isotopes of polonium, $Q_\alpha$ grows by less than a factor of two while the half-life falls by a factor of $10^{14}$. The logarithm of the half-life lies near a line in $1/\sqrt{Q_\alpha}$ (@fig:dcy-geiger-nuttall), and quantum tunnelling explains it. Beta electrons have a continuous spectrum up to an end point at the Q value. Ellis and Wooster measured $\qty{0.344(40)}{MeV}$ of heat per decay of bismuth-210, against a Q value of $\qty{1.16}{MeV}$. Pauli explained the gap with the neutrino (@eq:dcy-beta-neutrino). Gamma rays come in sharp lines, such as the lines of cobalt-60 at $\qty{1173.2}{keV}$ and $\qty{1332.5}{keV}$.
- Clocks in rocks and bones. Living carbon holds carbon-14 at a fixed activity, $\qty{0.226}{Bq}$ per gram, and after death @eq:dcy-age gives the time; a quarter of the activity means $\qty{11400}{yr}$. Laboratories report conventional ages with the Libby half-life of 5568 years. The curve IntCal20 turns them into calendar ages, and 11 136 BP becomes 13 091 years before 1950. Potassium-argon dating counts the argon trapped since a lava set (@eq:dcy-kar-age), and a basalt of the Columbia River gives $\qty{1.744e7}{yr}$. Patterson's lead of five meteorites lies on one isochron (@eq:dcy-isochron) with the slope $0.603 \pm 0.009$, which gives $(4.58 \pm 0.02) \times 10^{9}$ years. The absorbed dose $D$ is counted in grays, $\qty{1}{Gy} = \qty{1}{J/kg}$, and the equivalent dose $H = w_R D$ in sieverts weighs alpha particles by 20. Natural sources give $\qty{2.4}{mSv}$ a year on average, about half of it from radon. The potassium-40 in a body decays about four thousand times a second.
- Counting the background. A Geiger tube counts a fixed fraction $\varepsilon$ of the decays near it, and a background record of 10 s intervals tests the Poisson law. In the simulated sample record the background gives $s^2/\bar{n} = 1.00$ and $\chi^2 = 8.98$ for 5 degrees of freedom. A dish of $\qty{200}{g}$ of salt substitute holds $\qty{3327}{Bq}$ of potassium-40 and adds $(0.343 \pm 0.032)\ \mathrm{s^{-1}}$, so $\varepsilon = 1.03 \times 10^{-4}$. The uncertainty of a difference of two counts comes from the sum of their variances.
- Misconceptions. A sample is not gone after two half-lives, and an old nucleus is no closer to decay than a new one. Most sources do not glow, and food exposed to gamma rays does not become radioactive. The scatter of the counts belongs to the decays, not to the counter. A long half-life makes a gram of a nuclide less active, not more.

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
| $\lambda_1$, $\lambda_2$ | decay constants of the parent and of the daughter | @sec:dcy-chains |
| $N_1$, $N_2$ | numbers of nuclei of the parent and of the daughter | @sec:dcy-chains |
| $A_1$, $A_2$ | activities of the parent and of the daughter | @sec:dcy-chains |
| $t_{\max}$ | time at which the daughter has the most nuclei | @sec:dcy-chains |
| $Q_\alpha$, $Q_{\beta^-}$ | Q values of an alpha decay and of a beta-minus decay | @sec:dcy-energy |
| $M$ | mass of a neutral atom | @sec:dcy-energy |
| $\Delta$ | mass excess, $(M - A\,\mathrm{u})c^2$ | @sec:dcy-energy |
| $K_\alpha$ | kinetic energy of the alpha particle | @sec:dcy-energy |
| $A_0$ | activity per gram of living carbon | @sec:dcy-dating |
| $\lambda_{\mathrm{e}}$ | decay constant of the branch of potassium-40 to argon-40 | @sec:dcy-dating |
| $N_{\mathrm{K}}$ | number of nuclei of potassium-40 left | @sec:dcy-dating |
| $N_{\mathrm{Ar}}$ | number of atoms of argon-40 made by decay | @sec:dcy-dating |
| $\lambda_{235}$, $\lambda_{238}$ | decay constants of uranium-235 and of uranium-238 | @sec:dcy-dating |
| $a_0$, $b_0$ | ratios of lead-206 and of lead-207 to lead-204 at the start | @sec:dcy-dating |
| $D$ | absorbed dose | @sec:dcy-dating |
| $w_R$ | radiation weighting factor | @sec:dcy-dating |
| $H$ | equivalent dose | @sec:dcy-dating |
| $\bar{n}$ | mean number of counts in an interval of a record | @sec:dcy-geiger-lab |
| $s$ | standard deviation of the counts in the intervals of a record | @sec:dcy-geiger-lab |
| $m$ | number of intervals in a record | @sec:dcy-geiger-lab |
| $\varepsilon$ | efficiency of a counter | @sec:dcy-geiger-lab |
| $R_\mathrm{b}$ | count rate of the background | @sec:dcy-geiger-lab |
| $R_\mathrm{s}$ | count rate of the salt with the background | @sec:dcy-geiger-lab |
| $A_\mathrm{KCl}$ | activity per gram of potassium chloride | @sec:dcy-geiger-lab |

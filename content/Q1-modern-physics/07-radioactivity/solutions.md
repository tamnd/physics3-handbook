---
title: Solutions
---

## Check yourself

::: answer chk:dcy-three-rays
1. Paper stops alpha rays, and a magnet bends beta rays. So the rays are gamma rays.
2. By @eq:dcy-attenuation, a layer of $\ln 2/\mu = \ln 2/\qty{0.6669}{cm^{-1}} = \qty{1.04}{cm}$ halves them. One eighth is three halvings, so it takes $3 \times \qty{1.039}{cm} = \qty{3.12}{cm}$.
3. ${}^{210}_{84}\mathrm{Po} \rightarrow {}^{206}_{82}\mathrm{Pb} + {}^{4}_{2}\mathrm{He}$ and ${}^{210}_{82}\mathrm{Pb} \rightarrow {}^{210}_{83}\mathrm{Bi} + \mathrm{e}^- + \bar{\nu}$. In each equation the $A$ and the $Z$ on the two sides add up to the same numbers.
:::

::: answer chk:dcy-decay-law
1. Thirty minutes are three half-lives, so $(1/2)^3 = 1/8$ is left. By @eq:dcy-mean-life, $\tau = \qty{10}{min}/\ln 2 = \qty{14.4}{min}$.
2. The chance $p = 1/6$ belongs to one whole throw, but $\lambda$ is a rate. After one throw $1 - p = 5/6$ is left, so $e^{-\lambda} = 5/6$ and $\lambda = -\ln(5/6) = 0.182$. The two are nearly the same when $p$ is small, because $-\ln(1 - p) \approx p$ then.
3. A nucleus has no memory, so its age does not count. The chance is $(1/2)^{3.8/3.8215} = 0.502$, the same as for a new nucleus.
:::

::: answer chk:dcy-poisson
1. The standard uncertainty is $\sqrt{400} = 20$, or 5 percent. One percent needs $1/\sqrt{N} = 0.01$, so $N = 10\,000$ counts.
2. The limit keeps $\mu = np$ fixed while $p \to 0$. Then $1 - p \to 1$, and $np(1 - p) \to np = \mu$.
3. Fifteen classes give 15 terms. The total and the mean both come from the table, so $15 - 2 = 13$ degrees of freedom are left.
:::

::: answer chk:dcy-chains
1. Equal activities mean $\lambda_1 N_1 = \lambda_2 N_2$. The decay constants differ, so the numbers differ in the inverse ratio: the member with the shorter life is the rarer one.
2. The radium is made again from its parent thorium-230, whose half-life of $75\,400$ years keeps its activity nearly constant. So the radium activity grows as $1 - e^{-\lambda t}$ with the radium half-life of 1600 years. After a thousand years it is back to $1 - 2^{-1000/1600} = 35$ percent of its old value.
3. $A$ falls from 232 to 208, by 24, so there are $24/4 = 6$ alpha decays. These lower $Z$ by 12, but $Z$ falls only from 90 to 82, by 8. So there are 4 beta decays.
:::

::: answer chk:dcy-energy
1. The parent atom has $Z$ electrons and the daughter atom $Z + 1$. The emitted electron makes up the difference, so the atomic masses on the two sides hold the same number of electrons. Only the small binding energies of the electrons are left out.
2. On the line, $\log_{10}(t_{1/2}/\mathrm{s}) = -54.459 + 142.005/\sqrt{Q_\alpha/\mathrm{MeV}}$. It gives 9.05 at $\qty{5}{MeV}$ and $-4.25$ at $\qty{8}{MeV}$. The emitter with $\qty{8}{MeV}$ has the shorter half-life, by a factor of about $10^{13}$. The line holds for polonium, so for other elements this is a rough guide.
3. Two bodies with a total momentum of zero can share a fixed energy in one way only. So each alpha particle gets the same energy. An electron with a spread of energies means that a third body takes the rest in each decay.
:::

::: answer chk:dcy-dating
1. The production of carbon-14 has changed over time, so the activity at the start was not always $\qty{0.226}{Bq}$ per gram. And the Libby half-life is 2 percent too short. The curve, measured on tree rings and other samples of known age, corrects both. After 50 000 years only 0.23 percent of the carbon-14 is left, and the background of the counter hides its decays.
2. Molten lava loses its argon, so the clock starts with no argon-40 when the lava sets. A rock that lost half of its argon shows half the ratio $N_{\mathrm{Ar}}/N_{\mathrm{K}}$. For a young rock that means about half the true age: the basalt of @ex:dcy-imnaha would give $\qty{8.74e6}{yr}$ instead of $\qty{1.744e7}{yr}$.
3. The irons hold almost no uranium, so their lead has hardly grown since they formed. Their ratios lie close to $a_0$ and $b_0$, the lead at the start, and fix the low end of the line. The stones, with more uranium, have moved far up the line and fix its slope.
:::

::: answer chk:dcy-lab
1. The rate is $1200/\qty{3600}{s} = \qty{0.333}{s^{-1}}$. The count has the uncertainty $\sqrt{1200} = 34.6$, so the rate is $(0.333 \pm 0.010)\ \mathrm{s^{-1}}$.
2. The two counts are independent, so their variances add, and the variance of a difference is the sum of the two variances. The uncertainties themselves add only when the two errors always go the same way.
3. No. For $m = 100$ the ratio has the spread $\sqrt{2/99} = 0.142$, and 1.25 lies 1.76 spreads above 1. A value this far from 1 comes by chance in about one record in thirteen. Count longer before you decide.
:::

## Problems

::: answer exr:dcy-equations
(a) Thorium-234. (b) Protactinium-234. (c) Neon-22. (d) Calcium-40.
:::

::: solution exr:dcy-equations
In alpha decay $A$ falls by 4 and $Z$ by 2. In beta decay with an electron $Z$ grows by 1, and with a positron $Z$ falls by 1. In both kinds of beta decay $A$ stays the same.

$$ {}^{238}_{92}\mathrm{U} \rightarrow {}^{234}_{90}\mathrm{Th} + {}^{4}_{2}\mathrm{He}, \qquad {}^{234}_{90}\mathrm{Th} \rightarrow {}^{234}_{91}\mathrm{Pa} + \mathrm{e}^- + \bar{\nu}, $$

$$ {}^{22}_{11}\mathrm{Na} \rightarrow {}^{22}_{10}\mathrm{Ne} + \mathrm{e}^+ + \nu, \qquad {}^{40}_{19}\mathrm{K} \rightarrow {}^{40}_{20}\mathrm{Ca} + \mathrm{e}^- + \bar{\nu}. $$

The first two equations are the first two steps of @fig:dcy-decay-moves. Potassium-40 can also turn into argon-40, by a positron or by the capture of an electron, but the electron branch is the larger.
:::

::: answer exr:dcy-lead-brick
(a) 0.0356, or 3.6 percent. (b) $\qty{10.4}{cm}$.
:::

::: solution exr:dcy-lead-brick
(a) By @eq:dcy-attenuation, $I/I_0 = e^{-0.6669 \times 5.0} = e^{-3.3345} = 0.0356$. (b) A factor of 1000 needs $e^{-\mu x} = 10^{-3}$, so $x = \ln 1000/\mu = 6.908/\qty{0.6669}{cm^{-1}} = \qty{10.36}{cm}$. This is ten halvings, because $2^{10} = 1024$. The law holds for a narrow beam. In a wide beam some rays scatter in the lead and still come out, so a real shield needs a little more.
:::

::: answer exr:dcy-royds-helium
About $4.9 \times 10^{15}$ atoms of helium, or $\qty{1.8e-4}{cm^3}$, which is $\qty{0.18}{mm^3}$.
:::

::: hint exr:dcy-royds-helium
Find the number of radon atoms from the activity with @eq:dcy-activity. Then find the share of them that decays in six days.
:::

::: solution exr:dcy-royds-helium
The activity of the radon was $A = 0.140 \times \qty{3.658e10}{Bq} = \qty{5.121e9}{Bq}$. Radon-222 has $\lambda = \ln 2/(\qty{3.8215}{d}) = \qty{2.099e-6}{s^{-1}}$, so by @eq:dcy-activity the tube held $N_0 = A/\lambda = 2.439 \times 10^{15}$ atoms of radon. In six days a share $1 - (1/2)^{6/3.8215} = 0.663$ of them decayed. Each decay gives three alpha particles, so $3 \times 0.663 \times 2.439 \times 10^{15} = 4.85 \times 10^{15}$ atoms of helium were made. Their volume is $4.85 \times 10^{15}/(2.687 \times 10^{19}\ \mathrm{cm^{-3}}) = \qty{1.8e-4}{cm^3}$. This is a small bubble, but the mercury pressed it into the narrow tube V. A gas at low pressure in a discharge tube needs little matter to give its lines, so the test was plausible. In fact Royds saw the yellow line of helium after two days.
:::

::: answer exr:dcy-c14-times
$\lambda = \qty{1.2160e-4}{yr^{-1}} = \qty{3.854e-12}{s^{-1}}$, $\tau = \qty{8223}{yr}$, and 0.8855 of it is left after $\qty{1000}{yr}$.
:::

::: solution exr:dcy-c14-times
By @eq:dcy-half-life, $\lambda = \ln 2/\qty{5700}{yr} = \qty{1.2160e-4}{yr^{-1}}$. A year has $\qty{3.1557e7}{s}$, so $\lambda = \qty{3.854e-12}{s^{-1}}$. By @eq:dcy-mean-life, $\tau = 1/\lambda = \qty{8223}{yr}$. After $\qty{1000}{yr}$, @eq:dcy-decay-law gives $e^{-0.12160} = 0.8855$. The sample loses about 11 percent in a thousand years.
:::

::: answer exr:dcy-co60-source
(a) $\qty{9.93e9}{Bq}$. (b) $8.88 \times 10^{18}$ nuclei, or $\qty{0.884}{mg}$.
:::

::: solution exr:dcy-co60-source
(a) The activity falls as the number of nuclei, so $A = \qty{3.7e10}{Bq} \times (1/2)^{10/5.2714} = \qty{3.7e10}{Bq} \times 0.2685 = \qty{9.93e9}{Bq}$. (b) $\lambda = \ln 2/(5.2714 \times \qty{3.1557e7}{s}) = \qty{4.167e-9}{s^{-1}}$. By @eq:dcy-activity, $N_0 = A_0/\lambda = 8.88 \times 10^{18}$. This is $8.88 \times 10^{18}/(6.022 \times 10^{23}) = 1.475 \times 10^{-5}$ mol, or $\qty{0.884}{mg}$. A source used in a hospital holds less than a milligram of the active metal.
:::

::: answer exr:dcy-dice-lambda
(c) For $p = 1/6$, $\lambda = 0.1823$ and $t_{1/2} = 3.80$ throws, against $\ln 2/p = 4.16$. For $p = 1/20$, $t_{1/2} = 13.51$ throws, against 13.86.
:::

::: solution exr:dcy-dice-lambda
(a) Each die stays with the probability $1 - p$ at each throw, and the throws are independent. So it stays $n$ throws with the probability $(1 - p)^n$, and the expected number left is $N_0(1 - p)^n$. Write $1 - p = e^{-\lambda}$, so $\lambda = -\ln(1 - p)$ and $(1 - p)^n = e^{-\lambda n}$. (b) The series $-\ln(1 - p) = p + p^2/2 + \cdots$ gives $\lambda \approx p$ when $p \ll 1$. (c) For $p = 1/6$, $\lambda = 0.1823$ and $t_{1/2} = \ln 2/\lambda = 3.80$ throws, while $\ln 2/p = 4.16$, which is 9 percent more. For $p = 1/20$, $\lambda = 0.05129$ and $t_{1/2} = 13.51$, while $\ln 2/p = 13.86$, only 3 percent more. For a nucleus the chance in a short time $\mathrm{d}t$ is $\lambda\,\mathrm{d}t$, which is as small as you like, so the two values agree exactly.
:::

::: answer exr:dcy-memory
(a) $e^{-\lambda s}$, whatever $t$ is. (b) $e^{-\lambda t_m} = 1/2$ gives $t_m = t_{1/2}$. (c) A few nuclei live much longer than the rest and pull the mean up.
:::

::: solution exr:dcy-memory
(a) The probability that a nucleus survives to $t$ is $e^{-\lambda t}$, by @eq:dcy-decay-law. The probability that it survives to $t + s$, given that it reached $t$, is $e^{-\lambda(t + s)}/e^{-\lambda t} = e^{-\lambda s}$. This does not depend on $t$. (b) The median life $t_m$ is the time by which half of the nuclei have gone, so $e^{-\lambda t_m} = 1/2$ and $t_m = \ln 2/\lambda = t_{1/2}$. (c) No life is shorter than zero, but some lives are many half-lives long. These long lives raise the mean to $\tau = 1/\lambda = 1.443\,t_{1/2}$, while they leave the median where it is.
:::

::: answer exr:dcy-two-point
(a) $\lambda = \qty{0.01268}{s^{-1}}$ and $t_{1/2} = \qty{54.6}{s}$. (b) $\lambda = \qty{0.01098}{s^{-1}}$ and $t_{1/2} = \qty{63.1}{s}$.
:::

::: solution exr:dcy-two-point
(a) $\lambda = \ln(1/0.14)/\qty{155}{s} = \qty{0.01268}{s^{-1}}$, and $t_{1/2} = \ln 2/\lambda = \qty{54.6}{s}$. (b) $\lambda = \ln(0.69/0.018)/\qty{332}{s} = \qty{0.01098}{s^{-1}}$, and $t_{1/2} = \qty{63.1}{s}$. (c) Two readings give a line through two points, and the scatter of each point goes fully into the slope. The two pairs differ by $\qty{8.5}{s}$, much more than the uncertainty $\qty{2.2}{s}$ of the fit in @ex:dcy-thoron-half. A fit to all eight points lets the scatter of the points cancel in part. It also gives the scatter itself, and from it an uncertainty, which a pair of points cannot give.
:::

::: answer exr:dcy-thoron-offset
(a) $\lambda = \qty{0.01318}{s^{-1}}$, $I_0 = 1.018$ and $C = 0.0094$. (b) $t_{1/2} = \qty{52.6}{s}$. (c) Not with certainty.
:::

::: hint exr:dcy-thoron-offset
For each trial value of $\lambda$, the functions $e^{-\lambda t}$ and 1 make a linear fit with two unknowns. A short program can scan $\lambda$ from $\qty{0.010}{s^{-1}}$ to $\qty{0.015}{s^{-1}}$.
:::

::: solution exr:dcy-thoron-offset
(a) For a fixed $\lambda$, set the derivatives of $\sum_i w_i(I_i - I_0e^{-\lambda t_i} - C)^2$ with respect to $I_0$ and $C$ to zero, with $w_i = 1/I_i^2$. This gives two linear equations for $I_0$ and $C$. A scan of $\lambda$ in steps of $\qty{1e-5}{s^{-1}}$ finds the least sum at $\lambda = \qty{0.01318}{s^{-1}}$, with $I_0 = 1.018$ and $C = 0.0094$. (b) Then $t_{1/2} = \ln 2/\lambda = \qty{52.6}{s}$. The steady current took the long tail away from the exponential, so the half-life fell from $\qty{60.6}{s}$ to $\qty{52.6}{s}$. It is now $\qty{3}{s}$ below the modern $\qty{55.6}{s}$ instead of $\qty{5}{s}$ above it. Divide each reading by $e^{-t\ln 2/55.6}$ to see the effect: the ratios are 1.00, 0.98, 1.10, 1.00, 0.97, 0.92, 1.22 and 1.60. Only the last two rise, as an offset would make them. (c) The relative sum of squares falls from about 0.116 for a plain exponential to 0.028, a factor of four for one more parameter. This favours the offset. But the readings have two figures and an unknown uncertainty, and the last point carries most of the effect. So the data hint at $C$, but they cannot settle it.
:::

::: answer exr:dcy-zero-count
$P(0) = e^{-7.74} = 4.35 \times 10^{-4}$. About 0.57 intervals, so most likely none.
:::

::: solution exr:dcy-zero-count
An interval of 15 s is two intervals of 7.5 s, so the mean is $\mu = 2 \times 3.87 = 7.74$. By @eq:dcy-poisson, $P(0) = e^{-\mu} = e^{-7.74} = 4.35 \times 10^{-4}$. The 2608 intervals of 7.5 s make 1304 intervals of 15 s. The expected number with no count is $1304 \times 4.35 \times 10^{-4} = 0.57$.
:::

::: answer exr:dcy-poisson-mean
The sum is $e^{-\mu}e^{\mu} = 1$, the mean of $k$ is $\mu$, and the mean of $k(k - 1)$ is $\mu^2$, so the variance is $\mu^2 + \mu - \mu^2 = \mu$.
:::

::: solution exr:dcy-poisson-mean
The sum is $\sum_k e^{-\mu}\mu^k/k! = e^{-\mu}e^{\mu} = 1$. For the mean, the term with $k = 0$ is zero, and $k/k! = 1/(k - 1)!$ for the others:

$$
\langle k\rangle = e^{-\mu}\sum_{k=1}^{\infty}\frac{\mu^k}{(k - 1)!} = \mu e^{-\mu}\sum_{j=0}^{\infty}\frac{\mu^j}{j!} = \mu.
$$

In the same way the terms with $k = 0$ and $k = 1$ drop out of $\langle k(k - 1)\rangle$, and $k(k - 1)/k! = 1/(k - 2)!$. So $\langle k(k - 1)\rangle = \mu^2$. Then $\langle k^2\rangle = \mu^2 + \mu$, and the variance is $\langle k^2\rangle - \langle k\rangle^2 = \mu$.
:::

::: answer exr:dcy-background
(a) $800 \pm 40$ counts in 10 min. (b) A variance measures spread, and spread does not cancel when you subtract.
:::

::: solution exr:dcy-background
(a) The net count is $1200 - 400 = 800$. The two counts follow Poisson laws, so their variances are 1200 and 400. For independent counts the variance of the difference is $1200 + 400 = 1600$, so the standard uncertainty is $\sqrt{1600} = 40$, or 5 percent. (b) If $x$ and $y$ are independent, the variance of $x - y$ is $\sigma_x^2 + \sigma_y^2$, because the sign of $y$ goes away when it is squared. A high reading of the background is as likely as a low one, so it can widen the difference as well as narrow it. The net count is uncertain by 40, not by $\sqrt{800} = 28$.
:::

::: answer exr:dcy-count-time
(a) $\qty{2000}{s}$. (b) $\qty{6000}{s}$ for each count.
:::

::: solution exr:dcy-count-time
(a) A relative uncertainty of 1 percent needs $1/\sqrt{N} = 0.01$, so $N = 10\,000$ counts. At 5 counts per second this takes $\qty{2000}{s}$, about 33 minutes. (b) Count for a time $T$ with the source and for $T$ without it. The counts are $10T$ and $5T$ for $T$ in seconds, the net count is $5T$, and its variance is $10T + 5T = 15T$. The relative uncertainty is $\sqrt{15T}/(5T) = 0.01$, so $T = 15/(5 \times 0.01)^2 = \qty{6000}{s}$. The background triples the time for each count, and with the two counts the work takes six times as long.
:::

::: answer exr:dcy-tmax
$t_{\max} = \ln(\lambda_2/\lambda_1)/(\lambda_2 - \lambda_1)$, and there $\lambda_1 N_1 = \lambda_2 N_2$.
:::

::: solution exr:dcy-tmax
The amount of daughter is largest where $\mathrm{d}N_2/\mathrm{d}t = 0$. By @eq:dcy-bateman this needs $-\lambda_1 e^{-\lambda_1 t} + \lambda_2 e^{-\lambda_2 t} = 0$, or $e^{(\lambda_2 - \lambda_1)t} = \lambda_2/\lambda_1$. Taking the logarithm gives @eq:dcy-tmax. At this moment the second equation of @eq:dcy-chain-rates reads $0 = \lambda_1 N_1 - \lambda_2 N_2$. So $A_1 = A_2$, whatever the two decay constants are. In @fig:dcy-chain-ratios (b) and (c) the two curves cross at $t_{\max}$.
:::

::: answer exr:dcy-actinium-series
7 alpha decays and 4 beta-minus decays.
:::

::: solution exr:dcy-actinium-series
$A$ falls from 235 to 207, by 28, and only alpha decays change $A$. So there are $28/4 = 7$ alpha decays. They lower $Z$ by 14, from 92 to 78. The chain ends at $Z = 82$, so 4 beta-minus decays raise $Z$ by 4.
:::

::: answer exr:dcy-basement
$7.15 \times 10^{9}$ atoms, with a mass of $\qty{2.6e-12}{g}$.
:::

::: solution exr:dcy-basement
The whole basement has the activity $A = \qty{300}{Bq/m^3} \times \qty{50}{m^3} = \qty{15000}{Bq}$. The decay constant is $\lambda = 0.693147/(3.8215 \times \qty{86400}{s}) = \qty{2.0993e-6}{s^{-1}}$. So $N = A/\lambda = 7.15 \times 10^{9}$ atoms. Their mass is $N \times \qty{222.02}{g/mol}/(\qty{6.02214e23}{mol^{-1}}) = \qty{2.6e-12}{g}$, a few picograms. A sensitive balance could never find this radon, but a counter finds it with ease.
:::

::: answer exr:dcy-radium-alpha
$Q_\alpha = \qty{4870.7}{keV}$ and $K_\alpha = \qty{4784.4}{keV}$.
:::

::: solution exr:dcy-radium-alpha
By @eq:dcy-q-alpha, $Q_\alpha = 23667.6 - 16372.0 - 2424.9 = \qty{4870.7}{keV}$. The alpha particle takes the share $M_{\mathrm{Rn}}/(M_{\mathrm{Rn}} + M_{\mathrm{He}}) = 222.0176/226.0202$ of it, so $K_\alpha = \qty{4784.4}{keV}$. The radon atom recoils with the remaining $\qty{86.3}{keV}$.
:::

::: answer exr:dcy-c14-q
$\qty{156.5}{keV}$.
:::

::: solution exr:dcy-c14-q
By @eq:dcy-q-beta, $Q_{\beta^-} = \qty{3019.89}{keV} - \qty{2863.42}{keV} = \qty{156.47}{keV}$. The nitrogen nucleus is heavy and takes almost no energy, so the end point of the electron spectrum equals the Q value, $\qty{156.5}{keV}$.
:::

::: answer exr:dcy-potassium-branches
1. $\qty{1310.9}{keV}$ to calcium-40 and $\qty{1504.4}{keV}$ to argon-40. 2. Yes, with at most $\qty{482.4}{keV}$.
:::

::: solution exr:dcy-potassium-branches
1. For the beta-minus branch, @eq:dcy-q-beta gives $Q = -33535.5 + 34846.4 = \qty{1310.9}{keV}$. For electron capture the atom of potassium-40 turns into an atom of argon-40, and the electron numbers on both sides agree. So $Q = -33535.5 + 35039.9 = \qty{1504.4}{keV}$.
2. In positron decay the nucleus loses one charge, so the daughter atom must shed one electron of its $Z$ electrons. That electron and the created positron both come out of the mass difference. The atomic masses must therefore differ by more than $2m_ec^2$, and the largest kinetic energy of the positron is $\qty{1504.4}{keV} - \qty{1022.0}{keV} = \qty{482.4}{keV}$. Potassium-40 can emit positrons, and NUBASE2020 lists this branch together with electron capture in 10.72 percent of its decays [@kondev2021].
:::

::: answer exr:dcy-charcoal
$\qty{8041}{yr}$, and the conventional age $\qty{7855}{yr}$ BP.
:::

::: solution exr:dcy-charcoal
The ratio is $A_0/A = 0.226/0.085 = 2.6588$, and $\ln 2.6588 = 0.97788$. By @eq:dcy-age, $t = (\qty{5700}{yr}/0.693147) \times 0.97788 = \qty{8041}{yr}$. The same formula with 5568 years gives $\qty{7855}{yr}$ BP. The conventional age is 2.3 percent shorter, as the half-lives are.
:::

::: answer exr:dcy-young-lava
$\qty{1.72e5}{yr}$.
:::

::: solution exr:dcy-young-lava
With $\lambda/\lambda_{\mathrm{e}} = 5.543/0.581 = 9.540$, @eq:dcy-kar-age gives $t = \ln(1 + 9.540 \times 10^{-5})/\qty{5.543e-10}{yr^{-1}} = \qty{1.721e5}{yr}$.
:::

::: answer exr:dcy-kar-short
The short form gives $\qty{1.752e7}{yr}$ against $\qty{1.744e7}{yr}$, so it is 0.5 percent too large.
:::

::: solution exr:dcy-kar-short
Write $x = (\lambda/\lambda_{\mathrm{e}})(N_{\mathrm{Ar}}/N_{\mathrm{K}})$. When $\lambda t \ll 1$, $x$ is small too, and $\ln(1 + x) \approx x$. Then $t \approx x/\lambda = N_{\mathrm{Ar}}/(\lambda_{\mathrm{e}} N_{\mathrm{K}})$. In a short time the potassium hardly decreases, so argon builds up at the steady rate $\lambda_{\mathrm{e}} N_{\mathrm{K}}$. For the basalt, $N_{\mathrm{Ar}}/N_{\mathrm{K}} = 1.0179 \times 10^{-3}$, and the short form gives $1.0179 \times 10^{-3}/\qty{5.81e-11}{yr^{-1}} = \qty{1.752e7}{yr}$. The full formula gives $\qty{1.744e7}{yr}$, so the short form is 0.5 percent too large, because $x = 0.0097$ is small but not zero.
:::

::: answer exr:dcy-patterson-slope
$t = \qty{4.557e9}{yr}$.
:::

::: solution exr:dcy-patterson-slope
Call the right side of @eq:dcy-isochron $f(t)$, with $\lambda_{235} = \qty{9.72e-10}{yr^{-1}}$ and $\lambda_{238} = \qty{1.537e-10}{yr^{-1}}$. Then $f(\qty{4.55e9}{yr}) = 0.5900$ and $f(\qty{4.56e9}{yr}) = 0.5940$. The slope 0.5927 lies between them, and halving the interval a few more times gives $t = \qty{4.557e9}{yr}$. Patterson's paper gives $(4.55 \pm 0.07) \times 10^{9}$ years.
:::

::: answer exr:dcy-background-energy
$\qty{0.168}{J}$.
:::

::: solution exr:dcy-background-energy
For gamma rays $w_R = 1$, and for a dose spread evenly through the body the effective dose equals the equivalent dose. So $D = \qty{2.4}{mGy} = \qty{2.4e-3}{J/kg}$, and the body absorbs $\qty{2.4e-3}{J/kg} \times \qty{70}{kg} = \qty{0.168}{J}$ in the year. That is the energy needed to lift an apple of $\qty{100}{g}$ by $\qty{17}{cm}$. So little energy can still do harm, because each ray leaves its energy in a few molecules and can break them.
:::

::: answer exr:dcy-alpha-weight
$\qty{20}{mSv}$; $\qty{20}{mGy}$ of gamma rays.
:::

::: solution exr:dcy-alpha-weight
With $w_R = 20$ for alpha particles, $H = 20 \times \qty{1}{mGy} = \qty{20}{mSv}$. Gamma rays have $w_R = 1$, so they need an absorbed dose of $\qty{20}{mGy}$ for the same equivalent dose.
:::

::: answer exr:dcy-c14-inventory
About $2.2 \times 10^{30}$ atoms, or 50 tonnes.
:::

::: hint exr:dcy-c14-inventory
Take the production and the decay to balance. In that steady state the number of atoms made each second equals the activity $\lambda N$.
:::

::: solution exr:dcy-c14-inventory
The Earth, with the radius $\qty{6371}{km}$, has the area $4\pi R^2 = \qty{5.10e18}{cm^2}$. So it makes $P = 1.64 \times 5.10 \times 10^{18} = \qty{8.37e18}{s^{-1}}$ atoms of carbon-14 each second. In the steady state $\lambda N = P$, so $N = P\tau$ with the mean life $\tau = \qty{5700}{yr}/0.693147 = \qty{8223}{yr} = \qty{2.595e11}{s}$. That gives $N = 2.17 \times 10^{30}$ atoms. With the molar mass $\qty{14.003}{g/mol}$ their mass is $\qty{5.05e7}{g}$, about 50 tonnes.
:::

::: answer exr:dcy-lab-time
About $\qty{26000}{s}$, or 7.2 hours.
:::

::: solution exr:dcy-lab-time
A count $N$ has the relative uncertainty $\sqrt{N}/N = 1/\sqrt{N}$. For 1 percent you need $N = 10\,000$ counts. At $\qty{0.384}{s^{-1}}$ they take $10\,000/0.384 = \qty{26042}{s}$, which is 7.23 hours.
:::

::: answer exr:dcy-lab-dead-time
$\qty{556}{s^{-1}}$; the tube loses 10 percent of the pulses.
:::

::: solution exr:dcy-lab-dead-time
In a long time $T$ the tube counts $R_\mathrm{c}T$ pulses and is dead for $R_\mathrm{c}T\tau_\mathrm{d}$ of the time. It is alive for $T(1 - R_\mathrm{c}\tau_\mathrm{d})$, and in that time the true rate gives $RT(1 - R_\mathrm{c}\tau_\mathrm{d})$ counts. These are the counted pulses, so $R(1 - R_\mathrm{c}\tau_\mathrm{d}) = R_\mathrm{c}$. Solved for $R_\mathrm{c}$, this is $R_\mathrm{c} = R/(1 + R\tau_\mathrm{d})$. Solved for $R$, it is $R = R_\mathrm{c}/(1 - R_\mathrm{c}\tau_\mathrm{d})$. With $R_\mathrm{c}\tau_\mathrm{d} = 500 \times 0.0002 = 0.1$, $R = 500/0.9 = \qty{555.6}{s^{-1}}$. At the $\qty{0.73}{s^{-1}}$ of the lab the loss is only $R_\mathrm{c}\tau_\mathrm{d} = 1.5 \times 10^{-4}$.
:::

::: answer exr:dcy-lab-lite-salt
About $\qty{2200}{Bq}$, and an extra rate of $\qty{0.23}{s^{-1}}$.
:::

::: solution exr:dcy-lab-lite-salt
The salt holds $0.66 \times \qty{200}{g} = \qty{132}{g}$ of KCl. By @eq:dcy-kcl-activity its activity is $132 \times \qty{16.634}{Bq} = \qty{2196}{Bq}$. The sample record gave $\varepsilon = 0.3433/3327 = 1.032 \times 10^{-4}$. So the extra rate is about $1.032 \times 10^{-4} \times \qty{2196}{s^{-1}} = \qty{0.227}{s^{-1}}$. This holds if the salt fills the dish to the same depth and has the same density, so that the tube sees the same layer.
:::

::: answer exr:dcy-lab-1910-ratio
Mean 3.872, variance 3.696, ratio 0.955; the ratio lies 1.6 spreads below 1.
:::

::: solution exr:dcy-lab-1910-ratio
The 2608 intervals hold 10 097 particles, so $\bar{n} = 10\,097/2608 = 3.8715$. The sum of $(k - \bar{n})^2$ over the classes, weighted by their numbers of intervals, is 9636.0. Divided by $m - 1 = 2607$ this gives $s^2 = 3.6962$. The ratio is $s^2/\bar{n} = 0.9547$. Its spread is $\sqrt{2/2607} = 0.0277$, so the ratio lies $(1 - 0.9547)/0.0277 = 1.6$ spreads below 1. A value this far from 1 comes by chance in about one record in ten, so the counts of 1910 agree with the Poisson law.
:::

::: answer exr:dcy-old-radon
0.166 in both cases.
:::

::: solution exr:dcy-old-radon
A nucleus survives one day with the probability $2^{-1/3.8215} = 0.8341$, so it decays within the day with the probability $0.1659$. The law has no memory (@sec:dcy-decay-law), so the nucleus that has lived 10 days has the same probability, 0.1659.
:::

::: answer exr:dcy-two-grams
$\qty{1.24e4}{Bq}$, about three million times smaller.
:::

::: solution exr:dcy-two-grams
The decay constant is $\lambda = 0.693147/(\qty{4.468e9}{yr} \times \qty{3.1557e7}{s/yr}) = \qty{4.916e-18}{s^{-1}}$. One gram holds $N = 6.02214 \times 10^{23}/238.051 = 2.5298 \times 10^{21}$ nuclei. So $A = \lambda N = \qty{1.244e4}{Bq}$. The ratio to the $\qty{3.658e10}{Bq}$ of radium is $2.94 \times 10^{6}$.
:::

---
title: Summary
---

- The CMS open data hold 278 events of four leptons from 2011 and 2012. Near 125 GeV one bin of 3 GeV holds 7 events, where its neighbours hold 0 to 3. The question of the chapter is how often chance by itself would do that.
- A probability is read as a frequency, the fraction of trials that pass in a long run, or as a degree of belief in a statement such as the value of a mass. Both readings obey the sum rule $P(A) + P(\bar{A}) = 1$ and the product rule $P(A \text{ and } B) = P(A \mid B)\,P(B)$. Bayes' theorem turns $P(B \mid A)$ into $P(A \mid B)$. An identification that accepts a real electron with 0.95 and a fake with 0.01 gives $P(\text{real} \mid \text{pass}) = 0.913$ when one candidate in ten is real, and 0.49 when one in a hundred is. The base rate matters as much as the test, and $P(B \mid A)$ is not $P(A \mid B)$.
- The selection efficiency $\varepsilon$ is the probability that a selection accepts what it should. Four leptons found independently with $\varepsilon = 0.95$ give $\varepsilon^4 = 0.81$. The number of passes in $n$ independent trials follows the binomial distribution, with the mean $n\varepsilon$ and the variance $n\varepsilon(1 - \varepsilon)$. An efficiency measured from $k$ passes in $n$ trials is $\hat\varepsilon = k/n$ with $u(\hat\varepsilon) = \sqrt{\hat\varepsilon(1 - \hat\varepsilon)/n}$. A simulated tag and probe with 940 passes of 1000 gives $0.940 \pm 0.008$, and 2000 simulated runs confirm the width. When all $n$ trials pass, the inefficiency is below $3/n$ at 95 percent: 0.15 for 20 trials, against the exact 0.139.
- The Poisson distribution of F2 is the binomial of many trials that each seldom succeed, with $\mu = n\varepsilon$. Independent Poisson counts add to a Poisson count whose mean is the sum of their means. So the six counts of three final states and two years pool into the 12 events of the window from 121 to 130 GeV, with the mean $\mu = s + b$. Sidebands from 103 to 118 GeV and from 133 to 148 GeV hold 14 events in 30 GeV, which gives the background $b = 4.2 \pm 1.12$ in the 9 GeV of the window. Symmetric sidebands are right for a background that rises in a straight line.
- The tail probability $P(k \ge 12 \mid 4.2) = 0.00137$ says that the background by itself gives 12 or more about once in 730 repeats. Code adds the tail from $N$ upward, since 1 minus a sum close to 1 loses digits. Over $b \pm u(b)$ the tail runs from 0.00009 to 0.0087, and other reasonable sidebands give $4.5 \times 10^{-6}$ or 0.0024. The bin of 7 on 1.4 has the tail 0.00062, but one of 37 bins reaches it with 0.023. The tail is the probability of the data with no signal, not the probability of no signal.

- The Poisson distribution of a large mean is close to a Gaussian, and $P(k \ge N \mid \mu) \approx 1 - \Phi(z)$ with $z = (N - \tfrac{1}{2} - \mu)/\sqrt{\mu}$. For 12 on 4.2 this gives $1.84 \times 10^{-4}$, 7.5 times too small, and 19 times without the half count. A count 3.8 standard deviations out still has a Poisson tail 2.08 times the Gaussian one at $\mu = 100$, and 1.31 times at 1000. The same 12 events are 3.8 standard deviations of the background, but only 3.0 as a tail probability.
- The whitened strain of LIGO Hanford around GW150914, 16 711 680 samples, is Gaussian out to 5 standard deviations: it has 9 samples beyond 5 where 9.58 are expected. Three of the 9 come from one glitch and lie beyond 8, where a Gaussian expects $2.1 \times 10^{-8}$. In single samples the wave reaches only 5.32, less than chance noise elsewhere; a matched filter finds it. Time slides measure the tail of the noise on the data, as sidebands measure a background. A robust spread, 1.4826 times the median distance from the median, is not moved by a few far values.
- The mass of four leptons is $m_{4\ell}^2 = (\sum E_i)^2 - |\sum \mathbf{p}_i|^2$, the same in every frame. One event of four muons gives 141.85 GeV of energy, 66.4 GeV of momentum and 125.34 GeV of mass. A function $y = g(x)$ that rises or falls steadily has the density $f_y = f_x/|\mathrm{d}y/\mathrm{d}x|$. A uniform angle $\varphi$, put through $m = M + (\Gamma/2)\tan\varphi$, gives the Breit-Wigner shape of a resonance, of full width $\Gamma$ at half maximum.
- The detector resolution is the spread of a measured value around the true one that the detector causes. The 47 events of the Z peak have a robust spread of $2.49 \pm 0.45$ GeV, against 1.63 GeV for the natural line. A simulation gives the resolution $\sigma_\mathrm{det} \approx 1.5$ GeV, between about 0.9 and 2.1 GeV, or 1.6 percent of the mass. Widths of a Breit-Wigner do not add in quadrature.
- In the lab, a Go program reads the six CSV files of CMS by the names of their columns, rebuilds all 278 masses within 0.01 GeV and counts 12 events in the window and 14 in the sidebands again.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(A)$ | the probability of the statement $A$ | @sec:prb-rules |
| $\bar{A}$ | the negation of $A$ | @sec:prb-rules |
| $P(A \mid B)$ | the probability of $A$ when $B$ is known to be true | @sec:prb-rules |
| $\varepsilon$ | the selection efficiency | @sec:prb-binomial |
| $\varepsilon_{4\ell}$ | the efficiency of a whole event of four leptons | @sec:prb-binomial |
| $n$ | the number of trials | @sec:prb-binomial |
| $k$ | the number of passes, or a count | @sec:prb-binomial |
| $\bar{k}$ | the mean of $k$ | @sec:prb-binomial |
| $\sigma$ | the standard deviation of $k$ | @sec:prb-binomial |
| $\hat\varepsilon$ | the estimate $k/n$ of an efficiency | @sec:prb-binomial |
| $u$ | a standard uncertainty | @sec:prb-binomial |
| $\mu$ | the mean of a Poisson count | @sec:prb-poisson |
| $s$ | the expected signal in a window | @sec:prb-poisson |
| $b$ | the expected background in a window | @sec:prb-poisson |
| $N_\mathrm{sb}$ | the number of events in the sidebands | @sec:prb-poisson |
| $w$ | the width of the window in mass | @sec:prb-poisson |
| $w_\mathrm{sb}$ | the total width of the sidebands | @sec:prb-poisson |
| $N$ | the observed count in the window | @sec:prb-poisson |
| $z$ | a deviation in units of the standard deviation | @sec:prb-gaussian |
| $\Phi(z)$ | the probability that a Gaussian variable of mean 0 and standard deviation 1 lies below $z$ | @sec:prb-gaussian |
| $h(t)$ | the strain of a gravitational-wave detector | @sec:prb-gaussian |
| $m_{4\ell}$ | the mass of four leptons, as its rest energy | @sec:prb-transform |
| $E_i$ | the energy of lepton $i$ | @sec:prb-transform |
| $\mathbf{p}_i$ | the momentum of lepton $i$, as $pc$ | @sec:prb-transform |
| $M$ | the mass at the peak of a resonance | @sec:prb-transform |
| $\Gamma$ | the full width at half maximum of a resonance | @sec:prb-transform |
| $\sigma_\mathrm{det}$ | the detector resolution | @sec:prb-transform |
| $\sigma_\mathrm{r}$ | the robust standard deviation | @sec:prb-transform |

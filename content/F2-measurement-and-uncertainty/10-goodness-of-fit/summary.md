---
title: Summary
---

- The chi-square of a fit is the sum of its squared normalized residuals, $\chi^2 = \sum_i z_i^2$ with $z_i = d_i/u(y_i)$. If the model is right, the $u(y_i)$ are right and the errors are independent, its mean is $\nu$ and its standard deviation $\sqrt{2\nu}$; the tail probabilities also need Gaussian errors. The simulated pendulum of Chapter 9 gives $\chi^2 = 1.58$, and 4000 simulated fits for each of $\nu = 3$, 10 and 30 reproduce the mean and the spread.
- A fit with $n_\mathrm{p}$ parameters to $n$ independent points has $\nu = n - n_\mathrm{p}$ degrees of freedom, because the normal equations tie $n_\mathrm{p}$ of the residuals to the others. The reduced chi-square $\chi^2/\nu$ is the square of the Birge ratio, and it spreads by $\sqrt{2/\nu}$: for $\nu = 4$, 95 percent of right fits lie between 0.12 and 2.79. Report $\chi^2$ and $\nu$ together. The pendulum has $\chi^2/\nu = 0.40$, inside the band.
- The probability of a larger chi-square is the tail area of the chi-square density beyond the observed value: 0.021 for $\chi^2 = 18$ with $\nu = 8$. A chi-square that is too large means a wrong model or $u$ that are too small, and the residual plot tells which. One that is too small means $u$ that are too large, correlated points or chosen data: a reduced chi-square of 0.2 with $\nu = 8$ has a probability of 0.009. No chi-square can see an error that all points share.
- A residual plot in units of $u$ shows what the chi-square adds away: a curve, a funnel, a step and a lone point each leave their own shape. The run test counts the stretches of one sign, with $\langle R \rangle = 1 + 2n_+n_-/(n_+ + n_-)$ in random order. The rubber cord has 3 runs where 5.2 are expected, and a probability of 0.083 of so few.
- Adding a parameter always lowers $\chi^2$. If the simpler model is right, the drop $\Delta\chi^2$ follows the chi-square distribution with one degree of freedom, and it exceeds 3.84 in 5 percent of cases; it equals $(C/u(C))^2$ with $u$ from the stated $u(y_i)$. The cord gives $\Delta\chi^2 = 38.8$ and $C = -108 \pm 17$ mm/kg², the spring only 0.24. Choose models from the physics first.
- The load cell of NIST's Pontius set has two runs over 20 loads, which give the pure error $s_\mathrm{pe} = 2.147 \times 10^{-4}$ with 20 degrees of freedom. Its line has $\chi^2 = 3885$ for $\nu = 38$ and 5 runs where 20.2 are expected. The quadratic gives $\chi^2 = 33.8$ for $\nu = 37$, a probability of 0.62, and $\Delta\chi^2 = 3852$. The fit reproduces every certified value to at least 11 significant digits.
- In the simulated lab a ringing glass decays in level along a line, $L_p = L_0 - (20/\ln 10)\,t/\tau$, read by a phone in 100 ms blocks on an uncalibrated scale. The fit from 0 to 3.0 s gives $B = -10.320 \pm 0.080$ dB/s, but $\chi^2 = 140.7$ for $\nu = 29$, and the residuals show a beat with a period of 0.8 s. Scaled by the Birge ratio 2.20, $\tau = 0.842(14)$ s, against the 0.850 s used. A fit over three whole beat periods gives 0.850 s.
- Six wrong ideas turn up often. A reduced chi-square of 1 does not show that a model is right, and a small one is not good news. A fit that passes still needs its residual plot, and more parameters do not make a better model. A correlation coefficient near 1, like the 0.999994 of Pontius, does not test a fit, and a point should not be dropped because it lies far from the line.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\chi^2$ | the chi-square of a fit, the sum of the squared normalized residuals | @sec:gof-chi-square |
| $z_i$ | the normalized residual of the $i$th point, $d_i/u(y_i)$ | @sec:gof-chi-square |
| $n$ | the number of points of a fit | @sec:gof-chi-square |
| $\nu$ | the number of degrees of freedom of a fit | @sec:gof-chi-square |
| $n_\mathrm{p}$ | the number of free parameters of a fit | @sec:gof-degrees-of-freedom |
| $\chi^2/\nu$ | the reduced chi-square | @sec:gof-degrees-of-freedom |
| $\varphi_\nu$ | the chi-square density with $\nu$ degrees of freedom | @sec:gof-reading |
| $\chi^2_\mathrm{obs}$ | the chi-square found by a fit | @sec:gof-reading |
| $P(\dots)$ | the probability of the event in brackets | @sec:gof-reading |
| $n_+$ | the number of positive residuals | @sec:gof-residual-patterns |
| $n_-$ | the number of negative residuals | @sec:gof-residual-patterns |
| $R$ | the number of runs of one sign among the residuals | @sec:gof-residual-patterns |
| $C$ | the coefficient of the quadratic term | @sec:gof-model-choice |
| $\Delta\chi^2$ | the drop of $\chi^2$ when a parameter is added | @sec:gof-model-choice |
| $s_\mathrm{pe}$ | the pure-error standard deviation from repeated readings | @sec:gof-pontius |
| $L_p$ | the sound pressure level of the glass, in decibels | @sec:gof-sound-decay-lab |
| $\tau$ | the decay time of the amplitude of the sound | @sec:gof-sound-decay-lab |

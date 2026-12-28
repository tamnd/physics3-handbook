---
title: Misconceptions
---

Four wrong ideas about Bayesian inference, each with the evidence of this chapter against it.

::: misconception mis:bay-flat-prior (A flat prior says nothing)
A prior flat in one variable is not flat in another. Flat in the rate $\mu$, it gives the mean 13 for 12 counts; flat in the time $\tau = 1/\mu$, it gives 11 (@sec:bay-theorem). After 0 counts the flat prior sets the 95 percent limit at 3.00, and the prior of Jeffreys at 1.92 (@sec:bay-priors). Near zero the flat prior also decides the limit on a signal over a background (@sec:bay-intervals). A flat prior is a statement like any other, and a report must state it.
:::

::: misconception mis:bay-likelihood (The posterior is the likelihood)
With a flat prior the two curves have the same shape, so they are easy to confuse. But the posterior is a density in the parameter, with the area 1, and the likelihood is not (@sec:lik-function). Rename the parameter and the difference shows. The likelihood keeps its values and its peak, which for 12 counts lies at $\tau = 1/12$. The posterior picks up the factor of @eq:prb-density-change, and its mode moves to $\tau = 1/14$ (@sec:bay-marginal). Integrating out a parameter is a step for a posterior, which a likelihood does not allow without a prior.
:::

::: misconception mis:bay-same-interval (A 95 percent credible interval and a 95 percent confidence interval are the same thing)
Sometimes their numbers agree: for 12 counts the interval of highest density at 68 percent is the likelihood interval of Chapter 2, from 8.86 to 15.81. Their meanings never do. The credible interval gives the probability of the parameter for the data in hand. The confidence interval gives the fraction of experiments whose interval holds a fixed true value (@sec:bay-intervals). Near a limit the numbers part too. With a background of 4.2 and 2 counts, the credible upper limit on the signal is 4.14 and the classical one 2.10. With 0 counts the classical rule leaves no signal at all, while the credible limit is 3.00.
:::

::: misconception mis:bay-subjective (Bayesian results are subjective, so they are not science)
The prior is written down, and anyone can repeat the analysis with another one. When the data are many, the choice hardly matters. For 300 counts the three priors of @sec:bay-priors move the mean by 1, a seventeenth of the width. In the lab a prior flat in $\ln H_0$ moves $H_0$ by 0.01 km/s/Mpc. When the data are few, the choice matters, and a report should show it rather than hide it. The prior that mattered most in the lab, the $M$ of the Cepheids, was not a taste at all. It was an earlier measurement, with its own uncertainty, and it set 0.89 of the 0.93 km/s/Mpc (@sec:bay-hubble-lab). A classical analysis makes choices too, such as its statistic and the kind of interval it reports.
:::

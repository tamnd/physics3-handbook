---
title: From likelihood to posterior
---

A counter records 12 counts in a run. Chapter 2 found the best value of the mean and an interval around it. It could not say how probable it is that the mean lies above 15, because the likelihood is not a probability of the parameter (@sec:lik-function). This section gives that probability, and shows what it costs.

## Bayes' theorem for a parameter

Bayes' theorem of @sec:prb-rules turns $P(B \mid A)$ into $P(A \mid B)$ (@eq:prb-bayes). Let $A$ be the statement that a parameter lies in a small interval $\mathrm{d}\theta$ near $\theta$, and let $B$ be the data $D$. The probability of $A$ is a density times the width, $p(\theta)\,\mathrm{d}\theta$. The width appears on both sides and cancels, and the theorem becomes
$$ p(\theta \mid D) = \frac{P(D \mid \theta)\, p(\theta)}{P(D)} , \qquad P(D) = \int P(D \mid \theta)\, p(\theta)\, \mathrm{d}\theta . $$ {#eq:bay-theorem}
Each piece has a name:

- $p(\theta)$ is the prior: what you believe about $\theta$ before the data, as a density.
- $P(D \mid \theta)$ is the likelihood $L(\theta)$ of @eq:lik-def, the probability of the data for each value of $\theta$.
- $p(\theta \mid D)$ is the **posterior distribution**, or the posterior for short: what you believe about $\theta$ after the data.
- $P(D)$ is the evidence, the probability of the data averaged over the prior. Its integral is the sum rule of @eq:prb-total, with the two cases replaced by all values of $\theta$.

The evidence does not depend on $\theta$. It makes the area under the posterior equal to 1, and it does nothing to the shape:
$$ p(\theta \mid D) \propto L(\theta)\, p(\theta) . $$ {#eq:bay-proportional}
The posterior is the likelihood times the prior, scaled to the area 1. To learn about a parameter in this way, with a probability for every value it might have, is **Bayesian inference**. It reads a probability as a degree of belief, the second reading of @sec:prb-rules. The parameter does not change from one run to the next; your knowledge of it does.

When the parameter has only two values, the integral of @eq:bay-theorem is a sum of two terms, as in @eq:prb-total. Chapter 1 asked how probable it is that 12 events on a background of 4.2 hold no signal at all. @exr:bay-signal answers with this form, and the answer depends on what you believed before.

## Twelve counts

::: example ex:bay-twelve (The posterior of a Poisson mean)
A counter records 12 counts in a run. Take a prior that is flat in the mean $\mu$ for $\mu > 0$. Find the posterior, its mean, mode and median, and the probability that $\mu$ lies above 15.

*Estimate.* The likelihood of Chapter 2 peaks at 12 and has the width $\sqrt{12} \approx 3.5$ (@sec:lik-intervals). A flat prior leaves its shape alone. So the posterior should sit near 12 and spread by about 3.5. A value of 15 lies less than one width above the peak, so between a fifth and a third of the posterior should lie beyond it.

*Solve.* The likelihood is $L(\mu) = \mu^{12} e^{-\mu}/12!$, and the prior is a constant. By @eq:bay-proportional the posterior is proportional to $\mu^{12} e^{-\mu}$. Its area is $\int_0^\infty \mu^{12} e^{-\mu}\,\mathrm{d}\mu = 12!$, so
$$ p(\mu \mid 12) = \frac{\mu^{12} e^{-\mu}}{12!} . $$ {#eq:bay-gamma}
A density proportional to $\mu^{a-1} e^{-b\mu}$ is called a gamma density of shape $a$ and rate $b$, and this one has $a = 13$ and $b = 1$. Its mean is 13, and its standard deviation is $\sqrt{13} = 3.61$ (@exr:bay-gamma). Its mode, the highest point, is at 12, and its median is 12.67. The area above 15 is
$$ P(\mu > 15 \mid 12) = \int_{15}^{\infty} \frac{\mu^{12} e^{-\mu}}{12!}\, \mathrm{d}\mu = 0.268 . $$

*Check.* Integrate by parts twelve times and the area above 15 becomes $\sum_{k=0}^{12} e^{-15}\, 15^k/k!$. That is the probability of at most 12 counts for a Poisson mean of 15, which is also 0.268. The Go function `Posterior` of @sec:bay-grid computes the same posterior on 4000 cells from 0 to 40. Its test finds the mean 13 and the standard deviation $\sqrt{13}$ to within $10^{-4}$, and the median 12.668.
:::

The posterior is skewed, with a long tail toward large $\mu$. So its three centres differ: the mode 12, the median 12.67 and the mean 13. With a flat prior the mode is the maximum of the likelihood, the estimate of Chapter 2. The tail pulls the mean one count higher.

The likelihood interval of Chapter 2, from 8.86 to 15.81 (@sec:lik-intervals), holds 68.0 percent of this posterior. The central interval, which leaves 16 percent of the posterior on each side, runs from 9.46 to 16.54. Both hold 68 percent, and they are different intervals. A later section of this chapter chooses between them.

## Yesterday's posterior is today's prior

Suppose the 12 counts came from a second run, and a first run of the same length gave 8. Start from a flat prior before the first run. After it, the posterior is $\mu^8 e^{-\mu}/8!$, the gamma density of shape 9. Use it as the prior of the second run. Then @eq:bay-proportional gives
$$ p(\mu \mid 8, 12) \propto \mu^{12} e^{-\mu} \cdot \mu^{8} e^{-\mu} = \mu^{20} e^{-2\mu} . $$ {#eq:bay-update}
This is the gamma density of shape 21 and rate 2. Its mean is $21/2 = 10.5$, and its standard deviation is $\sqrt{21}/2 = 2.29$. @fig:bay-bayes shows the three curves. The posterior lies between the prior and the likelihood, and it is narrower than both.

::: figure fig:bay-bayes {fig=f6-04-bayes width=1}
Bayes' theorem for a Poisson mean. The prior (dashed) is the posterior of a first run with 8 counts, the gamma density of shape 9. The likelihood (thin) is $P(12 \mid \mu)$ for a second run with 12 counts; its area over $\mu$ is 1, so it is drawn as it is. The posterior (solid) is their product divided by the evidence 0.060: the gamma density of shape 21 and rate 2, with the mean 10.5 and the standard deviation 2.29.
:::

The result is the same as for 20 counts in one run twice as long. The likelihood of that run is $(2\mu)^{20} e^{-2\mu}/20!$, which has the same shape in $\mu$. So it does not matter whether you take the data in one step or in two, or in which order. Bayes' theorem used twice gives what it gives once on all the data (@exr:bay-two-runs).

The evidence of the second run is the area under the prior times the likelihood:
$$ P(12 \mid 8) = \int_0^\infty \frac{\mu^{8} e^{-\mu}}{8!}\, \frac{\mu^{12} e^{-\mu}}{12!}\, \mathrm{d}\mu = \frac{20!}{8!\; 12!\; 2^{21}} = 0.060 . $$
It is the probability of 12 counts in the second run, predicted from the 8 of the first. The evidence plays no part in the shape of a posterior. It comes back in Chapter 10, where the evidence of two models decides between them.

## Where it fails

Bayes' theorem is exact. What can fail is the prior, which must be stated, and whose form depends on the variable it is written in. Take the 12 counts again. Suppose you claim to know nothing about the mean time between counts, $\tau = 1/\mu$, and take a prior flat in $\tau$. By @eq:prb-density-change, a density flat in $\tau$ is, as a density in $\mu$, proportional to $|\mathrm{d}\tau/\mathrm{d}\mu| = 1/\mu^2$. The posterior becomes $\mu^{10} e^{-\mu}/10!$, the gamma density of shape 11, with the mean 11 and the mode 10. The prior flat in $\mu$ gave 13 and 12.

The data are the same; only the variable in which the prior is flat has changed. The likelihood does not behave this way. Its maximum is at $\mu = 12$, or at $\tau = 1/12$, whichever variable you use (@exr:lik-reparam). So a flat prior is not a statement that you know nothing. It is a choice, and @sec:bay-priors treats it.

::: check chk:bay-theorem
1. A run gives 5 counts, and the prior is flat in $\mu$. What are the posterior, its mean and its mode?
2. The posterior of a first run with 3 counts, from a flat prior, is the prior of a second run of the same length with 7 counts. What is the posterior after both runs, and what is its mean?
3. Why can the evidence be left out when you only want the shape of a posterior?
:::

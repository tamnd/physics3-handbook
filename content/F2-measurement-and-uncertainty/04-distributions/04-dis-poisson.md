---
title: Counting
---

A Geiger counter clicks when an ionising particle crosses its tube. In the background far from any source, the clicks come from cosmic rays, from radon in the air and from traces of radioactive atoms in the walls. Each click is a separate event, and the events do not wait for each other. @fig:dis-clicks shows simulated clicks on a time line, at a steady rate of 0.5 per second. Counted in intervals of 10 s, they give 5 on average, but 2 in one interval and 9 in another. This scatter is not a fault of the counter. It belongs to the events.

::: figure fig:dis-clicks {fig=f2-04-clicks width=1}
Simulated clicks of a counter at a steady rate of 0.5 per second. (a) The clicks of 120 s as ticks on a time line, divided into twelve intervals of 10 s, with the count of each interval written above it. (b) The histogram of the twelve counts.
:::

## The Poisson distribution

Suppose that three conditions hold. The events are independent: one event does not make the next more or less likely. The rate $R$ is steady over the counting. And in a short enough time $\mathrm{d}t$ the probability of one event is $R\,\mathrm{d}t$, while two events in $\mathrm{d}t$ are far less likely. Then the number of events $k$ in a time $t$ follows the Poisson distribution with mean $\mu = Rt$:
$$ P(k) = \frac{\mu^k e^{-\mu}}{k!} , \qquad k = 0, 1, 2, \ldots $$ {#eq:dis-poisson}
Its mean and its variance are equal,
$$ \bar{k} = \mu , \qquad \sigma^2 = \mu , $$ {#eq:dis-poisson-variance}
so the standard deviation of a count is the square root of its mean. A single number fixes the whole distribution. @fig:dis-poisson-means shows it for three means. At $\mu = 1$ a count of zero is as likely as a count of one, 0.368. At $\mu = 4$ the shape leans to the right. At $\mu = 20$ it is close to a Gaussian with $\sigma = \sqrt{20} = 4.5$.

::: figure fig:dis-poisson-means {fig=f2-04-poisson-means width=1 interactive=poisson-counts}
The Poisson probabilities of @eq:dis-poisson for the means $\mu = 1$, 4 and 20, as bars, computed from the formula. Beside the bars for $\mu = 20$ a dashed Gaussian with mean 20 and standard deviation $\sqrt{20}$ is drawn.
:::

## The uncertainty of a count

The rules of counting events, with their scatter, are called **counting statistics**. Their main result comes from @eq:dis-poisson-variance. If you count $N$ events once, $N$ is your estimate of $\mu$, and the standard uncertainty of the count is
$$ u(N) = \sqrt{N} . $$ {#eq:dis-sqrt-n}
You get an uncertainty from a single count, without repeating it, because the distribution has only one parameter. The relative uncertainty $1/\sqrt{N}$ falls as you count longer: 100 counts give 10 percent, 10 000 counts give 1 percent.

@eq:dis-sqrt-n has conditions, and each can fail. The events must be independent at a steady rate; a source that decays during the count, or a burst of cosmic-ray showers, breaks this. The counter must miss few events; a counter that is dead for a time after each click loses more at high rates. The number must be a count of events, not a scaled reading: a display that shows 10 times the clicks has $u = 10\sqrt{N_\mathrm{clicks}}$, not the root of the number shown. And $N$ must not be small: a count of 0 does not mean $u = 0$, and below about 10 counts the root of the count is a rough estimate of the root of $\mu$.

@fig:dis-variance-mean tests @eq:dis-poisson-variance in simulation. For many rates it plots the experimental variance of counts in 100 intervals against their mean, and the points lie along the line on which they are equal.

::: figure fig:dis-variance-mean {fig=f2-04-variance-mean width=0.8}
Simulated counting runs: for twelve rates, from a mean of 0.5 to 200 counts per interval, the experimental variance of the counts in 100 intervals against their mean, on logarithmic axes. The dots scatter about the line on which the variance equals the mean, by about $\sqrt{2/99} = 14$ percent at large means, and more at small ones.
:::

::: example ex:dis-400-counts (A count and a rate)
A counter records 400 counts in 100 s near a source. Find the standard uncertainty of the count, and the count rate with its standard uncertainty.

*Estimate.* The root of 400 is 20, so 5 percent.

*Solve.* By @eq:dis-sqrt-n, $u(N) = \sqrt{400} = 20$. The rate is $R = N/t = 400/\qty{100}{s} = \qty{4.00}{s^{-1}}$, with $u(R) = u(N)/t = \qty{0.20}{s^{-1}}$, since the time is known far better than the count.

*Check.* The relative uncertainty of the rate is that of the count, 5 percent. Repeating the 100-s count would give counts that scatter by about 20.
:::

## The background

A counter clicks even without a source. The **background count** is the count it records with the source taken away, in the same place and with the same settings. To find the rate due to the source, count with the source for a time $t_\mathrm{s}$, getting $N_\mathrm{s}$, and without it for a time $t_\mathrm{b}$, getting $N_\mathrm{b}$. The net rate and its standard uncertainty are
$$ R = \frac{N_\mathrm{s}}{t_\mathrm{s}} - \frac{N_\mathrm{b}}{t_\mathrm{b}} , \qquad u(R) = \sqrt{\frac{N_\mathrm{s}}{t_\mathrm{s}^2} + \frac{N_\mathrm{b}}{t_\mathrm{b}^2}} . $$ {#eq:dis-net-rate}
The variances add because the two counts are independent; the background in the first count is not the same events as in the second. The background must also be steady between the two counts.

::: example ex:dis-background (Salt substitute)
A cheap Geiger counter lies on a bag of salt substitute, mostly potassium chloride. It records 540 counts in 300 s. Away from the bag it records 300 counts in 600 s. Find the net rate from the salt and its standard uncertainty.

*Estimate.* The rates are 1.8 and 0.5 per second, so the net rate is about 1.3 per second.

*Solve.* By @eq:dis-net-rate, $R = 540/\qty{300}{s} - 300/\qty{600}{s} = \qty{1.30}{s^{-1}}$. The two terms of the variance are $540/(\qty{300}{s})^2 = \qty{0.00600}{s^{-2}}$ and $300/(\qty{600}{s})^2 = \qty{0.000833}{s^{-2}}$, so $u(R) = \qty{0.083}{s^{-1}}$. The result is $R = \qty{1.30(8)}{s^{-1}}$.

*Check.* The count with the source gives most of the uncertainty. A longer background count would hardly help; a longer count on the salt would.
:::

::: example ex:dis-count-time (How long to count)
With the counter on the salt, the rate is 1.8 per second. How long must you count to know the count to 1 percent?

*Estimate.* One percent needs $1/\sqrt{N} = 0.01$, so $N = 10\,000$ counts.

*Solve.* At $\qty{1.8}{s^{-1}}$, 10 000 counts take $10\,000/\qty{1.8}{s^{-1}} = \qty{5600}{s}$, about 93 minutes.

*Check.* Each tenfold gain in precision costs a hundredfold time. The net rate would need longer still, since the background adds its own variance.
:::

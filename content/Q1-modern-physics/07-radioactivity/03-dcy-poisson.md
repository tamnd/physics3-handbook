---
title: Random decays and Poisson counts
---

Hold a Geiger counter near a weak source and listen. The clicks come at uneven times, sometimes three close together and then a long gap. A count over ten seconds gives 38, the next one 45, the next 31. If each nucleus decays at random by the law of @sec:dcy-decay-law, how much should such counts scatter? F2 gave the answer as a rule for counts, the Poisson law (@sec:dis-poisson). This section derives that law from the decay of single nuclei. Then it tests the law on the counts of 1910 with a single number, the $\chi^2$ of the table.

## From single decays to a count

Watch $n$ nuclei of one kind for a short time $\Delta t$. By @thm:dcy-decay-law each one decays in that time with the probability $p = 1 - e^{-\lambda\Delta t}$, and the nuclei decay independently. The number $k$ that decay is then like the number of sixes in a throw of $n$ dice. It follows the binomial distribution, with the mean $np$ and the variance $np(1 - p)$. In a real source $n$ is huge and $p$ is tiny, while the mean number of decays $\mu = np$ is a few. In that limit the binomial distribution becomes simple.

::: derivation der:dcy-poisson (The Poisson law from the binomial)
The binomial probability of $k$ decays among $n$ nuclei is

$$
P_n(k) = \frac{n!}{k!\,(n - k)!}\,p^k(1 - p)^{n - k}.
$$ {#eq:dcy-binomial}

Put $p = \mu/n$ and keep $\mu$ and $k$ fixed as $n$ grows. The first factor is $n(n - 1)\cdots(n - k + 1)/k!$, a product of $k$ factors close to $n$, so $n!\,p^k/(n - k)! \to \mu^k$. The factor $(1 - \mu/n)^{n}$ tends to $e^{-\mu}$, and $(1 - \mu/n)^{-k}$ tends to 1. So

$$
P(k) = \frac{\mu^k}{k!}\,e^{-\mu}.
$$ {#eq:dcy-poisson}

The mean of the binomial, $np = \mu$, stays the same. Its variance $np(1 - p) = \mu(1 - \mu/n)$ tends to $\mu$.
:::

::: theorem thm:dcy-poisson (The Poisson law of counts) {lean="none: the limit of the binomial law and the mean and variance of the Poisson law are targets of the Lean list of Q1 that are not written yet"}
Suppose that many nuclei decay independently, each with a small probability in the time of a count. Suppose also that their number hardly changes during all the counts, and that the detector misses no count by being busy with the last one. Then the number of counts $k$ in each interval follows @eq:dcy-poisson, where $\mu$ is the mean count. Its variance is $\mu$, so its standard deviation is $\sqrt{\mu}$.
:::

The law holds also when the detector sees only a share of the decays, say one in ten. It must pick each decay independently with the same chance. Then $\mu$ is the mean number of counts, not of decays. The law of counts, with its scatter of $\sqrt{\mu}$, is the core of **counting statistics**. @fig:dcy-binom-poisson shows how quickly the binomial approaches it.

::: figure fig:dcy-binom-poisson {fig=q1-07-binom-poisson width=1 alt="A bar chart of the probability, from 0 to 0.25, against the number of decays k, from 0 to 11. For each k three bars stand side by side: the binomial with n equal to 10, the binomial with n equal to 100, and the Poisson law with mean 3.87. All three peak at k equal to 3 or 4. The bars for n equal to 10 are taller near the peak and shorter in the tails than the others. The bars for n equal to 100 are close to the Poisson bars everywhere."}
The binomial distribution of the number of decays $k$ for $n = 10$ and $n = 100$ nuclei, each with the mean $np = 3.87$, beside the Poisson law with $\mu = 3.87$. With 100 nuclei the binomial differs from the Poisson law by at most 0.004 in any bar, and with 10 nuclei by up to 0.055.
:::

::: example ex:dcy-few-counts (No count, one count, two counts)
A source gives a mean of 3.87 counts in each interval of 7.5 s. Find the probability of 0, 1 and 2 counts in one interval, and the number of such intervals expected among 2608.

The factor $e^{-3.87} = 0.020858$, so @eq:dcy-poisson gives $P(0) = 0.0209$, $P(1) = 3.87 \times 0.020858 = 0.0807$ and $P(2) = (3.87^2/2) \times 0.020858 = 0.1562$. Among 2608 intervals, 54.4, 210.5 and 407.4 are expected. These are the theoretical numbers that Bateman printed in 1910, 54, 210 and 407 [@rutherford1910].
:::

## The counts of 1910 and the chi-squared test

In 1910 Rutherford and Geiger counted the alpha particles of a polonium source in 2608 intervals of 7.5 s [@rutherford1910]. F2 compares their table with the Poisson law class by class (@sec:dis-rutherford). Each class agrees within about 1.2 standard deviations, except the class $k = 8$ at $-2.8$. Is the table as a whole consistent with the law? One class in a dozen as far out as that is not rare, so we need one number for the whole table.

The number is the *chi-squared* of the table. In each class $k$ compare the observed number of intervals $O_k$ with the expected number $E_k$:

$$
\chi^2 = \sum_k \frac{(O_k - E_k)^2}{E_k}.
$$ {#eq:dcy-chi2}

Each term is the square of a difference in units of its standard deviation, $\sqrt{E_k}$, since the number in each class is itself a count. If the law holds, each term is about 1 on average, and $\chi^2$ is about the number of degrees of freedom. That number is the number of classes minus 1, because the classes must add up to the total. Subtract 1 more for each constant fitted from the data. The test needs $E_k$ of about 5 or more in each class, so classes with fewer are joined.

::: experiment xp:dcy-rgb1910 (Four parts of a long count, 1910)
The observer counted on five days, about 2000 scintillations a day [@rutherford1910]. He recorded each flash on a moving tape with marks every half minute. The polonium source was brought closer to the screen each day, to keep the rate nearly the same as the polonium decayed. The tape was read in four parts, and the table gives each part apart. The data set `rutherford1910-counts` holds them:

| Part | I | II | III | IV | All |
| --- | --- | --- | --- | --- | --- |
| Intervals | 792 | 596 | 632 | 588 | 2608 |
| Particles | 3179 | 2334 | 2373 | 2211 | 10 097 |
| Mean per interval | 4.01 | 3.92 | 3.75 | 3.76 | 3.87 |

:::

For all four parts together, the mean is $\mu = 10\,097/2608 = 3.8715$. The classes $k = 0$ to $10$ have $E_k$ from 11.3 to 525.3. The classes $k = 11$ and higher are joined into one, with $O = 6$ and $E = 5.80$. So there are 12 classes, and the fit took one constant, $\mu$. The degrees of freedom are $12 - 1 - 1 = 10$.

::: example ex:dcy-chi2-1910 (The chi-squared of 1910)
Take the table of 1910. From $k = 0$ to $k \ge 11$, the twelve terms of @eq:dcy-chi2 are 0.13, 0.25, 1.42, 0.00, 1.09, 0.52, 1.42, 0.02, 7.78, 0.17, 0.15 and 0.01. Find $\chi^2$, and judge the fit.

The sum is $\chi^2 = 12.96$ with 10 degrees of freedom. If the law holds, $\chi^2$ has the mean 10 and the standard deviation $\sqrt{2 \times 10} = 4.5$, so 12.96 is less than one standard deviation above the mean. The chance of a $\chi^2$ of 12.96 or more is 0.23. The class $k = 8$ gives 7.78 of the total, but the table as a whole is consistent with the Poisson law.
:::

The four parts test something else, @fig:dcy-rgb1910. Suppose that one mean held for all five days. Then each part mean would scatter about 3.8715 with the standard deviation $\sqrt{3.8715/n}$ for $n$ intervals, from 0.070 to 0.081. Part I lies $+2.0$ of its standard deviations above, and part III $-1.5$ below. The four terms give $\chi^2 = 8.56$ with $4 - 1 = 3$ degrees of freedom, and a chance of only 0.036. So the counts inside each part follow the Poisson law, but the rate itself changed a little from part to part. That fits a source that was moved by hand once a day, and the test finds it from nothing but the counts.

::: figure fig:dcy-rgb1910 {fig=q1-07-rgb1910 width=1 alt="Two panels. Panel (a): a bar chart of the term of chi squared, from 0 to 8, for each class k from 0 to 10 and a last class labelled 11 or more. All bars are below 1.5 except the bar at k equal to 8, which reaches 7.8. A note reads chi squared 12.96, 10 degrees of freedom. Panel (b): the mean count per interval, from 3.5 to 4.2, for the parts I, II, III and IV, as four dots with error bars of about plus or minus 0.08. A horizontal line at 3.87 is labelled all parts. The dot of part I lies above the line by more than its error bar, and the dot of part III lies below it."}
The counts of Rutherford, Geiger and Bateman (1910) [@rutherford1910]. (a) The terms of $\chi^2$ for the twelve classes; their sum is 12.96 for 10 degrees of freedom. (b) The mean count per interval in each of the four parts, with the standard deviations $\sqrt{3.8715/n}$, against the mean of all parts.
:::

## The error of a count

A single count $N$ is one draw from a Poisson law whose mean we do not know. Its best estimate is $N$ itself, and by @thm:dcy-poisson its standard uncertainty is $\sqrt{N}$, @eq:dis-sqrt-n. The relative uncertainty $1/\sqrt{N}$ falls only as the root of the count. Rutherford and Geiger counted 10 097 particles, so their total is uncertain by $\sqrt{10\,097} = 100$, or 1.0 percent. The mean count per interval is then 3.872, with the standard uncertainty 0.039. To halve the uncertainty they would have had to count four times as long.

This uncertainty does not come from the counter, nor from the observer. It is in the decays. A perfect counter with no dead time gives the same scatter, because the number of nuclei that decay in an interval is itself random.

## The normal limit

For a large mean the Poisson law loses its skew, @fig:dcy-normal-limit. It takes the shape of a Gaussian (@sec:dis-gaussian) with the mean $\mu$ and the standard deviation $\sqrt{\mu}$. The count is a sum of many independent small chances, so the central limit theorem applies (@sec:dis-clt). At $\mu = 3.87$ the law is still lopsided. Its standard deviation is 1.97, and no count can lie two standard deviations below the mean, since that is below zero. Yet 4.4 percent of the counts lie more than two standard deviations above it, where a Gaussian puts 2.3 percent. At $\mu = 100$ the chance of a count from 90 to 110 is 0.7065, and the Gaussian gives 0.7063 for the same range. So for counts of about 100 or more, you can use the Gaussian rules. About 68 percent of counts lie within $\sqrt{\mu}$ of the mean, and about 95 percent within $2\sqrt{\mu}$.

::: figure fig:dcy-normal-limit {fig=q1-07-normal-limit width=1 alt="Two panels. Panel (a): bars of the Poisson probability for mean 3.87 at k from 0 to 12, with a smooth bell curve of the Gaussian with the same mean and standard deviation drawn over them. The bars lean to the left of the curve near zero and have a longer tail on the right. Panel (b): bars of the Poisson probability for mean 100 at k from 65 to 135, with the Gaussian curve of mean 100 and standard deviation 10 drawn over them; the bars follow the curve closely on both sides."}
The Poisson law (bars) and the Gaussian with the same mean and standard deviation (curve). (a) For $\mu = 3.87$ the Poisson law is skewed, with a longer tail to the right. (b) For $\mu = 100$ the two agree closely.
:::

::: check chk:dcy-poisson
1. A count gives 400. What is its standard uncertainty, and how many counts would give a relative uncertainty of 1 percent?
2. Why does the binomial variance $np(1 - p)$ become $\mu$ in the Poisson limit?
3. A table of counts in 15 classes is compared with a Poisson law whose mean comes from the same table. How many degrees of freedom does the $\chi^2$ have?
:::

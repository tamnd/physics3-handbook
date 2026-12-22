---
title: The experimental standard deviation
---

The spread of the readings needs a second number. The natural one is the typical size of a deviation $q_k - \bar{q}$, but the deviations add to zero, so their mean is useless. Square them first, average, and take the square root. With one change, a divisor $n - 1$ in place of $n$, this is the **experimental standard deviation** [@jcgm2008gum; @jcgm2012vim]:
$$ s(q_k) = \sqrt{ \frac{1}{n - 1} \sum_{k=1}^{n} (q_k - \bar{q})^2 } . $$ {#eq:rep-s}
Its square $s^2(q_k)$ is the experimental variance. The argument $q_k$ is a reminder that $s$ describes single readings, not the mean.

::: example ex:rep-ten-timings (Ten timings of one swing)
The first ten simulated timings of @fig:rep-opening are 1.76, 1.74, 1.75, 1.81, 1.59, 1.88, 1.78, 1.86, 1.77 and 1.80 s. Find their experimental standard deviation.

*Estimate.* Most timings lie within about 0.05 s of the centre, and one lies 0.18 s below it, so $s$ is somewhat above 0.05 s.

*The deviations.* With $\bar{q} = 1.774$ s (@sec:rep-mean), the deviations in seconds are $-0.014$, $-0.034$, $-0.024$, $0.036$, $-0.184$, $0.106$, $0.006$, $0.086$, $-0.004$ and $0.026$. They add to zero, as they must.

*The sum of squares.* The squares add to $S(\bar{q}) = 0.056\,44\ \mathrm{s}^2$. The timing of 1.59 s gives 0.033 86 of it, more than half.

*The standard deviation.* By @eq:rep-s,
$$ s(q_k) = \sqrt{ \frac{\qty{0.05644}{s^2}}{9} } = \qty{0.0792}{s} . $$

*Check.* The value is close to the 0.07 s expected from two clicks with a scatter of 0.05 s each (@sec:rep-scatter). With the divisor 10 it would be 0.0751 s, 5 percent smaller.
:::

## Why $n - 1$

The deviations are taken from the mean $\bar{q}$, not from the true centre $\mu$ of the readings, which you do not know. By @eq:rep-squares, the sum of squares about $\mu$ is
$$ S(\mu) = S(\bar{q}) + n (\bar{q} - \mu)^2 , $$
so the sum about the mean is always the smaller of the two. Take the expectation over many sets of $n$ readings. Each reading has variance $\sigma^2$, so $S(\mu)$ has the expectation $n\sigma^2$. The mean has the variance $\sigma^2/n$ if the readings are independent (@eq:rep-var-mean in @sec:rep-standard-error), so $n(\bar{q} - \mu)^2$ has the expectation $\sigma^2$. What is left for $S(\bar{q})$ is
$$ \langle S(\bar{q}) \rangle = n\sigma^2 - \sigma^2 = (n - 1)\sigma^2 . $$
Dividing by $n - 1$ makes $s^2$ right on average: its expectation is $\sigma^2$. Dividing by $n$ would make it too small by the factor $(n - 1)/n$.

Another way to say it: the $n$ deviations are not free. They must add to zero, so once you know $n - 1$ of them, the last one is fixed. The mean used up one of the $n$ pieces of information, and $\nu = n - 1$ are left to tell the spread. These are the degrees of freedom of $s$. With one reading there are none, and $s$ is not defined: one reading says nothing about the scatter.

The factor matters when $n$ is small. For $n = 2$ the two divisors differ by a factor of 2 in $s^2$ and $\sqrt{2}$ in $s$. For $n = 20$ they differ by 2.6 percent in $s$, much less than the scatter of $s$ itself.

## What $s$ estimates

The readings come from a process, here your thumb timing one swing, and the process has a standard deviation $\sigma$ that you do not know. The experimental standard deviation is an estimate of $\sigma$. Take more readings and $s$ does not shrink; it settles near $\sigma$.

How near? @fig:rep-s-spread shows the values of $s$ from many simulated sets of readings with $\sigma = 0.0707$ s, for $n = 3$, 10 and 30. For $n = 3$ the values of $s$ spread from almost zero to twice $\sigma$. For $n = 30$ about two thirds of them lie within 13 percent of it. If the errors follow a normal distribution, the relative standard deviation of $s$ is about
$$ \frac{\sigma(s)}{\sigma} \approx \frac{1}{\sqrt{2(n - 1)}} , $$ {#eq:rep-rel-s}
which is 0.50 for $n = 3$, 0.24 for $n = 10$ and 0.13 for $n = 30$. The formula is close for $n$ of about 10 or more; for smaller $n$, it is only a guide. This is the rule $\nu \approx \tfrac12 (\Delta u/u)^{-2}$ of @sec:ins-type-b read backwards.

::: figure fig:rep-s-spread {fig=f2-03-s-spread width=1}
The experimental standard deviation from simulated sets of readings with $\sigma = 0.0707$ s. Each panel is a histogram of $s$ from 10 000 sets of $n$ normal readings: (a) $n = 3$, (b) $n = 10$, (c) $n = 30$. A vertical line marks $\sigma$. The spread of $s$ narrows as $n$ grows, and its centre stays near $\sigma$.
:::

Two consequences matter in practice. First, an $s$ from five readings is uncertain by about $1/\sqrt{8} = 35$ percent, so do not quote it to three digits. Second, $s$ is right on average only in its square: the mean of $s$ itself is a little below $\sigma$, by 11 percent for $n = 3$ and 3 percent for $n = 10$. The GUM uses $s$ as it is, and Chapter 13 accounts for the small $n$ through the degrees of freedom.

::: check chk:rep-s
1. Three readings are 4, 6 and 8. Find $s$ with the divisor $n - 1$ and with $n$.
2. You take 100 timings of one swing in place of 10. What happens to $s$?
3. About how many readings give an $s$ trusted to 10 percent?
:::

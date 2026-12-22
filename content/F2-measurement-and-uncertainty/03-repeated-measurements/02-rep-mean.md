---
title: The mean
---

You have $n$ readings $q_1, q_2, \ldots, q_n$ of one quantity, taken under repeatability conditions. Which single value should you report? The GUM takes the arithmetic mean [@jcgm2008gum]:
$$ \bar{q} = \frac{1}{n} \sum_{k=1}^{n} q_k . $$ {#eq:rep-mean}
Take the first ten timings of @fig:rep-opening: 1.76, 1.74, 1.75, 1.81, 1.59, 1.88, 1.78, 1.86, 1.77 and 1.80 s. Their sum is 17.74 s, and their mean is $\bar{q} = 1.774$ s.

The mean has a property that the next sections use again and again. The deviations $q_k - \bar{q}$ add to zero, since $\sum_k (q_k - \bar{q}) = \sum_k q_k - n\bar{q} = 0$. The mean is the balance point of the dot plot.

## The mean makes the squares smallest

Why the mean and not some other centre? One answer: the mean is the value $c$ that makes the sum of squared deviations
$$ S(c) = \sum_{k=1}^{n} (q_k - c)^2 $$
smallest. To see it, set the derivative to zero:
$$ \frac{\mathrm{d}S}{\mathrm{d}c} = -2 \sum_{k=1}^{n} (q_k - c) = -2 \left( \sum_{k=1}^{n} q_k - n c \right) = 0 , $$
so $c = \bar{q}$. The second derivative is $2n > 0$, so this is a minimum. A little algebra gives the whole curve:
$$ S(c) = S(\bar{q}) + n (c - \bar{q})^2 . $$ {#eq:rep-squares}
To check it, write $q_k - c = (q_k - \bar{q}) + (\bar{q} - c)$ and square. The cross term is $2(\bar{q} - c)\sum_k (q_k - \bar{q})$, which is zero because the deviations add to zero.

@eq:rep-squares says that $S$ is a parabola in $c$ with its lowest point at the mean, and that it rises by $n$ times the square of the distance from the mean (@fig:rep-squares). The mean is the least-squares estimate of a constant, the first case of the method that Chapter 9 uses to fit a line.

::: figure fig:rep-squares {fig=f2-03-squares width=1 interactive=least-squares-mean}
The sum of squared deviations for five simulated timings. (a) The five timings on a line, a trial value $c$ as a vertical line, and the squared deviation of each timing drawn as a square on its distance from $c$. (b) The sum $S(c)$ against $c$: a parabola with its lowest point at the mean $\bar{q}$, where the squares of panel (a) have their smallest total area.
:::

This holds for any list of numbers. There is a stronger reason when the readings have independent errors with one centre and one variance. Then, of all averages whose weights add to 1, the mean has the smallest variance (@exr:rep-weights).

## The median

The median is another centre: put the readings in order and take the middle one, or the mean of the two middle ones for an even $n$. For the ten timings above, sorted, the two middle ones are 1.77 s and 1.78 s, and the median is 1.775 s, close to the mean.

Now suppose you missed one stop, and the timing of 1.59 s became 2.59 s. The mean moves by $(2.59 - 1.59)/10 = 0.10$ s, to 1.874 s. The median moves only to 1.79 s (@fig:rep-median). One bad reading can drag the mean as far as it likes, but the median only by one place in the order.

::: figure fig:rep-median {fig=f2-03-median width=1}
Mean and median of ten simulated timings of one swing. (a) The ten timings as a dot plot, with the mean 1.774 s and the median 1.775 s marked. (b) The same timings with 1.59 s replaced by 2.59 s, as for a missed stop: the mean moves to 1.874 s, the median to 1.79 s.
:::

So why not always use the median? When the readings are well behaved, the median scatters more than the mean from one set of readings to the next; for normal errors and large $n$, its variance is $\pi/2 \approx 1.57$ times larger. The GUM uses the mean. Use the median as a check: if the two differ by more than the uncertainty of the mean, look for a bad reading, then find its cause before you change anything (@sec:rep-misconceptions).

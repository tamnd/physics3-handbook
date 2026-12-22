---
title: Alpha particles in 1910
---

In 1910 Ernest Rutherford and Hans Geiger asked whether the alpha particles from a radioactive source come out at random, or in groups [@rutherford1910]. A polonium source faced a screen of zinc sulphide, and each alpha particle that struck it made a faint flash, a scintillation. An observer in a dark room watched the screen through a microscope and closed an electric contact at each flash, and each contact made a mark on a moving tape. The tape was then divided into intervals of one eighth of a minute, 7.5 s, and the flashes in each interval were counted.

They counted 10 097 particles in 2608 intervals. The table of the paper gives, for each number $k$ of particles, the number of intervals that held $k$. The mathematician Harry Bateman added a note to the paper with the law that random arrivals should follow, which is @eq:dis-poisson. The table is the data set `rutherford-geiger-1910` of this volume.

## The counts against the law

The mean number of particles per interval is $\bar{k} = 10\,097/2608 = 3.8715$, with the standard uncertainty $\sqrt{\bar{k}/2608} = 0.039$ by @eq:dis-poisson-variance. The Poisson law with this mean predicts $2608 \times P(k)$ intervals with $k$ particles. The tables give both, the counts from the paper [@rutherford1910] and the predictions $2608 \times P(k)$ with the mean 3.8715, and @fig:dis-rutherford plots them.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| counted | 57 | 203 | 383 | 525 | 532 | 408 | 273 | 139 |
| Poisson | 54.3 | 210.3 | 407.1 | 525.3 | 508.4 | 393.7 | 254.0 | 140.5 |

| $k$ | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 or more |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| counted | 45 | 27 | 10 | 4 | 0 | 1 | 1 | 0 |
| Poisson | 68.0 | 29.2 | 11.3 | 4.0 | 1.3 | 0.4 | 0.1 | 0.04 |

The agreement is close over two orders of magnitude of frequency. Each counted number is itself a count, so it scatters about its prediction by about the root of the prediction (@eq:dis-sqrt-n). In those units, for $k$ from 0 to 11, every difference but one is 1.2 or less in size. The largest is at $k = 8$: 45 counted against 68.0 predicted, a difference of $-2.8$ standard deviations. Among a dozen classes, a difference that large turns up by chance in roughly 6 percent of such tables. Chapter 10 gives a single test for all the classes at once.

::: figure fig:dis-rutherford {fig=f2-04-rutherford width=1}
The counts of Rutherford and Geiger in 1910. (a) The number of intervals of 7.5 s with $k$ alpha particles, as bars, and the Poisson prediction with the mean 3.87, as dots. (b) The difference between the counted and the predicted number for each $k$ from 0 to 11, in units of the root of the prediction, with the band $\pm 2$ shaded.
:::

## The variance against the mean

A sharper test uses @eq:dis-poisson-variance directly. The experimental variance of the 2608 counts is $s^2 = 3.696$, so the ratio of variance to mean is
$$ \frac{s^2}{\bar{k}} = \frac{3.696}{3.8715} = 0.955 . $$ {#eq:dis-dispersion}
For Poisson counts this ratio scatters about 1 with a standard deviation close to $\sqrt{2/N} = 0.028$ for $N$ intervals. The counted ratio lies $1.6$ standard deviations below 1, so the data agree with the Poisson law. Groups of particles would have made the ratio larger than 1, since a burst fills some intervals and empties others. A ratio below 1 would mean events that avoid each other; a slow eye that misses a second flash soon after the first would do that. The data show neither effect plainly.

The rate in this experiment was 0.52 particles per second, about 31 per minute. That is the background of a cheap Geiger counter today, so the lab of the next section can repeat the test.

::: example ex:dis-no-alpha (No particle at all)
In how many of the 2608 intervals do you expect no alpha particle, by the Poisson law with the mean of the counts? Compare with the table.

*Estimate.* With a mean near 4, $e^{-4}$ is about 0.02, so about 50 intervals.

*Solve.* By @eq:dis-poisson, $P(0) = e^{-3.8715} = 0.02083$. The expected number is $2608 \times 0.02083 = 54.3$ intervals. The table has 57.

*Check.* The count of 57 intervals scatters by about $\sqrt{54.3} = 7.4$ about its expectation. The difference, 2.7, is 0.4 of that, well within the scatter.
:::

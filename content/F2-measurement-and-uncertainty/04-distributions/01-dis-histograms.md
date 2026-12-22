---
title: From histogram to density
---

Each reading of @fig:dis-opening differs from the true acceleration by its error. The VIM splits an error into two parts [@jcgm2012vim]. A **random error** is the part that, in replicate measurements, varies in an unpredictable manner. A systematic error is the part that stays the same or varies in a predictable manner. Repeated readings show only the random part: its size is the spread of a histogram, and its law is the shape. This section turns the shape into a number you can compute with.

## Bins and counts

Divide the axis into bins of width $\Delta$ and count the readings in each. The heights depend on choices that have nothing to do with the phone. Take twice as many readings and every bar is about twice as tall. Make the bins twice as wide and every bar is again about twice as tall. To compare histograms, divide both out. For bin $j$ with $n_j$ of the $N$ readings, the height
$$ \hat{f}_j = \frac{n_j}{N\Delta} $$ {#eq:dis-density-estimate}
is the fraction of readings per unit of the axis. It has the unit of one over the unit of the reading, here 1/(m/s²). The total area of the bars, $\sum_j \hat{f}_j \Delta$, is 1.

@fig:dis-bin-widths shows the 10 000 readings of the phone in bins of three widths. Narrow bins leave few readings in each, and the heights jump from bin to bin by about $\sqrt{n_j}$ (@sec:dis-poisson shows why). Wide bins smooth the jumps away, but they also smooth the shape: one bin as wide as the spread shows nothing. Between them lies a width that shows the shape. A common rule takes about $\sqrt{N}$ bins across the range of the readings; it assumes one smooth hump, and it is only a start.

::: figure fig:dis-bin-widths {fig=f2-04-bin-widths width=1 interactive=histogram-density}
The 10 000 simulated readings of @fig:dis-opening as densities, counts per reading per unit of acceleration, in bins of three widths, with the normal density of the noise drawn over each. (a) Bins 0.0005 m/s² wide: the heights jump from bin to bin. (b) Bins 0.002 m/s² wide: the bars follow the curve. (c) Bins 0.01 m/s² wide: the bars hide the shape.
:::

## The density

As $N$ grows the jumps shrink, and as $\Delta$ then shrinks the bars approach a smooth curve $f(x)$, the *probability density* of the readings. A histogram is an estimate of $f$, not $f$ itself. The density answers the question that a measurement asks: how likely is a reading in a given range? The probability that a reading falls between $a$ and $b$ is the area under the density,
$$ P(a < x < b) = \int_a^b f(x) \, \mathrm{d}x , \qquad \int_{-\infty}^{\infty} f(x) \, \mathrm{d}x = 1 . $$ {#eq:dis-probability-area}
The second integral says that every reading falls somewhere. A density can be larger than 1, since it is a probability per unit of the axis: the noise of the phone has a peak density of about 31 per m/s². Only its areas are probabilities. @fig:dis-area shows one area, and the fraction of readings that falls in the same range.

::: figure fig:dis-area {fig=f2-04-area width=0.8}
Probability as an area. The normal density of the simulated readings of the phone has centre 9.806 m/s² and standard deviation 0.0127 m/s². The histogram shows the 10 000 readings in bins 0.002 m/s² wide. The area under the curve between 9.800 m/s² and 9.820 m/s² is shaded. It is 0.547, and 0.545 of the readings fall in that range.
:::

## The mean and the variance of a density

A density has a centre and a width, as a set of readings has. Its mean and its variance are
$$ \mu = \int x f(x) \, \mathrm{d}x , \qquad \sigma^2 = \int (x - \mu)^2 f(x) \, \mathrm{d}x , $$ {#eq:dis-mean-variance}
with both integrals over the whole axis. The square root $\sigma$ is the standard deviation of the distribution. These are the $\mu$ and $\sigma$ that the mean $\bar{q}$ and the experimental standard deviation $s$ of Chapter 3 estimate (@sec:rep-standard-deviation). The mean of a histogram, $\sum_j x_j \hat{f}_j \Delta$ with $x_j$ the centre of bin $j$, is close to $\bar{q}$, but not equal: every reading in a bin is moved to its centre.

Two distributions can have the same $\mu$ and $\sigma$ and still differ in shape. A rounded reading and a Gaussian error of the same $\sigma$ have different tails: the first never strays beyond $\sqrt{3}\sigma$, the second does now and then. The shape matters whenever you ask how often a reading lies far out, and @sec:dis-gaussian asks that.

::: example ex:dis-density (A density from counts)
Of $N = 10\,000$ readings of the phone, 630 fall in a bin 0.002 m/s² wide at the centre of the histogram. Find the density there, and the probability that one reading falls in that bin.

*Estimate.* About 6 percent of the readings are in a bin a sixth of $\sigma$ wide, so the density is about 0.06 per 0.002 m/s², or 30 per m/s².

*Solve.* By @eq:dis-density-estimate, $\hat{f} = 630/(10\,000 \times \qty{0.002}{m/s^2}) = \qty{31.5}{(m/s^2)^{-1}}$. The probability of the bin is $\hat{f}\Delta = 630/10\,000 = 0.063$.

*Check.* A normal density with $\sigma = \qty{0.0127}{m/s^2}$ has the peak height $1/(\sigma\sqrt{2\pi}) = \qty{31.4}{(m/s^2)^{-1}}$ (@sec:dis-gaussian), so the estimate agrees within its scatter, about $\sqrt{630} = 25$ counts or 4 percent.
:::

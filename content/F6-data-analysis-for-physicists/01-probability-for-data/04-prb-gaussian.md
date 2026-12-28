---
title: Gaussian noise and heavy tails
---

The window holds 12 events where 4.2 are expected. The background scatters by $\sqrt{4.2} = 2.05$, so the excess is 3.8 standard deviations. Many people would now read the chance from a table of the Gaussian. Would they get the right answer?

## The Gaussian limit of the Poisson

@sec:dis-poisson showed that the Poisson distribution of mean 20 looks much like a Gaussian with the mean 20 and the variance 20. The reason is the central limit theorem of @sec:dis-clt. By @eq:prb-poisson-sum, a count of mean $\mu$ is the sum of many independent counts of smaller means. A sum of many independent pieces tends to a Gaussian. So for a large $\mu$ the count is close to a Gaussian of mean $\mu$ and standard deviation $\sqrt{\mu}$.

Near the centre the agreement comes early. At $\mu = 4.2$ the probability of 4 counts is 0.1944, and the Gaussian density at 4 is 0.1937. A count is a whole number, while the Gaussian is spread over all real numbers. So the count $k$ stands for the stretch of the Gaussian from $k - \tfrac{1}{2}$ to $k + \tfrac{1}{2}$. The probability of $N$ or more is then the Gaussian area above $N - \tfrac{1}{2}$:
$$ P(k \ge N \mid \mu) \approx 1 - \Phi(z) , \qquad z = \frac{N - \tfrac{1}{2} - \mu}{\sqrt{\mu}} , $$ {#eq:prb-gauss-tail}
where $\Phi(z)$ is the probability that a Gaussian variable of mean 0 and standard deviation 1 lies below $z$. The $\tfrac{1}{2}$ is called the half count, or the continuity correction. The function $\Phi$ is the area of @eq:dis-probability-area under the curve of @eq:dis-gaussian.

::: example ex:prb-gauss-tail (The Gaussian answer for twelve on 4.2)
What does @eq:prb-gauss-tail give for 12 or more counts on the background 4.2, and how far is it from the Poisson answer 0.00137?

*Estimate.* The Gaussian falls as $e^{-z^2/2}$, faster than any Poisson tail. Expect the Gaussian answer to be too small.

*Solve.* Without the half count, $z = (12 - 4.2)/2.05 = 3.81$ and $1 - \Phi(z) = 7.06 \times 10^{-5}$. That is 19 times too small. With the half count, $z = (11.5 - 4.2)/2.05 = 3.56$ and the tail is $1.84 \times 10^{-4}$. That is still 7.5 times too small. The Gaussian says one in 5400 where the truth is one in 730.

*Check.* The function `GaussApprox` of the package `examples/F6/fourlep` gives $1.84 \times 10^{-4}$. The ratio to `counts.Tail(12, 4.2)` is 7.47, and the test prints it.
:::

::: figure fig:prb-gauss-tail {fig=f6-01-gauss-tail width=1}
The Poisson probabilities $P(k \mid 4.2)$ as bars, and the Gaussian with the same mean 4.2 and variance 4.2 as a curve, on a logarithmic axis. From $k = 1$ to 8 the two agree within a factor of 1.2. At $k = 12$ the bar is 6.8 times the curve, and at $k = 15$ it is 140 times. The dashed line marks where 12 or more begins.
:::

@fig:prb-gauss-tail shows why. The Poisson distribution of a small mean leans to the right: it cannot go below 0, but it has no upper end. The Gaussian is symmetric, so it gives too little on the right and too much on the left. It even puts 0.036 of its area below $\tfrac{1}{2}$, where the Poisson has only $P(0) = 0.015$.

The error shrinks as $\mu$ grows, but slowly. Take a count 3.8 standard deviations above its mean, as ours is. At $\mu = 100$ that is 138 counts, and the Poisson tail is 2.08 times the Gaussian one. At $\mu = 1000$ it is 1121 counts, and the ratio is 1.31. The farther out you look, the larger $\mu$ must be before the Gaussian is good there.

The package computes the Gaussian tail with the complementary error function of Go's `math`. Like the sum from $N$ upward in @sec:prb-poisson, it keeps the digits of a small tail:

```go file=examples/F6/fourlep/fourlep.go region=gauss
// GaussTail returns the probability that a Gaussian variable lies z or
// more standard deviations above its mean.
func GaussTail(z float64) float64 {
    return 0.5 * math.Erfc(z/math.Sqrt2)
}

// GaussApprox returns the Gaussian approximation of P(k >= n | mu): the
// tail above n - 1/2 of the Gaussian with the mean mu and the variance mu.
func GaussApprox(n int, mu float64) float64 {
    return GaussTail((float64(n) - 0.5 - mu) / math.Sqrt(mu))
}

// Sigmas returns the z whose one-sided Gaussian tail is p.
func Sigmas(p float64) float64 {
    return math.Sqrt2 * math.Erfcinv(2*p)
}
```

`Sigmas` goes the other way. It turns a tail probability into the number of standard deviations with the same one-sided Gaussian tail. `Sigmas(0.0013739)` is 2.995, the 3.0 standard deviations quoted at the end of @sec:prb-poisson. So "3.8 sigma" and "3.0 sigma" describe the same 12 events. The first is a count of standard deviations, the second a probability in disguise. Only the second carries the right chance.

## The noise of a real detector

A significance in sigma assumes Gaussian noise. Is the noise of a real instrument Gaussian that far out? On 14 September 2015 the two LIGO detectors saw the first gravitational wave, GW150914. It came from two black holes that merged 1.3 billion light years away [@abbott2016]. The Gravitational Wave Open Science Center gives the strain of each detector for 4096 seconds around the event [@abbott2021]. We read the data of LIGO Hanford, 4096 samples a second.

The strain $h(t)$ is the relative change in the length of the arms, of order $10^{-21}$. Its noise is far larger at low frequencies than at high ones. The program `fetch.py` of the data set takes out that difference, a step called whitening, which Chapter 11 explains. It keeps the band from 20 to 1000 Hz and divides by the spread of the result. Each sample is then a deviation $z$ in units of the noise. After 8 seconds are dropped at each end, 4080 seconds remain, with 16 711 680 samples.

The spread must not be moved by the few large values we are looking for. So the program uses a robust measure: the median of the distances of the samples from their median. For a Gaussian, half of the values lie within $0.6745\sigma$ of the centre. So $1/0.6745 = 1.4826$ times that median is the standard deviation, and a handful of far values cannot change it. The function `RobustSigma` of the package does the same, and @sec:prb-transform uses it again.

If the noise is Gaussian, the samples beyond $\pm k$ standard deviations should number $16\,711\,680 \times 2[1 - \Phi(k)]$. The table sets the counts against that rule:

| Beyond | Observed | Gaussian |
| --- | --- | --- |
| 1 | 5 301 151 | 5 302 792 |
| 2 | 760 227 | 760 386 |
| 3 | 45 409 | 45 118 |
| 4 | 1145 | 1059 |
| 5 | 9 | 9.58 |
| 6 | 3 | 0.033 |
| 7 | 3 | $4.3 \times 10^{-5}$ |
| 8 | 3 | $2.1 \times 10^{-8}$ |

Out to 3 standard deviations the counts agree with the Gaussian within 0.7 percent. At 4 there are 8 percent too many. Beyond 5 the tail $5.7 \times 10^{-7}$ of @sec:dis-gaussian predicts 9.58 samples, and there are 9. Three of those 9 lie beyond 8, far from the rest. The other 6 still agree with the Gaussian: a mean of 9.58 gives 6 or fewer about one time in six. The three do not agree with it. Beyond 8 a Gaussian would give one such sample in 50 million runs of 4080 seconds.

::: figure fig:prb-ligo-noise {fig=f6-01-ligo-noise width=1}
The whitened strain of LIGO Hanford around GW150914, 4080 seconds at 4096 samples a second, in units of its robust standard deviation. (a) The number of samples in bins of 0.25 against $z$, on a logarithmic axis, with the Gaussian of the same number of samples as a curve. The dots follow the curve over seven powers of ten. Three samples near $-8$, $-10$ and $-12$ lie far off it. (b) The largest $|z|$ in each stretch of 8 seconds. It wavers between about 3.7 and 5.5, with one jump to 11.7 at 2308 seconds, 261 seconds after GW150914.
:::

@fig:prb-ligo-noise shows where the three come from. All three lie in the same second, 2308 seconds into the file: $-11.7$, $-10.1$ and $-8.1$. It is a glitch, a short burst of noise from the instrument or its surroundings. A Gaussian puts $1.4 \times 10^{-31}$ of its area beyond 11.7 standard deviations. Glitches of many kinds are known in these detectors, and every search must live with them.

Look now at the moment of the event, 2047 seconds into the file. The largest sample there is 5.32. Another second, 742 seconds later, holds a sample of 5.47. In single samples the first gravitational wave ever seen is weaker than chance noise. It was found by a matched filter, which adds up the signal over many cycles, with a signal-to-noise ratio of 24 [@abbott2016]. Chapter 11 builds it.

A glitch can mimic a signal, so the tail of the noise must be measured, not assumed. LIGO does it with time slides. The two detectors are 3000 km apart, and a real wave reaches both within 10 ms. Shift the data of one detector by much more than that, and any coincidence left is noise. Repeat with many shifts, and you count how often noise by itself gives a coincidence as loud as the event. This is the idea of the sidebands of @sec:prb-poisson: estimate the background from data that cannot hold the signal. For GW150914 the time slides gave fewer than one such false alarm in 203 000 years [@abbott2016].

## Where it fails

@eq:prb-gauss-tail is good near the centre and poor in the tail, and the error grows with the distance from the mean. For a small count use the Poisson tail, as the package does. Even at $\mu = 1000$ the Poisson tail 3.8 standard deviations out is 31 percent larger than the Gaussian one.

The table of the noise needs care too. Neighbouring samples are not independent, since the band from 20 to 1000 Hz ties each to the next few. So the counts in the table scatter more than Poisson counts would. That does not save the Gaussian. Beyond 7 standard deviations it allows $4.3 \times 10^{-5}$ samples, and one glitch gave 3. Heavy tails come from rare causes that the Gaussian knows nothing of, the blunders of @sec:dis-gaussian. A significance in sigma, read from a Gaussian table, is a claim about the tail of the noise. It must be checked on the noise.

::: check chk:prb-gaussian
1. A count has the mean 25. Use @eq:prb-gauss-tail to estimate the probability of 35 or more.
2. Why does the Gaussian give too small a tail for 12 counts on a background of 4.2?
3. A detector records $10^8$ samples of Gaussian noise. About how many lie beyond $\pm 5$ standard deviations?
:::

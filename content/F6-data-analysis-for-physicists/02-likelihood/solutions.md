---
title: Solutions
---

## Check yourself

::: answer chk:lik-ready
1. $P(3 \mid 3) = 3^3 e^{-3}/3! = 4.5\,e^{-3} = 0.224$.
2. The density falls by $e^{-(2/2)^2/2} = e^{-1/2} = 0.607$, so it is 1.65 times lower.
3. Of the squared residuals, the differences between the readings and the model.
4. $x_1 = 1 - (1 - 2)/2 = 1.5$.
:::

::: answer chk:lik-function
1. $L(\mu) = P(0 \mid \mu) = e^{-\mu}$. It falls everywhere, so its largest value is at the edge, $\mu = 0$.
2. $L = 0.2 \times 0.5 = 0.1$ and $\ln L = -2.303$.
3. The factor multiplies $L$ by the same number at every $\theta$. It does not move the maximum, and it cancels in every ratio.
:::

::: answer chk:lik-maximum
1. $\ln L = 12\ln\mu - 3\mu + \text{const}$, so $\hat\mu = 4$, the mean of the counts.
2. The mean of the times, 3 μs.
3. $90.68 - (-1.342)/(-6.181) = 90.68 - 0.217 = 90.463$ GeV.
:::

::: answer chk:lik-least-squares
1. $-2\ln L = S/0.5^2 + \text{const} = 4S + \text{const}$, so both have their minimum at the same parameters.
2. Neyman's: the empty bin is dropped, and the bin of 2 gives 2. Pearson's: $\sqrt{(0 + 4)/2} = 1.41$. Poisson: the mean count, 1.
3. An empty bin would have $u = 0$, and its term $(k - b)^2/k$ would divide by zero.
:::

::: answer chk:lik-binned-unbinned
1. The terms $\ln \nu_j$ of the bins with one event, where $\ln \nu_j = \ln f(m_i \mid \theta) + \ln(nw)$. The terms $-\nu_j$ of all the bins add up to $-n$ whatever the parameter.
2. $1 - 0.933 = 0.067$, about 7 percent. The part above 150 GeV is far too small to count.
3. The best $s$ is 0. At that $M$ the data prefer no peak, and $\ln L$ is that of the flat background by itself.
:::

::: answer chk:lik-intervals
1. The second derivative is $-4$, so $\hat\sigma = 1/2$. The log-likelihood is a parabola, and the interval is 4.5 to 5.5.
2. For a large count the Poisson distribution is close to a Gaussian, so $\ln L$ is close to a parabola over the whole interval. Its curvature $k/\mu^2$ changes little from 90 to 110.
3. $z = \sqrt{2 \times 0.36} = 0.85$.
:::

::: answer chk:lik-toys
1. The estimate is biased low by 0.3 of its uncertainty on average. The intervals have the right length.
2. By $n/(n - 1) = 3/2$.
3. Only the count 0 covers 0.3, since the interval of 1 starts at 0.302. So the coverage is $e^{-0.3} = 0.741$.
:::

::: answer chk:lik-lab
1. At 125 GeV the factor $A(M)$ is 1, so a program that forgot it would still pass. At 111 GeV it is 0.691, and the error shows.
2. $0.656 \times 15 = 9.8$ events, against 7.1 in the main fit. The range leaves out the background events from 136 to 149 GeV. So the fit sees a lower level of background, 0.26 events per GeV against 0.52, and gives more events to the peak.
3. With the width: it moves $\hat M$ by 1.16 GeV, and the range by at most 0.36 GeV.
:::

## The likelihood function

::: answer exr:lik-predict-check
(a) $\mu = 12$. (b) The mean. (c) Too high: the fit gives 2.30 times the true level at $b = 0.5$, and 1.32 times at $b = 1$.
:::

::: solution exr:lik-predict-check
(a) @sec:lik-maximum shows that one count gives $\hat\mu = k$. Most people guess this, and here the guess is right. (b) @eq:lik-lifetime gives the mean. The median of an exponential lies at $\tau\ln 2$, about 30 percent below $\tau$, so it would need a correction. (c) Many people expect a fit to be about right, or a little low because of the low bins. At low levels the empty bins are the bigger effect. Neyman's rule must drop them, and it fits only the bins that happen to hold an event. From $b = 2$ on the error turns: the low bins get large weights and pull the fit down.
:::

::: answer exr:lik-two-bins
(a) $\hat\mu = 10$. (b) $\hat\mu = 20/3 = 6.67$ per run of the first length. (c) The likelihood adds the counts and the times; averaging the rates gives the short run too much weight.
:::

::: solution exr:lik-two-bins
(a) $\ln L = (7\ln\mu - \mu) + (13\ln\mu - \mu) + \text{const} = 20\ln\mu - 2\mu + \text{const}$. The derivative $20/\mu - 2$ is zero at $\mu = 10$. (b) The second factor is now $P(13 \mid 2\mu)$, so $\ln L = 7\ln\mu - \mu + 13\ln(2\mu) - 2\mu + \text{const}$. The term $13\ln 2$ is a constant, and $\ln L = 20\ln\mu - 3\mu + \text{const}$. The derivative is zero at $\hat\mu = 20/3$: all the counts divided by all the time. (c) The second run holds more counts, so its rate is known better. The plain average of the rates weighs the two runs equally, and that throws away part of the information in the long run.
:::

::: answer exr:lik-reparam
(a) $12!/12! = 1$. (b) $10!/12! = 1/132$. (c) The place of the top survives; the area does not.
:::

::: solution exr:lik-reparam
(a) $\int_0^\infty \mu^{12} e^{-\mu}\,\mathrm{d}\mu = 12!$, so the area of $L(\mu)$ is 1. (b) With $\mu = 1/\tau$, the likelihood is $L(\tau) = \tau^{-12} e^{-1/\tau}/12!$. Put $u = 1/\tau$, so that $\mathrm{d}\tau = -\mathrm{d}u/u^2$ and the limits swap. The area becomes $\int_0^\infty u^{12} e^{-u}\,u^{-2}\,\mathrm{d}u/12! = 10!/12! = 1/(12 \times 11) = 1/132$. (c) $\ln L(\tau) = -12\ln\tau - 1/\tau + \text{const}$. The derivative $-12/\tau + 1/\tau^2$ is zero at $\tau = 1/12$, which is $1/\hat\mu$. The place of the maximum moves with the variable, because $L$ takes the same values in the same order. The area changes, because $L$ gains no factor $|\mathrm{d}\mu/\mathrm{d}\tau|$ as a density would. That is why the area of a likelihood means nothing.
:::

::: answer exr:lik-underflow
(a) $-1788$. (b) From about 400 times.
:::

::: solution exr:lik-underflow
(a) As in @ex:lik-muon, $\ln L(\tau) = -n\ln\tau - \sum t_i/\tau$. At $\hat\tau = \bar t$ the second term is $-n\bar t/\bar t = -n$. So $\ln L(\hat\tau) = -n(\ln\hat\tau + 1) = -1000 \times (0.7885 + 1) = -1788$. (b) The product underflows when $\ln L$ falls below $-708.4$. That happens when $n > 708.4/1.7885 = 396$. The sum $\ln L$ has no such limit: $-1788$ is an ordinary `float64`.
:::

## The maximum of the likelihood

::: answer exr:lik-lifetime-hand
(a) $\hat\tau = 1.25$ μs. (b) $-4.893$, $-5.000$ and $-5.273$. (c) 1.11 times and 1.46 times.
:::

::: solution exr:lik-lifetime-hand
(a) The four times add up to 5.0 μs, and their mean is $\hat\tau = 1.25$ μs. (b) $\ln L(\tau) = -4\ln\tau - 5.0/\tau$. At 1.25 μs it is $-0.893 - 4.000 = -4.893$. At 1 μs it is $0 - 5.000 = -5.000$. At 2 μs it is $-2.773 - 2.500 = -5.273$. (c) The ratio of two likelihoods is $e$ to the difference of their logarithms. $e^{0.107} = 1.11$ and $e^{0.380} = 1.46$. Four times do not tell these lifetimes apart well; even under 2 μs, 60 percent above $\hat\tau$, the data are only 1.46 times less probable.
:::

::: answer exr:lik-score-mean
(a) The mean is $\int \partial f/\partial\theta\,\mathrm{d}x = \mathrm{d}(1)/\mathrm{d}\theta = 0$. (b) $-1/\tau + \tau/\tau^2 = 0$. (c) The mean score is $-1/\theta$, because the range of $x$ moves with $\theta$.
:::

::: solution exr:lik-score-mean
(a) The derivative of a logarithm is $\partial\ln f/\partial\theta = (\partial f/\partial\theta)/f$. Multiply by $f$ and integrate over $x$: the mean score is $\int \partial f/\partial\theta\,\mathrm{d}x$. When the limits of $x$ do not depend on $\theta$, the derivative may come out of the integral. That leaves $\mathrm{d}/\mathrm{d}\theta \int f\,\mathrm{d}x$. The integral of a density is 1 for every $\theta$, so its derivative is 0. For $n$ events the score is a sum of $n$ such terms, and its mean is also 0. (b) For $f = e^{-t/\tau}/\tau$, $\ln f = -\ln\tau - t/\tau$ and the score of one event is $-1/\tau + t/\tau^2$. The mean of $t$ is $\tau$, so the mean score is $-1/\tau + 1/\tau = 0$. (c) Here $\ln f = -\ln\theta$ for every $x$ in range, so the score is $-1/\theta$ for every event, and so is its mean. The argument of (a) fails at the step that moves the derivative out of the integral. The upper limit $\theta$ moves too, and the rule for differentiating an integral then adds the term $f(\theta \mid \theta) = 1/\theta$. The likelihood of such a density has its maximum at an edge, the largest $x$, where the score is not zero.
:::

::: hint exr:lik-score-mean
Write the score as $(\partial f/\partial\theta)/f$, so that the factor $f$ of the mean cancels.
:::

::: answer exr:lik-newton-z
(a) From 85 GeV to about $-2250$ GeV; from 90.68 GeV to 90.463 GeV; from 96 GeV to 92.96 GeV. (b) At 90.68 and 96 GeV, where $S' < 0$. (c) Newton's method seeks a zero of $S$ whatever its slope; with $S' > 0$ that zero is a minimum of $\ln L$.
:::

::: solution exr:lik-newton-z
(a) Each step is $M - S/S'$. From 85 GeV: $85 - 16.266/0.00697 = 85 - 2334 \approx -2250$ GeV. From 90.68 GeV: $90.68 - 0.217 = 90.463$ GeV. From 96 GeV: $96 - (-12.572)/(-4.135) = 96 - 3.04 = 92.96$ GeV. (b) $\ln L$ curves downward, like the top of a hill, where its second derivative $S'$ is negative. That holds at 90.68 and at 96 GeV. At 85 GeV $\ln L$ curves upward. (c) At 85 GeV the score is positive, so $\ln L$ rises toward larger $M$, where the maximum is. But the tangent of $S$ rises too, so it meets zero to the left. Newton's method follows the tangent and walks away from the maximum. A zero of $S$ with $S' > 0$ is a minimum of $\ln L$, and that is what the method seeks here. The near-zero slope makes the step huge as well.
:::

## Least squares from the likelihood

::: answer exr:lik-weighted-mean
(a) $\hat\mu = \sum (y_i/u_i^2) / \sum (1/u_i^2)$. (b) Each term of $\chi^2$ has the second derivative $2/u_i^2$. (c) $\hat\mu = 9.86$.
:::

::: solution exr:lik-weighted-mean
(a) With $g = \mu$, @eq:lik-chi2 gives $-2\ln L = \sum (y_i - \mu)^2/u_i^2 + \text{const}$. Its derivative with respect to $\mu$ is $-2\sum (y_i - \mu)/u_i^2$. It is zero when $\mu \sum 1/u_i^2 = \sum y_i/u_i^2$, which is @eq:cmb-wmean. (b) Differentiate once more: the second derivative of $-2\ln L$ is $2\sum 1/u_i^2$, so that of $\ln L$ is $-\sum 1/u_i^2$. The larger the weights, the sharper the top. (c) The weights are $1/0.1^2 = 100$ and $1/0.2^2 = 25$. Then $\hat\mu = (100 \times 9.8 + 25 \times 10.1)/125 = 1232.5/125 = 9.86$. It lies closer to the more precise reading.
:::

::: answer exr:lik-mass-width
(a) 0.577 GeV. (b) It is $\sigma/\sqrt{n} = 2/\sqrt{12}$. (c) It halves, to 0.289 GeV.
:::

::: solution exr:lik-mass-width
(a) Set $n(M - \hat M)^2/(2\sigma^2) = \tfrac{1}{2}$. Then $|M - \hat M| = \sigma/\sqrt{n} = 2/\sqrt{12} = 0.577$ GeV. (b) It is the same number: the standard uncertainty of a mean of $n$ readings, each with the standard deviation $\sigma$. The fall of $\ln L$ by $\tfrac{1}{2}$ will become a general rule for intervals later in this chapter. (c) Four times the events halves the distance, to $2/\sqrt{48} = 0.289$ GeV.
:::

::: answer exr:lik-three-levels
(a) 1.5, 2.24 and 2. (b) 1.5, 1.83 and 1.33. (c) Neyman's, because it drops the empty bin.
:::

::: solution exr:lik-three-levels
(a) Neyman's: two bins, $\sum 1/k_i = 1 + 1/3 = 4/3$, so $\hat b = 2/(4/3) = 1.5$. Pearson's: $\hat b = \sqrt{(1 + 9)/2} = \sqrt 5 = 2.24$. Poisson: the mean count, $(1 + 3)/2 = 2$. (b) Neyman's must drop the empty bin, so $\hat b$ stays 1.5. Pearson's: $\sqrt{10/3} = 1.83$. Poisson: $4/3 = 1.33$. (c) An empty bin is a measurement. It says that the level is probably low there. A rule that ignores it fits only the bins that happened to catch events, and comes out too high when the level is low.
:::

::: answer exr:lik-pearson-bias
(a) $\mathrm{d}\chi^2/\mathrm{d}b = N - \sum k_i^2/b^2 = 0$. (b) $\hat b \approx \sqrt{b + b^2} = b\sqrt{1 + 1/b}$. (c) 1.73, 1.41 and 1.10, against 1.69, 1.39 and 1.09 from the toys.
:::

::: solution exr:lik-pearson-bias
(a) Expand the square: $\chi^2(b) = \sum k_i^2/b - 2\sum k_i + N b$, for $N$ bins. The derivative is $-\sum k_i^2/b^2 + N$. It is zero when $b^2 = \sum k_i^2/N$, the mean of the $k_i^2$. (b) For many bins the mean of the $k_i^2$ is close to its expected value $b + b^2$. Then $\hat b \approx \sqrt{b + b^2}$, and $\hat b/b \approx \sqrt{1 + 1/b}$. (c) $\sqrt 3 = 1.73$, $\sqrt 2 = 1.41$ and $\sqrt{1.2} = 1.10$. The toys give a little less, because each fit takes the square root of its own mean of $k_i^2$. The mean of a square root is smaller than the square root of the mean, since the square root curves downward.
:::

## Histograms and single events

::: answer exr:lik-narrow-bins
(a) The empty bins add $-\nu_j$ each, and the bins with one event add $\ln f(m_i \mid \theta) + \ln(nw) - \nu_j$. The sum of all $\nu_j$ is $n$, and $\ln(nw)$ is the same for every event, so only $\sum_i \ln f(m_i \mid \theta)$ depends on $\theta$. (b) The term $-\nu$, the expected number of events.
:::

::: solution exr:lik-narrow-bins
(a) In @eq:lik-binned a bin with $k_j = 0$ adds $-\nu_j$, since $0 \ln\nu_j = 0$ and $\ln 0! = 0$. A bin with $k_j = 1$ adds $\ln\nu_j - \nu_j$, since $\ln 1! = 0$. Put $\nu_j = n f(m_i \mid \theta)\, w$ for the bin that holds the event $i$. Its logarithm splits into $\ln f(m_i \mid \theta) + \ln(nw)$. Collect all the $-\nu_j$, from empty and full bins alike: they add up to $n$ times the area of the density, which is $n$ for every $\theta$. The $n$ terms $\ln(nw)$ do not depend on $\theta$ either. So $\ln L = \sum_i \ln f(m_i \mid \theta) - n + n\ln(nw)$, which is @eq:lik-unbinned plus a constant. (b) If the model predicts $\nu$ events in all, the means are $\nu_j = \nu f(m_j \mid \theta)\, w$ and their sum is $\nu$. The term $-\nu$ now depends on a parameter and stays, and each event adds $\ln\nu$. This is the extended likelihood. Its maximum in $\nu$ is at $\hat\nu = n$, as for one Poisson count.
:::

::: answer exr:lik-cms-window
(a) 4.71 events. (b) 0.962. (c) $4.71 + 6.82 = 11.5$ events, against the 12 counted.
:::

::: solution exr:lik-cms-window
(a) The background holds $(1 - 0.253) \times 28 = 20.9$ events, spread evenly over 40 GeV. The window is 9 GeV wide, so it expects $20.9 \times 9/40 = 4.71$ events of background. (b) The peak is a Gaussian at 124.64 GeV with $\sigma = 2$ GeV. The window starts at $(121 - 124.64)/2 = -1.82$ standard deviations and ends at $(130 - 124.64)/2 = 2.68$. The Gaussian holds $0.9963 - 0.0344 = 0.962$ of its area between them. Here $A(M)$ is 1 to many decimals. (c) The peak holds $0.253 \times 28 = 7.09$ events, and $7.09 \times 0.962 = 6.82$ of them fall in the window. With the background, that is 11.5 events, against the 12 counted. The fit agrees with the count of Chapter 1, though it used no window.
:::

::: answer exr:lik-edge-area
(a) 0.5, 0.691 and 0.841. (b) $0.5 \times 0.691 + 0.5 = 0.846$. It will avoid peaks near the edges of the range.
:::

::: solution exr:lik-edge-area
(a) The point 110 GeV lies $(M - 110)/2$ standard deviations below the centre, so the part of the Gaussian above it is $\Phi((M - 110)/2)$. The part above 150 GeV is negligible for these $M$. At $M = 110$ GeV half the Gaussian lies below the range, so $A = 0.5$. At 111 GeV, $A = \Phi(0.5) = 0.691$. At 112 GeV, $A = \Phi(1) = 0.841$. (b) Without $A$, the peak term has the area $s A(M)$ instead of $s$, so the density has the area $0.5 \times 0.691 + 0.5 = 0.846$. Every event then gets a smaller density than it should, and $\ln L$ is too low. The program will prefer values of $M$ where nothing is lost, away from the edges, whatever the data say.
:::

## Intervals from the likelihood

::: answer exr:lik-poisson-four
(a) 2 to 6. (b) 2.32 to 6.35. (c) The upper side, 2.35 against 1.68.
:::

::: solution exr:lik-poisson-four
(a) The curvature gives $\hat\sigma = \sqrt{4} = 2$, so the interval is $4 \pm 2$. (b) The ends solve $4\ln\mu - \mu = 4\ln 4 - 4 - \tfrac{1}{2}$. A search, or `Interval`, gives 2.32 and 6.35. Check the lower end: $4\ln(2.318/4) - 2.318 + 4 = -2.183 + 1.682 = -0.50$. (c) The interval reaches 2.35 above 4 and 1.68 below. The Poisson $\ln L$ falls steeply toward $\mu = 0$, where it goes to $-\infty$, and slowly toward large $\mu$, where it falls only like $-\mu$.
:::

::: answer exr:lik-lifetime-expand
(a) and (b) See the solution. (c) 1.82 and 2.83 μs, within 0.01 μs of the exact ends.
:::

::: solution exr:lik-lifetime-expand
(a) $\ln L(\tau) = -n\ln\tau - n\hat\tau/\tau$, since the times add up to $n\hat\tau$. At $\hat\tau$ it is $-n\ln\hat\tau - n$. The difference is $-n\ln(\tau/\hat\tau) - n\hat\tau/\tau + n = -n(\ln x + 1/x - 1)$. (b) Put $x = 1 + e$. Then $\ln(1 + e) = e - e^2/2 + e^3/3$ and $1/(1 + e) = 1 - e + e^2 - e^3$, to the third power. Their sum minus 1 is $e^2/2 - 2e^3/3$. The ends solve $e^2/2 - 2e^3/3 = 1/2n$. Without the cubic term, $e = \pm 1/\sqrt{n}$. Try $e = a + c$ with $a = \pm 1/\sqrt{n}$ and a small $c$. To the lowest order, $ac - 2a^3/3 = 0$, so $c = 2a^2/3 = 2/3n$. Both ends move up by $2/3n$ of $\hat\tau$. (c) For $n = 20$: $1 \pm 0.2236 + 0.0333$, or 0.810 and 1.257. Times 2.25 μs, that is 1.82 and 2.83 μs. The exact ends are 1.81 and 2.84 μs.
:::

::: answer exr:lik-rate-interval
(a) $\ln L = n\ln\lambda - \lambda\sum t_i$, and $\hat\lambda = 1/\hat\tau = 0.444$ μs⁻¹. (b) 0.352 to 0.551 μs⁻¹. (c) 0.345 to 0.544 μs⁻¹ from the curvature in $\lambda$, and 0.363 to 0.572 μs⁻¹ from the curvature in $\tau$.
:::

::: solution exr:lik-rate-interval
(a) Each time has the density $\lambda e^{-\lambda t}$, so $\ln L = n\ln\lambda - \lambda\sum t_i$. Its derivative $n/\lambda - \sum t_i$ is zero at $\hat\lambda = n/\sum t_i = 1/\hat\tau = 0.444$ μs⁻¹. (b) Put $\lambda = 1/\tau$: then $\ln L(\lambda) = -n\ln\tau - \sum t_i/\tau$, which is $\ln L(\tau)$ term by term. So the fall from the top is the same at matching points, and the fall by $1/2$ comes at $\lambda = 1/2.84$ and $1/1.81$, or 0.352 and 0.551 μs⁻¹. (c) The second derivative in $\lambda$ is $-n/\lambda^2$, so $\hat\sigma_\lambda = \hat\lambda/\sqrt{n} = 0.099$ μs⁻¹, and the interval is 0.345 to 0.544 μs⁻¹. The curvature in $\tau$ gives $2.25 \pm 0.50$, or 1.75 to 2.75 μs, and upside down 0.363 to 0.572 μs⁻¹. The curvature rule assumes that $\ln L$ is a parabola in the parameter used. It cannot be a parabola in both $\tau$ and $1/\tau$, so at least one of the two answers is off. The fall by $1/2$ uses only the values of $L$, which do not care how the parameter is named.
:::

::: answer exr:lik-z-gap
(a) $z = 1.44$ with the probability 0.15, and $z = 0.85$ with the probability 0.40. (b) The resolution must come from the data, not from the answer we would like.
:::

::: solution exr:lik-z-gap
(a) For 0.9 GeV the fall is 1.04, so $z = \sqrt{2.08} = 1.44$. A Gaussian lands beyond 1.44 standard deviations on one side with the probability 0.075, so on either side with 0.15. For 2.1 GeV the fall is 0.36, $z = \sqrt{0.72} = 0.85$, and the probability is 0.40. (b) The resolution is a property of the detector, which Chapter 1 estimated from the width of the Z peak as about 1.5 GeV, between 0.9 and 2.1 GeV. Picking the value that makes the gap smallest would use the gap twice: once to choose the model and once to judge it. The honest report gives the result over the whole allowed range, $z$ from 1.44 to 0.85, and Chapter 8 shows how to fold that range into one interval.
:::

::: answer exr:lik-cramer-rao
(a) $I = n/\tau^2$, and the variance of $\bar t$ is $\tau^2/n$. (b) The median has the variance $\tau^2/n$, and dividing by $\ln 2$ gives $\tau^2/(n(\ln 2)^2) = 2.08\,\tau^2/n$. (c) 2.08 times as many.
:::

::: solution exr:lik-cramer-rao
(a) From $\ln L = -n\ln\tau - \sum t_i/\tau$, the second derivative is $n/\tau^2 - 2\sum t_i/\tau^3$. The mean of $\sum t_i$ is $n\tau$, so the mean of the second derivative is $n/\tau^2 - 2n/\tau^2 = -n/\tau^2$. Thus $I = n/\tau^2$ and the bound is $\tau^2/n$. Each time has the variance $\tau^2$, so their mean has the variance $\tau^2/n$, exactly the bound. (b) The median of the exponential is $m_0 = \tau\ln 2$, where the density is $e^{-\ln 2}/\tau = 1/2\tau$. The variance of the sample median is $1/(4n \cdot 1/4\tau^2) = \tau^2/n$. Dividing the median by $\ln 2 = 0.693$ divides the variance by $0.693^2 = 0.480$, which gives $2.08\,\tau^2/n$. (c) Variance falls as $1/n$, so $\tilde\tau$ needs 2.08 times as many muons for the same precision. The median throws away how far each long time lies beyond it, and the mean uses it.
:::

::: hint exr:lik-cramer-rao
In (a), take the mean of $\sum t_i$ before anything else. In (b), the density at the median is half its value at $t = 0$.
:::

## Testing an estimate with toys

::: answer exr:lik-pull-meaning
(a) A bias of half an uncertainty upward. (b) Intervals twice too long. (c) A fit that sometimes finds the wrong solution; the standard deviation is not the right summary.
:::

::: solution exr:lik-pull-meaning
(a) The estimates land on average half their uncertainty above the truth, so the estimate is biased high. The width of 1 says that the uncertainties are right. (b) The estimates scatter only half as much as their intervals claim. The intervals are twice too long, and they hold the truth in about 95 percent of the toys instead of 68. (c) The middle is right, but in 3 toys of 100 the fit lands far away, as the lost peaks of @sec:lik-toys did. Those few toys dominate the standard deviation of all the pulls. Look at them one by one, quote the quantiles of the pulls rather than the standard deviation, and count the lost fits as a fraction of their own.
:::

::: answer exr:lik-coverage-one
(a) The intervals of 1, 2 and 3. (b) $e^{-2}(2 + 2 + 4/3) = 0.722$. (c) Their lower ends lie above 2.
:::

::: solution exr:lik-coverage-one
(a) The interval of 0 ends at 0.5, below 2. The intervals of 1, 2 and 3 reach from below 2 to above it. The interval of 4 starts at 2.318, above 2. (b) The coverage is $P(1 \mid 2) + P(2 \mid 2) + P(3 \mid 2) = e^{-2}(2 + 4/2 + 8/6) = 5.333\, e^{-2} = 0.722$. That is a point on @fig:lik-coverage, and `Coverage(2)` gives the same. (c) The lower end of the interval grows with the count, and it is already 2.318 for the count 4. So no larger count covers $\mu = 2$.
:::

::: answer exr:lik-rate-bias
(a) See the solution. (b) $5/4 = 1.25$, as the test finds. (c) 101 times or more.
:::

::: solution exr:lik-rate-bias
(a) The mean of $n/T$ is $\int_0^\infty (n/T)\, T^{n-1} e^{-T/\tau}\,\mathrm{d}T / ((n-1)!\,\tau^n)$. The integral is that of $T^{n-2} e^{-T/\tau}$, which is $(n-2)!\,\tau^{n-1}$. So the mean is $n (n-2)!\,\tau^{n-1}/((n-1)!\,\tau^n) = n/((n-1)\tau)$. (b) For $n = 5$ the factor is $5/4 = 1.25$, so the mean of $\hat\lambda$ is $1.25/\tau$, as `TestRateBias` finds. (c) The bias is $n/(n-1) - 1 = 1/(n-1)$. It is at most 0.01 when $n - 1 \ge 100$, so from 101 decay times on.
:::

## Lab: the mass of the peak

::: answer exr:lik-lab-width
(a) 0.58 GeV. (b) $\sqrt{1.37^2 + 0.58^2} = 1.49$ GeV. (c) CMS had 0.64 GeV in all, 2.3 times less. The result $124.6 \pm 1.5$ GeV agrees with 125.20 GeV.
:::

::: solution exr:lik-lab-width
(a) The spread is $125.41 - 124.25 = 1.16$ GeV, and half of it is 0.58 GeV. (b) The mean of the two sides is $(1.41 + 1.33)/2 = 1.37$ GeV. In quadrature, $\sqrt{1.37^2 + 0.58^2} = \sqrt{1.877 + 0.336} = 1.49$ GeV. (c) The CMS total is $\sqrt{0.4^2 + 0.5^2} = 0.64$ GeV, so ours is 2.3 times larger. Our result is $124.6 \pm 1.5$ GeV, and 125.20 GeV lies 0.4 of an uncertainty from it. Half the spread is a rough rule. Chapter 8 replaces it by a fit that lets the width vary.
:::

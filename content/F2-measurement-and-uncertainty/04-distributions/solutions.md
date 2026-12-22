---
title: Solutions
---

## Check yourself

::: answer chk:dis-ready
1. The half-width is 0.5 g, and the standard uncertainty is $\qty{0.5}{g}/\sqrt{3} = \qty{0.29}{g}$.
2. $0.012/\sqrt{10} = 0.0038$.
3. $\sqrt{3^2 + 4^2} = 5$.
4. $e^{-2} = 0.1353$, $4! = 24$, and $16 \times 0.1353/24 = 0.0902$.
5. The area is $x^2$ at the upper limit: 1 from 0 to 1, and $1/4$ from 0 to $1/2$.
:::

## Densities and the Gaussian

::: answer exr:dis-predict-check
(a) 0.91 expected; at least one with probability 0.61. (b) 20, for independent events at a steady rate, counted directly. (c) Close to a bell. (d) No: counts with a small mean, and sums with one dominant or heavy-tailed error.
:::

::: solution exr:dis-predict-check
(a) A reading lies beyond $2\sigma$ with probability 0.0455, so 20 readings hold 0.91 such readings on average, and at least one with probability $1 - 0.9545^{20} = 0.606$ (@ex:dis-two-sigma). (b) $u(N) = \sqrt{400} = 20$ by @eq:dis-sqrt-n, if the events are independent at a steady rate and the counter neither misses nor scales them. (c) The variances add to $10a^2/3$, and by the central limit theorem the shape is close to a Gaussian; three terms are already close (@fig:dis-uniform-sums). (d) No. The counts per second of a weak background, with a mean below 1, stay skewed however many intervals you count (@fig:dis-opening). A sum with one dominant rectangular error keeps a flat top, and means of Cauchy readings never become a bell (@fig:dis-no-bell).
:::

::: answer exr:dis-bins
(a) 0.25, 0, 2.00, 5.50, 6.25, 3.50, 4.00, 2.50, 0.75 and 0.25 per second; the areas add to 1. (b) 1.8004 s against 1.7983 s. (c) About 4.
:::

::: solution exr:dis-bins
(a) By @eq:dis-density-estimate, $\hat{f}_j = n_j/(100 \times \qty{0.04}{s})$, so each count is divided by 4 s. The areas $\hat{f}_j \times \qty{0.04}{s}$ are the counts divided by 100, and the counts add to 100. (b) With the centres 1.62 s, 1.66 s, and so on, $\sum_j x_j n_j/100 = \qty{1.8004}{s}$. The histogram moves each reading to the centre of its bin, by up to 0.02 s, and these shifts do not cancel exactly. (c) A count in a bin is close to a Poisson count, so it scatters by about $\sqrt{16} = 4$, a quarter of itself.
:::

::: answer exr:dis-fractions
(a) 0.0062. (b) 0.819. (c) 3.1; a count of 6 lies 1.6 standard deviations above, not a strong surprise.
:::

::: solution exr:dis-fractions
(a) $z = (20.50 - 20.00)/0.20 = 2.5$, and the Gaussian leaves $0.0062$ above it. (b) From $z = -1$ to $z = 2$: $0.34134 + 0.47725 = 0.8186$. (c) $500 \times 0.00621 = 3.1$. The number above the limit is a count of rare independent events, so its scatter is about $\sqrt{3.1} = 1.8$. Then 6 lies $(6 - 3.1)/1.8 = 1.6$ standard deviations above the expectation, and a count of 6 or more happens by chance in about one set of 500 readings in ten.
:::

::: answer exr:dis-fwhm
(c) The half-height points are at 637 keV and 687 keV, so the full width is 50 keV and $\sigma = \qty{21}{keV}$.
:::

::: solution exr:dis-fwhm
(a) The curve falls to half its peak where $\exp[-(x - \mu)^2/(2\sigma^2)] = 1/2$, so $(x - \mu)^2 = 2\sigma^2 \ln 2$ and $x - \mu = \pm\sigma\sqrt{2\ln 2}$. The full width is $2\sqrt{2\ln 2}\,\sigma = 2.3548\sigma$. (b) The second derivative of $\exp[-y^2/(2\sigma^2)]$ is $(y^2/\sigma^4 - 1/\sigma^2)\exp[-y^2/(2\sigma^2)]$, which changes sign at $y = \pm\sigma$. (c) $\sigma = \qty{50}{keV}/2.3548 = \qty{21.2}{keV}$. (d) The half-height points lie where the curve is steep, so noise in the counts moves them little. The points of inflection lie where the curvature is small, and a second derivative of noisy data is far noisier than the data.
:::

::: answer exr:dis-shapes
(a) Set (a) is skewed to the right; set (b) is made of two groups. (b) Reaction times are skewed, with a floor and a long tail of slow responses; two students reading a length differently give two groups. (c) Yes: see the solution.
:::

::: solution exr:dis-shapes
(a) In (a) the right end rises above the line, so large readings lie farther out than a Gaussian allows, and the left end lies flat, so small readings are bunched. That is a skew to the right. In (b) each half lies on its own straight line, offset by a step: two Gaussian groups with different means. (b) A reaction time cannot be shorter than about 0.1 s, but a slow response can take much longer, so (a) is the reaction times. Two students who read a scale differently, for instance from different ends of a mark, give the two groups of (b). (c) In (a) the mean lies above the most common reading, and the Gaussian fractions of $\pm 2s$ do not hold. In (b) the mean lies between the groups, where few readings fall, and $s$ includes the offset between the students, an error to find and correct, not a random error.
:::

::: answer exr:dis-steps
(a) $\qty{0.002394}{m/s^2}$. (b) Each bin holds either one step or none; widths that are whole multiples of the step avoid the comb. (c) By 0.30 percent. (d) A few tall bars, or one.
:::

::: solution exr:dis-steps
(a) $\qty{9.80665}{m/s^2}/4096 = \qty{0.002394}{m/s^2}$. (b) The readings take only the values on the steps, 2.39 bin widths apart. Most bins hold no step and stay empty; the others hold one step and all the readings on it. A bin width of one, two or more whole steps, with the bin edges halfway between steps, gives every bin the same number of steps. (c) The rounding error has the half-width $a = \qty{0.001197}{m/s^2}$ and the variance $a^2/3 = \qty{4.78e-7}{(m/s^2)^2}$. Against $0.0127^2 = \qty{1.61e-4}{(m/s^2)^2}$ that is 0.30 percent, so the steps do not change $s$. (d) With noise below one step, almost every reading falls on one or two steps. The histogram is then one or two bars, $s$ is set by the steps more than by the noise, and the mean of many readings no longer improves as $1/\sqrt{n}$ (@sec:rep-standard-error).
:::

::: answer exr:dis-two-uniforms
(b) $\sigma = 0.8165a$. (c) 0.650 and 0.966, against 0.577 and 1 for the rectangle, and 0.683 and 0.954 for the Gaussian.
:::

::: solution exr:dis-two-uniforms
(a) For a fixed sum $x$, the first error $e_1$ ranges over the part of $(-a, a)$ for which $x - e_1$ also lies in $(-a, a)$. That part has length $2a - |x|$ for $|x| < 2a$. Each error has the density $1/(2a)$, so the sum has the density $(2a - |x|)/(4a^2)$, a triangle of height $1/(2a)$ at zero. (b) $\sigma^2 = 2\int_0^{2a} x^2 (2a - x)/(4a^2)\,\mathrm{d}x = 2a^2/3$, the same as $a^2/3 + a^2/3$. So $\sigma = a\sqrt{2/3} = 0.8165a$. (c) The area outside $\pm c$ is $(1 - c/(2a))^2$. For $c = \sigma$ it is $0.350$, so 0.650 lies inside; for $c = 2\sigma$ it is $0.034$, so 0.966 lies inside. The triangle lies between the rectangle and the Gaussian.
:::

## Counting

::: answer exr:dis-geiger
(a) 5. (b) 0.0067 and 0.175. (c) 0.40. (d) 30.0(17) per minute.
:::

::: solution exr:dis-geiger
(a) $30/60 \times 10 = 5$ counts. (b) $P(0) = e^{-5} = 0.00674$ and $P(5) = 5^5 e^{-5}/5! = 0.1755$ by @eq:dis-poisson. (c) $60 \times 0.00674 = 0.40$, so most sets of 60 intervals have no empty interval. (d) $u(N) = \sqrt{300} = 17.3$ counts in 10 min, so $R = 30.0$ per minute with $u(R) = 1.73$ per minute.
:::

::: answer exr:dis-cars
(a) 6.0, 22.1 and 3.68. (b) 8.5 standard deviations above 1. (d) $\sqrt{120} = 11$ against 21; report 21.
:::

::: solution exr:dis-cars
(a) The counts add to 120, so the mean is 6.0. The squared deviations add to 420, so $s^2 = 420/19 = 22.105$ and the ratio is 3.684. (b) $\sqrt{2/20} = 0.316$, and $(3.684 - 1)/0.316 = 8.5$: far too large for Poisson counts. (c) The light lets cars through in groups, so the cars are not independent events, and the rate is not steady: it is high while the light is green and low while it is red. (d) The total is $20\bar{k}$, so from the scatter $u = 20 \times s/\sqrt{20} = \sqrt{20 \times 22.105} = 21$. The value $\sqrt{120} = 11$ assumes the Poisson law that the data reject, and it is too small by a factor 1.9. Report 21.
:::

::: answer exr:dis-split
(b) $t_\mathrm{s} = \qty{667}{s}$ and $t_\mathrm{b} = \qty{333}{s}$, $u(R) = \qty{0.0671}{s^{-1}}$, against $\qty{0.0707}{s^{-1}}$ for equal times.
:::

::: solution exr:dis-split
(a) With the approximations, $u(R)^2 = R_\mathrm{s}/t_\mathrm{s} + R_\mathrm{b}/t_\mathrm{b}$. Set the derivative with respect to $t_\mathrm{s}$, with $t_\mathrm{b} = T - t_\mathrm{s}$, to zero: $-R_\mathrm{s}/t_\mathrm{s}^2 + R_\mathrm{b}/t_\mathrm{b}^2 = 0$, so $t_\mathrm{s}/t_\mathrm{b} = \sqrt{R_\mathrm{s}/R_\mathrm{b}}$. (b) The ratio is $\sqrt{4} = 2$, so $t_\mathrm{s} = 2T/3 = \qty{667}{s}$ and $t_\mathrm{b} = \qty{333}{s}$. Then $u(R)^2 = 2.0/666.7 + 0.5/333.3 = \qty{0.00450}{s^{-2}}$ and $u(R) = \qty{0.0671}{s^{-1}}$. With 500 s each, $u(R)^2 = 2.5/500 = \qty{0.00500}{s^{-2}}$ and $u(R) = \qty{0.0707}{s^{-1}}$. The best split gains 5 percent, the same as counting 11 percent longer.
:::

::: answer exr:dis-dead-time
(a) $\qty{909}{s^{-1}}$. (b) 0.826. (c) Too large, by a factor 1.10.
:::

::: solution exr:dis-dead-time
(a) In a time $t$ the counter records $mt$ counts and is dead for $mt\tau$. It is live for $t(1 - m\tau)$, in which $nt(1 - m\tau)$ events arrive, and each is counted. So $m = n(1 - m\tau)$, which gives $m = n/(1 + n\tau) = 1000/1.1 = \qty{909}{s^{-1}}$. (b) The time between counts has the mean $\tau + 1/n = \qty{1.1}{ms}$ and the standard deviation $1/n = \qty{1.0}{ms}$, since the constant $\tau$ adds no spread. The ratio is $1/1.1$, and its square is 0.826. (c) The counts are more regular than Poisson counts, since no two lie closer than $\tau$. Their standard deviation is $\sqrt{0.826N} = 0.909\sqrt{N}$, so $\sqrt{N}$ is too large by a factor 1.10. The rate must also be corrected by (a): it is 9 percent low, a far larger error than the uncertainty of the count.
:::

## Sums and the 1910 counts

::: answer exr:dis-two-dice
(a) 0.1667. (b) 7 and 2.415. (c) 0.1640, 1.6 percent low.
:::

::: solution exr:dis-two-dice
(a) Six of the 36 equally likely throws add to 7: (1, 6), (2, 5), (3, 4) and their reverses, so $P = 6/36 = 0.1667$. (b) The mean is $2 \times 3.5 = 7$ and the variance $2 \times 35/12 = 5.833$, so $\sigma = 2.415$. (c) Take 7 as the interval from 6.5 to 7.5, or $z$ from $-0.207$ to $0.207$: the Gaussian gives 0.1640. Even two dice are close, because the triangle is symmetric and has short tails.
:::

::: answer exr:dis-skew
(b) $2/\sqrt{n}$ gives 2.0, 1.0, 0.63, 0.40 and 0.20; the simulated values lie within a few percent of these. (c) About 100 terms.
:::

::: solution exr:dis-skew
(a) and (b) The third powers of the deviations add for independent errors, as the variances do. One exponential error has $\sigma = 1$ and a mean cube of deviations of 2. The sum of $n$ has $\sigma^3 = n^{3/2}$ and a mean cube of $2n$, so the skewness is $2n/n^{3/2} = 2/\sqrt{n}$. A program with 100 000 sums finds values within a few percent of 2.0, 1.0, 0.63, 0.40 and 0.20, the scatter growing for the large skew of small $n$. (c) $2/\sqrt{n} = 0.2$ gives $n = 100$. A skewed error needs about thirty times more terms than a symmetric one before its sum looks like a bell.
:::

::: answer exr:dis-rutherford-classes
(a) 210.3, 407.1, 508.4 and 11.3. (b) $-0.50$, $-1.19$, $+1.04$ and $-0.39$. (c) 17.1 predicted against 16 counted.
:::

::: solution exr:dis-rutherford-classes
(a) $P(k) = 3.8715^k e^{-3.8715}/k!$ gives 0.08063, 0.15608, 0.19496 and 0.004342; times 2608 these are 210.3, 407.1, 508.4 and 11.3. (b) $(203 - 210.3)/\sqrt{210.3} = -0.50$, and likewise $-1.19$, $+1.04$ and $-0.39$, all within the scatter of a count. (c) The Poisson probability of 10 or more is $1 - \sum_{k=0}^{9} P(k) = 0.00656$, or 17.1 intervals. The counted 16 lies $-1.1/\sqrt{17.1} = -0.27$ standard deviations from it.
:::

::: hint exr:dis-dead-time
In (a), count only the live time. In (b), the random wait is exponential, and the standard deviation of an exponential wait equals its mean.
:::

::: hint exr:dis-skew
Draw exponential numbers with the generator of your language, with a fixed seed. For (b), the mean cubes of the deviations of independent errors add, as the variances do.
:::

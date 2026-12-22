---
title: Solutions
---

## Check yourself

::: answer chk:rep-ready
1. $\qty{0.01}{s}/\sqrt{12} = \qty{0.0029}{s}$.
2. $(1 - 2) + (3 - 2) + (2 - 2) + (4 - 2) = 2$.
3. The derivative $-2(3 - c) - 2(5 - c)$ is zero at $c = 4$, the mean of 3 and 5.
4. $\sigma_1^2 + \sigma_2^2$; for half the sum, $(\sigma^2 + \sigma^2)/4 = \sigma^2/2$.
5. $\nu \approx \tfrac12 (0.25)^{-2} = 8$.
:::

::: answer chk:rep-s
1. The mean is 6, the squared deviations add to 8, so $s = \sqrt{8/2} = 2$ with $n - 1$, and $\sqrt{8/3} = 1.63$ with $n$.
2. It stays near the same value, about 0.07 s; only its own scatter shrinks.
3. $1/\sqrt{2(n - 1)} = 0.1$ gives $n - 1 = 50$, so about 51 readings.
:::

::: answer chk:rep-standard-error
1. $0.30/\sqrt{25} = 0.060$ mm.
2. $\sqrt{n} = 3$, so 9 readings.
3. $\sqrt{1 + 99 \times 0.1} = \sqrt{10.9} = 3.3$.
:::

::: answer chk:rep-cavendish
1. $0.2928/\sqrt{6} = 0.120$.
2. The mean of the other 28 is 5.4336, so the mean moves down by 0.014.
:::

## Scatter and the mean

::: answer exr:rep-predict-check
(a) No. (b) $\sqrt{10} = 3.2$. (c) The resolution, a drift, correlated readings, and errors that all readings share. (d) Ten swings once.
:::

::: solution exr:rep-predict-check
(a) The scatter of single timings is a property of the thumb and the swing; with a hundred timings $s$ settles near $\sigma$ (@sec:rep-standard-deviation). (b) By @eq:rep-standard-error the mean improves by $\sqrt{100/10} = 3.2$. (c) A display step larger than the scatter, a drift of the centre, correlations between readings, and any error shared by every reading (@sec:rep-standard-error). (d) One timing of ten swings has a tenth of the click error, $\sqrt{10}$ times better than the mean of ten single timings, under the conditions of @ex:rep-ten-swings.
:::

::: answer exr:rep-desk
(a) Reproducibility. (b) 602.4 mm, 601.5 mm, 4.3 mm, 1.2 mm. (c) 601.6 mm, 601.5 mm, 1.9 mm, 0.54 mm.
:::

::: solution exr:rep-desk
(a) Twelve operators read the tape, so the operator changed: these are reproducibility conditions, even with one tape and one desk. (b) The sum is 7229 mm, so $\bar{q} = 602.42$ mm. Sorted, the two middle readings are 601 mm and 602 mm, so the median is 601.5 mm. The squared deviations add to 198.9 mm², so $s = \sqrt{198.9/11}\ \mathrm{mm} = 4.25$ mm and $s(\bar{q}) = 4.25/\sqrt{12}\ \mathrm{mm} = 1.23$ mm. (c) With 605 mm, $\bar{q} = 601.58$ mm, the median is still 601.5 mm, $s = 1.88$ mm and $s(\bar{q}) = 0.54$ mm. Finding the cause of the slip, not dropping it, fixed the result.
:::

::: answer exr:rep-weights
(c) The variance $\sigma^2 (1/n + \sum_k d_k^2)$ is smallest for all $d_k = 0$. (d) The single variance $\sigma^2$.
:::

::: solution exr:rep-weights
(a) The errors are independent, so the variance of $\sum_k w_k q_k$ is $\sum_k w_k^2 \sigma^2$. (b) $\sum_k (1/n + d_k)^2 = n/n^2 + (2/n)\sum_k d_k + \sum_k d_k^2 = 1/n + \sum_k d_k^2$, since the $d_k$ add to zero. (c) The sum of squares $\sum_k d_k^2$ is never negative, and it is zero only when every $d_k = 0$, that is for the mean. (d) The assumption of one variance fails. A more precise reading deserves a larger weight; Chapter 8 shows that the weights $1/u_k^2$ give the smallest variance.
:::

## Standard deviation and standard error

::: answer exr:rep-two-readings
(b) $s = 0.014$ s, $s(\bar{q}) = 0.010$ s, known to about 70 percent.
:::

::: solution exr:rep-two-readings
(a) The mean is $(q_1 + q_2)/2$, and the deviations are $\pm(q_1 - q_2)/2$. Their squares add to $(q_1 - q_2)^2/2$, and with $n - 1 = 1$, $s = |q_1 - q_2|/\sqrt{2}$. Then $s(\bar{q}) = s/\sqrt{2} = |q_1 - q_2|/2$. (b) $s = 0.02/\sqrt{2} = 0.014$ s and $s(\bar{q}) = 0.010$ s. With $\nu = 1$, $s$ is uncertain by about $1/\sqrt{2} = 71$ percent. (c) Two readings can agree by chance: these two lie 0.02 s apart, while the scatter of the lab is 0.07 s. A result from them would claim a precision five times too good.
:::

::: answer exr:rep-correlated
(b) $\rho\sigma^2$. (c) $n \geq 91$. (d) No: $\rho \geq -1/(n - 1)$.
:::

::: solution exr:rep-correlated
(a) In @eq:rep-var-mean-general there are $n$ terms $\sigma^2$ and $n(n - 1)$ terms $\rho\sigma^2$, so $\sigma^2(\bar{q}) = [n\sigma^2 + n(n - 1)\rho\sigma^2]/n^2 = (\sigma^2/n)[1 + (n - 1)\rho]$. (b) As $n \to \infty$ the bracket over $n$ tends to $\rho$, so $\sigma^2(\bar{q}) \to \rho\sigma^2$. (c) The ratio of $\sigma^2(\bar{q})$ to its limit is $1 + (1 - \rho)/(n\rho)$. For $\sigma(\bar{q})$ within 10 percent, this must be at most $1.1^2 = 1.21$, so $n \geq 0.95/(0.05 \times 0.21) = 90.5$, that is $n \geq 91$. (d) The variance of the mean cannot be negative, so $1 + (n - 1)\rho \geq 0$, or $\rho \geq -1/(n - 1)$.
:::

::: answer exr:rep-program
(b) The law fails near $n = 34$. (c) The spread approaches $3/\sqrt{n}$.
:::

::: solution exr:rep-program
(a) The points fall on a line of slope $-1/2$ within the scatter of 2000 means. (b) The mean of $n$ readings has the drift error $0.01(n + 1)/2 \approx 0.005n$ from the value at the start. It equals the random part $1/\sqrt{n}$ when $n^{3/2} = 200$, near $n = 34$; beyond that the error grows. (c) These errors have the variance $0.36/(1 - 0.64) = 1$ and the correlation $0.8^m$ between readings $m$ apart. For large $n$ the variance of the mean tends to $(1/n)(1 + 0.8)/(1 - 0.8) = 9/n$, so the spread approaches $3/\sqrt{n}$; for small $n$ it lies between $1/\sqrt{n}$ and $3/\sqrt{n}$.
:::

::: answer exr:rep-resolution-floor
(a) Both zero. (b) About 0.29 g, plus the calibration of the scale. (c) Yes, under conditions.
:::

::: solution exr:rep-resolution-floor
(a) Every reading is 8 g, so $s = 0$ and $s/\sqrt{10} = 0$. (b) The zero says only that the scatter is below the step. The resolution leaves the rectangle of half-width 0.5 g, so $u = 0.5/\sqrt{3} = 0.29$ g (@sec:ins-rectangular), and the calibration of the scale adds its own term. (c) The masses of the objects differ, so the two readings round from different places within a step, and their difference is 7 g, 8 g or 9 g. If the masses of the objects spread over several grams, the two rounding errors of each difference are nearly independent and rectangular. Then each difference has $u = \sqrt{2} \times 0.29 = 0.41$ g, and the mean of $n$ differences has $0.41/\sqrt{n}$ g. That beats 0.29 g for $n \geq 3$. It needs a linear scale, a zero that does not drift between the two readings, and objects whose masses are unrelated to the steps.
:::

## Type A evaluation

::: answer exr:rep-spring-runs
(a) 0.44 ms, against 0.41 ms. (c) 0.81113(14) s, $\nu = 9$.
:::

::: solution exr:rep-spring-runs
(a) The mean is 0.811130 s and $s(q_k) = 0.439$ ms. With $\nu = 9$, $s$ is known to about 24 percent, so it agrees with the Type B value of 0.41 ms. (b) The Type B model of Chapter 2 predicted the scatter that the repeats show, as it should. (c) $s(\bar{q}) = 0.439/\sqrt{10} = 0.139$ ms, so the period is 0.81113(14) s with $\nu = 9$.
:::

::: answer exr:rep-cavendish-order
(a) 5.496(50) and 5.472(63). (b) No: 0.3 times its uncertainty.
:::

::: solution exr:rep-cavendish-order
(a) The first 11 values of the second wire have the mean 5.4964 with $s = 0.1643$ and $s(\bar{q}) = 0.0495$. The last 12 have 5.4717 with $s = 0.2183$ and $s(\bar{q}) = 0.0630$. (b) The difference is 0.0247, with the standard uncertainty $\sqrt{0.04954^2 + 0.06302^2} = 0.0802$; the ratio is 0.31. (c) A difference of several standard uncertainties would suggest a drift; then $s/\sqrt{23}$ would not be the uncertainty of the mean.
:::

::: answer exr:rep-lab-bias
(a) $b = 0.022$ s, $u(b) = 0.014$ s. (b) From $-0.007$ s to $0.050$ s. (c) $b = 0.001$ s, $u(b) = 0.016$ s, from $-0.031$ s to $0.034$ s; the two tests differ by a factor of 1.14 only.
:::

::: solution exr:rep-lab-bias
(a) A shared error $b$ in every timing of ten swings adds $b/10$ to the period, so $b = 10 \times (1.79735 - 1.7952)$ s $= 0.0215$ s, with $u(b) = 10 \times \sqrt{0.00141^2 + 0.0002^2}$ s $= 0.0143$ s. (b) $0.0215 \pm 0.0286$ s, from $-0.007$ s to $0.050$ s. (c) For timings of one swing, $b = 1.7965 - 1.7952 = 0.0013$ s with $u(b) = \sqrt{0.0163^2 + 0.0002^2} = 0.0163$ s, so $b$ lies from $-0.031$ s to $0.034$ s. The two tests of $b$ differ by a factor of $0.0163/0.0143 = 1.14$. Both sets have about the same click scatter, and $b$ is an error of each timing, so both find it about equally well. The division by 10 makes the period 11 times more precise, but it divides the effect of $b$ by 10 too.
:::

::: hint exr:rep-program
Use a generator with a fixed seed, so that a run can be repeated. In (b), add $0.01k$ to reading $k$ and measure the error of each mean from 0, the value at the start. In (c), start each run with $e_1$ standard normal and build the later errors by the rule.
:::

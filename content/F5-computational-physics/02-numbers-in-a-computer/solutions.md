---
title: Solutions
---

## Check yourself

::: answer chk:flt-ready
1. The rounding error is spread evenly over $\pm 0.005$ s, so its standard uncertainty is $\qty{0.01}{s}/\sqrt{12} = \qty{0.00289}{s}$.
2. $\sigma \sqrt{n}$, since the variances of independent errors add.
3. $13 = 1101_2$ and $0.375 = 1/4 + 1/8 = 0.011_2$.
4. Sixteen: $2^{53} = 9\,007\,199\,254\,740\,992$.
:::

::: answer chk:flt-integers
1. $200 = 128 + 64 + 8 = 11001000_2$. It fits `uint8` and every larger unsigned type. An `int8` reads the pattern as $200 - 256 = -56$, since its first bit is 1.
2. After $2^{31} - 1 = 2\,147\,483\,647$ samples, which take 2 147 483.647 s, or 24.86 days.
3. The conversion drops the fraction, so 32767.9 becomes 32767, which fits. The number 32768 does not fit, and neither does anything from 32768 up, so the test refuses `x >= 32768`.
:::

::: answer chk:flt-floats
1. $-2.5 = -1.25 \times 2^{1}$. So $s = 1$, $e = 1023 + 1 = 1024$, and the fraction is $0.25 \times 2^{52}$, which is $\mathtt{4000000000000}$ in hexadecimal.
2. @eq:flt-gap gives $1.11 \times 10^{-13} < \operatorname{gap} \le 2.22 \times 10^{-13}$. The power of 2 below $10^{3}$ is $2^{9} = 512$, so the gap is $2^{9 - 52} = 2^{-43} = 1.1369 \times 10^{-13}$, near the lower end.
3. Yes: $0.625 = 1/2 + 1/8 = 0.101_2$. No: $0.7 = 7/10$ has the factor 5 in its denominator, so its binary digits never end.
:::

::: answer chk:flt-roundoff
1. $\lvert \delta \rvert \le \tfrac12\epsilon_\mathrm{m} = 1.11 \times 10^{-16}$. The product is near 21, so its error is at most $21 \times 1.11 \times 10^{-16} = 2.33 \times 10^{-15}$, larger than $10^{-15}$.
2. With $\hat S_k \approx k$, the bound is $\tfrac12\epsilon_\mathrm{m} \sum_{k=2}^{10^4} k = 5.55 \times 10^{-9}$, or $6 \times 10^{-9}$ to one figure. The estimate is $\epsilon_\mathrm{m} (\sum k^2/12)^{1/2} = 3.70 \times 10^{-11}$, about 150 times smaller.
3. The sum that a term meets is about the size of the terms not yet added, near $1/k$. A term $1/k^2$ is then $1/k$ of the sum, at least $10^{-6}$ for $k \le 10^6$. Half the relative gap of `float32` is $2^{-24} = 6.0 \times 10^{-8}$, so no term is rounded away.
:::

## Integers and floats

::: answer exr:flt-predict-check
(a) 0.9999999999999999, not 1. (b) About $10^{-8}$, as the random walk of @eq:flt-walk gives. (c) From the smallest up.
:::

::: solution exr:flt-predict-check
(a) Not 1, but 0.9999999999999999, the float below 1, short by $2^{-53} = 1.11 \times 10^{-16}$. (b) Near $10^{-8}$: the run of @sec:flt-roundoff is off by $-1.148 \times 10^{-8}$, and the random walk of @eq:flt-walk gives $1.247 \times 10^{-8}$. The bound, $1.894 \times 10^{-5}$, is the worst case, about 1650 times the error found. (c) From the smallest up. Added from $k = 1$ in `float32`, the sum stops changing at $k = 4097$, and only its first four digits are right at $N = 10^6$.
:::

::: answer exr:flt-clocks
(a) 49.71 days. (b) 7 February 2106. (c) 327.67 m/s, so the speed of sound does not fit.
:::

::: solution exr:flt-clocks
(a) $2^{32}$ ms $= 4\,294\,967.296$ s $= 49.71$ days. (b) $2^{32}$ s after the start of 1970, which is 7 February 2106. (c) 32767 cm/s, or 327.67 m/s. The speed of sound does not fit, so a program that stores it needs a range check like `ToInt16`, or a larger type.
:::

::: answer exr:flt-fields
1: sign 0, $e = 1023$, fraction 0. $-0.75$: sign 1, $e = 1022$, fraction $\mathtt{8000000000000}$. $10^{8}$: sign 0, $e = 1049$, fraction $\mathtt{7d78400000000}$.
:::

::: solution exr:flt-fields
$1 = 1.0 \times 2^{0}$: sign 0, $e = 1023$, fraction 0. $-0.75 = -1.5 \times 2^{-1}$: sign 1, $e = 1022$, fraction $0.5 \times 2^{52} = \mathtt{8000000000000}$. $10^{8} = 1.4901161193847656 \times 2^{26}$: sign 0, $e = 1049$. In binary $10^{8} = 101\,1111\,0101\,1110\,0001\,0000\,0000_2$, 27 digits; the 26 after the leading 1 open the fraction, which is $\mathtt{7d78400000000}$. Each number is a whole number times a power of 2 with few binary digits, so the rest of the 52 bits are zeros.
:::

::: answer exr:flt-third
(a) $e = 1021$ and the fraction $\mathtt{5555555555555}$, rounded down. (b) The relative error is $-2^{-54} = -\epsilon_\mathrm{m}/4$. (c) The exact product $1 - 2^{-54}$ is a tie, and the tie goes to 1.
:::

::: solution exr:flt-third
(a) $1/3 = \tfrac43 \times 2^{-2}$, so $e = 1021$. In binary $4/3 = 1.0101\dots_2$, and the 52 bits of the fraction are $0101\dots01 = \mathtt{5555555555555}$. The next bits are $0101\dots$, less than half a unit, so the number is rounded down. (b) The fraction is $(2^{52} - 1)/3$, so the number is $(2^{52} + (2^{52} - 1)/3)/2^{54} = (2^{54} - 1)/(3 \times 2^{54}) = \tfrac13 (1 - 2^{-54})$. Its error is $-1.850 \times 10^{-17}$, a relative error of $-2^{-54} = -\epsilon_\mathrm{m}/4$. (c) The exact product is $1 - 2^{-54}$. It lies halfway between the float below 1, $1 - 2^{-53}$, and 1. The tie goes to the neighbour whose last bit is 0, which is 1, since $1 - 2^{-53}$ has a fraction of all ones. The answer is right because of the tie, not because the error cancelled.
:::

::: answer exr:flt-physics-gaps
(a) $9.31 \times 10^{-10}$ m, $3.05 \times 10^{-5}$ m and 64 s. (b) 0.5 m, 16 384 m and $3.4 \times 10^{10}$ s. (c) No: near 1 au a `float32` holds positions 16 km apart.
:::

::: solution exr:flt-physics-gaps
(a) The powers of 2 below the three numbers are $2^{22}$, $2^{37}$ and $2^{58}$. So the gaps are $2^{-30} = 9.31 \times 10^{-10}$ m, $2^{-15} = 3.05 \times 10^{-5}$ m and $2^{6} = 64$ s. (b) In `float32` they are $2^{-1} = 0.5$ m, $2^{14} = 16\,384$ m and $2^{35} = 3.4 \times 10^{10}$ s. (c) No. Near 1 au a `float32` can only hold positions 16 km apart, so a position is rounded by up to 8 km. A `float64` holds it to 15 µm.
:::

## Round-off

::: answer exr:flt-kahan-toy
(a) 1000. (b) 1001. (c) The exact sum 1001.2 rounds to 1001, which the sum of Kahan gives.
:::

::: solution exr:flt-kahan-toy
(a) $1000 + 0.4 = 1000.4$ rounds to 1000 at each step, so the plain sum gives 1000. (b) The first term gives $s = 1000$ and $c = 0$. The second: $y = 0.4$, $t = 1000$, $c = (1000 - 1000) - 0.4 = -0.4$, $s = 1000$. The third: $y = 0.4 + 0.4 = 0.8$, $t = 1000.8 \to 1001$, $c = (1001 - 1000) - 0.8 = 0.2$, $s = 1001$. The fourth: $y = 0.4 - 0.2 = 0.2$, $t = 1001.2 \to 1001$, $c = -0.2$, $s = 1001$. It gives 1001. (c) The exact sum 1001.2 rounds to 1001. So Kahan's sum is the best that 4 digits allow, while the plain sum is off by 1.2.
:::

::: answer exr:flt-harmonic
(a) Between $2^{3}$ and $2^{4}$; from $k = 2^{21} = 2\,097\,152$ on. (b) At $k = 2\,097\,152$, at 15.403683, which is 0.27 above $\ln k + 0.5772 = 15.133$. (c) Near $k = 2^{48} = 2.8 \times 10^{14}$, after about 3.3 days.
:::

::: solution exr:flt-harmonic
(a) Near $k = 2 \times 10^{6}$ the sum is about $\ln(2 \times 10^{6}) + 0.5772 = 15.1$, between $2^{3}$ and $2^{4}$. The gap there is $2^{3 - 23} = 2^{-20}$, and $1/k < 2^{-21}$ for $k > 2^{21} = 2\,097\,152$. (b) The sum stops at $k = 2^{21} = 2\,097\,152$, at 15.403683. The term $2^{-21}$ is exactly half a gap, and the tie goes to the even neighbour, which here is the sum itself. The exact sum is $\ln 2^{21} + 0.5772 = 15.133$, so the float sum is 0.27 too high. The terms from $k = 2^{20}$ to $2^{21}$ lie between half a gap and a whole gap, and each adds a whole gap, more than its size. (c) In `float64` the sum near $k = 2^{48}$ is $\ln 2^{48} + 0.5772 = 33.85$, between $2^{5}$ and $2^{6}$, where half the gap is $2^{5 - 53} = 2^{-48}$. So it stops near $k = 2^{48} = 2.8 \times 10^{14}$, after about 3.3 days.
:::

::: answer exr:flt-walk-ratio
(a) $\epsilon_\mathrm{m} n^2 \bar x/4$. (b) $\epsilon_\mathrm{m} \bar x\, n^{3/2}/6$. (c) The ratio is $\tfrac32 \sqrt{n}$, which is 1500 for $n = 10^6$, against 1519 in the run of @sec:flt-roundoff.
:::

::: solution exr:flt-walk-ratio
(a) $\hat S_k \approx k \bar x$, so the bound is $\tfrac12\epsilon_\mathrm{m} \bar x \sum_{k=2}^{n} k \approx \tfrac12\epsilon_\mathrm{m} \bar x\, n^2/2 = \epsilon_\mathrm{m} n^2 \bar x/4$. (b) $\sum_{k=2}^{n} (\epsilon_\mathrm{m} k \bar x)^2/12 \approx \epsilon_\mathrm{m}^2 \bar x^2 n^3/36$, whose square root is $\epsilon_\mathrm{m} \bar x\, n^{3/2}/6$. (c) The ratio is $\tfrac32 \sqrt{n}$. Both the bound and the estimate are proportional to the gaps, so a common factor in the gaps cancels. For $n = 10^6$ the ratio is 1500. The run of @sec:flt-roundoff gives $1.894 \times 10^{-5}/1.247 \times 10^{-8} = 1519$; there the gaps are powers of 2, not exactly proportional to $\hat S_k$.
:::

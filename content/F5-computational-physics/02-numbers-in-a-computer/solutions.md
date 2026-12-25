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

::: answer chk:flt-cancellation
1. About six. The condition number is near $2 \times 10^{10}$, so the error of the difference can reach $2 \times 10^{10} \times 10^{-16} = 2 \times 10^{-6}$ of its value.
2. Only $x = 10^{-3}$. There @eq:flt-cos-error gives $\epsilon_\mathrm{m}/(2x^2) = 1.1 \times 10^{-10}$, so about ten digits are right. At $x = 10^{-7}$ it gives $1.1 \times 10^{-2}$, two digits.
3. $q = (10^6 + \sqrt{10^{12} - 4})/2$ is $10^6$ to many digits, so the small root is $1/q = 1.00 \times 10^{-6}$.
4. A shared relative error $\delta$ enters @eq:flt-diff as $x\delta - y\delta = (x - y)\delta$, so the relative error of the difference is $\delta$ itself. Only the part of the errors that differs is multiplied by $\kappa$.
:::

::: answer chk:flt-units
1. The unit is $\sqrt{0.25/9.80665}\ \mathrm{s} = 0.15967$ s, half that of the rod of 1 m. The period is $2\pi \times 0.15967 = 1.0032$ s.
2. $1000\,\tau = 2.151 \times 10^{-9}$ s, about 2 ns.
3. No. In that unit the two terms become 1 and $1/(1 + h/R)$. They are as close as before, and $\kappa = 2R/h$ does not change. Only the form without the subtraction helps.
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

## Cancellation and reduced units

::: answer exr:flt-expm1
(a) `math.Exp(x) - 1` is off by $-9.70 \times 10^{-12}$, $8.27 \times 10^{-8}$ and $8.89 \times 10^{-5}$ of its value; `math.Expm1` is right to all digits printed. (b) The bound is $\epsilon_\mathrm{m}/(2x)$: $1.1 \times 10^{-11}$, $1.1 \times 10^{-6}$ and $1.1 \times 10^{-4}$. (c) $x = 1.600 \times 10^{-10}$, and the bound is $6.9 \times 10^{-7}$.
:::

::: solution exr:flt-expm1
(a) The program prints $1.0000050000069649 \times 10^{-5}$, $1.000000082740371 \times 10^{-10}$ and $1.000088900582341 \times 10^{-12}$ for `math.Exp(x) - 1`. The series gives $1.0000050000166667 \times 10^{-5}$, $1.00000000005 \times 10^{-10}$ and $1.0000000000005 \times 10^{-12}$, so the relative errors are $-9.70 \times 10^{-12}$, $8.27 \times 10^{-8}$ and $8.89 \times 10^{-5}$. `math.Expm1` returns the series value to every digit printed.

(b) Take $\hat x = e^x(1 + \delta)$ and $\hat y = 1$, which is exact. A correctly rounded $e^x$ slightly above 1 has $\lvert e^x \delta \rvert \le \tfrac12\epsilon_\mathrm{m}$, half the gap above 1. The subtraction of 1 is exact by the lemma of Sterbenz. @eq:flt-diff then gives the relative error $e^x\delta/(e^x - 1)$, at most $\tfrac12\epsilon_\mathrm{m}/x$ for small $x$. That is $1.1 \times 10^{-11}$, $1.1 \times 10^{-6}$ and $1.1 \times 10^{-4}$ for the three values, and each error found lies within its bound.

(c) $k_\mathrm{B}T = 1.380649 \times 10^{-23} \times 300 = 4.141947 \times 10^{-21}$ J and $h\nu = 6.62607015 \times 10^{-31}$ J, so $x = 1.5997 \times 10^{-10}$. The relative error of $e^x - 1$ computed with `math.Exp` can reach $\tfrac12\epsilon_\mathrm{m}/x = 6.9 \times 10^{-7}$, and the noise power inherits it, so only about six digits are safe. With `math.Expm1` the result agrees with $k_\mathrm{B}T(1 - x/2) = 4.141947 \times 10^{-21}$ W/Hz to every digit.
:::

::: answer exr:flt-variance
(a) $-512$ Hz², which is impossible for a variance. (b) $0.0233334$ Hz². (c) $\sum x_k^2 = 8.67 \times 10^{18}$, where the gap is 1024, far larger than the true $\sum (x_k - \bar x)^2 = 0.047$. (d) $0.0233334$ Hz²; a shift leaves the variance unchanged, and subtracting $x_1$ is exact.
:::

::: solution exr:flt-variance
(a) The sum of squares is $8.670000002380001 \times 10^{18}$ and $(\sum x_k)^2/3$ is $8.670000002380002 \times 10^{18}$. They differ by one gap, $-1024$, and $s^2 = -1024/2 = -512$ Hz².

(b) The mean is $1\,700\,000\,000.2333336$ Hz. The squares of the deviations add to 0.0466667, and $s^2 = 0.02333336$ Hz². This is the exact variance of the three stored numbers to ten digits. It differs from that of the decimals, 0.02333333 Hz². The reason is that each reading was rounded to a multiple of the gap $2^{-22} = 2.4 \times 10^{-7}$ Hz near $1.7 \times 10^9$ when it was stored.

(c) Between $2^{62}$ and $2^{63}$ the gap of `float64` is $2^{10} = 1024$. Each of the two large terms is rounded to a multiple of it. So their difference is a multiple of 1024, while the true difference is 0.047. With @eq:flt-kappa, $\kappa = 2 \times 8.67 \times 10^{18}/0.047 = 3.7 \times 10^{20}$, and no digit survives.

(d) The shifted values are 0, 0.1000001 and 0.3000002. Each subtraction of $x_1$ is exact, by the lemma of Sterbenz, and the variance of $x_k - c$ equals that of $x_k$ for any constant $c$. The sums are now small, so the one-pass formula loses almost nothing and gives $0.02333336$ Hz² again. Any value near the data serves as the shift.
:::

::: answer exr:flt-reduced-oscillator
(a) See the solution. (b) One, $\zeta$. (c) The unit is 0.063246 s and $\zeta = 0.047434$; 100 units last 6.3246 s.
:::

::: solution exr:flt-reduced-oscillator
(a) Put $x = x_0 \tilde x$ and $t = \tilde t\sqrt{m/k}$. Each derivative with respect to $t$ is $\sqrt{k/m}$ times one with respect to $\tilde t$, so $\dot x = x_0\sqrt{k/m}\,\tilde x'$ and $\ddot x = x_0 (k/m)\, \tilde x''$. The equation becomes $k x_0 \tilde x'' + b x_0 \sqrt{k/m}\, \tilde x' + k x_0 \tilde x = 0$. Dividing by $k x_0$ gives $\tilde x'' + (b/\sqrt{mk})\, \tilde x' + \tilde x = 0$, which is the stated form with $2\zeta = b/\sqrt{mk}$. At $t = 0$, $x = x_0$, so $\tilde x(0) = 1$.

(b) With $\tilde x(0) = 1$ and $\tilde x'(0) = 0$ only $\zeta$ is left. One family of curves, one for each $\zeta$, covers every damped spring.

(c) $\sqrt{m/k} = \sqrt{0.2/50}$ s $= 0.063246$ s, and $\zeta = 0.3/(2\sqrt{0.2 \times 50}) = 0.3/6.3246 = 0.047434$. A run of 100 units lasts $100 \times 0.063246 = 6.3246$ s, about 16 periods.
:::

::: answer exr:flt-argon-state
(a) $T^* = 0.7275$. (b) $n = 2.1036 \times 10^{28}$ m⁻³ and $\rho^* = 0.8268$. (c) $1.065\,\sigma$, a little less than $2^{1/6} = 1.122$.
:::

::: solution exr:flt-argon-state
(a) $T^* = 87.3/120 = 0.7275$.

(b) The mass of an atom is $39.948 \times 1.66053906660 \times 10^{-27}$ kg $= 6.6335 \times 10^{-26}$ kg. So $n = 1395.4/(6.6335 \times 10^{-26})$ m⁻³ $= 2.1036 \times 10^{28}$ m⁻³. With $\sigma^3 = 3.9304 \times 10^{-29}$ m³, $\rho^* = 0.8268$.

(c) $n^{-1/3} = \rho^{*-1/3}\,\sigma = 1.065\,\sigma$. That is a little less than the distance $2^{1/6}\sigma = 1.122\,\sigma$ of the minimum, so each atom sits near the bottom of the wells of its neighbours. Both reduced numbers are of the order of 1, as @sec:flt-units promised.
:::

::: answer exr:flt-clock-fix
(a) $4.66 \times 10^{-11}$ s, at tick 3 145 728 (87.38 h); 0 at 100 hours. (b) 32 digits, for a drift of 0.50 ms.
:::

::: solution exr:flt-clock-fix
(a) `float64(n)` is exact, and the stored 0.1 is too large by $5.55 \times 10^{-17}$ of its value. So the exact product of the two is too large by at most $360000 \times 5.55 \times 10^{-17} = 2.0 \times 10^{-11}$ s. Rounding the product adds at most half a gap. Above $2^{18}$ s the gap is $2^{-34} = 5.82 \times 10^{-11}$ s, so half a gap is $2.91 \times 10^{-11}$ s. The sum of the two, $4.9 \times 10^{-11}$ s, bounds the error. The program finds the largest error, $4.66 \times 10^{-11}$ s, at tick $3 \times 2^{20} = 3\,145\,728$, after 87.38 hours. At 100 hours the product rounds to 360000 exactly. The error does not grow with the count, since there is one rounding, not one per tick.

(b) The drift after 100 hours is $3.6 \times 10^6\, e$, so the part dropped must be $e < 2.78 \times 10^{-10}$. `ChoppedTenth` gives $e = 3.73 \times 10^{-10}$ for 29, 30 and 31 digits, a drift of 1.34 ms each. The remainder of $2^n$ divided by 10 runs through 2, 4, 8 and 6, so $e = (2^n \bmod 10)/(10 \times 2^n)$ falls unevenly. With 32 digits $e = 1.40 \times 10^{-10}$, and the drift is 0.50 ms.
:::

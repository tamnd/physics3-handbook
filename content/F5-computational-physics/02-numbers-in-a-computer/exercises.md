---
title: Exercises
---

## Integers and floats

::: exercise exr:flt-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) What does a program get when it adds 0.1 to a sum ten times, starting from 0? (b) How large is the error of a sum of a million numbers near 0.5 in `float64`, and which estimate of @sec:flt-roundoff gives it? (c) In which order should the terms of $\sum 1/k^2$ be added, and why?
:::

::: exercise exr:flt-clocks {level=1 kind=computation}
Many small computers count the milliseconds since they were switched on in a `uint32`. (a) After how many days does the count wrap? (b) A signed count of seconds since 1 January 1970 in 32 bits wraps on 19 January 2038. On what date would an unsigned count of 32 bits wrap? (c) A program stores a speed in centimetres per second in an `int16`. What is the largest speed it can hold? Can it hold the speed of sound in air, 343 m/s?
:::

::: exercise exr:flt-fields {level=1 kind=computation}
Find by hand the sign bit, the exponent field $e$ and the fraction in hexadecimal of three `float64` numbers: 1, $-0.75$ and $10^8$. Then check them with `Parts`. Why does each fraction end in a row of zeros?
:::

::: exercise exr:flt-third {level=2 kind=computation}
(a) Find the exponent field and the fraction of the `float64` nearest 1/3. Is it rounded up or down? (b) Show that the stored number is $\tfrac13 (1 - 2^{-54})$, and give its relative error as a multiple of $\epsilon_\mathrm{m}$. (c) In Go, with `x := 1.0 / 3`, the test `3*x == 1` is true. Find the exact product of 3 and the stored number, and use the rule of @sec:flt-floats to explain why the rounded product is 1.
:::

::: exercise exr:flt-physics-gaps {level=1 kind=computation}
(a) Find the gap between neighbouring `float64` numbers near each of three sizes. They are the radius of the Earth, $6.371 \times 10^{6}$ m; the astronomical unit, $1.496 \times 10^{11}$ m; and the age of the universe, $4.355 \times 10^{17}$ s. (b) Find the same gaps for `float32`. (c) A program stores the position of the Earth on its orbit in metres from the Sun. Can it use `float32` if the position must be right to 1 km?
:::

## Round-off

::: exercise exr:flt-kahan-toy {level=1 kind=computation}
A decimal computer keeps 4 significant digits and rounds to nearest. It adds 1000, 0.4, 0.4 and 0.4. (a) What does the plain sum give? (b) Follow the sum of Kahan step by step, with $y$, $t$, $c$ and $s$ after each term. What does it give? (c) Compare both with the exact sum rounded to 4 digits.
:::

::: exercise exr:flt-harmonic {level=2 kind=computation}
Change `Basel32` so that it adds $1/k$ instead of $1/k^2$, forward in `float32`. The exact partial sum is close to $\ln k + 0.5772$. (a) Between which powers of 2 does the sum lie near $k = 2 \times 10^{6}$? From which $k$ on is $1/k$ less than half the gap there? (b) Run the loop until the sum stops changing. At which $k$ does it stop, and at what value? Compare with $\ln k + 0.5772$. (c) Estimate where the same sum in `float64` would stop, and how long it would take to get there at $10^{9}$ additions a second.
:::

::: exercise exr:flt-walk-ratio {level=2 kind=derivation}
Take $n$ terms that all equal $\bar x > 0$, and take each gap as $\epsilon_\mathrm{m} \hat S_k$, the upper end of @eq:flt-gap. (a) Show that the bound of @eq:flt-sum-bound is close to $\epsilon_\mathrm{m} n^2 \bar x/4$ for large $n$. (b) Show that the estimate of @eq:flt-walk is close to $\epsilon_\mathrm{m} \bar x\, n^{3/2}/6$. (c) Find the ratio of the two. Why does it not depend on the size of the gaps? Compare it for $n = 10^6$ with the ratio of the bound to the estimate in @sec:flt-roundoff.
:::

## Cancellation and reduced units

::: exercise exr:flt-expm1 {level=2 kind=computation}
Planck's law and the thermal noise of a resistor both contain $e^x - 1$, with $x = h\nu/k_\mathrm{B}T$, and $x$ can be tiny. (a) Print `math.Exp(x) - 1` and `math.Expm1(x)` for $x = 10^{-5}$, $10^{-10}$ and $10^{-12}$, and find the relative error of each against $x + x^2/2 + x^3/6$. (b) Explain the errors of the first form with @eq:flt-diff, assuming that `math.Exp` is correctly rounded. (c) The noise power of a resistor per unit of bandwidth is $h\nu/(e^x - 1)$, which tends to $k_\mathrm{B}T$ for small $x$. Find $x$ at 300 K and 1 kHz, and bound the relative error of the noise power computed with `math.Exp`.
:::

::: exercise exr:flt-variance {level=2 kind=computation}
A counter reads the frequency of an oscillator three times: $1.7 \times 10^{9}$ Hz plus 0.1, 0.2 and 0.4 Hz. (a) Compute the variance in `float64` by the one-pass formula $s^2 = (\sum x_k^2 - (\sum x_k)^2/n)/(n - 1)$, adding in the order given. (b) Compute it again by the two-pass formula, which first finds the mean $\bar x$ and then adds $(x_k - \bar x)^2$. (c) Explain the result of (a) with the gap of `float64` near $\sum x_k^2$. (d) Show that the one-pass formula applied to $x_k - x_1$ gives the same variance as (b), and say why.
:::

::: exercise exr:flt-reduced-oscillator {level=1 kind=derivation}
A mass $m$ on a spring of stiffness $k$ with the damping coefficient $b$ obeys $m\ddot x + b\dot x + kx = 0$. (a) Measure time in units of $\sqrt{m/k}$ and length in units of the starting displacement $x_0$. Show that the equation becomes $\tilde x'' + 2\zeta \tilde x' + \tilde x = 0$, with $\zeta = b/(2\sqrt{mk})$, and that $\tilde x(0) = 1$. (b) How many parameters are left, if the mass starts at rest? (c) Find the unit of time and $\zeta$ for $m = 0.2$ kg, $k = 50$ N/m and $b = 0.3$ kg/s. How long, in seconds, is a run of 100 units of time?
:::

::: exercise exr:flt-argon-state {level=1 kind=computation}
Liquid argon boils at 87.3 K under one atmosphere, where its density is 1395.4 kg/m³. Take $\varepsilon/k_\mathrm{B} = 120$ K, $\sigma = 0.34$ nm and $m = 39.948$ u, with $1\ \mathrm{u} = 1.66053906660 \times 10^{-27}$ kg. (a) Give the reduced temperature $T^* = k_\mathrm{B}T/\varepsilon$. (b) Give the number density $n$ and the reduced density $\rho^* = n\sigma^3$. (c) What is the mean distance $n^{-1/3}$ between neighbouring atoms in units of $\sigma$? Compare it with the minimum of the potential, $2^{1/6}$.
:::

::: exercise exr:flt-clock-fix {level=2 kind=computation}
(a) Change `Clock` so that it returns `float64(n) * 0.1` as a fifth clock. Find the largest size of its error over all ticks of 100 hours, the tick where it occurs and the error at 100 hours. Explain the size from the gaps of `float64`. (b) The register of the Patriot chopped 1/10 after 23 binary digits. How many digits behind the point would it have needed to keep the drift below 1 ms after 100 hours? Use `ChoppedTenth`, and note that the part dropped does not fall at every added digit.
:::

---
title: Summary
---

- A computer holds every number in a fixed number of bits, so whole numbers can overflow and real numbers are rounded. On 25 February 1991 a Patriot battery at Dhahran had run for about 100 hours. Its clock counted tenths of a second and multiplied the count by 1/10 held in 24 bits. Chopping 1/10 drops $9.54 \times 10^{-8}$ s from each tenth, and the clock was 0.3433 s behind. The battery did not track the Scud that killed 28 soldiers. Each step was right to within one unit of the last digit of the register; the error mattered because it was repeated in one direction.
- A whole number in binary is a sum of powers of 2, and $n$ bits hold $2^n$ patterns. The signed types use two's complement, so an `int16` holds $-32768$ to 32767. In Go a signed count that passes the top wraps to the bottom with no error, as `Example_wrap` shows. A signed count of seconds since 1970 in 32 bits wraps on 19 January 2038. Converting a `float64` outside the range of an integer type gives a result that depends on the machine. On Ariane 501 the same conversion of the horizontal bias to a 16-bit integer was not protected. It raised an operand error that shut down both inertial reference systems, and the rocket broke up about 39 s after lift-off. `ToInt16` checks the range and `NaN` before it converts.
- A `float64` has a sign bit, an exponent field $e$ of 11 bits with the bias 1023 and a fraction $f$ of 52 bits. For $1 \le e \le 2046$ it is $(-1)^s (1 + f/2^{52})\, 2^{e - 1023}$, with 53 bits of precision. The nearest float to 0.1 has $e = 1019$ and the fraction $\mathtt{999999999999a}$, rounded up; it exceeds 1/10 by a quarter of $2^{-52}$ of its value. The machine epsilon is $\epsilon_\mathrm{m} = 2^{-52} = 2.220446 \times 10^{-16}$, the gap above 1. For a normal number the gap to the next float lies between $\tfrac12\epsilon_\mathrm{m}\lvert x \rvert$ and $\epsilon_\mathrm{m}\lvert x \rvert$, which gives about 16 decimal digits. Every whole number up to $2^{53}$ is exact. Each operation returns the float nearest the exact result, ties to even, so $\lvert \mathrm{fl}(x) - x \rvert \le \tfrac12\epsilon_\mathrm{m}\lvert x \rvert$ in the normal range from $2^{-1022}$ to $1.797693 \times 10^{308}$. Only fractions made of powers of 1/2 are exact. The sum 0.1 + 0.2 gives 0.30000000000000004, while the constant sum `0.1 + 0.2` is rounded once and gives 0.3. Below the normal range the subnormal numbers keep the gap at $2^{-1074}$; beyond it lie `±Inf` and `NaN`.
- One operation obeys $\mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta)$ with $\lvert \delta \rvert \le \tfrac12\epsilon_\mathrm{m}$, if the result is in the normal range. For 0.1 + 0.2 the rounding is a tie and $\delta = 0.417\,\epsilon_\mathrm{m}$. The error of a sum is the sum of the errors of its steps. Each is at most half the gap at the partial sum, so the bound grows like $n^2$ for terms of one sign. Add such terms from the smallest up. The sum of $1/k^2$ to $N = 10^6$ in `float32` stops changing at $k = 4097$ when added forward, and is off by $-2.077 \times 10^{-4}$. Backward it is off by $-8.15 \times 10^{-8}$. Kahan's compensated sum carries the lost part in a second variable, and its bound does not grow with $n$ while $n\epsilon_\mathrm{m} \ll 1$. For a million numbers between 0 and 1 the plain sum is off by $-1.148 \times 10^{-8}$ and Kahan's by $-1.743 \times 10^{-11}$, against a bound of $1.894 \times 10^{-5}$. Independent roundings with no side favoured add like a random walk, $1.247 \times 10^{-8}$ here, growing like $N^{3/2}$. Repeated operations on the same numbers, or terms smaller than half a gap, make round-off systematic, and then the bound is the honest estimate.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s$ | the sign bit of a float | @sec:flt-floats |
| $e$ | the biased exponent field of a float | @sec:flt-floats |
| $f$ | the fraction field of a float | @sec:flt-floats |
| $\epsilon_\mathrm{m}$ | the machine epsilon, the gap above 1 | @sec:flt-floats |
| $\operatorname{gap}(x)$ | the gap from $\lvert x \rvert$ to the next float above it | @sec:flt-floats |
| $\mathrm{fl}(x)$ | the float nearest the real number $x$ | @sec:flt-floats |
| $\delta$ | the relative error of one rounded operation | @sec:flt-roundoff |
| $\hat S_k$ | the partial sum held after $k$ terms | @sec:flt-roundoff |
| $S$ | the exact sum | @sec:flt-roundoff |
| $e_k$ | the rounding error of step $k$ of a sum | @sec:flt-roundoff |

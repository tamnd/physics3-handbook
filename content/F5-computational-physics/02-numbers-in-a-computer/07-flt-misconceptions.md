---
title: Misconceptions
---

Four wrong ideas about the numbers in a computer, each with the evidence against it.

::: misconception mis:flt-sixteen-digits (Double precision has 16 correct digits in any result)
A `float64` stores about 16 significant digits, and one operation keeps them to within half a gap (@sec:flt-roundoff). A result of many operations can keep far fewer. The small root of $x^2 - 10^8 x + 1$ by the formula of school is off by 25 percent. As written, $1 - \cos x$ has no correct digit at $x = 10^{-8}$ (@sec:flt-cancellation). The forward sum of $1/k^2$ in `float32` keeps four of its seven digits (@sec:flt-roundoff). The precision of the format bounds each step, not the result.
:::

::: misconception mis:flt-averages-away (Round-off is random, so it averages away)
Round-off adds up like a random walk only when the roundings are independent and favour no side (@sec:flt-roundoff). A sum of the same step breaks both conditions. The `float32` sum of 0.1 adds 1.5625 percent too much at each tick for 27 hours, and then 6.25 percent too little. After 100 hours it is 12975 s behind (@sec:flt-patriot-lab). The Patriot clock multiplied its count by the same chopped tenth, so the error of one tenth was counted $3.6 \times 10^6$ times with one sign. Then the bound, not the random walk, is the honest estimate.
:::

::: misconception mis:flt-good-difference (Subtracting two good numbers gives a good number)
The difference of two close numbers keeps their absolute errors but is much smaller than either, so its relative error is multiplied by $\kappa = (\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ (@sec:flt-cancellation). Two potentials of $6.26 \times 10^7$ J/kg, each good to 16 digits, give the gain for a lift of 1 µm to four digits only. For two floats within a factor of 2 of each other the subtraction itself is exact. It exposes the errors that the two numbers brought with them, unless a shared part of those errors cancels. The cure is a form with no such subtraction, such as $2\sin^2(x/2)$ for $1 - \cos x$.
:::

::: misconception mis:flt-integers-safe (Integers never go wrong)
Integers in a computer are exact, but only within their range. An `int16` holds $-32768$ to 32767, and in Go a signed count that passes the top wraps to the bottom with no error (@sec:flt-integers). A signed count of seconds since 1970 in 32 bits wraps on 19 January 2038. Converting a float outside the range of an integer type raised the operand error that led to the loss of Ariane 501. Reduced units keep numbers near 1 (@sec:flt-units), but a count of steps still needs a type large enough for the whole run.
:::

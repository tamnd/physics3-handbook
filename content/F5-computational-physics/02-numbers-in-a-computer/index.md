---
title: Numbers in a computer
---

::: figure fig:flt-opening {fig=f5-02-opening width=1}
The clock of the Patriot battery at Dhahran against the hours it had run without a restart [@gao1992]. (a) The error of the time. The dots are the table of the GAO report. The line counts the tenths of a second and multiplies the count by what chopping 1/10 after 23 binary digits drops. It meets every dot to the four decimals printed. (b) The shift of the range gate that the report gives for the same hours. Data from Israel showed a shift of 20 percent after 8 hours. At 50 percent, after about 20 hours, the system no longer tracked an incoming Scud. On 25 February 1991 the battery had run for about 100 hours.
:::

On 25 February 1991 a Scud missile struck an Army barracks at Dhahran, Saudi Arabia, and killed 28 American soldiers. The Patriot battery that guarded the area did not track it. A report of the US General Accounting Office found the cause a year later [@gao1992]. The battery had run without a restart for more than 100 hours. Its computer counted time in tenths of a second, as a whole number. To predict where a Scud would be, it converted the count to seconds and multiplied by 1/10. It held 1/10 in a register of 24 bits.

In binary, 1/10 has no end: $0.000110011001100\dots$, with the pattern 0011 repeated for ever. A register of 24 bits keeps a few digits and drops the rest. The part it drops is less than $10^{-7}$, but it is lost once for every tenth of a second. After 100 hours the clock was 0.34 s behind. A Scud flies at about 1700 m/s, so it moves more than half a kilometre in that time. So the computer looked for the target in the wrong part of the sky. @fig:flt-opening shows the error growing with the time the battery had run. A corrected program reached Dhahran on 26 February, one day too late.

The arithmetic of the Patriot was not careless. Every step was right to within one unit of the last digit of the register, and the error of one step was too small to notice. It mattered because it was repeated millions of times in the same direction. This chapter is about such errors. A computer stores whole numbers and real numbers in a fixed number of bits. Whole numbers can overflow. Real numbers are rounded at every step. We first look at how a `float64` stores a number and how far apart its neighbours are. We then follow the rounding through a sum of a million terms and find when it grows and when it averages away. The second half of the chapter takes up cancellation and reduced units, and returns to the clock of the Patriot in a lab.

## Goals

After this chapter you can:

- write a whole number in binary, give the range of `int16` and `int64`, and say what Go does when a count or a conversion leaves the range;
- read the fields of a `float64`, give the gap to its neighbour, the machine epsilon $\epsilon_\mathrm{m} = 2^{-52}$ and the range, and say which decimals are exact;
- bound the error of one operation and of a sum, order the terms of a sum, and use the compensated sum of Kahan;
- tell when round-off adds up like a random walk and when it adds up in one direction;
- find the digits lost when close numbers are subtracted, and rewrite a formula so that it loses none;
- choose reduced units for a model, and say what they fix and what they do not.

## Are you ready?

This chapter uses the rectangular distribution of a rounding error (@sec:ins-rectangular), the law of propagation for independent inputs (@sec:prp-law) and the powers of 2. Try the questions.

::: check chk:flt-ready
1. A display rounds a reading to the nearest 0.01 s. What is the standard uncertainty that the rounding adds? (@sec:ins-rectangular)
2. The errors $e_1, \dots, e_n$ are independent, each with mean zero and standard deviation $\sigma$. What is the standard deviation of their sum? (@sec:prp-law)
3. Write 13 and 0.375 in binary.
4. How many decimal digits does $2^{53}$ have?
:::

## Predict

Before you read on, write down your answers. (1) A program adds 0.1 to a sum ten times, starting from 0. Does it get exactly 1? (2) A sum of a million numbers near 0.5 is done in `float64`, each step rounded. Is its error nearer $10^{-16}$, $10^{-8}$ or $10^{-5}$? (3) Should you add the terms of $\sum 1/k^2$ from the largest down or from the smallest up? @sec:flt-floats and @sec:flt-roundoff give the answers, and @exr:flt-predict-check asks you to check yours.

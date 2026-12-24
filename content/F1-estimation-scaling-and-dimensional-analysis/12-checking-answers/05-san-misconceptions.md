---
title: Misconceptions
---

Six wrong ideas about checking answers are common.

::: misconception mis:san-units-enough (A formula that passes the unit check is right)
The unit check finds a term of the wrong dimension, but not a wrong number. The range $v^{2}\sin\theta\cos\theta/g$ has the right unit and is half the true range. A number in pound-force seconds read as newton seconds has the right dimension and is 4.45 times too small (@sec:san-units, @sec:san-limits).
:::

::: misconception mis:san-computer (The output of a computer needs no check)
A computer does what its program and its input say. The software of the Mars Climate Orbiter ran for months, and every step was right by itself. The error sat in a file between two programs, and its numbers looked reasonable (@sec:san-units).
:::

::: misconception mis:san-new-physics (A surprising result means new physics)
A large surprise is far more often an error than a discovery. The neutrinos of OPERA seemed faster than light by $2.5 \times 10^{-5}$, ten thousand times the bound from SN 1987A. The cause was a cable that was not properly connected (@sec:san-size).
:::

::: misconception mis:san-rounding (Rounding at each step does no harm)
Each rounding adds an error, and the errors add up over many steps. A difference of two close numbers can lose all its figures. The 60.7 ns of OPERA in @sec:san-size are 25 parts in a million of the time of light, so a time of light rounded to four figures would hide them. Keep two or three more figures than you need in the middle steps, and round only the result (@exr:san-rounding).
:::

::: misconception mis:san-one-case (A check of one special case is enough)
Each case tests only a part of a formula. The range $v^{2}\sin\theta/g$ passes the case $\theta = 0$ and fails the case $\theta = 90°$. Check every limit that you know, the symmetry and the sign (@sec:san-limits).
:::

::: misconception mis:san-two-methods (If two methods agree, both are right)
Two methods that share an input share its error. Two programs that read the same file of the Mars Climate Orbiter would agree on the wrong path. A check helps only when it does not share the step that may be wrong (@sec:san-units, @exr:san-two-methods).
:::

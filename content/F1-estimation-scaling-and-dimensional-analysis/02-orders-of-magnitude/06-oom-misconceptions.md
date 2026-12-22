---
title: Misconceptions
---

Six wrong ideas about powers of ten and log scales are common. Each one below comes with the evidence against it.

::: misconception mis:oom-exponent-is-order (The order of magnitude of a number is its exponent)
The exponent is one rule, but it puts $9 \times 10^{5}$ with $10^{5}$, a factor of 9 away, and not with $10^{6}$, a factor of 1.1 away. This book takes the power of ten nearest on a log scale, with the boundary at $\sqrt{10} = 3.16$ (@sec:oom-powers-of-ten). So the order of magnitude of $3 \times 10^{5}$ is $10^{5}$, and that of $5 \times 10^{5}$ is $10^{6}$. When you give an order of magnitude, say which rule you use.
:::

::: misconception mis:oom-log-exaggerates (A log scale makes small differences look large)
A log scale shows ratios. A difference of 10 between 1 and 11 is a factor of 11 and looks long. A difference of 10 between 1000 and 1010 is a factor of 1.01, too short to see (@sec:oom-log-scales, @fig:oom-linear-log). The log scale makes small ratios look small and large ratios look large. Read it as ratios, and it does not mislead.
:::

::: misconception mis:oom-log-zero (A log axis can start at zero)
The logarithm of zero does not exist: $\log_{10} x$ goes to minus infinity as $x$ goes to zero. A log axis starts at a power of ten, as $10^{-3}$ or $10^{-15}$, and it can go down as far as the data need (@sec:oom-log-scales). A value of zero or a negative value cannot go on a log axis at all.
:::

::: misconception mis:oom-planck-smallest (The Planck length is the smallest length that exists)
The Planck length is the length that $G$, $c$ and $\hbar$ give together (@sec:oom-natural-scales, @eq:oom-planck-units). It marks where we expect the quantum effects of gravity to be large, and where the theories that we have stop. No experiment has come near it, and no tested theory says that space has a smallest length there.
:::

::: misconception mis:oom-prefix-new-quantity (A quantity with a prefix is a different quantity)
A prefix is a power of ten that the unit carries: 3 km and 3000 m are the same length (@sec:oom-powers-of-ten). A prefix does not change the kind of quantity, and it does not change its value. Before you combine quantities in a formula, write each in the base units, and the prefixes become powers of ten.
:::

::: misconception mis:oom-factor-ten-small (A factor of 10 is a small error)
In an estimate of a factor of a few, a factor of 10 is a wrong rung of the ladder. It is the step from a car to a train, or from a month to almost a year. In @lab:oom-pinhole-sun, an error of 10 in the reading of $d$ would put the Sun on the rung of $10^{10}$ m, with a volume a thousand times too large. An estimate that is off by 10 is wrong, and the ladders of @sec:oom-ladders help you find such an error.
:::

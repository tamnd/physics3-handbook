---
title: Notes
---

## History

::: note {for=history}
Before 1985 each maker of computers had its own format for floating-point numbers and its own way of rounding. A program could give different answers on two machines, and some machines could even find $x \ne y$ while $x - y$ came out as 0. William Kahan led the work of an IEEE committee that agreed on one standard, IEEE 754, adopted in 1985 [@goldberg1991]. It fixed the formats, asked that each operation return the float nearest the exact result, and defined the subnormal numbers, the infinities and `NaN`. Kahan received the Turing Award in 1989 for this work. The standard was revised in 2008 and in 2019, when it added operations but kept the binary64 format of this chapter [@ieee2019].
:::

::: note {for=history}
The General Accounting Office, the audit office of the US Congress, reported on the failure at Dhahran on 4 February 1992 [@gao1992]. Its table of the drift of the clock is the source of @fig:flt-opening. The report found that data sent by Israel had already shown the range gate shifting after long runs, by 20 percent after 8 hours. Corrected software reached Dhahran on 26 February 1991, the day after the attack. The report printed the drift for runs of 1 to 100 hours, and Appendix II gives the range gate for each.
:::

::: note {for=history}
The board of inquiry into Ariane 501 was chaired by the mathematician Jacques-Louis Lions and reported on 19 July 1996 [@lions1996]. It found that the software of the inertial reference systems had been reused from Ariane 4 without a test against the path of Ariane 5. It recommended that such tests use realistic flight data and that no function run after lift-off without a need for it. The board noted the common view that software is correct until it is shown to be at fault. It asked for the opposite view: software should be taken as faulty until accepted methods show that it is correct.
:::

## Where it goes

Chapter 3 finds the minimum of the Lennard-Jones pair at $2^{1/6}\sigma$, in the reduced units of @sec:flt-units. Chapters 13 and 14 set up their models in reduced units, and Chapter 14 simulates the argon of @sec:flt-units with the same $\varepsilon$ and $\sigma$. Chapter 3 stops a search for a root when the interval reaches the gap between floats. Chapter 4 finds the step of a numerical derivative by balancing the error of the method against round-off. Chapter 6 meets the same floor in the step of an integrator. Chapter 12 uses the generator SplitMix64 of @sec:flt-roundoff and draws random numbers with it. The model of rounding and the error of a sum are treated as mathematics in math3:C1.

## Other books

Goldberg [@goldberg1991] is the classic survey of floating-point arithmetic for programmers; it is free to read and derives the main facts about rounding. Higham [@higham2002] is the reference on the errors of numerical methods. His Chapter 2 covers the model of @eq:flt-model, and his Chapter 4 covers sums, including the method of Kahan. Newman [@newman2013] gives a short and practical treatment in his Chapter 4. Press and his coauthors [@press2007] state the limits of floating point in their first chapter.

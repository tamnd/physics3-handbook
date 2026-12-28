---
title: Misconceptions
---

A budget is a table, and a table looks finished even when it is wrong. Here are six wrong ideas about budgets from lab reports, each with the evidence against it.

::: misconception mis:bdg-add (The uncertainties add)
For independent inputs the squares add, not the uncertainties (@eq:bdg-rss, @sec:bdg-combining). The plain sum of the six contributions of @ex:bdg-g-steps is 0.090 m/s², against $u_\mathrm{c} = \qty{0.071}{m/s^2}$. Plain sums overstate $u_\mathrm{c}$, by $\sqrt{N}$ for $N$ equal terms. They have one proper use: an error shared in full by two inputs adds linearly, and Chapter 7 shows how to treat it.
:::

::: misconception mis:bdg-largest-u (The input with the largest uncertainty dominates)
The standard uncertainties of the inputs have different units, so comparing them directly means nothing. The amplitude of the pendulum has the largest relative uncertainty of its six inputs, 4.8 percent, and one of the smallest contributions, 0.0017 m/s² (@sec:bdg-dominant). Rank the contributions $u_i(y)$, in the unit of the output.
:::

::: misconception mis:bdg-leave-out (A source that you cannot evaluate can be left out)
Leaving a source out gives it the value zero with no uncertainty, which is the most confident claim of all. A source that you cannot evaluate needs a bound from a judgement, or a change of method that removes it or makes it measurable (@sec:bdg-sources). The centre of mass of the phone could not be measured from the outside, and the guess of $\pm 10$ mm gave the dominant term. A pencil then measured it.
:::

::: misconception mis:bdg-many-lines (A budget is complete when it has many lines)
A budget is complete when it holds every source that could matter. Twenty lines on the tape and the clock, and none on the centre of mass, miss the term that holds 98 percent of the variance in @ex:bdg-g-steps. A cause-and-effect diagram helps to find what is missing (@sec:bdg-sources). A list of the sources considered and found small is part of a complete budget too.
:::

::: misconception mis:bdg-improve-any (Improving any input helps as much as any other)
Halving the dominant contribution after the pencil lowers $u_\mathrm{c}$ by 30 percent. Halving the third largest lowers it by 4 percent, and halving the period would gain 0.2 percent (@ex:bdg-improve). Improve the input with the largest contribution, and stop when the floor of the others is reached (@sec:bdg-dominant).
:::

::: misconception mis:bdg-drop-correction (A small correction can be dropped with its uncertainty)
A correction has a value and an uncertainty, and they are judged apart. The value goes into the result whenever it is known, even when it is small (@sec:ins-calibration). Its uncertainty stays in the budget, unless it is shown to be below about a tenth of $u_\mathrm{c}$. The factor for the air changes $g$ by only 0.06 percent, a third of $u_\mathrm{c}$. Dropped, it would bias $g$ by 0.0059 m/s² and remove a term of 0.0030 m/s² from the budget.
:::

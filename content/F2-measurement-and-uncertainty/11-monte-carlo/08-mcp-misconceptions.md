---
title: Misconceptions
---

A simulation prints its results to as many digits as you ask, and that invites trust. Six wrong ideas about Monte Carlo propagation turn up in lab reports and in software manuals. Each comes here with the evidence that settles it, and together they answer the Predict.

::: misconception mis:mcp-exact (A Monte Carlo result is exact)
A Monte Carlo result comes from a finite sample, so it scatters from run to run. The first 100 trials of the tower give $u(\tilde{y}) = \qty{5.59}{m}$ and the first $10^4$ give 6.03 m (@sec:mcp-method). Even $10^6$ trials leave the upper end of the speed of the ball uncertain by about 0.06 m/s over six seeds. The result is also no better than its inputs. It follows the model and the distributions you assign, and it cannot correct either. State $M$ with the result, and give no more digits than the numerical tolerance allows.
:::

::: misconception mis:mcp-more-trials (More trials make the uncertainty of the measurand smaller)
More trials make the numerical scatter of the results smaller, not the uncertainty they describe. This answers the second question of the Predict. The first $10^4$ trials of the tower give $u(\tilde{y}) = \qty{6.027}{m}$ and all $10^6$ give 6.028 m (@sec:mcp-method). What shrinks is the scatter of $\tilde{y}$ from run to run, from 0.06 m to 0.006 m. The standard deviation of the outputs measures the spread of the heights that the inputs allow. Only better inputs can narrow it: a better tape, a steadier phone, or a smaller angle.
:::

::: misconception mis:mcp-no-judgement (The Monte Carlo method needs no judgement about the inputs)
Every input needs a distribution, and that choice is a judgement, as for a Type B evaluation. It can change the result. For the two resistors, rectangles give a triangle with the interval $\pm 1.552$ Ω. Normal inputs with the same $u$ would give a bell and $\pm 1.600$ Ω (@sec:mcp-idea). For the ball of @sec:mcp-nonlinear, a normal time can come near zero, which no real gate can give. Those trials decide the mean of the speed. The method propagates judgements faithfully, so state them.
:::

::: misconception mis:mcp-wider (A Monte Carlo interval is always wider than the law's)
The simulated interval can be wider, shorter or shifted. This answers the third question of the Predict. For the two resistors it is $\pm 1.552$ Ω against the law's $\pm 1.600$ Ω. For the tower at 80 degrees it is 0.83 m longer and about 2 m higher (@sec:mcp-nonlinear). For the ball its upper end lies 5 m/s higher. The law assumes a normal output. So its interval is too wide where the output is flatter than a bell, and too narrow where it has a long tail.
:::

::: misconception mis:mcp-any-generator (Any random number generator will do)
A poor generator puts a pattern into the draws, and the pattern passes into the result. The rule $x_{n+1} = (5x_n + 1) \bmod 256$ gives all 256 values before it repeats. Yet its pairs $(x_n, x_{n+1})$ lie on only 5 lines, as @exr:mcp-lcg shows. RANDU, $x_{n+1} = 65539\,x_n \bmod 2^{31}$, was a common library generator in the 1960s. Since $65539 = 2^{16} + 3$, it obeys $x_{n+2} = 6x_{n+1} - 9x_n \bmod 2^{31}$, and all its triples lie on 15 planes. Marsaglia showed that every generator of this type puts its tuples on planes [@marsaglia1968]. Use a tested generator such as MT19937 (@sec:mcp-method), and a new seed for each repeat.
:::

::: misconception mis:mcp-law-analytic (When the two disagree, the law is right because it is a formula)
The law of propagation is a formula for an approximation, the tangent plane of the model. The simulation is an approximation too, but one whose error shrinks as $M$ grows. For the ratio of intensities of @sec:mcp-coverage, the law's interval reaches below zero, to $-0.354$. No ratio can lie there, and every simulated ratio is positive. When the two disagree, check the program first, then trust the simulation and find out which condition of the law failed.
:::

---
title: Reading the chi-square
---

A fit gives $\chi^2 = 18$ with 8 degrees of freedom. The expected value is 8 and the spread is 4, so the value lies 2.5 spreads above the mean. Is the fit wrong, or was the experiment unlucky? Probability gives the answer, and the answer is never a plain yes or no.

## The probability of a larger chi-square

Imagine many repeats of the experiment, each with a right model and right uncertainties. The fraction of them that would give a chi-square at least as large as yours is
$$ P(\chi^2 \ge \chi^2_\mathrm{obs}) = \int_{\chi^2_\mathrm{obs}}^{\infty} \varphi_\nu(t)\,\mathrm{d}t , $$ {#eq:gof-tail}
where $\varphi_\nu$ is the chi-square density with $\nu$ degrees of freedom. It is the area of the tail beyond the observed value (@fig:gof-tail). A spreadsheet gives it as `CHISQ.DIST.RT`, and math3:P2, Chapter 6, treats such tail probabilities as tests.

::: figure fig:gof-tail {fig=f2-10-tail width=0.9 interactive=gof-tail-area}
The chi-square density for $\nu = 8$, against $\chi^2$ from 0 to 30. The dark shaded tail beyond $\chi^2 = 18$ has the area 0.021. The light shaded area below $\chi^2 = 1.6$ is 0.009. Dashed lines mark the 2.5th and 97.5th percentiles, 2.18 and 17.53. In the moving version, the reader drags the observed value and sets $\nu$, and the two areas update.
:::

::: example ex:gof-tail-18 (A chi-square of 18 with 8 degrees of freedom)
A line through ten points gives $\chi^2 = 18.0$. How often would a right model with right uncertainties give as much or more?

*Estimate.* The mean is 8 and the spread $\sqrt{16} = 4$. The value lies 2.5 spreads above the mean, and the long right tail makes such values a little more common than for a Gaussian. Expect about 2 percent.

*Solve.* With $\nu = 10 - 2 = 8$, @eq:gof-tail gives $P(\chi^2 \ge 18) = 0.021$.

*Check.* The 97.5th percentile for $\nu = 8$ is 17.53, slightly below 18, so the tail beyond 18 must be a little less than 0.025. It is.

*Meaning.* About one right fit in 47 does this badly. That is rare enough to look for a cause, but not rare enough to be sure that one exists. Look at the residual plot: a pattern there would name the cause, and plain scatter would suggest bad luck or uncertainties a little too small.
:::

No fixed line divides a good fit from a bad one. Many people flag a fit when the probability falls below 0.05 or 0.01. But a probability of 0.03 means that 3 percent of right fits do as badly, and a laboratory that fits hundreds of lines will meet them. Report the value, and let the reader judge.

## Too large

A chi-square far above $\nu$ has two kinds of cause. Either the model is wrong, or the uncertainties are too small. The data cannot tell which from $\chi^2$ by itself. The residual plot can, often. A wrong model leaves a shape in the residuals, such as the arch of the rubber cord. Uncertainties that are too small leave plain scatter, only too wide.

@fig:gof-wrong-u shows the second cause. The spring of @fig:gof-opening has $\chi^2 = 11.6$ for 8 degrees of freedom when each length has its right $u$ of 1.0 mm. Suppose the student had stated $u = \qty{0.5}{mm}$, the half-width of the smallest scale division. Every term grows by a factor of 4, and $\chi^2 = 46.3$. The probability of so large a value is $2 \times 10^{-7}$, yet nothing is wrong with Hooke's law.

::: figure fig:gof-wrong-u {fig=f2-10-wrong-u width=1}
The simulated spring of @fig:gof-opening with three choices of the stated $u$, as residuals against the load $m$ in mm. Each panel draws the same ten residuals with bars of $\pm u$. (a) $u = \qty{0.5}{mm}$, too small: nine of the ten bars miss the zero line, and $\chi^2 = 46.3$ for $\nu = 8$. (b) $u = \qty{1.0}{mm}$, the true scatter: four bars cross zero and the other six end less than 0.6 of a bar short of it, and $\chi^2 = 11.6$. (c) $u = \qty{2.5}{mm}$, too large: every bar crosses zero with room to spare, and $\chi^2 = 1.85$.
:::

## Too small

A chi-square far below $\nu$ is also a warning. The probability of a value at least as small is the area of the left tail, $P(\chi^2 \le \chi^2_\mathrm{obs})$. A small value has three common causes. The stated uncertainties may be too large, perhaps because a range or a limit of error went in as $u$. The points may be correlated, so that they scatter less about the fit than independent points would. Or the data may have been chosen, smoothed or copied.

::: example ex:gof-small (A reduced chi-square of 0.2 with ten points)
A classmate fits a line to ten points and reports $\chi^2/\nu = 0.2$ as an excellent fit. What does it suggest?

*Estimate.* With $\nu = 8$, the band of @fig:gof-reduced-band runs from 0.27 to 2.19. The value 0.2 lies below it.

*Solve.* The chi-square is $0.2 \times 8 = 1.6$. The probability of a value this small or smaller is $P(\chi^2 \le 1.6) = 0.009$ for $\nu = 8$ (@fig:gof-tail, light area).

*Check.* Uncertainties that are too large by a factor $k$ divide $\chi^2$ by $k^2$. To bring $\chi^2/\nu$ from 0.2 to 1 takes $k = 1/\sqrt{0.2} = 2.2$.

*Meaning.* The fit is not excellent. It is suspicious: only about one right fit in 110 scatters so little. The most likely cause is that each stated $u$ is about twice too large. Then the uncertainties of $A$ and $B$ are also twice too large. Ask how each $u(y_i)$ was found before you shrink it, because a correlation between the points is the other common cause.
:::

## What the chi-square cannot tell

A good chi-square is not evidence that the model is right. A wrong model can hide inside uncertainties that are too large, as the spring of @fig:gof-wrong-u, panel (c), would hide a small bend. A chi-square also cannot see an error that all points share. A tape that reads 1 percent long scales every length, the line stays straight, and $\chi^2$ barely changes. Such systematic effects belong in the budget of Chapter 5, not in the fit. Finally, $\chi^2$ is one number for all the points. It cannot say which point or which region is wrong, and that is the work of the residual plot.

::: check chk:gof-reading
1. A fit gives $\chi^2 = 2.0$ with $\nu = 12$. Is that too large, too small or ordinary? Name one possible cause.
2. Name the two kinds of cause of a chi-square that is too large, and say how the residual plot can tell them apart.
3. Why can a fit with a perfect chi-square still give a wrong slope?
:::

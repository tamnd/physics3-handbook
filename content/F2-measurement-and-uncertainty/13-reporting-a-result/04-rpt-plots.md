---
title: Plots and error bars
---

A plot shows a result faster than a table, and it can mislead faster too. The commonest fault is a bar that nobody explains. Is it the scatter of the readings, the uncertainty of a mean, or a 95 percent interval? Each choice gives a different picture of the same data.

## Say what the bars are

@fig:rpt-bars draws the three means of the drops of Chapter 12 three times, with three kinds of bars. The standard deviation $s$ of ten drops is about 2 ms. The standard uncertainty of their mean, $s/\sqrt{10}$, is about 0.6 ms, a third as long. The expanded uncertainty with $t_{95}(9) = 2.262$ lies in between, near 1.4 ms. A reader who takes one kind for another misjudges the result by a factor of up to 3.2. So the caption, or a legend, must say what the bars are, with their coverage factor if they are expanded. Bars of one standard uncertainty are the common choice in physics, and the plots of this book use them unless the caption says otherwise.

::: figure fig:rpt-bars {fig=f2-13-bars width=1}
The mean time of fall read by the phone in Part B of @sec:sys-amplitude-lab, from simulated readings. The means are 447.1, 451.2 and 454.3 ms at the phone heights 0, 0.5 and 1 m. Each mean is drawn three times side by side with a different bar. On the left, $\pm s$ of the ten drops, about 2 ms. In the middle, $\pm u$ of the mean, $s/\sqrt{10}$, about 0.6 ms. On the right, $\pm U$ with $k = t_{95}(9) = 2.262$, about 1.4 ms.
:::

## Overlap is not a test

Readers often judge two results by whether their bars overlap. The test of compatibility in @sec:cmb-two-results uses $\zeta$ instead, and the two disagree. Take two independent results with the same $u$ and a gap $\Delta$ between them, so that $\zeta = \Delta/(\sqrt{2}\,u)$. Bars of $\pm u$ stop touching when $\Delta > 2u$, that is at $\zeta = \sqrt{2} = 1.41$. The test of @eq:cmb-compatible allows $\lvert \zeta \rvert$ up to 2. So bars of one standard uncertainty can miss each other while the results are compatible. Bars of $\pm 2u$ touch until $\Delta = 4u$, at $\zeta = 2.83$. So 95 percent bars can overlap while the results fail the test. @fig:rpt-overlap shows both cases.

::: figure fig:rpt-overlap {fig=f2-13-overlap width=1}
Two results with the same standard uncertainty $u$, as dots with bars on a line marked in units of $u$. (a) The results lie $2.4u$ apart with bars of $\pm u$. The bars do not touch, yet $\zeta = 1.70$, and the results are compatible. (b) The results lie $3.4u$ apart with bars of $\pm 2u$. The bars overlap, yet $\zeta = 2.40$, and the results fail the test.
:::

Bars cannot show a covariance either. Two results that share an input have a difference with a smaller uncertainty than their bars suggest (@eq:cmb-u-difference). For them, overlap says even less. So compute $\zeta$, with the covariance when there is one, and treat the bars as a picture, not a test.

## Bars in both directions

When the quantity on the horizontal axis has an uncertainty too, draw a horizontal bar as well. A fit then needs the effective variance of @eq:lsq-effective-variance, which turns the horizontal bar into a vertical one through the slope. Leaving the horizontal bars off the plot hides an input from the reader, even when the fit has used it.

## A line and its band

A fitted line in a report shows four things: the points with their bars, the line, its band, and the residuals. The band of $\pm u(y_0)$ from @eq:lsq-band says how well the line itself is known at each $x_0$. The residuals, in units of the $u$ of each point, show at a glance whether the line fits (@sec:gof-residual-patterns). @fig:rpt-plot does this for the drops of Chapter 12. The band is narrowest at a phone height of 0.542 m, with $u = 0.365$ ms. That is close to the height $H/2$ at which the lab read the time of fall. The three residuals are $-0.31$, 0.52 and $-0.27$ in units of $u$, with $\chi^2 = 0.44$ for one degree of freedom.

::: figure fig:rpt-plot {fig=f2-13-plot width=1}
The line of Part B of @sec:sys-amplitude-lab drawn as a report should draw it, from simulated readings. (a) The mean time of fall against the phone height: three dots with bars of $\pm u$ and the fitted line. A shaded band about the line shows the $\pm u$ of the line and is narrowest near 0.54 m. (b) The normalized residuals $z_i$, in units of $u$, three dots at $-0.31$, 0.52 and $-0.27$, with dashed lines at $\pm 1$.
:::

A few more rules make a plot honest. Label each axis with its quantity and unit. Say in the caption whether the readings are measured or simulated. Mark the points that a fit leaves out, and say why. When an axis does not start at zero, make that plain from its numbers.

::: check chk:rpt-plots
1. A plot shows the means of ten readings with bars of $\pm s$ of the readings. By what factor must the bars shrink to show the standard uncertainty of each mean?
2. Two independent results with $u = 0.3$ each lie 0.7 apart, so their bars of $\pm u$ miss each other. Find $\zeta$. Are the results compatible?
3. Can two independent results whose bars of $\pm u$ overlap fail the test of @eq:cmb-compatible?
:::

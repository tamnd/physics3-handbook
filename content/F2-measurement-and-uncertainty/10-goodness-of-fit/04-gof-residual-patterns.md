---
title: Patterns in the residuals
---

The chi-square says how much the points miss the fit, but not where or how. For that you plot the normalized residuals $z_i$ against $x$, as in @sec:lsq-residuals. This **residual plot** is the second half of every test of a fit. A right fit leaves a band of noise about zero, with about two points in three inside $\pm 1$ and few beyond $\pm 2$. Each way of going wrong leaves its own mark on that band.

## Four patterns

@fig:gof-patterns shows four simulated sets of twenty points, each fitted with a line with the stated $u = 1$, and each hiding one flaw.

::: figure fig:gof-patterns {fig=f2-10-patterns width=1}
Four residual plots of simulated line fits, each with twenty points and the stated $u = 1$, as normalized residuals $z_i$ against $x$ from 0.5 to 10. A grey band runs from $-1$ to $+1$. (a) A curve: the true law bends, and the residuals form an arch, low at both ends and high in the middle; $\chi^2 = 61.6$ for $\nu = 18$. (b) A funnel: the true scatter grows with $x$, and the residuals spread from within $\pm 0.6$ for $x$ up to 3.5 to beyond $\pm 2$ at the right; $\chi^2 = 42.0$. (c) A step: the points beyond $x = 6$ lie 4 units higher, and the residuals jump at $x = 6$; $\chi^2 = 25.8$. (d) A lone point: one reading at $x = 7.0$ lies 5.2 units above the line, and the others scatter normally; $\chi^2 = 45.3$.
:::

*A curve* (panel a) means a wrong model. The points follow a law that bends, and the line cuts through the bend. The signs of the residuals come in long runs: minus, then plus, then minus. Try a curve that the physics suggests, as @sec:gof-model-choice does, or a new choice of axes, as in @sec:lsq-linear-laws.

*A funnel* (panel b) means that the uncertainties are wrong in a way that depends on $x$. The scatter grows while the stated $u$ stays the same, so the weights are wrong too: they give the noisy points too much say. Find how $u(y_i)$ changes with $x$, often from repeated readings at a few values, and fit again with the new weights.

*A step* (panel c) means that something changed during the run. A meter switched its range, a clamp slipped, or a new student took over. Would the chi-square catch it? Here $\chi^2 = 25.8$ with $\nu = 18$ has the probability 0.10, so the chi-square by itself would pass the fit. The plot shows the jump at once. Plot the residuals against the order of the readings too, since a change in time may not line up with $x$.

*A lone point* (panel d) means one reading that does not belong to the others, or a rare large error. A misread digit or a wrong unit can do it. Without it, $\chi^2$ falls from 45.3 to 15.9 for $\nu = 17$, but that fall does not entitle you to drop it. As in @sec:cmb-consistency, drop a point only for a cause that you can name without its value, such as a note in the logbook. Otherwise report the fit with it and without it.

## A run of signs

A curve shows up as long runs, stretches of residuals with one sign. If the fit is right, the signs are like the tosses of a coin, and the runs are short. How many runs should you expect? With $n_+$ positive and $n_-$ negative residuals in random order, the expected number of runs is
$$ \langle R \rangle = 1 + \frac{2 n_+ n_-}{n_+ + n_-} . $$ {#eq:gof-runs}
Far fewer runs than this hint at a curve or a drift, and far more at a pattern that alternates, such as a periodic error.

::: figure fig:gof-runs {fig=f2-10-runs width=1}
The signs of the residuals of the two simulated sets of @fig:gof-opening, as a row of ten plus and minus marks against the load. (a) The spring: $- + + + - - + + + -$, 5 runs, with 6 plus and 4 minus signs; the ninth residual is $+0.003$, so close to zero that its mark is drawn small. (b) The rubber cord: $- + + + + + + + - -$, 3 runs, with 7 plus and 3 minus signs. Each run is outlined by a box.
:::

The rubber cord has 3 runs of signs (@fig:gof-runs), with 7 plus and 3 minus signs. The expected number is $1 + 2 \times 7 \times 3/10 = 5.2$. The probability of 3 runs or fewer, counted over all orders of the ten signs, is 0.083. So the run test by itself would not condemn the cord, but its chi-square of 50.2 does. The run test is weak for ten points, but it grows strong for many: @sec:gof-pontius meets 5 runs where 20 are expected. It also uses only the signs, so it works even when the $u(y_i)$ are unknown.

::: check chk:gof-residual-patterns
1. The residuals of a fit spread wider as $x$ grows. What is wrong, and what would you do?
2. Ten residuals have the signs $+ + - - + + - - + +$. Count the runs, and compare with @eq:gof-runs.
3. A fit has an ordinary chi-square, but the residuals jump halfway along. Should you trust the fit?
:::

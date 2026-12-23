---
title: Misconceptions
---

A program prints $\chi^2$ next to every fit, so the mistakes come from how that number is read. Six wrong ideas turn up in lab reports. Each comes here with the evidence that settles it, and together they answer the Predict.

::: misconception mis:gof-reduced-one (A reduced chi-square near 1 shows that the model is right)
The chi-square tests the model and the stated $u$ together, so a wrong model can pass with $u$ that are too large. Give each reading of the rubber cord $u = \qty{2.5}{mm}$ instead of 1.0 mm, and its line has $\chi^2 = 8.03$ for $\nu = 8$, a reduced chi-square of 1.00. Yet the cord bends, and its residuals still show 3 runs (@sec:gof-residual-patterns). A step in the data can pass as well: the step of @fig:gof-patterns gives $\chi^2 = 25.8$ for $\nu = 18$, with a probability of 0.10 of a larger value. A reduced chi-square near 1 says only that the model and the $u$ do not contradict each other.
:::

::: misconception mis:gof-small-good (A small chi-square is always good news)
A chi-square far below $\nu$ is as rare as one far above it, and it has causes of its own. This answers the second question of the Predict. A reduced chi-square of 0.2 with $\nu = 8$, $\chi^2 = 1.6$, has a probability of only 0.009 of being so small (@ex:gof-small in @sec:gof-reading). The usual cause is $u$ about $1/\sqrt{0.2} = 2.2$ times too large, which makes every result's uncertainty too large and every test of compatibility too lenient. Other causes are readings that are not independent, or readings that were adjusted toward the line. Find which before you report the fit.
:::

::: misconception mis:gof-plot-optional (A fit that passes the chi-square needs no residual plot)
The chi-square adds the squares and so forgets their order, and a pattern can hide in a fit that passes. The step of @fig:gof-patterns in @sec:gof-residual-patterns passes with a probability of 0.10, and its residuals show 8 runs where about 11 are expected. A drift in time hides even better: the residuals of @exr:gof-patterns (d) look random against $x$, with 10 runs where 11 are expected. Plotted against the order of reading, the same residuals form only 2 runs. The chi-square asks whether the misfit is large, and the plot asks what shape it has. Use both.
:::

::: misconception mis:gof-more-terms (A model with more parameters is a better model)
Every added parameter lowers $\chi^2$, because the fit has one more way to follow the noise. This answers the third question of the Predict. For the spring, the quadratic lowers $\chi^2$ from 11.59 to 11.35, by $\Delta\chi^2 = 0.24$, and its term $C = -8 \pm 17$ mm/kg² is zero within its uncertainty (@sec:gof-model-choice). A polynomial of degree $n - 1$ passes through all $n$ points with $\chi^2 = 0$ and $\nu = 0$, and so can never be tested. Keep a term only when $\Delta\chi^2$ is larger than about 4, and when the physics gives a reason for it.
:::

::: misconception mis:gof-high-r (A correlation coefficient near 1 shows a good fit)
The coefficient $r$ compares the scatter of the points about the best line with the spread of the $y_i$. It never meets the uncertainties, so it cannot test a fit. The load cell of @sec:gof-pontius has $r = 0.999994$, closer to 1 than any lab line, yet its line has $\chi^2 = 3885$ for $\nu = 38$. The residuals form an arch up to 20 times $s_\mathrm{pe}$, and the quadratic is needed. Chapter 9 met the same trap in the pendulum, with $r = 0.9948$ (@mis:lsq-high-r). Judge a fit by its $\chi^2$ and its residual plot.
:::

::: misconception mis:gof-drop-point (A point far from the line should be dropped)
A point far from the line may be the most informative reading of the set, or a mistake; the fit by itself cannot tell which. The lone point of @fig:gof-patterns lies 5.2 of its $u$ above the line. Dropping it lowers $\chi^2$ from 45.3 for $\nu = 18$ to 15.9 for $\nu = 17$, and moves the slope from 0.803 to 0.744, by 0.76 of its $u$ (@sec:gof-residual-patterns). Drop a point only with a reason that does not come from the fit, such as a note in the lab book. Then report both fits and the reason. Without such a reason, measure that point again.
:::

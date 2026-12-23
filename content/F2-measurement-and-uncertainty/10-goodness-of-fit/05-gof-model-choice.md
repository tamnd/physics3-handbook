---
title: A line or a curve
---

The rubber cord failed the line. The obvious repair is a curve, and the simplest curve is a quadratic, $y = A + Bx + Cx^2$. It has one more parameter, so it can only fit better. That is exactly the danger: a better fit is not yet a better model.

## The change of the chi-square

A fit with an extra parameter can always reproduce the old fit, by setting the new parameter to zero. So its minimum of $\chi^2$ is never higher. With $n$ parameters for $n$ points, the curve passes through every point and $\chi^2 = 0$. A falling chi-square therefore shows nothing by itself. The question is whether it falls by more than chance would make it fall.

Suppose the simpler model is right. Then the drop $\Delta\chi^2$ that one extra parameter brings follows the chi-square distribution with one degree of freedom. Its mean is 1, and it exceeds 3.84 in only 5 percent of cases. For one added parameter, with $u(C)$ from the stated $u(y_i)$, $\Delta\chi^2$ equals $(C/u(C))^2$, the square of the new parameter in units of its own uncertainty. So the test asks whether $C$ is compatible with zero. With $\Delta\nu$ added parameters, compare $\Delta\chi^2$ with the chi-square distribution of $\Delta\nu$ degrees of freedom.

::: figure fig:gof-line-quad {fig=f2-10-line-quad width=1 interactive=gof-wrong-model}
The simulated rubber cord of @fig:gof-opening fitted with a line and with a quadratic. (a) The lengths minus the line $\qty{200.0}{mm} + (\qty{401.7}{mm/kg})\,m$, in mm, against the load $m$, with bars of $\pm 1$ mm. The quadratic is drawn as a curve through them; the line is the zero level. (b) The normalized residuals of the line: an arch, with $\chi^2 = 50.2$ for $\nu = 8$. (c) The normalized residuals of the quadratic: scatter within $\pm 2$, with $\chi^2 = 11.3$ for $\nu = 7$. In the moving version, a slider adds a bend to the true law, from none to twice that of the cord, and the residuals and the chi-square of the line follow.
:::

For the cord, the line gives $\chi^2 = 50.2$ with $\nu = 8$, and the quadratic gives 11.3 with $\nu = 7$ (@fig:gof-line-quad). So $\Delta\chi^2 = 38.8$ for one parameter. The quadratic term is $C = \qty{-108}{mm/kg^2}$ with $u(C) = \qty{17}{mm/kg^2}$, 6.2 of its $u$ from zero. Chance does not do that.

The spring tells the other story. Its quadratic lowers $\chi^2$ from 11.59 to 11.35, so $\Delta\chi^2 = 0.24$. Its $C = \qty{-8}{mm/kg^2}$ with $u(C) = \qty{17}{mm/kg^2}$ is compatible with zero. The extra parameter fits only the noise, and Hooke's law stands.

## Physics first

The change of the chi-square is evidence, but the physics chooses the candidates. A steel spring within its elastic range is expected to obey Hooke's law, and the data agree. A rubber cord is not expected to, so a test that finds a bend is no surprise. When the data call for a term that physics cannot explain, look for an error in the experiment before you publish a new law.

Three habits follow. Add one term at a time, and only a term that the physics suggests. Stop when $\Delta\chi^2$ is ordinary for the parameters added. Then report the model with its $\chi^2$, $\nu$ and the parameters in their own units.

A model need not be a polynomial. The decay of the glass in @sec:gof-sound-decay-lab could be fitted as $a_0 e^{-t/\tau}$ in the amplitude itself. Then $\tau$ enters the model inside the exponential, the normal equations have no closed form, and a program searches for the minimum of $\chi^2$ step by step. The reading of the result is the same: $\chi^2$ against $\nu$, the residual plot, and $\Delta\chi^2$ for each added parameter.

::: check chk:gof-model-choice
1. A third parameter lowers $\chi^2$ from 12.0 to 10.5. Is the new term needed?
2. Why can a polynomial of degree $n - 1$ through $n$ points never be tested by its own chi-square?
3. The fitted $C$ is 2.5 times its $u(C)$. What is $\Delta\chi^2$, and what would you conclude?
:::

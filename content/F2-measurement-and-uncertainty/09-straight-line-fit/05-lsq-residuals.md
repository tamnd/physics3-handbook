---
title: Residuals
---

Least squares always returns a line, even for points that lie on a curve. So how do you know that the line is the right model? The residuals tell you, if you plot them.

## The residual plot

Plot each residual against $x$, in units of its standard uncertainty, $d_i/u(y_i)$. If the model is right and the $u(y_i)$ are right, these numbers scatter about zero with no pattern. About two thirds of them lie between $-1$ and $+1$, and few lie beyond $\pm 2$. @fig:lsq-residual-plots shows such a plot and two that fail.

::: figure fig:lsq-residual-plots {fig=f2-09-residual-plots width=1}
Three residual plots of the six simulated pendulum points, each in units of the standard uncertainty of the points. A grey band runs from $-1$ to $+1$. (a) $T^2$ against $L$ with the free line: the residuals scatter within the band. (b) $T$ against $L$ with a straight line. The residuals form an arch, $-36$ and $-27$ at the ends and up to $+27$ in the middle. (c) $T^2$ against $L$ with the line forced through the origin: the residuals fall steadily from $+40$ to $-20$.
:::

Each failure has its own shape:

- An arch or a wave says that the law is not a line in these variables. Panel (b) fits a line to $T$ against $L$, but $T$ grows as $\sqrt{L + c}$.
- A steady trend says that a parameter is missing or fixed at a wrong value, as in panel (c).
- A funnel, with residuals that grow along $x$, says that the $u(y_i)$ are wrong in proportion.
- One point far outside says that this point has a mistake, or that the model fails there. Look for a cause before you do anything else.

Panel (b) has a lesson of its own. The correlation coefficient of $T$ and $L$ is 0.9948, close to 1, yet the residuals are up to 36 times their uncertainty. A high correlation says that $y$ grows with $x$; it does not say that the growth is a line. Chapter 10 turns the size of the residuals into a test, the chi-square.

## When $x$ has an uncertainty too

The fit puts all the error on $y$, and @sec:lsq-weighted made this the first condition. The tape reads each length of the pendulum with $u(L) = \qty{0.5}{mm}$. An error $\delta x$ in $x$ moves the point along the line, and so it acts like an error $B\,\delta x$ in $y$ (@fig:lsq-both-errors). If the two errors are independent, they add in quadrature, and the effective variance is
$$ u_\mathrm{eff}^2(y_i) = u^2(y_i) + B^2 u^2(x_i) . $$ {#eq:lsq-effective-variance}
Fit with the weights $1/u_\mathrm{eff}^2$. The slope appears in the weights. So start with the fit that ignores $u(x)$, compute the weights, fit again, and repeat until the slope stops changing. Two or three rounds are enough when $B\,u(x)$ is small. The method was described by Orear in 1982 [@orear1982].

::: figure fig:lsq-both-errors {fig=f2-09-both-errors width=0.7}
One point with error bars in both directions, near a line of slope $B$; the bars are drawn much larger than those of the pendulum. The horizontal bar $u(x)$, carried along the line, covers a vertical height $B\,u(x)$, marked beside it. The vertical bar $u(y)$ and the height $B\,u(x)$ are the two sides of a right triangle, and its long side is the effective uncertainty $u_\mathrm{eff}$.
:::

For the pendulum, $B\,u(L) = 4.022 \times 0.0005 = \qty{0.00201}{s^2}$. It raises the six uncertainties by 1.9 to 7.4 percent, the most at the shortest length, where $u(T^2)$ is smallest. The slope moves from 4.02241 to 4.02217 s²/m, and $g$ from 9.8146 to 9.8152 m/s², a thirtieth of its uncertainty. The condition of @sec:lsq-weighted held well enough, but you only know that after you check it. From here on the pendulum uses the weights $1/u_\mathrm{eff}^2$.

## A line through the origin

Some laws have no intercept: the length of a spring with no load, or the voltage across a resistor with no current. For them the model is $y = Bx$. Minimizing $\sum w_i (y_i - B x_i)^2$ gives
$$ B = \frac{\sum_i w_i x_i y_i}{\sum_i w_i x_i^2} , \qquad u(B) = \left( \sum_i w_i x_i^2 \right)^{-1/2} . $$ {#eq:lsq-origin}
Force a line through the origin only when two things are true. The physics must make the intercept zero, and the instrument must have no offset. Even then, fit the free line first and test whether $A$ is compatible with zero.

::: example ex:lsq-origin (The pendulum forced through the origin)
Fit $T^2 = BL$ to the six pendulum points, with the weights $1/u_\mathrm{eff}^2$. Compare $g$ with the free fit.

*Estimate.* The free line meets $L = 0$ at $A = 0.33$ s². A line through the origin must be steeper to reach the points, by about $A/\bar{L} \approx 0.33/0.8 \approx 0.4$ s²/m.

*Solve.* By @eq:lsq-origin, $B_0 = \qty{4.36095}{s^2/m}$ with $u(B_0) = \qty{0.00356}{s^2/m}$. Then $g_0 = 4\pi^2/B_0 = \qty{9.0527}{m/s^2}$ with $u = \qty{0.0074}{m/s^2}$. The free fit gives $g = \qty{9.8152}{m/s^2}$ with $u = \qty{0.0184}{m/s^2}$.

*Check.* The residuals of the forced line, in units of $u_\mathrm{eff}$, are $+40.4$, $+19.8$, $+9.6$, $-2.5$, $-9.3$ and $-20.1$. Their weighted sum of squares is 2608 for 5 degrees of freedom, against 1.58 for 4 degrees of freedom for the free line.

*Meaning.* The forced fit is off by more than 41 standard uncertainties of the free fit, and it claims a smaller $u$. The model is wrong. The centre of mass of the phone lies 8 cm below the top of the bag, so the intercept is not zero. A smaller $u$ from a wrong model is false precision.
:::

::: check chk:lsq-residuals
1. The residuals of a fit, in units of their $u$, are $+0.5$, $-1.2$, $-0.3$, $+0.4$, $+0.9$ and $-0.6$. Do they show a problem?
2. A line has the slope $B = \qty{3}{V/A}$, and the points have $u(x) = \qty{0.01}{A}$ and $u(y) = \qty{0.04}{V}$. Find $u_\mathrm{eff}$. Is the first condition of @sec:lsq-weighted met?
3. Why does the forced fit of @ex:lsq-origin have a smaller $u(g)$ than the free fit?
:::

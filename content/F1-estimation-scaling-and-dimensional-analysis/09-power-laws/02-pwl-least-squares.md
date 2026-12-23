---
title: Fitting a line on log scales
---

Two points give an exponent, but real data have many points, and each has some scatter. A fit by least squares uses all of them and gives the uncertainty of the exponent too. This section sets out the fit on log scales and the conditions under which its uncertainty means what it says.

## The least-squares line

Write $X_i = \log_{10} x_i$ and $Y_i = \log_{10} y_i$ for the $n$ points of the data. The fit looks for the line $Y = a + b X$ that makes the sum of the squared vertical distances
$$ S(a, b) = \sum_{i=1}^{n} \left( Y_i - a - b X_i \right)^{2} $$ {#eq:pwl-ssr}
as small as it can be. The slope $b$ of the best line is the exponent $\alpha$ of the power law, and $10^{a}$ is its constant $C$.

::: derivation der:pwl-least-squares (The least-squares line)
*The condition.* At the least value of $S$, its derivatives with respect to $a$ and to $b$ are both zero.

*The derivative in $a$.* $\partial S/\partial a = -2 \sum (Y_i - a - b X_i) = 0$, so $\sum Y_i = n a + b \sum X_i$. Divide by $n$: $a = \bar{Y} - b \bar{X}$, where $\bar{X}$ and $\bar{Y}$ are the means. The best line passes through the point $(\bar{X}, \bar{Y})$.

*The derivative in $b$.* $\partial S/\partial b = -2 \sum X_i (Y_i - a - b X_i) = 0$. Put in $a = \bar{Y} - b \bar{X}$: $\sum X_i (Y_i - \bar{Y}) = b \sum X_i (X_i - \bar{X})$.

*The sums.* $\sum (Y_i - \bar{Y}) = 0$ and $\sum (X_i - \bar{X}) = 0$, so $\bar{X}$ can be taken from $X_i$ on both sides. With $S_{XX} = \sum (X_i - \bar{X})^{2}$ and $S_{XY} = \sum (X_i - \bar{X})(Y_i - \bar{Y})$,
$$ b = \frac{S_{XY}}{S_{XX}} , \qquad a = \bar{Y} - b \bar{X} . $$ {#eq:pwl-lsq}
:::

The scatter of the points about the line gives the uncertainty. The residual of a point is $r_i = Y_i - a - b X_i$. The line has two numbers found from the data, so the residuals have $n - 2$ degrees of freedom, and their standard deviation is $s = \sqrt{\sum r_i^{2} / (n - 2)}$. The standard uncertainties of the slope and of the intercept are
$$ u(b) = \frac{s}{\sqrt{S_{XX}}} , \qquad u(a) = s \sqrt{\frac{1}{n} + \frac{\bar{X}^{2}}{S_{XX}}} . $$ {#eq:pwl-lsq-u}
The slope is better fixed when the points scatter less and when they spread over more decades of $x$. Math 3.0 derives these uncertainties in math3:P2.

::: example ex:pwl-five-points (The slope and its uncertainty from five mammals)
The data set `mammal-bmr` gives the mass and the resting power of five mammals [@demagalhaes2024]. Fit a power law $P = C m^{\alpha}$ to them, with $m$ in kg and $P$ in W.

| Animal | $m$ (kg) | $P$ (W) | $X = \log_{10} m$ | $Y = \log_{10} P$ |
| --- | --- | --- | --- | --- |
| mouse | 0.018 | 0.271 | $-1.7447$ | $-0.5670$ |
| rat | 0.2069 | 1.404 | $-0.6842$ | 0.1474 |
| rabbit | 2.1679 | 7.395 | 0.3360 | 0.8689 |
| person | 70 | 82.78 | 1.8451 | 1.9179 |
| cow | 347 | 306.77 | 2.5403 | 2.4868 |

*The means.* $\bar{X} = 0.4585$ and $\bar{Y} = 0.9708$.

*The sums.* $S_{XX} = 12.432$ and $S_{XY} = 8.811$.

*The line.* $b = 8.811/12.432 = 0.70874$, and $a = 0.9708 - 0.70874 \times 0.4585 = 0.6458$, so $C = 10^{0.6458} = \qty{4.42}{W}$.

*The scatter.* The residuals are 0.0237, $-0.0135$, $-0.0151$, $-0.0356$ and 0.0405, so $s = \sqrt{0.003883/3} = 0.0360$. @fig:pwl-lsq draws the line through the five points and the residuals below it.

*The uncertainty.* $u(b) = 0.0360/\sqrt{12.432} = 0.0102$, so $\alpha = 0.709 \pm 0.010$.

*Meaning.* Chapter 8 fitted all 422 mammals of the data set and found $0.709 \pm 0.008$. Five animals give nearly the same result, because their masses span four decades and they lie close to the line. The 422 species scatter about five times more: the standard deviation of their residuals is 0.19. Five animals picked at random would scatter as much, and they would give an uncertainty near 0.05.
:::

::: figure fig:pwl-lsq {fig=f1-09-lsq width=0.8}
The five mammals of @ex:pwl-five-points on log-log axes, with the line of least squares. Below: their residuals, with dashed lines at $\pm s$.
:::

## The conditions of the fit

The numbers of @eq:pwl-lsq-u are true only under conditions on the data. Least squares on log scales assumes four things:

1. The values of $x$ are known well, and all the scatter is in $y$.
2. The scatter of one point does not depend on the scatter of the others.
3. The scatter of $\log y$ has one size at all $x$. So $y$ scatters by the same factor at all sizes, for example by 20 % for a mouse and by 20 % for a cow.
4. The law is a straight line on log axes over the whole range of the data.

The plot of the residuals against $X$ tests the last two conditions. Under them, the residuals scatter about zero with no pattern, as in the lower panel of @fig:pwl-lsq. A curve in the residuals breaks condition 4, and a spread that grows with $X$ breaks condition 3. The plot cannot test condition 2, because it depends on how the data were made. @exr:pwl-residual-patterns shows three plots that fail.

When condition 3 fails, the points with the most scatter pull the line too much. When condition 4 fails, the slope depends on the range of the data, as for the mammals of Chapter 8. When condition 2 fails, the scatter of the residuals does not measure the uncertainty, and $u(b)$ can be much too small. @sec:pwl-gutenberg-richter meets this case.

## How far can the line go?

The fitted line has its own uncertainty, and it grows away from the middle of the data. At the value $X$, the 95 % band of the line is
$$ Y = a + b X \pm t \, s \sqrt{\frac{1}{n} + \frac{(X - \bar{X})^{2}}{S_{XX}}} , $$ {#eq:pwl-band}
where $t$ is Student's factor for $n - 2$ degrees of freedom, 3.18 for five points. @fig:pwl-slope-band draws this band for the five mammals.

::: figure fig:pwl-slope-band {fig=f1-09-slope-band width=0.8}
The 95 % band of the line fitted to the five mammals, as the difference in $\log_{10} P$ from the line, against the mass. The dots are the five mammals. The dotted line marks the blue whale of Chapter 8.
:::

The band is narrowest at $\bar{X}$, the mass of about 3 kg, where it is $\pm 0.05$ in $\log_{10} P$. At the blue whale of 136 t it is $\pm 0.16$, a factor of 1.45 up or down. That is the uncertainty of the line, if the law stays a straight line all the way to the whale. Chapter 8 found that it does not: the line of all mammals bends, and three fits gave values for the whale that differ by a factor of 9. The band of @eq:pwl-band tests the line against its own data. It cannot tell you whether the law holds where you have no data.

The fit gives the same slope in any base of logarithm, because the slope is a ratio of logarithms. The intercept changes: with natural logarithms it is $\ln C$, not $\log_{10} C$. Always state the base that you used.

::: check chk:pwl-least-squares
1. A fit on log scales gives $b = 0.50$ with $s = 0.02$ and $S_{XX} = 4.0$. Find $u(b)$.
2. The same data spread over twice as many decades of $x$, with the same scatter and the same number of points. By what factor does $u(b)$ change?
3. The residuals of a fit are positive at both ends and negative in the middle. Which condition fails?
:::

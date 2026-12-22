---
title: Misconceptions
---

A program fits a line in a moment, so the mistakes come from what goes in and how the output is read. Six wrong ideas turn up in lab reports. Each comes here with the evidence that settles it, and together they answer the Predict.

::: misconception mis:lsq-end-points (The line through the two end points is as good as a fit)
The end points carry their own errors in full, and the points between them count for nothing. For the spring of @ex:lsq-spring the end-point line has the slope 0.490 m/kg against 0.487 m/kg from the fit. Its sum of squared residuals is $10.0 \times 10^{-6}$ m², against $5.9 \times 10^{-6}$ m². With equal $u$ for the five points, the slope of the end-point line has an uncertainty 1.118 times that of the fit (@sec:lsq-parameter-uncertainty). Least squares is the line with the smallest sum of squares, and no line by eye beats it.
:::

::: misconception mis:lsq-origin (A law with no constant term needs a line through the origin)
The law $T^2 = (4\pi^2/g)\,\ell$ has no constant term, but the measured $L$ is not $\ell$. The offset $c$ makes the intercept $4\pi^2 c/g$, which is not zero. Forced through the origin, the pendulum gives $g_0 = \qty{9.053}{m/s^2}$, 41 times its $u$ below the free fit. Its $\chi^2$ is 2608 for five degrees of freedom (@ex:lsq-origin in @sec:lsq-residuals). The residuals march from $+40$ to $-20$. This answers the third question of the Predict. Fit the free line, and drop $A$ only when it is compatible with zero and the physics demands zero.
:::

::: misconception mis:lsq-more-points (More points always give a better slope)
The slope depends on the spread of the points in $x$, through $S_{xx}$ in @eq:lsq-u-b, more than on their number. This answers the second question of the Predict. Add twelve points between 0.8 m and 1.0 m to the six of the lab, with the same $u(T^2)$, and $u(B)$ falls by only 2.3 percent (@sec:lsq-parameter-uncertainty). Eighteen points spread like the six would lower it by a factor of $\sqrt{3}$. Twelve points at 0.8 m to 1.0 m on their own give a $u(B)$ 4.6 times that of the six. Spread the points over the widest range that the law allows.
:::

::: misconception mis:lsq-scatter-only (The uncertainty of the slope comes from the scatter of the points)
It comes from the uncertainties of the points, through their weights, and from their spread in $x$. A weighted fit gets $u(B)$ from the $u(y_i)$ by @eq:lsq-u-b, whatever the scatter. The scatter enters only through $s$, in a fit with equal, unknown $u$, and with three degrees of freedom $s$ is uncertain by about 40 percent (@sec:lsq-parameter-uncertainty). No fit sees an error that all points share. A tape whose scale is off by 0.1 percent moves $g$ by 0.1 percent, or $\qty{0.0098}{m/s^2}$, half of $u(g)$, and leaves the residuals unchanged (@sec:lsq-pendulum-lengths-lab).
:::

::: misconception mis:lsq-independent (The slope and the intercept are two independent results)
They come from the same points, and their errors are correlated whenever the centroid of the points is not at $x = 0$. For the pendulum $r(A, B) = -0.88$, and the line meets $L = 0$ far from the points (@sec:lsq-parameter-uncertainty). This answers the first question of the Predict: the band is narrowest at the weighted centroid, $L = \qty{0.74}{m}$. That is left of the middle of the points, because the short lengths weigh most. If you treat $g$ and $c$ of the lab as independent, the period predicted at 0.900 m gets $u = \qty{0.00255}{s}$ instead of $\qty{0.00081}{s}$, three times too large (@sec:lsq-pendulum-lengths-lab).
:::

::: misconception mis:lsq-high-r (A correlation coefficient near 1 means a good fit)
The coefficient $r$ of the points measures how close they lie to some line, but it does not test the line against the uncertainties. The period $T$ against $L$ has $r = 0.9948$, yet the residuals form an arch from $-36$ to $+27$ of their $u$. Their $\chi^2$ is 3293 for four degrees of freedom (@sec:lsq-residuals). The model is wrong, since $T$ goes as a square root. Judge a fit by its residual plot and its $\chi^2$, never by $r$.
:::

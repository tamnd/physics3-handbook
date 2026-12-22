---
title: Weighted fits
---

The six points of the pendulum have uncertainties that differ by a factor of 2. Should a point known twice as well count twice as much, four times as much, or the same? Chapter 8 answered this for a single value, and the answer carries over to a line.

## Weights in the sum

Give each point the weight $w_i = 1/u^2(y_i)$, as in the weighted mean (@eq:cmb-weights). Then minimize the weighted sum of squared residuals,
$$ \chi^2(A, B) = \sum_{i=1}^{n} w_i (y_i - A - B x_i)^2 = \sum_{i=1}^{n} \left( \frac{y_i - A - B x_i}{u(y_i)} \right)^2 . $$ {#eq:lsq-chi2}
Each residual is now measured in units of its own standard uncertainty. A point with half the uncertainty counts four times. The line that minimizes @eq:lsq-chi2 is the **weighted least-squares fit**. With all the $u(y_i)$ equal, the weights cancel and it is the fit of @sec:lsq-least-squares.

The same steps as before give the weighted normal equations. With $W = \sum w_i$, they read
$$ A W + B \sum_i w_i x_i = \sum_i w_i y_i , \qquad A \sum_i w_i x_i + B \sum_i w_i x_i^2 = \sum_i w_i x_i y_i . $$ {#eq:lsq-normal-w}
The first equation, divided by $W$, says that the line passes through the weighted centroid,
$$ \bar{x}_\mathrm{w} = \frac{\sum w_i x_i}{W} , \qquad \bar{y}_\mathrm{w} = \frac{\sum w_i y_i}{W} . $$ {#eq:lsq-centroid-w}
So $A = \bar{y}_\mathrm{w} - B \bar{x}_\mathrm{w}$, and the second equation gives the slope:
$$ B = \frac{\sum_i w_i (x_i - \bar{x}_\mathrm{w})(y_i - \bar{y}_\mathrm{w})}{S_{xx}} , \qquad S_{xx} = \sum_i w_i (x_i - \bar{x}_\mathrm{w})^2 . $$ {#eq:lsq-b-w}
$S_{xx}$ measures how far the points spread along $x$, each counted by its weight. A horizontal line, $B = 0$, has $A = \bar{y}_\mathrm{w}$: the weighted mean of Chapter 8 is the weighted fit of a constant.

## A point that pulls less

@fig:lsq-weighted shows what the weights do. Take the five lengths of the spring, and suppose that you read the fourth length with a worse method. Then its $u$ is 6 mm against 1.5 mm for the others. Its weight drops by a factor of 16, to 1.5 percent of the total. The fit then follows the other four points, and the slope moves from 0.487 to 0.4895 m/kg.

::: figure fig:lsq-weighted {fig=f2-09-weighted width=0.8 interactive=lsq-weights}
The five simulated lengths of the spring. The vertical axis shows the length minus the reference line $L_\mathrm{r} = \qty{0.250}{m} + (\qty{0.490}{m/kg})\,m$, in millimetres, so that the millimetres show. The fourth point carries a bar of 6 mm, and the others bars of 1.5 mm. The dashed line is the fit with equal weights, with the slope 0.487 m/kg. The solid line is the weighted fit, with the slope 0.4895 m/kg. It passes close to the four points with small bars and leaves the fourth point 2.6 mm below it. In the moving figure a slider changes the uncertainty of the fourth point, and the weighted line turns.
:::

A large $u$ is not a reason to drop a point. The point still enters the fit, with less say. And a point far from the others is not a reason to give it a large $u$. The weights must come from your knowledge of each measurement, made before you see the residuals.

## The conditions

The weighted fit gives the best line, and the uncertainties of the next section, under four conditions:

1. The $x_i$ are known much better than the $y_i$. The test is $\lvert B \rvert\, u(x_i) \ll u(y_i)$: an error in $x$, moved along the line, is small against the error in $y$. @sec:lsq-residuals treats the case where it fails.
2. The errors of the $y_i$ are independent. Points read with one miscalibrated instrument share an error, and the fit then needs their covariances (Chapter 7).
3. The $u(y_i)$ are known. The line depends only on the ratios of the weights, but its uncertainties depend on their sizes.
4. The law is a straight line in the chosen variables. If it is not, the fit still returns a line, and only the residuals show the problem.

Under these conditions the weighted fit has the smallest variance of all estimates of $A$ and $B$ that are linear in the $y_i$ and unbiased. If the errors are Gaussian, it is also the most probable line. These results are proved in math3:P2, Chapter 10.

::: example ex:lsq-pendulum-weighted (The weighted fit of the pendulum)
Fit the line $T^2 = A + BL$ to the six simulated points of @sec:lsq-linear-laws, with the weights $1/u^2(T^2)$. Find $g$ from the slope.

*Estimate.* From the first to the last point $T^2$ grows by 4.83 s² over 1.2 m, so $B \approx 4.02$ s²/m and $g = 4\pi^2/B \approx 9.8$ m/s².

*Solve.* The weights are $1/0.0051176^2 = \qty{38182}{s^{-4}}$ at 0.300 m, down to $\qty{9414}{s^{-4}}$ at 1.260 m. They add to $W = \qty{119749}{s^{-4}}$, and the shortest length has 31.9 percent of the total. The weighted centroid is $\bar{x}_\mathrm{w} = \qty{0.73665}{m}$ and $\bar{y}_\mathrm{w} = \qty{3.28991}{s^2}$, and $S_{xx} = \qty{19211.45}{m^2 s^{-4}}$. By @eq:lsq-b-w,
$$ B = \qty{4.02241}{s^2/m} , \qquad A = \bar{y}_\mathrm{w} - B \bar{x}_\mathrm{w} = \qty{0.3268}{s^2} . $$
Then $g = 4\pi^2/B = 39.4784/4.02241 = \qty{9.8146}{m/s^2}$. @sec:lsq-parameter-uncertainty gives $u(B) = 1/\sqrt{S_{xx}} = \qty{0.0072147}{s^2/m}$, so $u(g)/g = u(B)/B$ and $u(g) = 9.8146 \times 0.0072147/4.02241 = \qty{0.0176}{m/s^2}$.

*Check.* The line through the first and the last point has the slope $(6.35695 - 1.53017)/1.2 = \qty{4.0223}{s^2/m}$, close to the fit. The fit with equal weights gives $B = \qty{4.01995}{s^2/m}$ and $g = \qty{9.8206}{m/s^2}$, which differs from the weighted value by a third of $u(g)$.

*Meaning.* The simulated readings were made with $g = \qty{9.8100}{m/s^2}$, and the fit finds $\qty{9.8146}{m/s^2}$ with $u = \qty{0.0176}{m/s^2}$, a difference of 0.26 standard uncertainties. The intercept is not zero. The ratio $A/B$ is $0.3268/4.02241 = \qty{0.0812}{m}$, the distance from the top of the bag to the centre of mass of the phone.
:::

@fig:lsq-pendulum-fit draws the fit with its residuals.

::: figure fig:lsq-pendulum-fit {fig=f2-09-pendulum-fit width=1}
The weighted fit of the six simulated points of the pendulum. (a) $T^2$ against $L$ with the line $T^2 = 0.32679 + 4.02241\,L$; the bars of one standard uncertainty are smaller than the dots. The weighted centroid is marked by a cross at 0.737 m. (b) The residuals in units of their $u(T^2)$, with a bar of length 1 on each. They lie between $-0.7$ and $+1.0$ and change sign four times.
:::

::: check chk:lsq-weighted
1. One point has $u = 2$ and another $u = 0.5$. What is the ratio of their weights?
2. Show that a fit with the weights $w_i = 1/u^2$, all equal, gives the line of @eq:lsq-ab.
3. A point lies far from the line of the others. Is it right to raise its $u$ until its residual is small? Why?
:::

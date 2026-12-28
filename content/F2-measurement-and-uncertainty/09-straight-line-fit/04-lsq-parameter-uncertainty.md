---
title: The uncertainty of the slope
---

A fit gives a slope and an intercept, but a result needs an uncertainty. If you repeated the six swings, you would get six new periods and a new line. The size of those moves, and the way the two parameters move together, is the uncertainty of the fit.

## The slope is a weighted sum of the readings

Look again at @eq:lsq-b-w. The term with $\bar{y}_\mathrm{w}$ drops out, because $\sum w_i (x_i - \bar{x}_\mathrm{w}) = 0$, so the slope is a linear combination of the readings,
$$ B = \sum_{i=1}^{n} c_i\, y_i , \qquad c_i = \frac{w_i (x_i - \bar{x}_\mathrm{w})}{S_{xx}} . $$ {#eq:lsq-b-sum}
The $x_i$ and the weights are fixed numbers, so each $c_i$ is a sensitivity coefficient. The law of propagation (@eq:prp-law) then gives, for independent errors of the $y_i$,
$$ u^2(B) = \sum_i c_i^2\, u^2(y_i) = \sum_i \frac{w_i^2 (x_i - \bar{x}_\mathrm{w})^2}{S_{xx}^2} \cdot \frac{1}{w_i} = \frac{1}{S_{xx}} . $$ {#eq:lsq-u-b}
The slope is known well when the points spread far along $x$ and have large weights. A point at $\bar{x}_\mathrm{w}$ has $c_i = 0$ and does nothing for the slope.

The intercept is $A = \bar{y}_\mathrm{w} - B \bar{x}_\mathrm{w}$, also a linear combination, with the coefficients $a_i = w_i/W - \bar{x}_\mathrm{w} c_i$. The same law, with $\sum_i c_i = 0$, gives
$$ u^2(A) = \frac{1}{W} + \frac{\bar{x}_\mathrm{w}^2}{S_{xx}} . $$ {#eq:lsq-u-a}
The first term is the uncertainty of the weighted mean of the $y_i$. The second carries the error of the slope from the centroid back to $x = 0$.

## The covariance of slope and intercept

$A$ and $B$ are computed from the same readings, so their errors are not independent. The covariance of two linear combinations of independent inputs is $\sum_i a_i c_i u^2(y_i)$ (@sec:cov-law). Here
$$ u(A, B) = \sum_i \left( \frac{w_i}{W} - \bar{x}_\mathrm{w} c_i \right) \frac{c_i}{w_i} = -\frac{\bar{x}_\mathrm{w}}{S_{xx}} . $$ {#eq:lsq-u-ab}
This is the **covariance of the fit parameters**, and its sign is opposite to that of $\bar{x}_\mathrm{w}$. When the points lie at positive $x$, a line that is too steep must still pass through the centroid. So it meets the axis $x = 0$ too low. Too steep goes with too low, and the correlation coefficient $r(A, B) = u(A, B)/[u(A)\, u(B)]$ is negative.

These three formulas assume that the $u(y_i)$ are known. Often you know only that all the points share one unknown $\sigma$. Then fit with equal weights, $w_i = 1$, and estimate $\sigma$ from the scatter about the line:
$$ s = \sqrt{\frac{\sum_i d_i^2}{n - 2}} . $$ {#eq:lsq-s}
The divisor is $n - 2$, not $n$, because the line was fitted to the same points with two parameters. Then $u^2(B) = s^2/S_{xx}$, $u^2(A) = s^2 (1/n + \bar{x}^2/S_{xx})$ and $u(A, B) = -\bar{x} s^2/S_{xx}$, with $S_{xx} = \sum (x_i - \bar{x})^2$. For the spring of @ex:lsq-spring, $s = \qty{1.40}{mm}$, so $u(B) = \qty{0.0044}{m/kg}$, $u(A) = \qty{0.0015}{m}$ and $r(A, B) = -0.90$. The end-point slope differs from the fit by 0.003 m/kg, less than $u(B)$. With only 3 degrees of freedom, $s$ is itself uncertain by about 40 percent, a problem that Chapter 10 treats.

## A cloud of lines

A formula for an uncertainty can be tested by simulation. @fig:lsq-cloud makes 2000 new sets of six periods from the true line of the pendulum, with the same $u(T^2)$, and fits each set. The 2000 pairs $(A, B)$ form a tilted cloud, and its ellipse follows from $u(A)$, $u(B)$ and $u(A, B)$. The sample correlation of the cloud is $-0.879$, and @eq:lsq-u-ab predicts $-0.879$ for these points.

::: figure fig:lsq-cloud {fig=f2-09-cloud width=1 interactive=lsq-cloud}
Simulated refits of the pendulum: 2000 sets of six values of $T^2$, each fitted with the weights of @ex:lsq-pendulum-weighted. (a) The intercept $A$ against the slope $B$ of each fit, as small dots. The ellipse of one standard uncertainty comes from @eq:lsq-u-b, @eq:lsq-u-a and @eq:lsq-u-ab. The cloud is a narrow ellipse that falls from upper left to lower right. (b) The same fits, with the intercept read at the weighted centroid, $\bar{x}_\mathrm{w} = 0.737$ m, instead of at $L = 0$. The cloud is an upright ellipse, narrower in the intercept by a factor of 2. In the moving figure one slider sets the number of refits, from 100 to 5000, and another turns the centring on and off.
:::

The tilt depends on where you put the origin of $x$. Shift it to the weighted centroid, $x' = x - \bar{x}_\mathrm{w}$. Then the intercept of the new line is $\bar{y}_\mathrm{w}$, with $u^2 = 1/W$, and $u(A', B) = 0$ by @eq:lsq-u-ab. Centring makes the two parameters independent, as panel (b) of @fig:lsq-cloud shows, and it also makes the sums of @eq:lsq-b-w safe on a computer.

## The band of the line

A line is often fitted to predict a value. At any $x_0$ it gives $y_0 = A + B x_0$, and since both $A$ and $B$ enter, the law with a covariance (@eq:cov-law) gives
$$ u^2(y_0) = u^2(A) + x_0^2\, u^2(B) + 2 x_0\, u(A, B) = \frac{1}{W} + \frac{(x_0 - \bar{x}_\mathrm{w})^2}{S_{xx}} . $$ {#eq:lsq-band}
The second form follows from the three formulas above. The band of $\pm u(y_0)$ is narrowest at the centroid, where it equals the uncertainty of the weighted mean, and it widens on both sides (@fig:lsq-band). A line is known best in the middle of its data and worst far outside.

::: figure fig:lsq-band {fig=f2-09-band width=1 interactive=lsq-band}
The band of the weighted pendulum line, from $L = 0$ to $L = 2$ m. (a) The six points and the line, with the band of $\pm u(y_0)$ drawn fifty times wider so that it can be seen. (b) $u(y_0)$ against $L$: a curve with its lowest point, 0.0029 s², at the weighted centroid 0.737 m. It rises to 0.0060 s² at $L = 0$ and 0.0096 s² at $L = 2$ m. A dashed curve shows $u(y_0)$ without the covariance; it lies above the true curve for every $L > 0$. In the moving figure a slider moves $x_0$ and reads off $u(y_0)$.
:::

::: example ex:lsq-predict (A prediction with and without the covariance)
Predict $T^2$ for the pendulum at $L_0 = \qty{2.000}{m}$, beyond the longest length, from the weighted fit of @ex:lsq-pendulum-weighted. Compare $u(T^2_0)$ with and without the covariance.

*Estimate.* $T^2 \approx 0.33 + 4.02 \times 2 = 8.37$ s². The point lies 1.26 m from the centroid, so the band there is wider than within the data.

*Solve.* The fit has $u(A) = \qty{0.0060496}{s^2}$, $u(B) = \qty{0.0072147}{s^2/m}$ and $u(A, B) = \qty{-3.8344e-5}{s^4/m}$, so $r(A, B) = -0.879$. Then $T^2_0 = 0.32679 + 4.02241 \times 2.000 = \qty{8.37161}{s^2}$. The three terms of @eq:lsq-band are $3.660 \times 10^{-5}$, $2.0821 \times 10^{-4}$ and $-1.5338 \times 10^{-4}$ s⁴, so
$$ u(T^2_0) = \sqrt{9.143 \times 10^{-5}} = \qty{0.00956}{s^2} . $$
Without the covariance the sum is $2.448 \times 10^{-4}$ s⁴, and $u = \qty{0.01565}{s^2}$.

*Check.* The second form of @eq:lsq-band gives $1/119749 + (2.000 - 0.73665)^2/19211.45 = 9.143 \times 10^{-5}$ s⁴, the same.

*Meaning.* Without the covariance the uncertainty is too large by 64 percent. The error is large, and not always on the safe side: for a prediction at negative $x_0$, leaving out the covariance makes $u$ too small. Report $u(A, B)$, or the correlation, with every fitted line.
:::

::: check chk:lsq-parameter-uncertainty
1. Four points with equal $u = 0.1$ lie at $x = 1, 2, 3, 4$. Find $u(B)$, $u(A)$ and $r(A, B)$.
2. Where must you add a fifth point to lower $u(B)$ the most, and where to lower $u(y_0)$ at $x_0 = 2.5$?
3. Why is $u(A, B) = 0$ when the $x_i$ are measured from their weighted centroid?
:::

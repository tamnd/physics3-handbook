---
title: Least squares
---

Many lines pass near the points of a plot, each with its own slope. We need a rule that picks one line, the same for everybody, and that uses every point. There is such a rule, and a good reason for it.

## The sum of squared residuals

Take $n$ points $(x_i, y_i)$ and a trial line $y = A + Bx$. The residual of point $i$ is the vertical distance from the point to the line,
$$ d_i = y_i - A - B x_i . $$ {#eq:lsq-residual}
A good line has small residuals. They have both signs, so their plain sum can be zero even for a bad line. Their squares cannot cancel, and we choose the line that makes the sum of the squares smallest:
$$ S(A, B) = \sum_{i=1}^{n} (y_i - A - B x_i)^2 . $$ {#eq:lsq-sum}
This is the method of least squares. @fig:lsq-residuals shows the residuals as vertical segments, and in the moving figure you set a trial line with sliders and watch $S$ change.

::: figure fig:lsq-residuals {fig=f2-09-residuals width=0.8 interactive=lsq-drag-line}
The five simulated lengths of the spring and the least-squares line. The vertical axis shows the length minus the reference line $L_\mathrm{r} = \qty{0.250}{m} + (\qty{0.490}{m/kg})\,m$, in millimetres. A vertical segment joins each point to the line; its length is the residual. The cross marks the centroid of the points, at 0.300 kg and 0.3972 m, and the line passes through it. The sum of the squared residuals is $5.9 \times 10^{-6}$ m². In the moving figure two sliders set the height and the slope of a trial line, and the segments and their sum of squares follow. A third slider snaps the line to the least-squares line.
:::

Why squares, and not absolute values? First, the squares give equations that you can solve on paper. Second, for a single quantity the rule gives the mean, as @sec:rep-mean showed, and Chapter 8 used it for the weighted mean. Third, the least-squares line makes the readings most probable when the errors of the $y_i$ are independent and Gaussian with one standard deviation. The rule works without the Gaussian, but that is where it is best.

The rule treats $x$ and $y$ differently. The residual is vertical, which puts all the error on $y$, so the method assumes that $x$ is known much better than $y$. @sec:lsq-residuals says what to do when it is not.

## The normal equations

The best line sits at the bottom of $S$. As a sum of squares, $S$ is a bowl-shaped function of $A$ and $B$ (@fig:lsq-surface), and at its lowest point both partial derivatives are zero:
$$ \frac{\partial S}{\partial A} = -2 \sum_i (y_i - A - B x_i) = 0 , \qquad \frac{\partial S}{\partial B} = -2 \sum_i x_i (y_i - A - B x_i) = 0 . $$ {#eq:lsq-derivatives}
Dividing by $-2$ and collecting the terms gives two linear equations in $A$ and $B$, the normal equations:
$$ n A + B \sum_i x_i = \sum_i y_i , \qquad A \sum_i x_i + B \sum_i x_i^2 = \sum_i x_i y_i . $$ {#eq:lsq-normal}
With $\Delta = n \sum x_i^2 - \left(\sum x_i\right)^2$, their solution is
$$ A = \frac{\sum x_i^2 \sum y_i - \sum x_i \sum x_i y_i}{\Delta} , \qquad B = \frac{n \sum x_i y_i - \sum x_i \sum y_i}{\Delta} . $$ {#eq:lsq-ab}
$\Delta$ is zero only if all the $x_i$ are equal, and then no line is defined, because the points stand in one column.

::: figure fig:lsq-surface {fig=f2-09-surface width=0.8}
The sum of squares $S$ of the spring data as a function of the intercept $A$ (horizontal) and the slope $B$ (vertical). It is drawn as contour lines. The contours are ellipses with a common centre, tilted so that a larger slope goes with a smaller intercept. The dot at the centre is the least-squares line, $A = 0.2511$ m and $B = 0.487$ m/kg. The cross marks the line through the first and the last point, on a higher contour.
:::

Divided by $n$, the first normal equation says $\bar{y} = A + B\bar{x}$: the least-squares line passes through the centroid $(\bar{x}, \bar{y})$ of the points. So you can write the line as $y = \bar{y} + B(x - \bar{x})$, with
$$ B = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2} . $$ {#eq:lsq-b-centred}
This form gives the same slope as @eq:lsq-ab. It is better for a computer, because it does not subtract two large and nearly equal sums.

::: example ex:lsq-spring (A spring by the normal equations)
A spring hangs from a hook, and you hang masses of 0.100 kg to 0.500 kg from it. You read its length $L$ with a ruler, to the millimetre. The readings are simulated: 0.300, 0.349, 0.397, 0.444 and 0.496 m. Find the line $L = A + B m$ and the spring constant $k = g/B$, with $g = \qty{9.81}{m/s^2}$.

*Estimate.* From the first to the last reading the length grows by 0.196 m over 0.4 kg, so $B \approx 0.49$ m/kg and $k \approx 20$ N/m.

*Solve.* The sums are exact: $n = 5$, $\sum m_i = \qty{1.5}{kg}$, $\sum L_i = \qty{1.986}{m}$, $\sum m_i^2 = \qty{0.55}{kg^2}$ and $\sum m_i L_i = \qty{0.6445}{kg m}$. Then $\Delta = 5 \times 0.55 - 1.5^2 = \qty{0.5}{kg^2}$. By @eq:lsq-ab,
$$ B = \frac{5 \times 0.6445 - 1.5 \times 1.986}{0.5} = \qty{0.487}{m/kg} , \qquad A = \frac{0.55 \times 1.986 - 1.5 \times 0.6445}{0.5} = \qty{0.2511}{m} . $$
So $k = g/B = 9.81/0.487 = \qty{20.14}{N/m}$, with $g = \qty{9.81}{m/s^2}$ taken as exact here.

*Check.* The centroid is $\bar{m} = \qty{0.300}{kg}$ and $\bar{L} = \qty{0.3972}{m}$, and $0.2511 + 0.487 \times 0.300 = 0.3972$. The residuals are $+0.2$, $+0.5$, $-0.2$, $-1.9$ and $+1.4$ mm, and they add to zero.

*Meaning.* The line through the end points has the slope 0.490 m/kg and the sum of squares $10.0 \times 10^{-6}$ m², against $5.9 \times 10^{-6}$ m² for the fit. Its intercept 0.251 m is near the fit, but its slope differs by 0.003 m/kg. @sec:lsq-parameter-uncertainty asks whether that difference matters.
:::

## The fit as a projection

The normal equations have a picture in which the fit becomes a right angle. Write the $n$ readings as one vector $\mathbf{y}$ in a space of $n$ dimensions. Every line $A + Bx$ gives a vector of predicted values, $A\mathbf{1} + B\mathbf{x}$, where $\mathbf{1}$ has all entries equal to 1. These vectors fill a plane, the plane of the model. The residual vector $\mathbf{d} = \mathbf{y} - A\mathbf{1} - B\mathbf{x}$ joins the plane to the data.

$S$ is the squared length of $\mathbf{d}$, and $\mathbf{d}$ is shortest when it meets the plane at a right angle. So the fit is the orthogonal projection of $\mathbf{y}$ onto the plane (@fig:lsq-projection). A right angle to the plane means a zero dot product with both $\mathbf{1}$ and $\mathbf{x}$: $\sum d_i = 0$ and $\sum x_i d_i = 0$. These are the normal equations of @eq:lsq-normal again. Least squares and orthogonal projection are taught in math3:A1, Chapters 10 and 11.

::: figure fig:lsq-projection {fig=f2-09-projection width=0.7}
A sketch, not to scale, of the fit as a projection. A grey parallelogram is the plane of the model, spanned by the arrows $\mathbf{1}$ and $\mathbf{x}$. The arrow $\mathbf{y}$ of the data rises out of the plane. A dashed arrow $\mathbf{d}$ rises from the point $A\mathbf{1} + B\mathbf{x}$ of the fit in the plane to the tip of $\mathbf{y}$. A small square marks the right angle.
:::

The picture also shows what least squares cannot do: it finds the best line of the form you chose. If the law is a curve, the projection still returns a line, and only the residuals reveal the mistake (@sec:lsq-residuals).

::: check chk:lsq-least-squares
1. Three points are $(0, 1)$, $(1, 3)$ and $(2, 4)$. Find $A$ and $B$ by @eq:lsq-ab.
2. Check that your line of question 1 passes through the centroid, and that its residuals add to zero.
3. Why does the method of least squares fail if all the $x_i$ are equal?
:::

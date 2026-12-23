---
title: Solutions
---

## Check yourself

::: answer chk:pwl-ready
1. $\log_{10} 500 = 2.70$ and $\log_{10} 0.002 = -2.70$.
2. $\log_{10} y = \log_{10} 3 + 2 \log_{10} x = 0.477 + 2 \log_{10} x$.
3. The slope is $(7 - 2)/(3 - 1) = 2.5$.
:::

::: answer chk:pwl-log-log
1. $\log_{10}(5/50)/\log_{10}(200/2) = -1/2$.
2. $1.1^{3} = 1.33$, so $y$ grows by 33 %.
3. No. The range from 3 to 20 is less than one decade. A log-normal curve or a power law with a cut-off looks straight over such a range too.
:::

::: answer chk:pwl-least-squares
1. $u(b) = 0.02/\sqrt{4.0} = 0.010$.
2. Each $X_i - \bar X$ doubles, so $S_{XX}$ grows by the factor 4 and $u(b)$ becomes half as large.
3. Condition 4: the law is not a straight line on log axes over the range of the data.
:::

::: answer chk:pwl-gutenberg-richter
1. Two steps of one unit divide the number by $10^{2}$, so 2 a year.
2. $10^{1.5 \times 2} = 1000$.
3. Below some magnitude the catalogue misses earthquakes, so the counts there are too small and they would bend the line. Near the smallest magnitudes the catalogue also mixes types of magnitude.
:::

::: answer chk:pwl-likelihood
1. $\hat{\alpha} = 1 + 5/3.0 = 2.67$ and $u(\hat{\alpha}) = 1.67/\sqrt{5} = 0.75$. Five values are far fewer than about 50, so the exponent is poorly known, and even its uncertainty is only a rough guide.
2. In the tail most bins hold no value or one value. The empty bins are left out, and a bin with one value gives a density far above the true one. So the right end of the line is lifted, and its slope is too flat.
3. $M_\text{c} = 3.95$, so $b = 0.4343/(4.40 - 3.95) = 0.97$ and $u(b) = 0.97/\sqrt{400} = 0.05$.
:::

::: answer chk:pwl-fractals
1. $L = 4608 \times (5/20)^{1 - 1.27} = 4608 \times 4^{0.27} = 6700$ km.
2. A circle is smooth: a short arc of it is nearly straight, so the steps follow it more and more closely. A coast has smaller bays inside its bays, so a shorter opening always finds more length.
3. $d = 60 \times (1/4)^{1/2.5} = 60 \times 0.574 = 34$ mm.
:::

::: answer chk:pwl-crumpled-lab
1. $D_\text{f} = 1/0.38 = 2.63$ and $u(D_\text{f}) = 0.02/0.38^{2} = 0.14$.
2. The masses come from the fractions of a sheet and are known to about 1 %. The diameters scatter by several percent. Least squares asks for the scatter in the quantity on the vertical axis.
3. $D_\text{f} = \ln 16/\ln(70/22) = 2.773/1.157 = 2.40$.
:::

## Exercises

::: answer exr:pwl-exponents
(a) 3. (b) $-2/3$. (c) $y$ falls by the factor 10. (d) $-1/2$, the same.
:::

::: solution exr:pwl-exponents
(a) $\alpha = \log_{10} 8/\log_{10} 2 = 3$.

(b) $\alpha = \log_{10}(1/100)/\log_{10} 1000 = -2/3$.

(c) $(400/4)^{-1/2} = 100^{-1/2} = 0.1$.

(d) $\ln(5/50)/\ln(200/2) = -2.303/4.605 = -0.5$. The ratio of two logarithms does not depend on the base.
:::

::: answer exr:pwl-close-planets
(a) 1.499. (b) 0.031. (c) 0.0029. (d) Take the two points as far apart as you can.
:::

::: solution exr:pwl-close-planets
(a) The run is $\log_{10}(1.496/1.082) = 0.1407$ and the rise is $\log_{10}(365.2/224.7) = 0.2109$. So $\alpha = 0.2109/0.1407 = 1.499$.

(b) An error of 1 % in a period changes the rise by $\log_{10} 1.01 = 0.00432$. The exponent changes by $0.00432/0.1407 = 0.031$.

(c) For the Earth and Neptune the run is 1.4797, so the change is $0.00432/1.4797 = 0.0029$.

(d) The error of the rise is divided by the run. A run ten times longer gives an exponent ten times less sensitive to the errors of the data.
:::

::: answer exr:pwl-local-slopes
(c) 0 for the power law, from $-1$ to $-1.26$ for the log-normal curve, and from $-1.02$ to $-1.2$ for the curve with the cut-off. (d) Never for the power law, at $x = e^{9} = 8100$ for the log-normal curve, and at $x = 50$ for the curve with the cut-off.
:::

::: solution exr:pwl-local-slopes
(a) $\ln y = -(\ln x)^{2}/18 - \ln x$. The derivative with respect to $\ln x$ is $-2 \ln x/18 - 1 = -1 - (\ln x)/9$.

(b) $\ln y = -(x - 1)/50 - \ln x$. The first term gives $x \times (-1/50) = -x/50$, and the second gives $-1$. So the local slope is $-1 - x/50$.

(c) The power law has the slope $-1.1$ everywhere. The log-normal slope goes from $-1$ at $x = 1$ to $-1 - 2.303/9 = -1.26$ at $x = 10$. The slope of the cut-off curve goes from $-1.02$ to $-1.2$. Over one decade all three slopes stay between $-1$ and $-1.26$.

(d) $-1 - (\ln x)/9 = -2$ gives $\ln x = 9$, so $x = 8100$. $-1 - x/50 = -2$ gives $x = 50$. The power law never has the slope $-2$.
:::

::: answer exr:pwl-fit-by-hand
(a) $b = 1.034$ and $a = 8.351$. (b) $s = 0.024$ and $u(b) = 0.021$. (c) The two agree. Four points over 1.5 units of magnitude fix the slope less well than 21 points over 2 units.
:::

::: solution exr:pwl-fit-by-hand
(a) $Y = \log_{10} N$ is 2.6771, 2.1443, 1.6064 and 1.1335. The means are $\bar X = 6.25$ and $\bar Y = 1.8903$. The deviations $X - \bar X$ are $-0.75$, $-0.25$, 0.25 and 0.75, so $S_{XX} = 1.25$ and $S_{XY} = -1.2922$. The slope of the line is $-1.0337$, so $b = 1.034$. Then $a = \bar Y + b \bar X = 1.8903 + 1.0337 \times 6.25 = 8.351$.

(b) The residuals are 0.0115, $-0.0045$, $-0.0255$ and 0.0185. Their squares add up to 0.001144. With $n - 2 = 2$, $s = \sqrt{0.001144/2} = 0.0239$, and $u(b) = 0.0239/\sqrt{1.25} = 0.021$.

(c) The difference from $1.030 \pm 0.007$ is 0.004, well inside the uncertainties. The 21 points of the example have $S_{XX} = 7.7$ and 19 degrees of freedom, so they fix the slope better. Neither uncertainty is honest, because the points of a cumulative count share their data.
:::

::: answer exr:pwl-residual-patterns
(a) Condition 4 fails. (b) Condition 3 fails. (c) One point is far from the line: a wrong value or a rare event.
:::

::: solution exr:pwl-residual-patterns
(a) The residuals form a bowl, so the data follow a curve on log axes, not a line. The fitted slope is the mean of a slope that changes, and it depends on the range of the data. Fit a shorter range, or a law with a bend.

(b) The spread of the residuals grows with $X$, so the scatter of $\log y$ does not have one size. The points with the most scatter pull the line too much, and $u(b)$ is wrong. Give each point a weight, or fit the range where the spread is constant.

(c) One residual is about ten times larger than the others. It may be a mistake in the data or a rare event. It pulls the line toward itself. Check the point, and fit with it and without it to see how much it changes the slope.
:::

::: answer exr:pwl-band-width
(a) $\pm 0.088$, a factor of 1.22. (b) At about 5 g and at about 1500 kg.
:::

::: solution exr:pwl-band-width
(a) $X - \bar X = -2.2032$, so the half-width is $3.18 \times 0.0360 \times \sqrt{0.2 + 4.854/12.432} = 0.1145 \times 0.768 = 0.088$. As a factor in $P$ this is $10^{0.088} = 1.22$.

(b) At $\bar X$ the root is $\sqrt{0.2}$. Twice this needs $0.2 + (X - \bar X)^{2}/S_{XX} = 0.8$. So $(X - \bar X)^{2} = 0.6 \times 12.432 = 7.46$ and $X - \bar X = \pm 2.731$. Then $X = 3.190$ or $-2.273$, which gives $m = \qty{1550}{kg}$ or $m = \qty{0.0053}{kg}$.
:::

::: answer exr:pwl-year-b
(a) The mean is 1.036 and the standard deviation 0.081. (b) 7.5. (c) No.
:::

::: solution exr:pwl-year-b
(a) The sum of the five values is 5.178, so the mean is 1.0356. The squares of the deviations add up to 0.02641. Divided by 4, this gives the variance 0.00660, so the standard deviation is 0.081.

(b) The difference is $1.128 - 0.942 = 0.186$. The combined uncertainty is $\sqrt{0.019^{2} + 0.016^{2}} = 0.0248$. The difference is $0.186/0.0248 = 7.5$ of them.

(c) The values scatter about five times more than their uncertainties say. Each point of the fit counts all the earthquakes of magnitude $M$ or more, so the points share their data. Their scatter is not independent, condition 2 fails, and least squares gives an uncertainty that is too small.
:::

::: answer exr:pwl-energy-share
(b) 71 %. (c) $b = 1.5$.
:::

::: solution exr:pwl-energy-share
(a) With $b = 1$, the earthquakes of the unit from $M + 1$ to $M + 2$ are 10 times fewer than those from $M$ to $M + 1$. Each has $10^{1.5}$ times the energy. Together they release $10^{1.5}/10 = 10^{1/2} = 3.16$ times more.

(b) Take the energy of the unit from 5 to 6 as 1. The units from 6 to 7 and from 7 to 8 give 3.16 and 10. The share of the last is $10/(1 + 3.16 + 10) = 0.71$.

(c) The ratio of (a) is $10^{1.5 - b}$ in general. It is 1 for $b = 1.5$.
:::

::: answer exr:pwl-return-times
(a) About 2.6 days, 3 months and 9 years. (b) About 14. (c) Too large.
:::

::: solution exr:pwl-return-times
(a) $N(6) = 10^{8.324 - 6.180} = 10^{2.144} = 139$ a year, so $T = 365/139 = 2.6$ days. $N(7.5) = 10^{0.599} = 3.97$ a year, so $T$ is 92 days, about 3 months. $N(9) = 10^{-0.946} = 0.113$ a year, so $T = 8.8$ years.

(b) $120 \times 0.113 = 14$.

(c) The law is fitted from 5.5 to 7.5. Above 8.5 the counts fall faster than the law, so the law predicts too many of the largest earthquakes, and 14 is too large.
:::

::: answer exr:pwl-mle-ten
(a) $2.51 \pm 0.48$. (b) $2.67 \pm 0.68$. (c) They agree, but both rest on fewer than 50 values.
:::

::: solution exr:pwl-mle-ten
(a) The logarithms of the ten values add up to 6.617. So $\hat{\alpha} = 1 + 10/6.617 = 2.51$, and $u(\hat{\alpha}) = 1.51/\sqrt{10} = 0.48$.

(b) Six values are 1.5 or more: 1.5, 3.4, 1.8, 2.6, 7.9 and 2.2. The sum of $\ln(x_i/1.5)$ is 3.595. So $\hat{\alpha} = 1 + 6/3.595 = 2.67$, and $u(\hat{\alpha}) = 1.67/\sqrt{6} = 0.68$.

(c) The difference, 0.16, is much smaller than either uncertainty. But ten values, or six, are far fewer than about 50. The exponent is poorly known, and the formula of $u(\hat{\alpha})$ holds only for large $n$. A larger $x_\text{min}$ leaves fewer values, so its result is less certain.
:::

::: answer exr:pwl-tail-moments
(c) The mean is 3 and the median 1.59.
:::

::: solution exr:pwl-tail-moments
(a) $\int_x^\infty \frac{\alpha - 1}{x_\text{min}} (x'/x_\text{min})^{-\alpha} \, \mathrm{d}x' = \left[ -(x'/x_\text{min})^{-(\alpha - 1)} \right]_x^\infty = (x/x_\text{min})^{-(\alpha - 1)}$, because the power goes to 0 at infinity for $\alpha > 1$.

(b) The mean is $\int_{x_\text{min}}^\infty x \, p(x) \, \mathrm{d}x = (\alpha - 1) x_\text{min}^{\alpha - 1} \int_{x_\text{min}}^\infty x^{1 - \alpha} \, \mathrm{d}x$. For $\alpha > 2$ the integral is $x_\text{min}^{2 - \alpha}/(\alpha - 2)$, so the mean is $x_\text{min} (\alpha - 1)/(\alpha - 2)$. For $\alpha \leq 2$ the integral does not converge.

(c) The mean is $1.5/0.5 = 3$. The median has $P(X \geq x) = 1/2$, so $x^{-1.5} = 1/2$ and $x = 2^{2/3} = 1.59$. The rare large values pull the mean up, but they do not move the median.
:::

::: answer exr:pwl-b-six
(a) $1.054 \pm 0.040$. (b) They agree. (c) 1.20, too large by about 0.15.
:::

::: solution exr:pwl-b-six
(a) $M_\text{c} = 5.95$, so $b = 0.4343/(6.362 - 5.95) = 0.4343/0.412 = 1.054$ and $u(b) = 1.054/\sqrt{697} = 0.040$.

(b) @ex:pwl-b-mle gave $1.06 \pm 0.02$ from magnitude 5.5. The difference is less than 0.01, far inside the uncertainties.

(c) $b = 0.4343/(6.362 - 6.0) = 1.20$. That is too large by 0.15, nearly four uncertainties. For magnitudes in tenths, the lower edge of the lowest tenth matters.
:::

::: answer exr:pwl-ruler
(a) 1.27. (b) About 10 000 km. (c) The map has no detail below about 1 km.
:::

::: solution exr:pwl-ruler
(a) The slope is $\log_{10}(2564/5410)/\log_{10}(160/10) = -0.324/1.204 = -0.269$, so $D_\text{f} = 1.27$.

(b) $L(1) = 5410 \times (1/10)^{-0.269} = 5410 \times 1.86 = 10\,000$ km.

(c) The line of `coastline-gb` has no detail smaller than about 1 km, and its whole length is only 7320 km. A walk along it with $G = 1$ km cannot give more than that. On a real coast a shorter opening finds more bays and rocks. So the length of a coast has a meaning only with the opening that measured it.
:::

::: answer exr:pwl-cantor
(a) $2^{k}$ pieces of length $3^{-k}$. (b) $\ln 2/\ln 3 = 0.63$. (c) $(2/3)^{k}$, which goes to 0.
:::

::: solution exr:pwl-cantor
(a) Each step doubles the number of pieces and divides their length by 3.

(b) Boxes of side $\varepsilon = 3^{-k}$ cover the $2^{k}$ pieces, so $N = 2^{k} = \varepsilon^{-\ln 2/\ln 3}$. So $D_\text{f} = \ln 2/\ln 3 = 0.63$, between a set of points and a line.

(c) The total length is $2^{k} \times 3^{-k} = (2/3)^{k}$, and it goes to 0. The set has no length, but it has infinitely many points.
:::

::: answer exr:pwl-sierpinski
(a) $3^{k}$ triangles of side $2^{-k}$. (b) $\ln 3/\ln 2 = 1.58$. (c) It goes to 0 as $(3/4)^{k}$.
:::

::: solution exr:pwl-sierpinski
(a) Each step makes three triangles of each one, with half the side.

(b) $N = 3^{k}$ at the size $\varepsilon = 2^{-k}$, so $N = \varepsilon^{-\ln 3/\ln 2}$ and $D_\text{f} = 1.58$, between a line and an area.

(c) Each step keeps 3 of 4 equal triangles, so the area falls by the factor 3/4. After $k$ steps it is $(3/4)^{k}$ of the first, and it goes to 0.
:::

::: answer exr:pwl-boxes
(a) 23 and 46. (b) 1.00. (c) Yes: the line is smooth.
:::

::: solution exr:pwl-boxes
(a) The line touches 23 boxes of the grid of 8 by 8 and 46 boxes of the grid of 16 by 16.

(b) Halving $\varepsilon$ doubles $N$, so $D = \log_{10}(46/23)/\log_{10} 2 = 1.00$.

(c) A smooth line has the dimension 1. With large boxes, for example 2 by 2, the line touches nearly every box. The count then shows the size of the square, not the shape of the line. Box counting needs boxes much smaller than the set.
:::

::: answer exr:pwl-big-ball
(a) 104 mm. (b) $\qty{0.044}{g/cm^3}$, about 5.5 % paper. (c) It falls by the factor 0.76.
:::

::: solution exr:pwl-big-ball
(a) $d = 60 \times 4^{1/2.5} = 60 \times 1.74 = 104$ mm.

(b) The volume is $\pi \times (\qty{6.0}{cm})^{3}/6 = \qty{113}{cm^3}$, so the mean density is $4.99/113 = \qty{0.044}{g/cm^3}$. That is $0.044/0.8 = 0.055$ of the density of paper.

(c) The density is $m/d^{3}$, and $d \propto m^{1/2.5}$. So it grows as $m^{1 - 3/2.5} = m^{-0.2}$. Four sheets give $4^{-0.2} = 0.76$ of the density of one.
:::

::: answer exr:pwl-outlier
(a) The lowest ball of half a sheet. (b) $2.43 \pm 0.09$. (c) About 10 mm.
:::

::: solution exr:pwl-outlier
(a) One ball of half a sheet lies at about 35 mm, near the balls of a quarter sheet. The other two lie near 45 mm. A slip of 1 cm on the scale of the caliper gives such a point.

(b) Report $2.43 \pm 0.09$, from the ball measured again. The first fit is nearer to 2.5 only by chance. Its larger uncertainty comes from the wrong point. In a real lab you do not know the true value, so you cannot pick the result that agrees with it.

(c) A residual of $-0.10$ in $\log_{10} d$ is a factor of $10^{-0.10} = 0.79$. The line gives about 45 mm at that mass, so the ball is off by about $0.21 \times 45 = 9$ mm, about 1 cm.
:::

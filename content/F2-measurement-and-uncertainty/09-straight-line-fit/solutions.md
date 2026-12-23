---
title: Solutions
---

## Check yourself

::: answer chk:lsq-ready
1. $u(T^2) = 2T\,u(T) = 2 \times 2.00 \times 0.01 = \qty{0.04}{s^2}$.
2. The mean, $c = 3$. The sum is $4 + 1 + 9 = 14$.
3. The weights are 4 and 1, so the mean is $(4 \times 4.0 + 1 \times 5.0)/5 = 4.2$, with $u = 1/\sqrt{5} = 0.447$.
4. $u^2 = 4 + 9 - 10 = 3$, so $u(x_1 + x_2) = \sqrt{3} = 1.73$.
:::

::: answer chk:lsq-linear-laws
1. Plot $h$ against $t^2$. The slope is $g/2$, and the intercept should be zero.
2. $u(T^2) = 2 \times 1.00 \times 0.004 = \qty{0.008}{s^2}$, a relative uncertainty of 0.8 percent, twice that of $T$.
3. $u(\ln R) = u(R)/R$ grows from $2/400 = 0.005$ to $2/25 = 0.08$, by a factor of 16.
:::

::: answer chk:lsq-least-squares
1. $\bar{x} = 1$ and $\bar{y} = 8/3$. The centred sums are 3 and 2, so $B = 1.5$ and $A = 8/3 - 1.5 = 7/6 = 1.1667$.
2. At $x = 1$ the line gives $7/6 + 3/2 = 8/3 = \bar{y}$. The residuals are $-1/6$, $+1/3$ and $-1/6$, which add to zero.
3. Then $\sum (x_i - \bar{x})^2 = 0$, so @eq:lsq-b-centred divides by zero. Every line through the centroid has the same $S$, and the points cannot choose a slope.
:::

::: answer chk:lsq-weighted
1. The weights go as $1/u^2$, so the point with $u = 0.5$ has 16 times the weight of the other.
2. A common factor $w$ multiplies every sum in @eq:lsq-normal-w, and it cancels. What remains are the equations of @eq:lsq-normal.
3. No. The $u$ of a point comes from how it was measured, not from where it falls. Raise it only for a cause you can name, such as a slip in the reading, as in Chapter 8.
:::

::: answer chk:lsq-parameter-uncertainty
1. The weights are 100, so $W = 400$, $\bar{x}_\mathrm{w} = 2.5$ and $S_{xx} = 500$. Then $u(B) = 1/\sqrt{500} = 0.0447$, $u(A) = \sqrt{1/400 + 6.25/500} = 0.1225$, and $u(A, B) = -2.5/500 = -0.005$, so $r(A, B) = -0.913$.
2. For $u(B)$, as far from the centroid as the law allows, which raises $S_{xx}$ the most. For $u(y_0)$ at $x_0 = 2.5$, at $x = 2.5$ itself: it raises $W$ and keeps the centroid at $x_0$.
3. By @eq:lsq-u-ab, $u(A, B) = -\bar{x}_\mathrm{w}/S_{xx}$, and the shift makes $\bar{x}_\mathrm{w} = 0$.
:::

::: answer chk:lsq-residuals
1. No. All six lie within $\pm 2$, and the signs change three times with no arch or trend. The sum of their squares is 3.11 for four degrees of freedom.
2. $B\,u(x) = \qty{0.03}{V}$, so $u_\mathrm{eff} = \sqrt{0.04^2 + 0.03^2} = \qty{0.05}{V}$. The condition is not met: $B\,u(x)$ is three quarters of $u(y)$.
3. The forced fit has one parameter, so no information goes to the intercept. But its model is wrong, and its small $u$ describes a wrong slope.
:::

::: answer chk:lsq-millikan
1. $P_\mathrm{s} = -A_1/B_1$ depends on both parameters. The readings lie far from $P = 0$, so the errors of $A_1$ and $B_1$ are almost fully correlated and largely cancel in the ratio. Without the covariance, $u(P_\mathrm{s})$ comes out 10 to 20 times too large for the first lines.
2. The line 2535 Å, with $u(P_\mathrm{s}) = \qty{0.034}{V}$, the largest of the six. It gets 4.5 percent of the weight.
3. No. It shows that the program computes the formulas right. The residual plot and $\chi^2$ of your own data test the model.
:::

## Lines and least squares

::: answer exr:lsq-predict-check
(a) At the weighted centroid, $L = \qty{0.737}{m}$, where $u(y_0) = \qty{0.00289}{s^2}$; it is $\qty{0.00605}{s^2}$ at $L = 0$ and $\qty{0.00622}{s^2}$ at 1.5 m. (b) By 2.3 percent. (c) The test of $A$ against zero, with the residual plot.
:::

::: solution exr:lsq-predict-check
(a) By @eq:lsq-band, $u^2(y_0) = 1/W + (x_0 - \bar{x}_\mathrm{w})^2/S_{xx}$ is smallest at $x_0 = \bar{x}_\mathrm{w} = \qty{0.737}{m}$, where $u = 1/\sqrt{W} = \qty{0.00289}{s^2}$. The short lengths have the most weight, so the centroid lies left of the middle, 0.9 m. (b) The eighteen points still have their mean at 0.9 m, so $S_{xx}$ grows from 1.008 to 1.055. Then $u(B)$ falls by the factor $\sqrt{1.008/1.055} = 0.977$, only 2.3 percent. (c) The free fit gives $A = \qty{0.3268}{s^2}$ with $u = \qty{0.0060}{s^2}$, 54 times its $u$ from zero. Forcing it to zero is wrong, and @ex:lsq-origin shows the damage.
:::

::: answer exr:lsq-linearize
(a) $\ln R$ against $t$: $A = \ln R_0$, $B = -\lambda$. (b) $1/d_\mathrm{i}$ against $1/d_\mathrm{o}$: $A = 1/f$, $B = -1$. (c) $T^2$ against $m$: $B = 4\pi^2/k$, $A = 4\pi^2 m_\mathrm{s}/k$. (d) $\qty{0.022}{m^{-1}}$.
:::

::: solution exr:lsq-linearize
(a) Take the logarithm: $\ln R = \ln R_0 - \lambda t$. (b) $1/d_\mathrm{i} = 1/f - 1/d_\mathrm{o}$, a line of slope $-1$; its intercept gives $f$. (c) Square: $T^2 = (4\pi^2/k)\,m + 4\pi^2 m_\mathrm{s}/k$, so $k = 4\pi^2/B$ and $m_\mathrm{s} = A/B$. (d) $u(1/d) = u(d)/d^2 = 0.002/0.09 = \qty{0.0222}{m^{-1}}$, a relative $u$ of 0.67 percent, the same as that of $d$.
:::

::: answer exr:lsq-normal-derive
(a) Divide the first normal equation by $n$: $\bar{y} = A + B\bar{x}$. (b) @eq:lsq-b-centred. (c) The first normal equation says $\sum d_i = 0$, and the second says $\sum x_i d_i = 0$.
:::

::: solution exr:lsq-normal-derive
(a) The first equation of @eq:lsq-normal is $\sum y_i = nA + B\sum x_i$. Divided by $n$ it reads $\bar{y} = A + B\bar{x}$, so the centroid lies on the line. (b) Put $A = \bar{y} - B\bar{x}$ into $\sum_i x_i (y_i - A - Bx_i) = 0$: $\sum_i x_i \left[(y_i - \bar{y}) - B(x_i - \bar{x})\right] = 0$. Since $\sum_i (y_i - \bar{y}) = 0$ and $\sum_i (x_i - \bar{x}) = 0$, you may replace the first $x_i$ by $x_i - \bar{x}$, and $B$ follows. (c) The two normal equations are $\partial S/\partial A = -2\sum d_i = 0$ and $\partial S/\partial B = -2\sum x_i d_i = 0$.
:::

::: answer exr:lsq-origin-derive
(a) $B = \sum w_i x_i y_i / \sum w_i x_i^2$. (b) $u(B) = (\sum w_i x_i^2)^{-1/2}$. (c) $\sum w_i x_i^2 = S_{xx} + W\bar{x}_\mathrm{w}^2 \ge S_{xx}$.
:::

::: solution exr:lsq-origin-derive
(a) $\mathrm{d}\chi^2/\mathrm{d}B = -2\sum_i w_i x_i (y_i - Bx_i) = 0$ gives @eq:lsq-origin. (b) $B = \sum_i c_i y_i$ with $c_i = w_i x_i / \sum_k w_k x_k^2$. Then $u^2(B) = \sum_i c_i^2/w_i = \sum_i w_i x_i^2 / (\sum_k w_k x_k^2)^2 = 1/\sum_k w_k x_k^2$. (c) Write $x_i = (x_i - \bar{x}_\mathrm{w}) + \bar{x}_\mathrm{w}$; the cross term vanishes, so the sum exceeds $S_{xx}$ by $W\bar{x}_\mathrm{w}^2$, and $u(B)$ of the forced line is smaller. That $u$ is right only if the true intercept is zero. If it is not, the forced slope is wrong by far more than its $u$, as for the pendulum.
:::

## Weighted fits

::: answer exr:lsq-ohm
(a) $R = \qty{47.20}{\Omega}$ with $u = \qty{0.32}{\Omega}$. (b) $A = \qty{-0.0028}{V}$ with $u = \qty{0.0105}{V}$; yes. (c) $\chi^2 = 6.53$ for 3 degrees of freedom. (d) No: $u_\mathrm{eff}$ grows by 2.7 percent.
:::

::: solution exr:lsq-ohm
(a) All the weights are $1/0.010^2 = \qty{10000}{V^{-2}}$, so $W = 50000$ and $\bar{I} = \qty{0.030}{A}$. The centred sums give $S_{xx} = \qty{10}{A^2 V^{-2}}$ and $B = 0.0472/0.001 = \qty{47.2}{\Omega}$, with $u(B) = 1/\sqrt{10} = \qty{0.316}{\Omega}$. (b) $A = 1.4132 - 47.2 \times 0.030 = \qty{-0.0028}{V}$ and $u^2(A) = 1/50000 + 0.0009/10$, so $u(A) = \qty{0.0105}{V}$. $A$ is $-0.27$ of its $u$ from zero, so it is compatible with zero. (c) The sum 6.53 is larger than 3, the value expected on average, but Chapter 10 shows that such a sum is not rare. (d) $B\,u(I) = 47.2 \times 0.00005 = \qty{0.00236}{V}$, so $u_\mathrm{eff} = \sqrt{0.010^2 + 0.00236^2} = \qty{0.01027}{V}$. All weights change by the same factor, so $R$ stays and its $u$ grows by 2.7 percent.
:::

::: answer exr:lsq-cooling
(a) $\tau = \qty{15.083}{min}$ with $u = \qty{0.087}{min}$, and $\theta_0 = 49.8$ K. (b) $\tau = \qty{15.022}{min}$, 0.7 of $u$ lower. (c) The early points, where $\theta$ is largest.
:::

::: solution exr:lsq-cooling
(a) The excess runs from 49.6 K to 13.0 K, and $u(\ln\theta) = 0.2/\theta$ runs from 0.0040 to 0.0154. The weighted fit gives $B = -1/\tau$, so $\tau = -1/B = \qty{15.083}{min}$ and $u(\tau) = u(B)/B^2 = \qty{0.087}{min}$. Then $\theta_0 = e^A = 49.79$ K. The fit has $\chi^2 = 9.63$ for 9 degrees of freedom, which passes. (b) Equal weights give $\tau = \qty{15.022}{min}$. The difference is small here, but equal weights let the late points, which are the least sure, count as much as the early ones. (c) The weight goes as $\theta^2$, so the first point has $(49.6/13.0)^2 = 14.6$ times the weight of the last.
:::

::: answer exr:lsq-centring
(a) The centred line passes through $(0, \bar{y})$. (b) $u(A') = \qty{0.627}{mm}$. (c) $u(A) = \qty{1.471}{mm}$, as before.
:::

::: solution exr:lsq-centring
(a) With $m'$ measured from $\bar{m}$, the line through the centroid meets $m' = 0$ at $\bar{y} = \qty{0.3972}{m}$, and $u(A', B) = -\bar{x}'s^2/S_{xx} = 0$ since $\bar{x}' = 0$. (b) $u(A') = s/\sqrt{n} = 1.402/\sqrt{5} = \qty{0.627}{mm}$. (c) $A = A' - B\bar{m}$, with $A'$ and $B$ independent, so $u^2(A) = 0.627^2 + (0.300 \times 4.435)^2 = 0.393 + 1.770$ mm², and $u(A) = \qty{1.471}{mm}$.
:::

::: answer exr:lsq-design
(a) The even design has a $u(B)$ 1.46 times that of the design with the ends. (b) Only spread points can show that the law is a line.
:::

::: solution exr:lsq-design
(a) With a common $u$, $u(B) \propto 1/\sqrt{S_{xx}}$. The even design has $S_{xx} = 2(0.6^2 + 0.36^2 + 0.12^2) = \qty{1.008}{m^2}$, and the ends have $6 \times 0.6^2 = \qty{2.16}{m^2}$. The ratio is $\sqrt{2.16/1.008} = 1.46$. (b) Two clusters fit any curve as well as a line, so their residuals cannot test the model. Points between the ends can show a curve that a line cannot follow. A smooth term like the size of the phone in @exr:lsq-phone-size hides in the line even then, so correct it before the fit.
:::

## Residuals and models

::: answer exr:lsq-residual-plots
(a) Nothing. (b) A wrong model. (c) The $u$ of the points on the right is too small. (d) One point needs a look.
:::

::: solution exr:lsq-residual-plots
(a) Random scatter within $\pm 2$ is what a right model with right $u$ gives. (b) A U says that the data curve and the line does not; try another linearization, as for $T$ against $L$. (c) A funnel says that the $u$ grows with $x$; find out why, and give each point its own $u$. (d) A point at $+6$ is far too rare to be chance. Check its record for a cause; drop it only if you find one, and report it either way.
:::

::: answer exr:lsq-eye
(a) Near $B = 0.8$ and $A = 1.4$, depending on the reader. (b) $A = 1.45 \pm 0.31$ and $B = 0.779 \pm 0.062$. (c) For most readers, within one $u(B)$.
:::

::: solution exr:lsq-eye
(b) With equal weights $1/0.40^2$, the fit gives $A = 1.449$ with $u = 0.312$, $B = 0.7786$ with $u = 0.0617$, and $\chi^2 = 9.74$ for 6 degrees of freedom. The points were made from the line $1.20 + 0.85x$, which lies within about $1.2\,u$ of both values. (c) A line by eye is often as close as this for clean points, but it has no $u$, and two readers draw two lines.
:::

::: answer exr:lsq-effective-variance
(a) $u^2(d_i) = u^2(y_i) + B^2 u^2(x_i)$. (b) $u_\mathrm{eff} = \qty{0.00550}{s^2}$, 7.4 percent above $u(T^2)$. (c) Its error is the same for every point.
:::

::: solution exr:lsq-effective-variance
(a) The sensitivities of $d_i$ are $+1$ to $y_i$ and $-B$ to $x_i$, and the errors are independent. (b) $B\,u(L) = 4.022 \times 0.0005 = \qty{0.00201}{s^2}$, so $u_\mathrm{eff} = \sqrt{0.00512^2 + 0.00201^2} = \qty{0.00550}{s^2}$. (c) An error shared by all points is not independent. A tape short by 1 mm moves every $L$ by 1 mm; the fit absorbs it in $c$, and $g$ does not change.
:::

::: answer exr:lsq-phone-size
(a) $r_\mathrm{g} = \qty{0.0510}{m}$. (b) About $\qty{0.0276}{s^2}$ at 0.380 m and $\qty{0.0066}{s^2}$ at 1.580 m. (c) The shortest point rises by 5.0 times its $u_\mathrm{eff}$, but no residual moves by more than 0.55 of its $u_\mathrm{eff}$. The fit hides the term in $A$ and $B$. (d) Subtract $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$ from each $T^2$ before the fit, with $\ell = L + c$.
:::

::: solution exr:lsq-phone-size
(a) $r_\mathrm{g}^2 = (0.160^2 + 0.075^2)/12 = \qty{0.002602}{m^2}$, so $r_\mathrm{g} = \qty{0.0510}{m}$. (b) With $g = \qty{9.81}{m/s^2}$, the extra term at the shortest length is $(4\pi^2/g)\,r_\mathrm{g}^2/\ell = 39.478 \times 0.002602/(9.81 \times 0.380) = \qty{0.0276}{s^2}$. At 1.580 m it is $\qty{0.0066}{s^2}$. (c) The ratio $0.0276/0.0055$ is 5.0, so the shortest point would sit five standard uncertainties above the old line. But the term falls smoothly with $\ell$, and a line follows most of it. Add it to the six $T^2$ of the lab and refit with the same weights. Then $g$ rises by $\qty{0.045}{m/s^2}$, 2.5 times $u(g)$, and $c$ by 7.9 mm. No residual moves by more than 0.55 of its $u_\mathrm{eff}$, so the residual plot cannot show the term. (d) Subtract $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$ from each $T^2$ before the fit. Take $\ell = L + c$, with $c$ from balancing the bag on a pencil, as in Chapter 5. The term is small, so $g = \qty{9.81}{m/s^2}$ is good enough inside it. The rigid plate is a model too. On a flexible thread the bag turns a little more than the thread, and the true term is a few percent larger. It is 0.0295 against 0.0276 s² at 0.380 m, and 0.0068 against 0.0066 s² at 1.580 m.
:::

::: hint exr:lsq-phone-size
$r_\mathrm{g}^2 = (0.160^2 + 0.075^2)/12 = \qty{0.00260}{m^2}$. The extra $T^2$ is $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$; it is near $\qty{0.028}{s^2}$ at 0.380 m. For (c), add the term to the six $T^2$ of the lab, refit, and compare the residuals.
:::

## Millikan, Norris and the lab

::: answer exr:lsq-millikan-five
(a) $h/e = (4.159 \pm 0.051) \times 10^{-15}$ V s. (b) $(4.170 \pm 0.107) \times 10^{-15}$ V s. (c) The unweighted $u$, which doubles.
:::

::: solution exr:lsq-millikan-five
(a) The weighted slope hardly moves, from 4.1588 to $4.1590 \times 10^{-15}$ V s, because the line 2535 Å had 4.5 percent of the weight. Its $u$ grows from 0.043 to 0.051 because the frequencies now span less. (b) With equal weights the slope moves from 4.171 to $4.170 \times 10^{-15}$ V s, and $u$ grows from 0.057 to 0.107. The last line set a third of the span of $\nu$, and equal weights counted it fully. (c) Both slopes remain within one $u$ of the exact $4.1357 \times 10^{-15}$ V s.
:::

::: answer exr:lsq-norris
(a) The values of @sec:lsq-millikan. (b) Between 13.3 and 14.4 digits for the centred formulas. (c) The uncentred sums keep only 8.9 digits of the slope; the centred fit keeps 14.0.
:::

::: solution exr:lsq-norris
(a) $A = -0.262323073774$, $B = 1.00211681802045$, $u(A) = 0.232818234301$, $u(B) = 0.000429796848200$ and $s = 0.884796396144$. (b) A good program reproduces every certified value to at least 13 digits. (c) The shift adds $10^6$ to every $x$, so $\sum x^2$ is near $3.6 \times 10^{13}$, and $n\sum x^2 - (\sum x)^2$ is a small difference of two huge numbers. About five digits are lost. The centred sums never form the huge numbers, so they keep their digits.
:::

::: answer exr:lsq-seconds
(a) $L_\mathrm{s} = \qty{0.91318}{m}$. (b) $\qty{0.00081}{m}$ with the covariance and $\qty{0.00234}{m}$ without. (c) $L_\mathrm{s}$ lies among the points, far from $L = 0$.
:::

::: solution exr:lsq-seconds
(a) $L_\mathrm{s} = (4 - A)/B = (4 - 0.327035)/4.022173 = \qty{0.913179}{m}$. (b) The sensitivities are $-1/B$ to $A$ and $-L_\mathrm{s}/B$ to $B$, so $u^2(L_\mathrm{s}) = [u^2(A) + L_\mathrm{s}^2 u^2(B) + 2L_\mathrm{s}\,u(A, B)]/B^2$. The three terms are $4.104 \times 10^{-5}$, $4.728 \times 10^{-5}$ and $-7.765 \times 10^{-5}$ s⁴, which leave $1.067 \times 10^{-5}$ s⁴. So $u(L_\mathrm{s}) = \qty{0.00081}{m}$, and without the last term $\qty{0.00234}{m}$. (c) $A$ is the value of the line at $L = 0$, far from the points. Its error is mostly the error of the slope times the distance. Near the centroid these two errors cancel, and only the covariance knows it.
:::

::: answer exr:lsq-lab-own
The answers depend on your readings. A good report gives $g$ and $c$ with $u$ and $r(g, c)$, a residual plot, and a prediction with $\zeta$.
:::

::: solution exr:lsq-lab-own
Follow @sec:lsq-pendulum-lengths-lab. Expect $u(g)$ near $\qty{0.02}{m/s^2}$ and $r(g, c)$ near $+0.9$ with six lengths. Subtract the term of the phone size before the fit (@exr:lsq-phone-size), since the residuals will not show it. The prediction passes if $\lvert\zeta\rvert \le 2$.
:::

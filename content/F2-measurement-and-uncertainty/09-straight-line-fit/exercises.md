---
title: Exercises
---

## Lines and least squares

::: exercise exr:lsq-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) For the weighted pendulum line, where is $u(y_0)$ smallest, and what is it there? Compare it with $u(y_0)$ at $L = 0$ and at $L = \qty{1.5}{m}$. (b) Six points spread from 0.3 m to 1.5 m have $S_{xx} = \qty{1.008}{m^2}$ about their mean, in units of a common weight. Twelve more points spread evenly from 0.8 m to 1.0 m add $\qty{0.0473}{m^2}$. By how much does $u(B)$ fall? (c) Which test of @sec:lsq-residuals tells you whether to force the line through the origin?
:::

::: exercise exr:lsq-linearize {level=1 kind=derivation}
Rewrite each law as a line $y = A + Bx$. Name $y$ and $x$, and give $A$ and $B$ in terms of the constants. (a) The count rate of a radioactive source, $R = R_0 e^{-\lambda t}$. (b) The thin lens, $1/d_\mathrm{o} + 1/d_\mathrm{i} = 1/f$, with the distances of the object and the image measured. (c) The period of a mass on a spring, $T = 2\pi\sqrt{(m + m_\mathrm{s})/k}$, where $m_\mathrm{s}$ is an unknown share of the mass of the spring. (d) For (b), the image distance is 0.300 m with $u = \qty{0.002}{m}$. Find $u(1/d_\mathrm{i})$.
:::

::: exercise exr:lsq-normal-derive {level=2 kind=derivation}
(a) From the normal equations @eq:lsq-normal, show that the fitted line passes through the centroid $(\bar{x}, \bar{y})$. (b) Use (a) to eliminate $A$, and derive @eq:lsq-b-centred. (c) Show that the residuals of a least-squares line sum to zero, and that $\sum_i x_i d_i = 0$.
:::

::: exercise exr:lsq-origin-derive {level=2 kind=derivation}
A line through the origin is $y = Bx$. (a) Minimize $\chi^2 = \sum_i w_i (y_i - Bx_i)^2$ and derive $B$ of @eq:lsq-origin. (b) Write $B$ as $\sum_i c_i y_i$ and derive $u(B)$. (c) Show that $u(B)$ of the forced line is never larger than $u(B)$ of the free line with the same points. Say why that smaller $u$ can mislead.
:::

## Weighted fits

::: exercise exr:lsq-ohm {level=1 kind=computation}
A resistor carries five currents set by a supply, and a voltmeter reads the voltage across it (@fig:lsq-exr-ohm). Each voltage has $u = \qty{0.010}{V}$, and the currents are taken as exact. The readings are simulated.

| $I$ (mA) | 10 | 20 | 30 | 40 | 50 |
| --- | --- | --- | --- | --- | --- |
| $V$ (V) | 0.456 | 0.960 | 1.408 | 1.892 | 2.350 |

(a) Fit $V = A + RI$ and find $R$ with its standard uncertainty. (b) Is $A$ compatible with zero? (c) Find $\chi^2$, and compare it with its degrees of freedom. (d) The currents have $u = \qty{0.05}{mA}$ after all. Does that change the fit?
:::

::: figure fig:lsq-exr-ohm {fig=f2-09-exr-ohm width=0.8}
The circuit of @exr:lsq-ohm: a supply, an ammeter and a resistor in a loop, with a voltmeter across the resistor. Beside it, the five simulated readings of voltage against current, from 10 mA to 50 mA, with bars of $\pm \qty{0.010}{V}$, too short to show beyond the dots.
:::

::: exercise exr:lsq-cooling {level=2 kind=data}
A cup of water cools in a room at 20.0 °C, and a thermometer with $u = 0.2$ °C reads it every 2 minutes. The readings are simulated.

| $t$ (min) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| reading (°C) | 69.6 | 63.6 | 58.5 | 53.6 | 49.1 | 45.5 | 42.7 | 39.6 | 37.1 | 35.3 | 33.0 |

(a) Form the excess $\theta$ over the room, and fit $\ln\theta = \ln\theta_0 - t/\tau$ with the weights of @eq:lsq-u-ln. Find $\tau$ with its standard uncertainty, and $\theta_0$. (b) Fit again with equal weights, and compare $\tau$. (c) Which points does the weighted fit trust most, and why?
:::

::: exercise exr:lsq-centring {level=2 kind=computation}
Refit the spring of @ex:lsq-spring with the shifted mass $m' = m - \qty{0.300}{kg}$. (a) Show that the new intercept is $\bar{y} = \qty{0.3972}{m}$ and that $u(A', B) = 0$. (b) With $s = \qty{1.402}{mm}$, find $u(A')$. (c) Recover $u(A)$ at $m = 0$ from $u(A')$ and $u(B) = \qty{0.004435}{m/kg}$, and compare it with @sec:lsq-parameter-uncertainty.
:::

::: exercise exr:lsq-design {level=2 kind=computation}
You may place six lengths between 0.3 m and 1.5 m, each with the same $u(T^2)$ (@fig:lsq-exr-design). (a) Compare $u(B)$ for six lengths spread evenly with $u(B)$ for three lengths at each end. (b) The design with the ends gives the smaller $u(B)$. Why does the lab of @sec:lsq-pendulum-lengths-lab still spread its lengths?
:::

::: figure fig:lsq-exr-design {fig=f2-09-exr-design width=0.8}
Two designs for the lengths of @exr:lsq-design, on one axis of length from 0.3 m to 1.5 m. Above: six dots spread evenly. Below: three dots stacked at 0.3 m and three at 1.5 m.
:::

## Residuals and models

::: exercise exr:lsq-residual-plots {level=1 kind=context}
@fig:lsq-exr-residuals shows four residual plots of simulated fits, in units of the standard uncertainty of the points. For each, say what is wrong, if anything, and what you would do next.
:::

::: figure fig:lsq-exr-residuals {fig=f2-09-exr-residuals width=1}
Four residual plots for @exr:lsq-residual-plots, each with twelve simulated points against $x$ and a grey band from $-1$ to $+1$. (a) The points scatter within about $\pm 2$ with no pattern. (b) The points form a U, high at both ends and low in the middle. (c) The points scatter within about $\pm 1$ on the left and within about $\pm 4$ on the right. (d) Eleven points scatter within $\pm 2$, and one lies at $+6$.
:::

::: exercise exr:lsq-eye {level=1 kind=estimation}
@fig:lsq-exr-eye shows eight simulated points, each with $u = 0.40$, at $x = 1$ to 8. The values of $y$ are 2.87, 2.73, 3.65, 3.80, 5.83, 5.90, 6.76 and 8.08. (a) Lay a ruler on the figure, draw the best line by eye, and read its slope and intercept. (b) Fit the line by least squares and find $A$, $B$ and their standard uncertainties. (c) How far is your line by eye from the fit, in units of $u(B)$?
:::

::: figure fig:lsq-exr-eye {fig=f2-09-exr-eye width=0.8}
Eight simulated points for @exr:lsq-eye, $y$ against $x$ from 1 to 8, each with a bar of $\pm 0.40$, on a fine grid. The points rise from about 2.9 to about 8.1.
:::

::: exercise exr:lsq-effective-variance {level=2 kind=derivation}
(a) A point has independent errors in $x_i$ and $y_i$. Use the law of propagation on $d_i = y_i - A - Bx_i$, with $A$ and $B$ held fixed, to derive $u_\mathrm{eff}^2 = u^2(y_i) + B^2 u^2(x_i)$. (b) For the pendulum at $L = \qty{0.300}{m}$, $u(T^2) = \qty{0.00512}{s^2}$, $u(L) = \qty{0.0005}{m}$ and $B = \qty{4.022}{s^2/m}$. Find $u_\mathrm{eff}$ and the percentage by which it exceeds $u(T^2)$. (c) Why does a tape that is short by 1 mm at every length not belong in $u(x_i)$?
:::

::: exercise exr:lsq-phone-size {level=3 kind=estimation}
The lab treats the phone as a point. Suppose instead that the phone, 0.160 m by 0.075 m, swings as a rigid plate about the pivot (@fig:lsq-exr-phone). A rigid body with the radius of gyration $r_\mathrm{g}$ about its centre of mass has $T^2 = (4\pi^2/g)(\ell + r_\mathrm{g}^2/\ell)$, as in @sec:bdg-measurement-model. A thin plate of sides $a$ and $b$ has $r_\mathrm{g}^2 = (a^2 + b^2)/12$. (a) Find $r_\mathrm{g}$. (b) Find the extra $T^2$ at the shortest length, $\ell = \qty{0.380}{m}$, and at the longest, $\ell = \qty{1.580}{m}$. (c) Compare them with $u_\mathrm{eff} = \qty{0.0055}{s^2}$ at the shortest length. Would the residual plot of the lab show the term? (d) How would you correct the readings of the lab for this effect?
:::

::: figure fig:lsq-exr-phone {fig=f2-09-exr-phone width=0.7}
The phone of @exr:lsq-phone-size as a rectangle 0.160 m by 0.075 m, hanging by two threads from a pivot. A dashed line runs from the pivot to the centre of the rectangle and is labelled $\ell$.
:::

## Millikan, Norris and the lab

::: exercise exr:lsq-millikan-five {level=2 kind=data}
Drop the line 2535 Å from Millikan's six stopping readings of @sec:lsq-millikan. (a) Refit the other five with the weights of @eq:lsq-u-ps, and find $h/e$ with its $u$. (b) Refit them with equal weights and $s$. (c) Which fit changes more when the line is dropped, and why?
:::

::: exercise exr:lsq-norris {level=2 kind=data}
Take the Norris data set from NIST [@nist-strd-norris], the file `data/F2/nist-strd-norris/` of this book. (a) Fit it with your own program or a spreadsheet, and find $A$, $B$, $u(A)$, $u(B)$ and $s$. (b) For each, count the significant digits that agree with the certified value, $-\log_{10}$ of the relative error. (c) Repeat (a) with $x$ replaced by $x + 10^6$, and explain what happens to the slope.
:::

::: exercise exr:lsq-seconds {level=2 kind=computation}
A seconds pendulum has the period 2 s. Use the lab result $A = \qty{0.327035}{s^2}$, $B = \qty{4.022173}{s^2/m}$, $u(A) = \qty{0.0064064}{s^2}$, $u(B) = \qty{0.0075298}{s^2/m}$ and $u(A, B) = \qty{-4.2515e-5}{s^4/m}$ (@fig:lsq-exr-seconds). (a) Find the length $L_\mathrm{s}$ that gives $T^2 = \qty{4}{s^2}$. (b) Find $u(L_\mathrm{s})$, with and without the covariance. (c) Why is the covariance so important here?
:::

::: figure fig:lsq-exr-seconds {fig=f2-09-exr-seconds width=0.8}
The fitted line of the simulated lab, $T^2$ against $L$ from 0.8 m to 1.0 m, with its band of $\pm u(y_0)$, which at this scale is thinner than the line. A horizontal dashed line at $T^2 = \qty{4}{s^2}$ meets the line, and a vertical dashed line drops from there to the axis of $L$, labelled $L_\mathrm{s}$.
:::

::: exercise exr:lsq-lab-own {level=2 kind=context}
Do the lab of @sec:lsq-pendulum-lengths-lab with your own phone. (a) Report $g$ and $c$ with their standard uncertainties and their correlation. (b) Draw the residual plot, and say whether the model passes. (c) Predict the period at a length you did not use, with its $u$, and test the prediction by the method of @sec:cmb-two-results.
:::

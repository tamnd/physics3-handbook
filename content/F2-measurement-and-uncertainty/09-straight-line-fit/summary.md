---
title: Summary
---

- A linearized law is a law rewritten so that two measured quantities lie on a line $y = A + Bx$. The pendulum gives $T^2 = (4\pi^2/g)(L + c)$, cooling gives $\ln\theta$ against $t$, and the photoelectric effect gives the stopping potential against $\nu$. The new variables carry new uncertainties: $u(T^2) = 2T\,u(T)$ and $u(\ln\theta) = u(\theta)/\theta$.
- Least squares chooses $A$ and $B$ to make the sum of squared residuals $S = \sum_i d_i^2$ smallest, with $d_i = y_i - A - Bx_i$. Setting both derivatives to zero gives two normal equations, so $B = \sum (x_i - \bar{x})(y_i - \bar{y}) / \sum (x_i - \bar{x})^2$ and $A = \bar{y} - B\bar{x}$. The spring gives $B = \qty{0.487}{m/kg}$, and its line through the end points has a larger $S$.
- When the points have different uncertainties, the weighted least-squares fit makes $\chi^2 = \sum_i w_i d_i^2$ smallest, with $w_i = 1/u^2(y_i)$. It assumes a right model, $x_i$ known much better than $y_i$, independent errors and right $u(y_i)$. The simulated pendulum gives $B = \qty{4.0224}{s^2/m}$ and $g = \qty{9.8146}{m/s^2}$; its shortest length has 32 percent of the weight.
- The fit parameters are sums of the $y_i$, so the law of propagation gives $u^2(B) = 1/S_{xx}$, $u^2(A) = 1/W + \bar{x}_\mathrm{w}^2/S_{xx}$ and the covariance of the fit parameters $u(A, B) = -\bar{x}_\mathrm{w}/S_{xx}$. With unknown equal $u$, the scale comes from $s = \sqrt{\sum d_i^2/(n - 2)}$. A value $y_0$ predicted at $x_0$ needs the covariance. Its $u$ is smallest at the weighted centroid, and at $L = \qty{2.0}{m}$ the covariance lowers it from 0.0156 to 0.0096 s².
- A residual plot in units of $u(y_i)$ tests the model: random scatter within about $\pm 2$, no arch, no trend. When $x$ also has an uncertainty, the effective variance $u_\mathrm{eff}^2 = u^2(y) + B^2 u^2(x)$ replaces $u^2(y)$. Force the line through the origin only when physics and instrument both make the intercept zero: the forced pendulum gives $g_0 = \qty{9.053}{m/s^2}$ and $\chi^2 = 2608$.
- Millikan's sodium readings of 1916 give six stopping readings from first fits, with uncertainties of 0.014 to 0.034 V when the covariance is kept. The weighted fit gives $h/e = (4.159 \pm 0.043) \times 10^{-15}$ V s, 0.54 of its $u$ from the exact value, with $r(A, B) = -0.976$ and $\chi^2 = 8.35$ for 4 degrees of freedom. The fit of this chapter reproduces the certified NIST results for Norris to at least 13 significant digits, which tests the arithmetic but not the model. Its residuals spread wider at large $x$, so equal weights do not suit it best.
- In the simulated lab a phone swings at six lengths from 0.300 m to 1.500 m. The fit with $u_\mathrm{eff}$ gives $g = 9.815(18)\ \mathrm{m/s^2}$ and $c = 81.3(1.7)$ mm, with $r(g, c) = +0.90$. The predicted period at 0.900 m is $\qty{1.98670}{s}$ with $u = \qty{0.00081}{s}$, three times smaller than without the covariance. The size of the phone would hide in the parameters. It raises $g$ by $\qty{0.045}{m/s^2}$ and $c$ by 7.9 mm, yet moves no residual by more than 0.55 $u_\mathrm{eff}$. So subtract it from each $T^2$ before the fit.
- Six wrong ideas turn up often. The end-point line is worse than the fit, and a law with no constant term does not mean a line through the origin. More points help less than a wider spread, and the slope's $u$ comes from the weights, not the scatter. The slope and the intercept are correlated, and a high $r$ does not mean a good fit.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x_i$ | the $x$ of the $i$th point of a straight-line fit | @sec:lsq-linear-laws |
| $y_i$ | the $y$ of the $i$th point of a straight-line fit | @sec:lsq-linear-laws |
| $A$ | the intercept of the fitted line | @sec:lsq-linear-laws |
| $B$ | the slope of the fitted line | @sec:lsq-linear-laws |
| $T$ | the period of the pendulum | @sec:lsq-linear-laws |
| $\ell$ | the length of a simple pendulum, pivot to centre of mass | @sec:lsq-linear-laws |
| $L$ | the measured length, pivot to the top of the bag | @sec:lsq-linear-laws |
| $c$ | the distance from the top of the bag to the centre of mass | @sec:lsq-linear-laws |
| $d_i$ | the residual of the $i$th point, $y_i - A - Bx_i$ | @sec:lsq-least-squares |
| $S$ | the sum of the squared residuals | @sec:lsq-least-squares |
| $w_i$ | the weight of the $i$th point, $1/u^2(y_i)$ | @sec:lsq-weighted |
| $W$ | the sum of the weights $w_i$ | @sec:lsq-weighted |
| $\chi^2$ | the weighted sum of the squared residuals of a fit | @sec:lsq-weighted |
| $\bar{x}_\mathrm{w}$ | the weighted mean of the $x_i$, the centroid of a fit | @sec:lsq-weighted |
| $\bar{y}_\mathrm{w}$ | the weighted mean of the $y_i$, the centroid of a fit | @sec:lsq-weighted |
| $S_{xx}$ | the weighted sum of squares of $x_i - \bar{x}_\mathrm{w}$ | @sec:lsq-weighted |
| $u(A, B)$ | the covariance of the intercept and the slope | @sec:lsq-parameter-uncertainty |
| $r(A, B)$ | the correlation coefficient of the intercept and the slope | @sec:lsq-parameter-uncertainty |
| $s$ | the scatter of the points about the line, $\sqrt{\sum d_i^2/(n - 2)}$ | @sec:lsq-parameter-uncertainty |
| $x_0$ | a chosen value of $x$ | @sec:lsq-parameter-uncertainty |
| $y_0$ | the value of the fitted line at $x_0$ | @sec:lsq-parameter-uncertainty |
| $u_\mathrm{eff}$ | the effective standard uncertainty of a point with errors in $x$ and $y$ | @sec:lsq-residuals |
| $B_0$ | the slope of a line forced through the origin | @sec:lsq-residuals |
| $P_\mathrm{s}$ | the potential of the emitter at which the current stops | @sec:lsq-millikan |
| $\nu$ | the frequency of light | @sec:lsq-millikan |
| $r_\mathrm{g}$ | the radius of gyration of the phone about its centre of mass | @sec:lsq-pendulum-lengths-lab |

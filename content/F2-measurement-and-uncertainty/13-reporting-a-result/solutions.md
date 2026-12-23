---
title: Solutions
---

## Check yourself

::: answer chk:rpt-ready
1. $u_\mathrm{c} = \sqrt{0.3^2 + 0.4^2 + 1.2^2}\ \mathrm{mm} = \sqrt{1.69}\ \mathrm{mm} = \qty{1.3}{mm}$.
2. With probability 0.884, since $(\bar{q} - \mu)/s(\bar{q})$ follows the $t$ distribution with four degrees of freedom.
3. Sort the values and take those at the places 25 000 and 975 000, which leave 2.5 percent of the values on each side.
4. $\zeta = 0.05/\sqrt{0.02^2 + 0.02^2} = 0.05/0.0283 = 1.77$. That is within the limit of 2, so they are compatible.
:::

::: answer chk:rpt-expanded
1. $u = U/k = \qty{0.03}{mm}$.
2. All of it, since the half-width $\sqrt{3}\,u_\mathrm{c} = \qty{0.52}{g}$ is less than $2u_\mathrm{c} = \qty{0.60}{g}$. For 95 percent, $U = 1.645 \times \qty{0.30}{g} = \qty{0.49}{g}$.
3. 90 percent and 99 percent.
:::

::: answer chk:rpt-dof
1. $\nu = 9$, so $t_{95}(9) = 2.262$ and $U = 2.262 \times \qty{0.12}{s} = \qty{0.27}{s}$.
2. $u_\mathrm{c} = 0.5$ and $\nu_\mathrm{eff} = 0.5^4/(0.4^4/4) = 9.77$, cut down to 9, so $k = 2.262$.
3. It adds $u_i^2$ to $u_\mathrm{c}^2$, which enters the numerator of @eq:rpt-welch squared, and it adds nothing to the denominator. The share of the terms with few degrees of freedom falls.
:::

::: answer chk:rpt-rounding
1. $u = \qty{0.0027}{m}$ and $y = \qty{3.1416}{m}$, or $y = 3.1416(27)$ m.
2. $G = 6.674\,255 \times 10^{-11}$ with $u = 0.000\,092 \times 10^{-11}$, in $\mathrm{m^3\,kg^{-1}\,s^{-2}}$. Then $u_\mathrm{r} = 0.000092/6.674255 = 1.4 \times 10^{-5}$.
3. To about 24 percent, the value of the GUM table; @eq:rpt-uu gives $1/\sqrt{18} = 0.24$.
:::

::: answer chk:rpt-plots
1. By $\sqrt{10} = 3.16$, since $u(\bar{q}) = s/\sqrt{10}$.
2. $\zeta = 0.7/(\sqrt{2} \times 0.3) = 1.65$. That is within 2, so they are compatible although the bars miss.
3. No. Bars that overlap have $\Delta < u_1 + u_2$, and $u_1 + u_2 \le \sqrt{2}\sqrt{u_1^2 + u_2^2}$. So $\lvert \zeta \rvert < 1.41$.
:::

## Coverage and degrees of freedom

::: answer exr:rpt-predict-check
(a) No: only for an output close to normal with many effective degrees of freedom. (b) Two significant digits at most. (c) No: bars of $\pm u$ miss each other from $\zeta = 1.41$ on, and the test allows 2.
:::

::: answer exr:rpt-rectangular
(b) $k = 1.645$ for 95 percent and $k = 1.715$ for 99 percent. (c) $k = 1.902$, and $\pm 2u$ holds 96.6 percent.
:::

::: answer exr:rpt-ws-bounds
(c) $\nu_\mathrm{eff} = 8$, the sum of the two $\nu_i$ and the same as for the pooled standard deviation. Equality holds in (b), since the two $u_i^2$ are equal and so are the two $\nu_i$.
:::

::: answer exr:rpt-five-readings
(a) 18.010 s, $\qty{0.0158}{s}$ and $\qty{0.0029}{s}$. (b) $u_\mathrm{c} = \qty{0.0161}{s}$, $\nu_\mathrm{eff} = 4.27$, cut down to 4, so $k = 2.776$ and $U = \qty{0.045}{s}$. (c) $T = (1.8010 \pm 0.0045)$ s with $k = 2.78$ and $p = 95$ percent.
:::

::: answer exr:rpt-budget
(a) $\infty$, 5 and 12. (b) $u_\mathrm{c} = \qty{3.91}{m\ohm}$, $\nu_\mathrm{eff} = 13.99$, cut down to 13, $k = 2.160$ and $U = \qty{8.4}{m\ohm}$. (c) $U = \qty{7.8}{m\ohm}$, which holds 93.3 percent.
:::

## Digits, notation and plots

::: answer exr:rpt-round
(a) $\lambda = 632.9914(12)$ nm. (b) $m = 100.021\,47(35)$ g. (c) $t = 2.65(10)$ s, or $2.65(11)$ s if you round up. (d) It is exact by the definition of the metre, so it has no uncertainty to write.
:::

::: answer exr:rpt-concise
(a) $u_\mathrm{r} = 6.4 \times 10^{-5}$, $1.0 \times 10^{-4}$ and $1.4 \times 10^{-5}$, as printed. (c) $(6.674\,18 \pm 0.000\,16) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ with $k = 2$.
:::

::: answer exr:rpt-intermediate
(a) $u_\mathrm{c} = \qty{0.0252}{mm}$, $\nu_\mathrm{eff} = 6.42$, cut down to 6, and $U = \qty{0.062}{mm}$. (b) By 0.036 mm, 0.62 of the correct $U$.
:::

::: answer exr:rpt-overlap
(c) A looser guide: the covariance makes $u(d)$ smaller than the bars suggest, so overlapping bars can hide a real difference.
:::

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

::: solution exr:rpt-predict-check
(a) No. The rule needs an output close to normal and a well known $u_\mathrm{c}$ (@sec:rpt-expanded). A $t$ with four degrees of freedom gives only 88.4 percent for $\pm 2u$, and a rectangle holds all of its spread within $\pm 2u$. (b) At most two significant digits, since a standard uncertainty is itself uncertain by about $1/\sqrt{2\nu}$ (@sec:rpt-rounding). (c) Not necessarily. Bars of $\pm u$ stop touching at $\zeta = 1.41$, but the test of @eq:cmb-compatible allows $\lvert \zeta \rvert$ up to 2 (@sec:rpt-plots).
:::

::: answer exr:rpt-rectangular
(b) $k = 1.645$ for 95 percent and $k = 1.715$ for 99 percent. (c) $k = 1.902$, and $\pm 2u$ holds 96.6 percent.
:::

::: solution exr:rpt-rectangular
(a) The density is $1/(2a)$ on $[-a, a]$, so $u^2 = \int_{-a}^{a} x^2\,\mathrm{d}x/(2a) = a^2/3$. The interval $\pm k u$ has the half-width $ka/\sqrt{3}$. While that half-width stays below $a$, the interval holds the fraction $(2ka/\sqrt{3})/(2a) = k/\sqrt{3}$. (b) $k = 0.95\sqrt{3} = 1.645$ and $k = 0.99\sqrt{3} = 1.715$. (c) The triangle runs from $-2a$ to $2a$ with its peak $1/(2a)$ at 0. Outside $\pm x$ it leaves two corner triangles of total area $(1 - x/(2a))^2$. With $x = ka\sqrt{2/3}$, $x/(2a) = k/\sqrt{6}$, which gives the fraction $1 - (1 - k/\sqrt{6})^2$. Setting it to 0.95 gives $k = \sqrt{6}\,(1 - \sqrt{0.05}) = 1.902$. With $k = 2$ the fraction is $1 - (1 - 2/\sqrt{6})^2 = 0.966$. (d) A flat shape has no tails: all of it lies within $\pm\sqrt{3}\,u$. A normal shape keeps 5 percent beyond $\pm 1.96u$, and a $t$ shape keeps more. The tails, not the width, set $k$, as the curves of @fig:rpt-shapes show.
:::

::: answer exr:rpt-ws-bounds
(c) $\nu_\mathrm{eff} = 8$, the sum of the two $\nu_i$ and the same as for the pooled standard deviation. Equality holds in (b), since the two $u_i^2$ are equal and so are the two $\nu_i$.
:::

::: solution exr:rpt-ws-bounds
(a) Let $\nu_\mathrm{min}$ be the smallest $\nu_i$. The denominator $\sum a_i^2/\nu_i$ is at most $\sum a_i^2/\nu_\mathrm{min}$. So $\nu_\mathrm{eff} \ge \nu_\mathrm{min}(\sum a_i)^2/\sum a_i^2 \ge \nu_\mathrm{min}$, since the cross terms of $(\sum a_i)^2$ are positive. (b) By Cauchy and Schwarz, $(\sum a_i)^2 = \bigl(\sum (a_i/\sqrt{\nu_i})\sqrt{\nu_i}\bigr)^2 \le (\sum a_i^2/\nu_i)(\sum \nu_i)$. Dividing by $\sum a_i^2/\nu_i$ gives $\nu_\mathrm{eff} \le \sum \nu_i$. Equality needs $a_i/\sqrt{\nu_i}$ proportional to $\sqrt{\nu_i}$, that is $a_i = u_i^2$ proportional to $\nu_i$. (c) The mean of the two means is $(\bar{q}_1 + \bar{q}_2)/2$, so each term has $u_i = s(\bar{q})/2$ and $\nu_i = 4$. With $a = s(\bar{q})^2/4$, $\nu_\mathrm{eff} = (2a)^2/(2a^2/4) = 8$. That is the sum of the two $\nu_i$, as for the pooled standard deviation of the ten readings. The two $a_i$ are equal and so are the two $\nu_i$, which is the case of equality in (b).
:::

::: hint exr:rpt-ws-bounds
(a) Replace every $\nu_i$ in the denominator by the smallest one, and use $(\sum a_i)^2 \ge \sum a_i^2$ for positive $a_i$. (b) Write $a_i = (a_i/\sqrt{\nu_i})\sqrt{\nu_i}$ before you apply the inequality to $\sum a_i$.
:::

::: answer exr:rpt-five-readings
(a) 18.010 s, $\qty{0.0158}{s}$ and $\qty{0.0029}{s}$. (b) $u_\mathrm{c} = \qty{0.0161}{s}$, $\nu_\mathrm{eff} = 4.27$, cut down to 4, so $k = 2.776$ and $U = \qty{0.045}{s}$. (c) $T = (1.8010 \pm 0.0045)$ s with $k = 2.78$ and $p = 95$ percent.
:::

::: solution exr:rpt-five-readings
(a) The mean is 18.010 s and $s = \qty{0.0354}{s}$, so $u_\mathrm{A} = 0.0354/\sqrt{5}\ \mathrm{s} = \qty{0.0158}{s}$. The display rounds to 0.01 s, a rectangle of half-width 0.005 s, so $u_\mathrm{B} = 0.005/\sqrt{3}\ \mathrm{s} = \qty{0.0029}{s}$. (b) $u_\mathrm{c} = \sqrt{0.0158^2 + 0.0029^2}\ \mathrm{s} = \qty{0.0161}{s}$. Only the Type A term has a finite $\nu$, so $\nu_\mathrm{eff} = 4\,(u_\mathrm{c}/u_\mathrm{A})^4 = 4.27$, cut down to 4. Then $k = t_{95}(4) = 2.776$ and $U = \qty{0.045}{s}$. (c) One period is a tenth of the time: $T = (1.8010 \pm 0.0045)$ s with $k = 2.78$ and $p = 95$ percent. (d) The display term is small: $u_\mathrm{B}^2/u_\mathrm{A}^2 = 0.0333$. So $(u_\mathrm{c}/u_\mathrm{A})^4 = 1.0333^2 = 1.068$, and the budget keeps nearly the four degrees of freedom of the scatter.
:::

::: answer exr:rpt-budget
(a) $\infty$, 5 and 12. (b) $u_\mathrm{c} = \qty{3.91}{m\ohm}$, $\nu_\mathrm{eff} = 13.99$, cut down to 13, $k = 2.160$ and $U = \qty{8.4}{m\ohm}$. (c) $U = \qty{7.8}{m\ohm}$, which holds 93.3 percent.
:::

::: solution exr:rpt-budget
(a) The certificate term is taken as exact, so $\nu = \infty$. Six readings give $\nu = 5$. A judgement trusted to 20 percent gives $\nu \approx 1/(2 \times 0.2^2) = 12.5$ by the rule of @sec:ins-type-b, taken as 12. (b) $u_\mathrm{c} = \sqrt{2.0^2 + 3.0^2 + 1.5^2}\ \mathrm{m\Omega} = \sqrt{15.25}\ \mathrm{m\Omega} = \qty{3.91}{m\ohm}$. Then $\nu_\mathrm{eff} = 15.25^2/(3.0^4/5 + 1.5^4/12) = 232.56/16.62 = 13.99$, cut down to 13. So $k = t_{95}(13) = 2.160$ and $U = \qty{8.4}{m\ohm}$. (c) $U = 2 \times \qty{3.91}{m\ohm} = \qty{7.8}{m\ohm}$. With 13 degrees of freedom, $\pm 2u_\mathrm{c}$ holds 93.3 percent, short of 95.
:::

## Digits, notation and plots

::: answer exr:rpt-round
(a) $\lambda = 632.9914(12)$ nm. (b) $m = 100.021\,47(35)$ g. (c) $t = 2.65(10)$ s, or $2.65(11)$ s if you round up. (d) It is exact by the definition of the metre, so it has no uncertainty to write.
:::

::: solution exr:rpt-round
(a) $u = \qty{0.0012}{nm}$ to two digits, so the value is rounded to the fourth decimal place: $632.9914(12)$ nm. (b) $u = \qty{0.35}{mg} = \qty{0.00035}{g}$, which ends on the fifth decimal place of the value in grams, so $m = 100.021\,47(35)$ g. (c) $u = \qty{0.10}{s}$ to two digits, and $t = 2.65(10)$ s. The GUM also allows rounding $u$ up, to 0.11 s, which is the cautious choice. (d) The metre is defined so that $c = 299\,792\,458$ m/s exactly. The value has no uncertainty and needs no parentheses.
:::

::: answer exr:rpt-concise
(a) $u_\mathrm{r} = 6.4 \times 10^{-5}$, $1.0 \times 10^{-4}$ and $1.4 \times 10^{-5}$, as printed. (c) $(6.674\,18 \pm 0.000\,16) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ with $k = 2$.
:::

::: solution exr:rpt-concise
(a) In units of $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$: NIST-82 is $6.67248(43)$, with $u_\mathrm{r} = 0.00043/6.67248 = 6.4 \times 10^{-5}$. LANL-97 is $6.67398(70)$, with $u_\mathrm{r} = 1.0 \times 10^{-4}$. UWash-00 is $6.674\,255(92)$, with $u_\mathrm{r} = 1.4 \times 10^{-5}$. All three agree with the printed column. (b) $u_\mathrm{r} = 0.00015/6.67430 = 2.2 \times 10^{-5}$. The sixteen values disagree by more than their uncertainties allow, so CODATA multiplied every $u$ by 3.9 before it averaged them (@sec:cmb-big-g). The mean of the expanded set has a larger $u$ than the best single experiment claims. (c) $U = 2 \times 0.000078 = 0.000156$, so $G = (6.674\,18 \pm 0.000\,16) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ with $k = 2$.
:::

::: answer exr:rpt-intermediate
(a) $u_\mathrm{c} = \qty{0.0252}{mm}$, $\nu_\mathrm{eff} = 6.42$, cut down to 6, and $U = \qty{0.062}{mm}$. (b) By 0.036 mm, 0.62 of the correct $U$.
:::

::: solution exr:rpt-intermediate
(a) With $s = \qty{0.05}{mm}$, $u_\mathrm{A} = 0.05/\sqrt{5}\ \mathrm{mm} = \qty{0.0224}{mm}$ and $u_\mathrm{c} = \sqrt{0.0224^2 + 0.0115^2}\ \mathrm{mm} = \qty{0.0252}{mm}$. Then $\nu_\mathrm{eff} = 4\,(0.0252/0.0224)^4 = 6.42$, cut down to 6 as before, and $U = 2.447 \times \qty{0.0252}{mm} = \qty{0.062}{mm}$. (b) The mean moves from 24.364 mm to 24.4 mm, by 0.036 mm. That is 0.62 of the correct $U = \qty{0.058}{mm}$. (c) The rounding of the mean. It moves the value by more than half of $U$. The rounding of $s$ from 0.0462 mm to 0.05 mm makes $U$ only 6.4 percent larger, and on the safe side.
:::

::: answer exr:rpt-overlap
(c) A looser guide: the covariance makes $u(d)$ smaller than the bars suggest, so overlapping bars can hide a real difference.
:::

::: solution exr:rpt-overlap
(a) Bars of $\pm ku$ around two values a distance $\Delta$ apart overlap when $\lvert \Delta \rvert < 2ku$. With $\zeta = \Delta/(\sqrt{2}\,u)$ this reads $\lvert \zeta \rvert < 2k/\sqrt{2} = k\sqrt{2}$. (b) Bars of $\pm u$ overlap when $\lvert \Delta \rvert < u_1 + u_2$. Since $(u_1 + u_2)^2 \le 2(u_1^2 + u_2^2)$, this gives $\lvert \Delta \rvert < \sqrt{2}\sqrt{u_1^2 + u_2^2}$, so $\lvert \zeta \rvert < \sqrt{2}$. (c) A looser guide. By @eq:cmb-u-difference, $u^2(d) = u_1^2 + u_2^2 - 2u(x_1, x_2)$, which is smaller than for independent results. So $\zeta$ is larger than the bars suggest, and bars that overlap can hide a difference that fails the test.
:::

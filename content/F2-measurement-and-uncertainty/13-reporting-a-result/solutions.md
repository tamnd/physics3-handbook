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

::: answer chk:rpt-notebook
1. The ten readings, so nobody can recompute the mean or its scatter, and whether a reading was left out and why. The conditions, such as the place of the phone, are lost too.
2. A struck entry stays readable. A reader sees what was changed and why, and can judge whether the change was fair. An erased entry leaves no trace.
3. The version of the spreadsheet that gave each value, the data file that it read, and a word on each change. Then the two versions can be compared line by line.
:::

::: answer chk:rpt-gravity
1. By $9.832185 - 9.780325 = \qty{0.051860}{m/s^2}$, about 5 parts in 1000. The equator lies farther from the centre of the Earth, and the spin pulls outward most there.
2. By $\qty{3.086e-6}{s^{-2}} \times \qty{120}{m} = \qty{3.70e-4}{m/s^2}$. The gradient hardly depends on the latitude.
3. It must find the disturbance of its place. Its $u_\mathrm{c}$ is below $u_\mathrm{d}$, so the model, not the measurement, would set the size of the test.
:::

::: answer chk:rpt-milestone
1. One error of the class enters $\ell$, $d$ and $H$ alike. As three rows it would count as three independent errors, and the covariance would be lost. As one row, with the sum of its weighted sensitivity coefficients, it is exact, and the rows stay independent, as @eq:rpt-welch needs.
2. The Monte Carlo test validates $\pm 2u_\mathrm{c}$ to two digits and fails $\pm 1.969\,u_\mathrm{c}$, with $d$ of 0.00086 and 0.00093 m/s² against $\delta = \qty{0.0005}{m/s^2}$. The trials are 4 percent wider than $u_\mathrm{c}$.
3. No. It shows only that the gap is small next to the uncertainty. A budget twice too large would also pass, and the band $g \pm U$ meets the curve of $\gamma_0$ from 30.4° to the pole.
:::

## Coverage and degrees of freedom

::: answer exr:rpt-predict-check
(a) No: only for an output close to normal with many effective degrees of freedom. (b) Two significant digits at most. (c) No: bars of $\pm u$ miss each other from $\zeta = 1.41$ on, and the test allows 2. (d) No: agreement shows only that the gap is small next to the uncertainty.
:::

::: solution exr:rpt-predict-check
(a) No. The rule needs an output close to normal and a well known $u_\mathrm{c}$ (@sec:rpt-expanded). A $t$ with four degrees of freedom gives only 88.4 percent for $\pm 2u$, and a rectangle holds all of its spread within $\pm 2u$. (b) At most two significant digits, since a standard uncertainty is itself uncertain by about $1/\sqrt{2\nu}$ (@sec:rpt-rounding). (c) Not necessarily. Bars of $\pm u$ stop touching at $\zeta = 1.41$, but the test of @eq:cmb-compatible allows $\lvert \zeta \rvert$ up to 2 (@sec:rpt-plots). (d) No. The band $g \pm U$ of the milestone meets the curve of $\gamma_0$ at every latitude from 30.4° to the pole. A budget twice too large would also pass (@sec:rpt-milestone-lab).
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

## The notebook, gravity and the milestone

::: answer exr:rpt-normal-data
(a) 0.032128 m/s², or $3.283 \times 10^{-3}$. (b) It falls by 3.29 ms, from 2.00842 s to 2.00514 s. (c) About 0.53°.
:::

::: solution exr:rpt-normal-data
(a) The table gives 9.786978 m/s² at Hanoi and 9.819106 m/s² at Oslo. The difference is 0.032128 m/s², and $0.032128/9.786978 = 3.283 \times 10^{-3}$. (b) $T = 2\pi\sqrt{L/g}$ gives 2.008425 s at Hanoi and 2.005136 s at Oslo, so the period falls by 3.29 ms. As a check, $\Delta T/T = -\tfrac{1}{2}\,\Delta g/g = -1.64 \times 10^{-3}$. (c) $0.00048/0.00091 = 0.53$°. A latitude read from a map to 0.01° is fifty times better than that.
:::

::: answer exr:rpt-free-air
(a) $g(h) = g\,(1 - 2h/R + 3h^2/R^2)$. (b) $\qty{3.078e-3}{m/s^2}$ and $\qty{7.25e-7}{m/s^2}$. (c) $\qty{0.002555}{m/s^2}$ less.
:::

::: solution exr:rpt-free-air
(a) $g(h) = GM/R^2 \times (1 + h/R)^{-2}$, and $(1 + x)^{-2} = 1 - 2x + 3x^2 - \dots$ for small $x$. So $g(h) = g\,(1 - 2h/R + 3h^2/R^2)$. (b) The first term takes off $2gh/R = 2 \times 9.806198 \times 1000/6\,371\,000 = \qty{3.078e-3}{m/s^2}$ at 1 km, a gradient of $\qty{3.078e-6}{s^{-2}}$. The ellipsoid gives $\qty{3.086e-6}{s^{-2}}$, 0.2 percent more, from its shape and its spin. The second term adds $3gh^2/R^2 = \qty{7.25e-7}{m/s^2}$, against $\qty{7.2e-7}{m/s^2}$ with $a$ in place of $R$. (c) The free-air term at 25.2° takes off $\qty{0.002556}{m/s^2}$ for 828 m, and the term in $h^2$ gives back $\qty{4.9e-7}{m/s^2}$. So the gravimeter reads 0.002555 m/s² less at the top. The mass of the tower itself is left out.
:::

::: answer exr:rpt-improve
(a) $u_\mathrm{c} = \qty{0.012395}{m/s^2}$, $u_\mathrm{r} = 1.26 \times 10^{-3}$, $\nu_\mathrm{eff} = 142.9$, $U = \qty{0.025}{m/s^2}$. (b) $u_\mathrm{c} = \qty{0.011601}{m/s^2}$, $u_\mathrm{r} = 1.18 \times 10^{-3}$, $\nu_\mathrm{eff} = 109.7$. (c) No. The height $H$ comes next.
:::

::: solution exr:rpt-improve
(a) Replace the row of $d$ in the sum of the squares: $u_\mathrm{c}^2 = 0.014313^2 - 0.007840^2 + 0.003201^2$, so $u_\mathrm{c} = \qty{0.012395}{m/s^2}$ with all digits kept. Then $u_\mathrm{r} = 0.012395/9.822150 = 1.26 \times 10^{-3}$. The sum $\sum u_i^4/\nu_i$ is unchanged, since $d$ has $\nu = \infty$, so @eq:rpt-welch gives $\nu_\mathrm{eff} = 142.9$. It falls because the rows of finite $\nu$ now make a larger share. $U = 2u_\mathrm{c} = \qty{0.025}{m/s^2}$. (b) The row of the class falls from 0.005041 to 0.002520 m/s². Then $u_\mathrm{c} = \qty{0.011601}{m/s^2}$, $u_\mathrm{r} = 1.18 \times 10^{-3}$ and $\nu_\mathrm{eff} = 109.7$. (c) The aim needs $u_\mathrm{c} \le \qty{0.0098}{m/s^2}$, so it is still missed. The largest row is now $H$, 0.005707 m/s², most of it from the ball read to $\pm 2$ mm. After it come the three means of the drops, which more drops would shrink.
:::

::: answer exr:rpt-mc-spread
(a) $\operatorname{Var}(sT) = s^2 \nu/(\nu - 2)$. (b) 0.014908 m/s². (c) It matches the trials to $10^{-6}$ m/s². The formula judges how well $u_\mathrm{c}$ is known, while JCGM 101 widens each Type A input.
:::

::: solution exr:rpt-mc-spread
(a) $T = Z/\sqrt{W/\nu}$, where $Z$ is a standard normal variable and $W$ an independent chi-squared variable with $\nu$ degrees of freedom. Then $E(T^2) = \nu\,E(Z^2)\,E(1/W) = \nu/(\nu - 2)$, since $E(1/W) = 1/(\nu - 2)$ for $\nu > 2$. The mean of $T$ is zero, so $\operatorname{Var}(sT) = s^2 \nu/(\nu - 2)$. (b) In the trials only the Type A inputs are scaled $t$ variables. They are the scatter of $T_0$ with $\nu = 4$ and the three means of the drops with $\nu = 9$. The judgements of $r_\mathrm{g}^2$ and $C_\mathrm{b}$ are rectangles, as in @sec:mcp-milestone-lab, although @tbl:rpt-final gives them $\nu = 8$. The row of $T_0$ adds $0.000946^2 \times (2 - 1) = 8.95 \times 10^{-7}$ m²/s⁴. The drops add $0.007595^2 \times (9/7 - 1) = 1.648 \times 10^{-5}$ m²/s⁴. With $u_\mathrm{c}^2 = 2.0486 \times 10^{-4}$ m²/s⁴, the variance is $2.2224 \times 10^{-4}$ m²/s⁴, and its root is 0.014908 m/s². (c) The trials give 0.014908 m/s² too, and the shape stays close to normal. The two methods answer different questions. Welch and Satterthwaite keep $u_\mathrm{c}$ and ask how well it is known, which gives $\nu_\mathrm{eff} = 254$ and $t_{95} = 1.969$. JCGM 101 puts the doubt about each $s$ into the spread of its input, which makes the output wider.
:::

::: hint exr:rpt-mc-spread
For (a), use the ratio $Z/\sqrt{W/\nu}$ and the mean of $1/W$. For (b), check which inputs the trials draw from $t$ distributions and which from rectangles.
:::

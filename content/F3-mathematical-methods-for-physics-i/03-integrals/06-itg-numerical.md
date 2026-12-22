---
title: Integrals by computer
---

A rubber band measured with bottles of water gives you nine pairs of numbers and no formula for the force. The error function of @sec:itg-gaussian has no formula either, and neither has the period of a pendulum that swings far. For all of these you go back to the sum of @sec:itg-sums, by hand or by computer. The sum should come close to the integral with few terms, and three rules do this.

## Three rules

Cut the interval from $a$ to $b$ into $n$ strips of the width $h = (b - a)/n$, with the edges $x_0 = a$, $x_1$, and so on up to $x_n = b$. Write $f_i$ for $f(x_i)$. The rules replace the curve over each strip with a shape whose area is easy to compute (@fig:itg-rules).

- The midpoint rule takes a rectangle of the height of the curve at the middle of the strip: $M = h\sum_{i=1}^n f\bigl(x_i - \tfrac12 h\bigr)$.
- The trapezoid rule joins the values at the two edges with a straight line: each strip gives $\tfrac12 h(f_{i-1} + f_i)$, and the inner values count twice,
$$ T = h\Bigl( \tfrac12 f_0 + f_1 + f_2 + \dots + f_{n-1} + \tfrac12 f_n \Bigr) . $$ {#eq:itg-trapezoid}
- Simpson's rule takes the strips in pairs, and puts a parabola through the three values of each pair. For an even $n$,
$$ S = \frac{h}{3}\Bigl( f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + 2f_{n-2} + 4f_{n-1} + f_n \Bigr) . $$ {#eq:itg-simpson}

::: figure fig:itg-rules {fig=f3-03-rules width=1}
Three rules on one pair of strips under a curve. (a) The midpoint rule: rectangles with the height of the curve at the middle. (b) The trapezoid rule: straight lines between the values at the edges. (c) Simpson's rule: one parabola through the three values.
:::

How large is the error? Expand the curve near the middle of a strip in a Taylor series, as in Chapter 2. The straight part of the curve gives no error in either the midpoint or the trapezoid rule, as for the spring of @ex:itg-spring. The bend, $f''$, gives the first error. For a smooth curve, the two errors are close to
$$ M - I \approx -\frac{(b - a)h^2}{24}\,\overline{f''} , \qquad T - I \approx \frac{(b - a)h^2}{12}\,\overline{f''} , $$ {#eq:itg-rule-errors}
where $I$ is the integral and $\overline{f''}$ is the mean of $f''$ over the interval. The proof, with a bound in place of the $\approx$, is in math3:N1, Chapter 13. For a curve that bends up, the chord of the trapezoid lies above the curve, and $T$ is too large. The midpoint rectangle misses more area on one side of the middle than it adds on the other, and $M$ is too small. The error of $T$ is about $-2$ times the error of $M$, so the mean $(2M + T)/3$ cancels both errors of order $h^2$. With $M$ and $T$ on strips of the width $2h$, this mean is Simpson's rule on strips of the width $h$, and its error falls as $h^4$.

So the error of each rule falls as a power of the step. Halve $h$, and the errors of $M$ and $T$ fall by a factor of 4, and the error of $S$ by 16. On a log-log plot of the error against $h$, each rule is a straight line, with the slope 2 or 4 (@fig:itg-error-step).

::: example ex:itg-three-rules (Three rules on the Gaussian)
Find $\int_0^2 e^{-x^2}\,\mathrm{d}x$ by the three rules with 4 strips, and compare with the exact value $\tfrac12\sqrt{\pi}\operatorname{erf}(2) = 0.8820814$.

*Values.* With $h = 0.5$, the edges are 0, 0.5, 1, 1.5 and 2, where $e^{-x^2}$ is 1, 0.7788008, 0.3678794, 0.1053992 and 0.0183156. The middles are 0.25, 0.75, 1.25 and 1.75, with 0.9394131, 0.5697828, 0.2096114 and 0.0467706.

*Rules.* The midpoint rule gives $0.5 \times 1.7655779 = 0.8827889$. By @eq:itg-trapezoid, $T = 0.5 \times (0.5 + 0.7788008 + 0.3678794 + 0.1053992 + 0.0091578) = 0.8806186$. By @eq:itg-simpson,
$$ S = \frac{0.5}{3}\bigl( 1 + 4 \times 0.7788008 + 2 \times 0.3678794 + 4 \times 0.1053992 + 0.0183156 \bigr) = 0.8818124 . $$
*Errors.* $M - I = +7.08 \times 10^{-4}$, $T - I = -1.46 \times 10^{-3}$ and $S - I = -2.69 \times 10^{-4}$.

*Check.* The error of $T$ is $-2.07$ times the error of $M$, close to the $-2$ of @eq:itg-rule-errors. The curve bends down near 0 and up beyond $x = 0.71$. Over this interval it bends down more, so $T$ is too small and $M$ too large.
:::

The table gives the errors for more strips. Each time $n$ doubles, the errors of $M$ and $T$ fall by close to 4, and the error of $S$ by close to 16. Simpson's rule with 16 strips is better than the trapezoid rule with 64.

| Strips $n$ | $M - I$ | $T - I$ | $S - I$ |
| --- | --- | --- | --- |
| 2 | $+2.12 \times 10^{-3}$ | $-5.04 \times 10^{-3}$ | $-5.21 \times 10^{-2}$ |
| 4 | $+7.08 \times 10^{-4}$ | $-1.46 \times 10^{-3}$ | $-2.69 \times 10^{-4}$ |
| 8 | $+1.87 \times 10^{-4}$ | $-3.78 \times 10^{-4}$ | $-1.59 \times 10^{-5}$ |
| 16 | $+4.75 \times 10^{-5}$ | $-9.51 \times 10^{-5}$ | $-9.94 \times 10^{-7}$ |
| 32 | $+1.19 \times 10^{-5}$ | $-2.38 \times 10^{-5}$ | $-6.21 \times 10^{-8}$ |
| 64 | $+2.98 \times 10^{-6}$ | $-5.96 \times 10^{-6}$ | $-3.88 \times 10^{-9}$ |

With 2 strips, Simpson's rule is worse than the other two: one parabola cannot follow the bell from 0 to 2. The powers of $h$ hold only once the step is small next to the scale on which the curve bends, here about 0.5. Then the slopes in @fig:itg-error-step settle at 2 and 4.

::: figure fig:itg-error-step {fig=f3-03-error-step width=0.8 interactive=numerical-rules}
The size of the error of the three rules for $\int_0^2 e^{-x^2}\,\mathrm{d}x$ against the step $h$, on log-log axes. The midpoint and trapezoid errors fall on lines of the slope 2, and the Simpson error on a line of the slope 4.
:::

The table also gives a way to estimate the error with no exact value. Compute the rule with $n$ and with $2n$ strips. For the trapezoid rule the error falls by a factor of 4, so the two results differ by about three times the error of the better one. A program that halves $h$ until two results agree to the precision it needs uses this test.

## The integral of measured data

The rules need values of $f$, not a formula. A table of measured values serves as well, and this is how a physicist integrates data. With readings at equal steps, use the trapezoid rule, or Simpson's rule when the readings are smooth and their number of strips is even. With steps that differ, use the trapezoid rule strip by strip. The error then has two parts: the error of the rule, which falls with the step, and the error of the readings, which does not.

::: example ex:itg-air-column (The mass of the air above you)
The U.S. Standard Atmosphere of 1976 [@ussa1976] gives the density of the air every kilometre from the ground to \qty{86}{km}; the data set `ussa1976` holds the table. Find the mass of the air above one square metre of the ground at sea level. Use a step of \qty{10}{km} by hand, then a step of \qty{1}{km} by computer. Compare with $p_0/g$, where $p_0 = \const{atm}$ is the pressure at sea level.

*Element.* A layer of the air of the thickness $\mathrm{d}z$ over one square metre has the mass $\rho(z)\,\mathrm{d}z$, so the mass of the column is $\int_0^{86\,\mathrm{km}} \rho\,\mathrm{d}z$, in $\mathrm{kg/m^2}$.

*By hand.* The density at 0, 10, 20, up to \qty{80}{km} is 1.225, 0.41351, 0.0889099, 0.0184102, 0.00399568, 0.00102688, 0.000309678, $8.28286 \times 10^{-5}$ and $1.8458 \times 10^{-5}$ $\mathrm{kg/m^3}$. Above \qty{80}{km} the column holds less than one part in $10^5$ of its mass. The half of the two end values is 0.612509, and the seven inner values add to 0.526245, so by @eq:itg-trapezoid
$$ m \approx (\qty{1.0e4}{m}) \times (0.612509 + 0.526245)\ \mathrm{kg/m^3} = \qty{11388}{kg/m^2} . $$
*By computer.* The trapezoid rule on all 87 rows gives \qty{10367}{kg/m^2}, and Simpson's rule on the 86 strips gives \qty{10358}{kg/m^2}. The formulas of the standard, integrated with a step of \qty{1}{m}, give \qty{10356}{kg/m^2}. The errors of the three sums are $+10.0$ percent, $+0.10$ percent and $+0.02$ percent.

*Against the pressure.* The pressure at the ground holds up the weight of the column, so the mass should be about $p_0/g_\text{n} = \const{atm}/\const{g_n} = \qty{10332}{kg/m^2}$. The integral is 0.23 percent more. Gravity is weaker up high: $g$ falls by $2z/R$, about 0.3 percent at \qty{10}{km}, and most of the air is below that height. So the column needs a little more mass to weigh $p_0$.

*Check.* The density falls off as a curve that bends up. So the trapezoid rule gives too much, and the more so with the long step, as @eq:itg-rule-errors says. Between the rows used by hand, the density falls by a factor of $e$ over 6 to \qty{9}{km}. The step of \qty{10}{km} is longer than that, the chords run far above the curve, and the error of 10 percent is no surprise.
:::

::: figure fig:itg-air-column {fig=f3-03-air-column width=1}
(a) The density of the air against the height in the U.S. Standard Atmosphere, with the trapezoids of the step \qty{10}{km}. The area under the curve is the mass of the column over one square metre. (b) The fraction of that mass below each height.
:::

@fig:itg-air-column b shows a second integral of the same data, with the upper limit as the variable. Half of the air is below \qty{5.5}{km}, about 74 percent below \qty{10}{km}, where airliners fly, and 99 percent below \qty{30}{km}. The fraction is the area function of @sec:itg-sums, built from a table.

::: check chk:itg-numerical
1. Find $\int_0^1 x^2\,\mathrm{d}x$ by the trapezoid rule with 2 strips and by Simpson's rule with 2 strips. Compare with the exact value. Why is Simpson's rule exact here?
2. The trapezoid rule gives an error of $1.0 \times 10^{-3}$ with the step 0.1. Which step gives $1.0 \times 10^{-5}$?
3. A car reads its speed every \qty{10}{s}: 0, 12, 20, 24 and \qty{25}{m/s}. Find the distance it covers in the \qty{40}{s} by the trapezoid rule and by Simpson's rule.
:::

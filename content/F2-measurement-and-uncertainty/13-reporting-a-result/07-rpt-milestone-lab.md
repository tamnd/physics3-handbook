---
title: "Lab: the milestone reported"
---

This is the last lab of the book's milestone. Chapter 5 built the budget of the phone pendulum, and Chapter 8 dropped a ball. Chapter 11 checked the law by simulation, and Chapter 12 measured two corrections and combined the two methods. What is left is to report the value as a result that someone else can use. Then we test it against the model of @sec:rpt-gravity-model at the place of the measurement.

::: lab lab:rpt-milestone (The milestone reported) {kind=home kit=phone}
*Goal.* Write the final budget of $g$ from the two methods of @sec:sys-amplitude-lab. Find its effective degrees of freedom and its expanded uncertainty, and check them by a Monte Carlo run. Compare the result with the normal gravity of your place, and write a report of two pages.

*Kit.* Your notebook with the readings of @sec:sys-amplitude-lab, or the simulated readings printed there. A spreadsheet, or the program of @sec:mcp-milestone-lab. A map or a phone that shows your latitude and your height above sea level.

*Steps.*

1. List every input of both methods with its standard uncertainty $u$, its degrees of freedom $\nu$ and its sensitivity coefficient.
2. Write the budget of the combined value in independent inputs. Give the class of the tape one row, since it enters $\ell$, $d$ and $H$. Multiply each row by the weight of its method.
3. Find $u_\mathrm{c}$, then $\nu_\mathrm{eff}$ by @eq:rpt-welch, and the coverage factors $t_{95}(\nu_\mathrm{eff})$ and $k = 2$.
4. Draw $10^6$ trials of both models with the tape shared, and combine them with the same weights. Test the law by @eq:mcp-validation for both coverage factors.
5. Read your latitude and height, and write them in the notebook. Find $\gamma$ by @eq:rpt-somigliana and @eq:rpt-gamma-h, and $\zeta$ by @eq:rpt-zeta-model.
6. Write the report, with the result rounded by the rules of @sec:rpt-rounding.

::: safety
The lab needs no new apparatus. If you repeat drops or swings, follow the safety notes of @sec:sys-amplitude-lab. Take your height from a map or a phone, and do not climb anything to measure it.
:::
:::

## The final budget

*Simulated readings.* The numbers of this section come from the simulated readings of Chapter 12, which were made for $g = \qty{9.8100}{m/s^2}$. They show the method, not a measurement.

The combined value is $g = w_\mathrm{p}\, g_\text{pend} + w_\mathrm{b}\, g_\text{ball}$, with the weights 0.526 and 0.474 of @sec:sys-amplitude-lab. The Welch-Satterthwaite formula needs independent inputs, so two inputs need care. The class of the tape enters both methods, which is why the two values are correlated. It goes in as one input, with the sum of its three sensitivity coefficients, each times its weight. The time of fall $t_\mathrm{f}$ is read off the line at $h_\mathrm{p} = H/2$. The line is linear in the three means, so $t_\mathrm{f}$ is a weighted sum of them. The weights are 0.308, 0.385 and 0.308, close to 4/13, 5/13 and 4/13. These three independent means, each with $\nu = 9$, give the same $u(t_\mathrm{f}) = \qty{0.367}{ms}$ as the line with its covariance.

| Input | $u_i(g)$ in m/s² | $\nu_i$ | share of $u_\mathrm{c}^2$, % |
| --- | --- | --- | --- |
| tape class, in $\ell$, $d$ and $H$ | 0.005041 | $\infty$ | 12.4 |
| $\ell$, the two ends | 0.002613 | $\infty$ | 3.3 |
| $d$, the balance point and the ends | 0.007840 | $\infty$ | 30.0 |
| $T_0$, scatter of the runs | 0.000946 | 4 | 0.4 |
| the clock | 0.000298 | $\infty$ | 0.0 |
| $r_\mathrm{g}^2$ | 0.004181 | 8 | 8.5 |
| $C_\mathrm{b}$ | 0.001563 | 8 | 1.2 |
| $H$, the ends and the ball | 0.005707 | $\infty$ | 15.9 |
| $\bar{t}$ at $h_\mathrm{p} = 0$ | 0.004492 | 9 | 9.8 |
| $\bar{t}$ at $h_\mathrm{p} = \qty{0.5}{m}$ | 0.004710 | 9 | 10.8 |
| $\bar{t}$ at $h_\mathrm{p} = \qty{1.0}{m}$ | 0.003914 | 9 | 7.5 |
| combined | 0.014313 | 254.1 | 100 |

: The final budget of $g$ from the lab of Chapter 12, with simulated readings. Each $u_i(g)$ is the sensitivity coefficient times the standard uncertainty of the input, times the weight of its method. The inputs are independent, and the sum of the squares is $u_\mathrm{c}^2$. {#tbl:rpt-final}

The sum of the squares gives $u_\mathrm{c} = \qty{0.014313}{m/s^2}$, the value of Chapter 12, now without a covariance term. @fig:rpt-final-budget sorts the rows. The lengths lead: the four rows of lengths give 0.011237 m/s², 62 percent of $u_\mathrm{c}^2$. The three means of the drops give 28 percent.

::: figure fig:rpt-final-budget {fig=f2-13-final-budget width=1}
The final budget of $g$ from the lab of Chapter 12, with simulated readings. Each bar is the contribution $u_i(g)$ of one independent input, in units of $10^{-3}$ m/s², sorted from the largest. The number at its end is its share of $u_\mathrm{c}^2$. Coloured bars are inputs with finite degrees of freedom, grey bars inputs taken as exactly known. The top line gives $u_\mathrm{c}$ and $\nu_\mathrm{eff}$.
:::

Only six rows have finite $\nu_i$. Their terms $u_i^4/\nu_i$ add up to $1.652 \times 10^{-10}\ \mathrm{m^4/s^8}$, and the three means of the drops make 76 percent of that sum. With $u_\mathrm{c}^4 = 4.197 \times 10^{-8}\ \mathrm{m^4/s^8}$, @eq:rpt-welch gives $\nu_\mathrm{eff} = 254.1$. Then $t_{95}(254) = 1.969$, and $k = 2$ covers 95.34 percent. The rule of thumb of @sec:rpt-dof applies: with $\nu_\mathrm{eff}$ above 61, $k = 2$ gives at least 95 percent.

## The Monte Carlo check

The formula of Welch and Satterthwaite rests on two conditions, independent inputs and an output close to normal. A simulation tests both at once. Each of $10^6$ trials draws every input from its distribution, as in @tbl:mcp-lab-inputs. The limits are rectangles, and one draw of the tape class enters $\ell$, $d$ and $H$. Each Type A input is a scaled $t$ with its own degrees of freedom. The trials run both models in full, with no linear step, and combine them with the same weights.

*Simulated trials.* The $10^6$ trials give $\tilde{y} = \qty{9.822185}{m/s^2}$ and $u(\tilde{y}) = \qty{0.014908}{m/s^2}$. Their symmetric 95 percent interval runs from 9.793104 to 9.851263 m/s², and the shortest one agrees with it to $3 \times 10^{-5}$ m/s². The covariance of the two methods in the trials is $\qty{1.962e-5}{m^2/s^4}$, against $\qty{1.994e-5}{m^2/s^4}$ by the law. @fig:rpt-milestone shows the histogram.

::: figure fig:rpt-milestone {fig=f2-13-milestone width=1}
The milestone reported, with simulated readings and simulated trials. (a) The histogram of $10^6$ simulated trials of the combined $g$ and the normal curve of the law, with $u_\mathrm{c} = \qty{0.014313}{m/s^2}$. Below it are three 95 percent intervals: that of the trials, $\pm 2u_\mathrm{c}$ and $\pm t_{95}\,u_\mathrm{c}$. (b) The band $g \pm U$ with $k = 2$ over the curve of normal gravity against latitude. The hollow dot is the 9.8100 m/s² of the simulated readings, at 49.21°.
:::

The spread of the trials is 4 percent larger than $u_\mathrm{c}$. JCGM 101 gives a mean of $n$ readings a $t$ distribution, whose standard deviation is $\sqrt{\nu/(\nu - 2)}$ times $s/\sqrt{n}$ (@sec:mcp-milestone-lab). For $\nu = 9$ that factor is 1.134, and the means of the drops carry 28 percent of $u_\mathrm{c}^2$. The half-width of the interval of the trials is $2.03\,u_\mathrm{c}$.

Now apply the test of @sec:mcp-validation. With $u_\mathrm{c}$ given to two digits, 0.014 m/s², the tolerance of @eq:mcp-tolerance is $\delta = \qty{0.0005}{m/s^2}$. The interval $g \pm 2u_\mathrm{c}$ gives $d_\mathrm{low} = 0.00042$ and $d_\mathrm{high} = 0.00049$ m/s², so it passes. The interval $g \pm t_{95}\,u_\mathrm{c}$ gives 0.00086 and 0.00093 m/s², so it fails to two digits and passes only to one. The round factor wins here because it happens to make up for the wider spread of the $t$ inputs. To two digits, the trials and $k = 2$ both give $U = \qty{0.029}{m/s^2}$, and $t_{95}$ gives 0.028 m/s².

## The result

With $k = 2$, $U = \qty{0.028626}{m/s^2}$. By the rules of @sec:rpt-rounding, the statement of @sec:rpt-expanded reads as follows.

"$g = (9.822 \pm 0.029)\ \mathrm{m/s^2}$, where the number after $\pm$ is the expanded uncertainty $U = k u_\mathrm{c}$. It is based on $u_\mathrm{c} = \qty{0.014}{m/s^2}$ and $k = 2$, with $\nu_\mathrm{eff} = 254$, and the interval is estimated to have a coverage probability of about 95 percent. A Monte Carlo run of $10^6$ trials validates the interval to two digits. The readings are simulated."

In the concise form it is $g = 9.822(14)\ \mathrm{m/s^2}$. The relative standard uncertainty is $u_\mathrm{r} = 1.46 \times 10^{-3}$. The aim of the book was near one part in a thousand, and the lab misses it by about half. To reach $10^{-3}$, $u_\mathrm{c}$ must fall to 0.0098 m/s², so $u_\mathrm{c}^2$ must lose 53 percent. No single row is that large. The lengths, though, hold 62 percent. Without their uncertainty, $u_\mathrm{c}$ would be 0.0089 m/s², or $u_\mathrm{r} = 0.90 \times 10^{-3}$. A better balance point for $d$ and a tape of a better class are the way forward.

## The comparison

The simulation used $g = \qty{9.8100}{m/s^2}$, the normal gravity at 49.2146° on the ellipsoid. So the simulated reader stands at 49.21° N and at the height 0. There $\gamma = \qty{9.810000}{m/s^2}$, and the gap is $g - \gamma = \qty{0.012150}{m/s^2}$. With $u_\mathrm{d} = \qty{0.00048}{m/s^2}$, the denominator of @eq:rpt-zeta-model is $\sqrt{0.014313^2 + 0.00048^2} = \qty{0.014321}{m/s^2}$, only 0.06 percent above $u_\mathrm{c}$. So $\zeta = 0.85$, and the result is compatible with the model.

A reader in Hanoi, at 21.03° and 10 m, has $\gamma = \qty{9.786947}{m/s^2}$. The same value of $g$ would lie 0.035203 m/s² above it, with $\zeta = 2.46$. That fails, and it would send her back to the notebook to look for an error. The model is no help in finding it. It only says that one is there, or that the budget is too small.

How sharp is the test? The band $g \pm U$ in @fig:rpt-milestone meets the curve of $\gamma_0$ at every latitude from 30.4° to the pole. Our $u_\mathrm{c}$ is 30 times $u_\mathrm{d}$, so the model is far better than the lab. Still, a lab this good cannot tell Paris from Oslo. And a $\zeta$ of 0.85 does not show that the budget is right. A budget twice too large would also pass, and so would some budgets that miss an effect smaller than $U$.

## The report

A report of two pages lets a reader check the result without asking you anything. It holds these parts.

1. The measurand: the acceleration of free fall at a stated place, by two methods combined.
2. The place and the date: the latitude, the height above sea level, the date and the room.
3. The models of both methods, with the corrections for the amplitude and the place of the phone.
4. The budget, as in @tbl:rpt-final, with the source of each $u$ and its degrees of freedom.
5. The correlation through the tape, and the weights of the combination.
6. The result in the form above, and the test by the Monte Carlo run.
7. The comparison with normal gravity, with $\gamma$, $u_\mathrm{d}$ and $\zeta$.
8. What limits the result, and where the readings and the programs are kept.

If your readings are simulated, or some of them are, the report says so in the first lines.

::: check chk:rpt-milestone
1. Why does the class of the tape appear as one row in @tbl:rpt-final, not as three?
2. The budget gives $t_{95} = 1.969$. Why does the report use $k = 2$?
3. The result agrees with normal gravity at 49.21° with $\zeta = 0.85$. Does this show that $u_\mathrm{c}$ is right?
:::

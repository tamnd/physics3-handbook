---
title: Degrees of freedom and the coverage factor
---

The factor $k = 1.960$ for 95 percent assumes that $u_\mathrm{c}$ is known exactly. It never is. A standard deviation from five readings is itself uncertain by about a third (@sec:rep-standard-deviation). A Type B judgement may be trusted only to a quarter (@sec:ins-type-b). An interval built on an uncertain $u_\mathrm{c}$ must be wider to keep its probability, and the degrees of freedom say how much wider.

## One input: the t factor

Take the mean $\bar{q}$ of $n$ readings with Gaussian errors. By @eq:dis-student-t, the ratio $(\bar{q} - \mu)/s(\bar{q})$ follows the Student $t$ distribution with $\nu = n - 1$ degrees of freedom. So the interval $\bar{q} \pm t_p(\nu)\, s(\bar{q})$ holds $\mu$ with probability $p$, where $t_p(\nu)$ is the $t$ factor. For 95 percent it is 12.71 for $\nu = 1$, 2.776 for $\nu = 4$ and 2.042 for $\nu = 30$. It falls toward 1.960 as $\nu$ grows (@fig:rpt-tfactor). @fig:rpt-coverage shows where the extra width comes from. The tails of the $t$ density hold more probability than the Gaussian's, so $\pm 2$ holds 88.4 percent for $\nu = 4$, against 95.45 percent.

::: figure fig:rpt-coverage {fig=f2-13-coverage width=1 interactive=rpt-coverage}
The Student $t$ density with four degrees of freedom, a solid curve, and the Gaussian density, a dashed curve, from $-5$ to 5. The area under the $t$ curve between $-2$ and 2 is shaded and holds 0.884 of the probability. The Gaussian holds 0.954 between the same limits. The $t$ curve is lower in the middle and higher in the tails. In the online figure you set the coverage factor $k$ and the degrees of freedom $\nu$, and the two probabilities follow.
:::

::: figure fig:rpt-tfactor {fig=f2-13-tfactor width=1}
The coverage factor $t_{95}(\nu)$ that gives 95 percent, against the degrees of freedom $\nu$ on a logarithmic axis from 2 to 1000. The curve falls from 4.303 at $\nu = 2$ and flattens toward 1.960, the value for $\nu = \infty$, written at the right end. A dashed line marks $k = 2$, which the curve crosses between $\nu = 60$ and 61. Three dots mark the cases of this section. The mean of five readings has 2.776 at $\nu = 4$, the book of @ex:rpt-book 2.447 at $\nu = 6$, and the milestone 1.969 at $\nu = 273$.
:::

## Many inputs: the Welch-Satterthwaite formula

A budget combines several terms, each with its own degrees of freedom $\nu_i$. Write $u_i(y) = \lvert c_i \rvert\, u(x_i)$ for the contribution of input $i$. The GUM treats $(y - Y)/u_\mathrm{c}$ as a $t$ variable with the **effective degrees of freedom**
$$ \nu_\mathrm{eff} = \frac{u_\mathrm{c}^4(y)}{\displaystyle\sum_{i=1}^{N} \frac{u_i^4(y)}{\nu_i}} , $$ {#eq:rpt-welch}
the formula of Welch and Satterthwaite [@jcgm2008gum]. A Type A term has $\nu_i = n - 1$, and a Type B term the $\nu_i$ of @sec:ins-type-b. A limit that you take as exact has $\nu_i = \infty$, and its term drops out of the sum. Then $k_p = t_p(\nu_\mathrm{eff})$, with $\nu_\mathrm{eff}$ cut down to the integer below it.

The formula holds under conditions. The inputs must be independent, and the output close to normal, as in @sec:rpt-expanded. The formula is an approximation that matches the variance of $u_\mathrm{c}^2$, and it is not exact. Correlated inputs have no place in it. If two correlated inputs both have $\nu_i = \infty$, as the two lengths of the pendulum do, their covariance stays in $u_\mathrm{c}$ and nowhere else. Two facts follow from the form of @eq:rpt-welch. $\nu_\mathrm{eff}$ is never smaller than the smallest $\nu_i$. A term with $\nu_i = \infty$ adds to $u_\mathrm{c}$ but not to the sum, so it raises $\nu_\mathrm{eff}$.

::: example ex:rpt-book (The thickness of a book)
A caliper reads the thickness of a book five times: 24.31, 24.40, 24.33, 24.42 and 24.36 mm. The maker gives a limit of error of 0.02 mm. Give the thickness with a 95 percent expanded uncertainty.

*Type A.* The mean is 24.364 mm and $s = \qty{0.04615}{mm}$, so $s/\sqrt{5} = \qty{0.020640}{mm}$ with $\nu = 4$.

*Type B.* The limit as a rectangle gives $0.02/\sqrt{3}\ \mathrm{mm} = \qty{0.011547}{mm}$. The maker's limit is taken as exact, so $\nu = \infty$.

*Combine.* $u_\mathrm{c} = \sqrt{0.020640^2 + 0.011547^2}\ \mathrm{mm} = \qty{0.023650}{mm}$.

*Degrees of freedom.* By @eq:rpt-welch, $\nu_\mathrm{eff} = 0.023650^4/(0.020640^4/4) = 6.90$, cut down to 6.

*Expand.* $t_{95}(6) = 2.447$, so $U = 2.447 \times 0.023650\ \mathrm{mm} = \qty{0.0579}{mm}$. The thickness is $(24.364 \pm 0.058)$ mm, with $k = 2.45$ and $p = 95$ percent.

*Meaning.* With $k = 2$ the interval would be $\pm 0.047$ mm, and it would hold the value with probability 0.908, not 0.954. The caliper's limit raised $\nu_\mathrm{eff}$ from 4 to 6.9, since it adds to $u_\mathrm{c}$ and nothing to the sum.
:::

## The degrees of freedom of the milestone

@tbl:rpt-welch applies @eq:rpt-welch to the pendulum of Chapter 5. The lengths, the amplitude and the clock rest on limits that the budget takes as exact. Three terms have finite $\nu_i$: the scatter of the five runs, and the two judgements of $r_\mathrm{g}^2$ and $C_\mathrm{b}$, each trusted to about 25 percent.

| Input | $u_i(g)$ in m/s² | $\nu_i$ | $u_i^4/\nu_i$ in m⁴/s⁸ |
| --- | --- | --- | --- |
| $\ell$, $d$, $\theta_0$, the clock | 0.006081, 0.015303, 0.001738, 0.000566 | $\infty$ | 0 |
| $T$, scatter of five runs | 0.001208 | 4 | $5.33 \times 10^{-13}$ |
| $r_\mathrm{g}^2$ | 0.007943 | 8 | $4.977 \times 10^{-10}$ |
| $C_\mathrm{b}$ | 0.002970 | 8 | $9.73 \times 10^{-12}$ |
| sum | | | $5.080 \times 10^{-10}$ |

: The effective degrees of freedom of the pendulum budget of Chapter 5. The combined $u_\mathrm{c} = \qty{0.019301}{m/s^2}$ includes the covariance of $\ell$ and $d$, which have $\nu = \infty$. {#tbl:rpt-welch}

With $u_\mathrm{c}^4 = 1.3877 \times 10^{-7}\ \mathrm{m^4/s^8}$, the formula gives $\nu_\mathrm{eff} = 273.2$. So $t_{95}(273) = 1.969$, and $k = 2$ holds 95.35 percent. The term of $r_\mathrm{g}^2$ makes up 98 percent of the sum. The judgement of the radius of gyration, not the five runs, sets how well $u_\mathrm{c}$ is known. The scatter of the runs has only four degrees of freedom, but its term is small, and the fourth power shrinks it further.

A rule of thumb follows. $k = 2$ holds at least 95 percent when $\nu_\mathrm{eff}$ is 61 or more. Below about 30 the $t$ factor matters, and below 10 it matters a lot. A large budget of Type B terms has many degrees of freedom. A budget dominated by a few repeated readings does not.

::: check chk:rpt-dof
1. Ten readings give $s(\bar{q}) = \qty{0.12}{s}$, and no other input matters. Find $U$ for 95 percent.
2. A budget has $u_1 = 0.4$ with $\nu_1 = 4$ and $u_2 = 0.3$ with $\nu_2 = \infty$, in the same unit. Find $\nu_\mathrm{eff}$ and $k$ for 95 percent.
3. Why does adding an input with $\nu = \infty$ raise $\nu_\mathrm{eff}$, although it adds to the uncertainty?
:::

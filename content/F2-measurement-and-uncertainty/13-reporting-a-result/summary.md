---
title: Summary
---

- The expanded uncertainty $U = k\,u_\mathrm{c}$ gives a coverage interval from $y - U$ to $y + U$. A report states $U$, the coverage factor $k$ and the coverage probability $p$ together. For a normal output $k = 1$, 2 and 3 give 68.27, 95.45 and 99.73 percent, and 95 percent needs $k = 1.960$. The rule $k = 2$ for about 95 percent needs an output close to normal and a well known $u_\mathrm{c}$. A rectangular output needs only $k = 1.645$ and is held entirely by $\pm 2u$; a $t$ with four degrees of freedom needs $k = 2.776$. The milestone of Chapter 7, $g = \qty{9.808494}{m/s^2}$ with $u_\mathrm{c} = \qty{0.019301}{m/s^2}$, becomes $(9.808 \pm 0.039)$ m/s² with $k = 2$. The sign $\pm$ belongs to the expanded uncertainty, and "the error is $\pm 3$ g" admits four meanings.
- An uncertain $u_\mathrm{c}$ needs a larger $k$. For a mean of $n$ readings, $k = t_p(n - 1)$. For a budget, the Welch-Satterthwaite formula gives $\nu_\mathrm{eff} = u_\mathrm{c}^4/\sum u_i^4/\nu_i$, cut down to an integer. It holds for independent inputs and a near normal output. Terms with $\nu_i = \infty$ add to $u_\mathrm{c}$ only. The book measured five times with a caliper has $u_\mathrm{c} = \qty{0.023650}{mm}$, $\nu_\mathrm{eff} = 6.90$ and $U = \qty{0.058}{mm}$ with $k = 2.447$. The pendulum budget has $\nu_\mathrm{eff} = 273.2$, set by the judgement of $r_\mathrm{g}^2$, so $k = 2$ holds 95.35 percent. From $\nu_\mathrm{eff} = 61$ on, $k = 2$ holds at least 95 percent.
- An uncertainty is itself uncertain by about $1/\sqrt{2\nu}$: 24 percent for ten readings and 4.3 percent for the milestone. So $u_\mathrm{c}$ and $U$ get at most two significant digits, and the value is rounded to the same decimal place. A correlation coefficient near 1 gets three. The lab of Chapter 12 is written $g = (9.822 \pm 0.029)$ m/s² with $k = 2$, or $9.822(14)$ m/s² in the concise notation. The digits in parentheses of the concise notation are always a standard uncertainty. $U$ is formed before rounding. Rounding $T_0$ to 1.80 s before computing $g$ moves it by 0.78 of its standard uncertainty, so every intermediate keeps all its digits.
- A plot must say what its bars are: $\pm s$, $\pm u$ of a mean and $\pm U$ differ by factors up to 3.2 for ten readings. Overlap of bars is not a test. With equal $u$, bars of $\pm u$ miss each other from $\zeta = 1.41$ on, and bars of $\pm 2u$ overlap up to $\zeta = 2.83$. The test of compatibility sets the limit at 2. Bars show no covariance. A fitted line is shown with its band and its residuals. The line of the drops of Chapter 12 is known best near 0.542 m, with $u = 0.365$ ms. Its residuals give $\chi^2 = 0.44$ for one degree of freedom.
- A notebook is written while the work goes on, so that someone else can check the result. It holds the date, the place and the conditions, and the raw readings with their units. It also holds the mistakes struck out with their reasons, and the model with each version of the budget. The names and versions of the data files go in too. A rule for leaving out a reading is written before the mean is known.
- The normal gravity of the WGS 84 ellipsoid follows the formula of Somigliana. It is 9.780325 m/s² at the equator, 9.806198 m/s² at 45° and 9.832185 m/s² at the poles, and the data set `normal-gravity` lists it. It falls with the height by the free-air gradient, $\qty{3.086e-6}{s^{-2}}$ at 45°, or 0.0031 m/s² per kilometre. The height above sea level will do for a home lab, since 100 m moves $\gamma$ by only $\qty{3.1e-4}{m/s^2}$. The model leaves out the gravity disturbance, whose root mean square on land is $u_\mathrm{d} = \qty{0.00048}{m/s^2}$. A measured $g$ is compared with it by $\zeta = (g - \gamma)/\sqrt{u_\mathrm{c}^2 + u_\mathrm{d}^2}$, which holds when the two share no input.
- The final budget of the lab has eleven independent rows. The class of the tape is one row, and $t_\mathrm{f}$ is split into its three means with the weights 0.308, 0.385 and 0.308. It gives $u_\mathrm{c} = \qty{0.014313}{m/s^2}$ and $\nu_\mathrm{eff} = 254.1$, and the lengths make 62 percent of $u_\mathrm{c}^2$. $10^6$ simulated trials spread 4 percent wider, because JCGM 101 widens each Type A input. They validate $\pm 2u_\mathrm{c}$ to two digits and fail $\pm t_{95}\,u_\mathrm{c}$. So $g = (9.822 \pm 0.029)$ m/s² with $k = 2$, or $9.822(14)$ m/s², with $u_\mathrm{r} = 1.46 \times 10^{-3}$, short of the aim of $10^{-3}$. At 49.21°, where the simulated readings were made, $\zeta = 0.85$, and in Hanoi the same value gives 2.46. Agreement does not show that the budget is right: the band $g \pm U$ meets the curve of $\gamma_0$ from 30.4° to the pole.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $U$ | the expanded uncertainty, $k\,u_\mathrm{c}$ | @sec:rpt-expanded |
| $k$ | the coverage factor | @sec:rpt-expanded |
| $p$ | the coverage probability of an interval | @sec:rpt-expanded |
| $y$, $Y$ | the estimate and the measurand | @sec:rpt-expanded |
| $\nu$ | the degrees of freedom of an uncertainty | @sec:rpt-dof |
| $t_p(\nu)$ | the factor of the $t$ distribution for the probability $p$ | @sec:rpt-dof |
| $u_i(y)$ | the contribution of input $i$ to $u_\mathrm{c}(y)$ | @sec:rpt-dof |
| $\nu_\mathrm{eff}$ | the effective degrees of freedom of a budget | @sec:rpt-dof |
| $u_\mathrm{r}$ | a relative standard uncertainty, $u/\lvert y \rvert$ | @sec:rpt-rounding |
| $r$ | a correlation coefficient | @sec:rpt-rounding |
| $\Delta$ | the gap between two results | @sec:rpt-plots |
| $\zeta$ | the gap between two results in units of its standard uncertainty | @sec:rpt-plots |
| $\gamma_0$ | the normal gravity on the ellipsoid | @sec:rpt-gravity-model |
| $\gamma$ | the normal gravity at a latitude and a height | @sec:rpt-gravity-model |
| $\varphi$ | the geodetic latitude | @sec:rpt-gravity-model |
| $h$ | the height above the ellipsoid | @sec:rpt-gravity-model |
| $u_\mathrm{d}$ | the standard uncertainty of normal gravity for the disturbance it leaves out | @sec:rpt-gravity-model |

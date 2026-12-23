---
title: Solutions
---

## Check yourself

::: answer chk:gof-ready
1. $\chi^2 = 1.0 + 4.0 + 0.25 = 5.25$ with $\nu = 2$, so the Birge ratio is $\sqrt{5.25/2} = 1.62$.
2. Each $w_i = 1/0.02^2 = 2500$, so $\sum_i w_i d_i^2 = 1.00 + 2.25 + 0.25 = 3.5$.
3. About 4.6 percent, 2.3 percent on each side.
4. The model is wrong. Residuals that march from one sign to the other trace a curve that the line misses.
:::

::: answer chk:gof-chi-square
1. $\chi^2 = 2.25 + 0.25 + 1.00 + 0 = 3.5$.
2. Each $z_i$ doubles, so each square and $\chi^2$ grow by a factor of 4.
3. The mean is 50 and the spread is $\sqrt{100} = 10$, so between about 40 and 60.
:::

::: answer chk:gof-degrees-of-freedom
1. $15 - 3 = 12$ for the quadratic, and $15 - 1 = 14$ for the line through the origin.
2. With $\nu = 4$ the reduced chi-square spreads by $\sqrt{2/4} = 0.71$, and the probability of a larger value is 0.23: ordinary. With $\nu = 400$ it spreads by only 0.071, so 1.4 lies 5.7 spreads above 1, with a probability of $2 \times 10^{-7}$: far too large.
3. Two parameters can always be chosen to pass through two points, whatever their errors. The residuals are zero, so nothing is left to test the model.
:::

::: answer chk:gof-reading
1. Too small: $P(\chi^2 \le 2.0) = 0.0006$ for $\nu = 12$. The most likely cause is $u(y_i)$ about $\sqrt{12/2} = 2.4$ times too large. Readings that are not independent, or that were adjusted toward the line, can also do it.
2. A wrong model, or $u(y_i)$ that are too small. A wrong model leaves a pattern in the residuals, such as an arch. Too small $u$ leave residuals that scatter without a pattern, only too widely.
3. The chi-square sees only the scatter of the points about the line. An error that all points share, such as a tape with a wrong scale, moves every point the same way and changes the slope, but not the residuals.
:::

::: answer chk:gof-residual-patterns
1. A funnel: the $u(y_i)$ grow with $x$, but the fit gave every point the same $u$. Measure the scatter at several $x$, and fit again with $u$ that grow with $x$.
2. Five runs, with $n_+ = 6$ and $n_- = 4$. @eq:gof-runs gives $1 + 2 \times 6 \times 4/10 = 5.8$, so 5 runs are ordinary.
3. No. A jump means that something changed halfway, such as the range of a meter or a slip of the set-up. Find the cause before you use the fit, even though $\chi^2$ passes.
:::

::: answer chk:gof-model-choice
1. No. $\Delta\chi^2 = 1.5$, below 3.84, and a chance drop this large happens in 22 percent of cases.
2. It passes through all $n$ points, so $\chi^2 = 0$ and $\nu = n - n = 0$. No value of $\chi^2$ could reject it.
3. $\Delta\chi^2 = 2.5^2 = 6.25$, with a probability of 0.012 of so large a drop by chance. The term is likely real, but look for a reason in the physics and more data before you keep it.
:::

::: answer chk:gof-pontius
1. The two readings at one load differ only by the scatter of the cell, so their differences measure that scatter with no model of the curve. That assumes the same scatter at every load and no drift between the two runs.
2. Yes. Their ratio is 0.956, while $s$ with 37 degrees of freedom and $s_\mathrm{pe}$ with 20 are each uncertain by 12 to 16 percent. The quadratic leaves nothing beyond the scatter of the cell to explain.
:::

## The chi-square and its degrees of freedom

::: answer exr:gof-predict-check
(a) Mean 8, standard deviation 4, range 2.2 to 17.5. (b) 0.009; $u$ about 2.2 times too large. (c) No: $\Delta\chi^2 = 0.24$.
:::

::: solution exr:gof-predict-check
(a) With $\nu = 10 - 2 = 8$, the mean is 8 and the standard deviation is $\sqrt{16} = 4$. The quantiles of @eq:gof-tail at 2.5 and 97.5 percent are 2.18 and 17.53. So a value of 1 would be suspiciously small, 10 ordinary, and 100 far too large. (b) $\chi^2 = 0.2 \times 8 = 1.6$, and $P(\chi^2 \le 1.6) = 0.0091$ (@ex:gof-small). The likely cause is that each $u$ is $1/\sqrt{0.2} = 2.2$ times too large. (c) No. A term whose true value is zero lowers $\chi^2$ by 1 on average, and the probability of a drop of 0.24 or more is 0.62. Its $C = -8 \pm 17$ mm/kg² is compatible with zero.
:::

::: answer exr:gof-expected-derive
(a) Mean 1, variance 2. (b) Mean $\nu$, standard deviation $\sqrt{2\nu}$. (c) Two linear constraints leave $n - 2$ free residuals.
:::

::: solution exr:gof-expected-derive
(a) $\langle Z^2 \rangle = 1$ is given. The variance is $\langle Z^4 \rangle - \langle Z^2 \rangle^2 = 3 - 1 = 2$. (b) Means add, so $\langle \sum Z_i^2 \rangle = \nu$. The $Z_i^2$ are independent, so their variances add as well, to $2\nu$, and the standard deviation is $\sqrt{2\nu}$. (c) The two equations tie the $n$ normalized residuals together, so they cannot all vary freely: given any $n - 2$ of them, the last two follow. The fitted line also comes closer to the points than the true line does, because it is chosen to make $\chi^2$ smallest. A full treatment, in math3:P2, Chapter 12, shows that the sum behaves exactly like $n - 2$ independent squares when the model is right and the errors are normal.
:::

::: answer exr:gof-dof
(a) 10. (b) 11. (c) 4. (d) 4. (e) 9.
:::

::: solution exr:gof-dof
(a) $12 - 2 = 10$. (b) The line through the origin has one parameter, so $12 - 1 = 11$. (c) The weighted mean is one parameter, so $5 - 1 = 4$, as for the Birge ratio of Chapter 8. (d) $7 - 3 = 4$. (e) Twelve points and three parameters, one slope and two intercepts, so $\nu = 9$.
:::

::: answer exr:gof-chart
(a) 0.09. (b) 0.07. (c) 0.98, so 0.02 below. (d) 0.03. Question (c) and (d).
:::

::: solution exr:gof-chart
The exact values, by @eq:gof-tail, are 0.092, 0.070, 0.981 and 0.029. Fits (a) and (b) are a little large, but a right fit does as badly in 7 to 9 cases of 100. Fit (d) does as badly in only 3 cases of 100: look at its residuals and its $u$. Fit (c) is too small: the probability of a chi-square of 3 or less with $\nu = 10$ is only 0.019, so its $u$ may be too large. Note that (a) and (d) have about the same probability with different reduced chi-squares, because small $\nu$ spreads widely.
:::

## Reading the chi-square

::: answer exr:gof-ohm
(a) $\nu = 3$, probability 0.089: acceptable, barely. (b) 5 runs, against 3.4 expected. (c) $\chi^2 = 6.18$, probability 0.10.
:::

::: solution exr:gof-ohm
(a) Five points and two parameters give $\nu = 3$. $P(\chi^2 \ge 6.53) = 0.089$, so a right fit does this badly in about one case of eleven. That is no reason to reject the line, but it is worth a look at the residuals. (b) The signs $- + - + -$ form 5 runs, with $n_+ = 2$ and $n_- = 3$. @eq:gof-runs gives $1 + 2 \times 2 \times 3/5 = 3.4$. Five is the most that five signs can form, and it occurs in one order of ten, so the alternation is no evidence of a periodic error. With five points, neither test can say much. (c) The slope is $R = \qty{0.0472}{V/mA}$, so $B\,u(I) = \qty{0.00236}{V}$ and $u_\mathrm{eff} = \sqrt{0.010^2 + 0.00236^2} = \qty{0.01027}{V}$. Then $\chi^2 = 6.18$ and its probability is 0.103. The currents add little, because their effect is a quarter of $u(V)$ and adds in quadrature.
:::

::: answer exr:gof-small-chi
(a) $\nu = 12$, probability 0.005. (b) $u$ should be $1/\sqrt{3}$ as large; $\chi^2 = 9.3$. (c) Readings that are not independent; readings adjusted or copied.
:::

::: solution exr:gof-small-chi
(a) $\nu = 14 - 2 = 12$, and $P(\chi^2 \le 3.1) = 0.0052$: only about one right fit in 190 scatters so little. (b) A rectangle of half-width $a$ has $u = a/\sqrt{3}$, not $a$. The group's $u$ is $\sqrt{3}$ times too large, so $\chi^2$ was 3 times too small: with the right $u$ it is $3 \times 3.1 = 9.3$, with a probability of 0.68 of a larger value. (c) A scale that settles slowly can give readings that follow one another, so they are not independent. Readings that were rounded, adjusted or copied toward a line scatter less than they should. Each also makes the $u$ of the slope too large.
:::

## Patterns and models

::: answer exr:gof-patterns
(a) An arch: a missing curve. (b) A wave: a periodic error. (c) Too small: $u$ too large. (d) A drift in time.
:::

::: solution exr:gof-patterns
(a) The residuals are high at both ends and low in the middle, with 7 runs where 10.6 are expected, and $\chi^2 = 77.1$ for $\nu = 18$. The law bends upward. Look for a curve that the physics suggests, and test it by $\Delta\chi^2$. (b) The residuals swing three times over the range, $\chi^2 = 77.7$. Something periodic in $x$, such as the pitch of a screw or a beat, adds to each reading. Find it and remove it, or put it in the model. (c) $\chi^2 = 1.26$ for $\nu = 18$, a reduced chi-square of 0.07: the stated $u$ is about $1/\sqrt{0.07} = 3.8$ times too large. Find how $u$ was set. (d) Against $x$ the residuals pass both tests: $\chi^2 = 23.1$, probability 0.19, and 10 runs where 11 are expected. Against the order of reading they form 2 runs: all negative at first, all positive later. The instrument drifted as it warmed. The random order of the readings kept the drift from forging a curve, but the drift still pulled the slope to $0.649 \pm 0.078$, 1.9 of its $u$ below the 0.80 used in the simulation. Measure a reference at the start and the end, and correct for the drift.
:::

::: answer exr:gof-runs
(a) $n_+ = 10$, $n_- = 6$, 5 runs. (b) 8.5. (c) Suspect a pattern; plot the residuals and find $\chi^2$.
:::

::: solution exr:gof-runs
(a) The runs are $+ + +$, $- -$, $+ + + +$, $- - - -$, $+ + +$: five, with ten plus and six minus signs. (b) @eq:gof-runs gives $1 + 2 \times 10 \times 6/16 = 8.5$. (c) Five runs or fewer happen in 4.7 percent of random orders, so the signs hint at a wave in the residuals. The run test uses only the signs, so it cannot say how large the misfit is. Plot the residuals in units of $u$ and find $\chi^2$ before you judge the model.
:::

::: answer exr:gof-model
(a) $\chi^2 = 9.93$, $\nu = 6$, probability 0.13. (b) $\chi^2 = 4.24$, $C = -0.055 \pm 0.023$. (c) $\Delta\chi^2 = 5.70$, probability 0.017.
:::

::: solution exr:gof-model
(a) The line is $y = 1.906 + 1.4476x$, with $u(A) = 0.234$ and $u(B) = 0.0463$. Then $\chi^2 = 9.93$ for $\nu = 6$, with a probability of 0.13 of a larger value. On its own, the line passes. (b) The quadratic gives $A = 8.710 \pm 0.161$, $B = 1.4476 \pm 0.0463$ and $C = -0.0552 \pm 0.0231$, with $\chi^2 = 4.24$ for $\nu = 5$. (c) $\Delta\chi^2 = 5.70$, which is $(C/u(C))^2 = 2.39^2$, with a probability of 0.017. The residuals of the line are lowest at both ends, the sign of a curve. The evidence favours the quadratic, at the 2 percent level, but not overwhelmingly. A reason from physics for a downward bend would settle it, and so would more points at the ends, where a curve differs most from a line. The simulation used a bend of $-0.065(x - 4.5)^2$.
:::

::: answer exr:gof-many-params
(a) The old minimum is one of the choices of the new fit. (b) The polynomial through $n$ points exists and is unique. (c) Mean 1; in 5 percent of cases.
:::

::: solution exr:gof-many-params
(a) Setting the new parameter to zero gives back every fit of the old model. The new fit takes the smallest $\chi^2$ over a larger set of choices, which contains the old best one, so its minimum can only be lower or equal. (b) The conditions $\sum_{k=0}^{n-1} p_k x_i^k = y_i$ for $i = 1, \dots, n$ are $n$ linear equations in $n$ unknowns. Their determinant, that of Vandermonde, is not zero when the $x_i$ differ, so there is one solution, with every residual zero. Then $\chi^2 = 0$ with $\nu = n - n = 0$. (c) The chi-square with one degree of freedom is the square of one standard normal variable, so its mean is 1, and it exceeds $1.96^2 = 3.84$ in 5 percent of cases.
:::

## The load cell and the glass

::: answer exr:gof-pontius-pure
(a) $s_\mathrm{pe} = 2.147 \times 10^{-4}$, $\nu = 20$. (b) 3885 and 33.8. (c) Ratio 0.956; compatible.
:::

::: solution exr:gof-pontius-pure
(a) The sum of the 20 terms $(y_{k,1} - y_{k,2})^2/2$ is $9.22 \times 10^{-7}$, so $s_\mathrm{pe} = \sqrt{9.22 \times 10^{-7}/20} = 2.147 \times 10^{-4}$. (b) With equal weights, the line leaves a sum of squares of $1.791 \times 10^{-4}$ and the quadratic $1.558 \times 10^{-6}$. Divided by $s_\mathrm{pe}^2$, they give $\chi^2 = 3885$ for $\nu = 38$ and 33.8 for $\nu = 37$. (c) $s = 2.052 \times 10^{-4}$, so $s/s_\mathrm{pe} = 0.956$. A standard deviation with $\nu$ degrees of freedom is uncertain by about $1/\sqrt{2\nu}$, here 12 percent for $s$ and 16 percent for $s_\mathrm{pe}$. The ratio of the two is uncertain by about 20 percent, so 0.956 is well within it.
:::

::: answer exr:gof-pontius-cubic
(a) $\chi^2 = 32.70$, $\Delta\chi^2 = 1.08$. (b) 1.04. (c) No.
:::

::: solution exr:gof-pontius-cubic
(a) The cubic gives $\chi^2 = 32.70$ for $\nu = 36$, so $\Delta\chi^2 = 33.78 - 32.70 = 1.08$ for one more parameter. (b) $D = 7.0 \times 10^{-23}$ with $u(D) = 6.8 \times 10^{-23}$, so $D/u(D) = 1.04$, whose square is $\Delta\chi^2$. (c) No. A drop of 1.08 is what a useless term gives on average, and $D$ is compatible with zero. The quadratic is enough. Without scaling, $x^3$ reaches $2.7 \times 10^{19}$ while the constant term is 1, and the normal equations lose most of their digits.
:::

::: answer exr:gof-glass-tau
(a) $\tau = 0.8417$ s, $u(\tau) = 0.0066$ s. (b) $B = -10.217$ dB/s, $\chi^2 = 117.1$ for $\nu = 23$, $R_\mathrm{B} = 2.26$, $\tau = 0.850(21)$ s. (c) The short fit spans whole beat periods.
:::

::: solution exr:gof-glass-tau
(a) $\tau = 20/(10.320 \ln 10) = \qty{0.8417}{s}$, and $u(\tau) = 0.8417 \times 0.080/10.320 = \qty{0.0066}{s}$. (b) The 25 readings give $B = -10.217\ \mathrm{dB/s}$ with $u(B) = 0.111\ \mathrm{dB/s}$, and $\chi^2 = 117.1$ for $\nu = 23$. The Birge ratio is 2.26. Then $\tau = \qty{0.8501}{s}$, with $u(\tau) = \qty{0.0092}{s}$ from the fit and 0.021 s after scaling. (c) The full fit lies 0.0083 s below 0.850 s, the short one only 0.0001 s above it. The beat adds a wave to the level. Over a whole number of periods the wave has no trend, so it adds scatter but no tilt. From 0 to 3.0 s there are 3.75 periods, and the extra three quarters of a period tilt the line. The short fit has a larger $u$, but less bias.
:::

::: answer exr:gof-knee
(a) A U shape: one line cannot follow two decays. (b) 1.26 s. (c) 0.405 s and 1.24 s.
:::

::: solution exr:gof-knee
(a) The residuals run from $+14$ down to about $-9$ near 1.2 s and back up to $+10$, with only 3 runs. The level bends: it falls fast at first, then slowly. The model of one exponential is wrong. (b) The amplitudes are equal when $e^{-t/0.40} = 0.10\, e^{-t/1.50}$, so $t = \ln 10/(1/0.40 - 1/1.50) = \qty{1.26}{s}$, close to the bottom of the U. (c) $\tau = 20/(21.43 \ln 10) = \qty{0.405}{s}$, with $u = \qty{0.010}{s}$, close to 0.40 s. $\tau = 20/(7.01 \ln 10) = \qty{1.24}{s}$, with $u = \qty{0.07}{s}$, 0.26 s short of 1.50 s. Two causes pull the second value. The fast mode still adds 0.27 dB to the level at 2.0 s and almost nothing at 3.0 s, which steepens the slope by about 0.24 dB/s. The rest, about 1.0 dB/s, is the scatter of only 11 readings over 1 s, 2.6 times $u(B) = 0.38\ \mathrm{dB/s}$. A fit of both modes at once would use all the readings.
:::

::: answer exr:gof-lab-own
Answers depend on your glass.
:::

::: solution exr:gof-lab-own
(a) Report $u$, the floor, the cut, $A$, $B$ and their $u$, $\chi^2$, $\nu$, the probability and the runs, as in @sec:gof-sound-decay-lab. (b) A wave of period $T_\mathrm{b}$ in the residuals is a beat of frequency $1/T_\mathrm{b}$. Choose the end of the fit at a whole number of periods from the start, and compare $\tau$ with that of the full fit. (c) With three values, the experimental standard deviation of their mean has only two degrees of freedom, so compare it with $u(\tau)$ by the test of Chapter 8, not by eye. A spread much larger than $u(\tau)$ means that each tap rings a little differently, for example because it strikes the glass at a different point and excites the two modes in a different ratio.
:::

::: hint exr:gof-lab-own
Fit only the readings at least 20 dB above the floor of the room, with $u$ from the scatter of the steady tone. Plot the residuals against time before you judge $\chi^2$. A wave in them is a beat, and its period sets the end of a fair fit.
:::

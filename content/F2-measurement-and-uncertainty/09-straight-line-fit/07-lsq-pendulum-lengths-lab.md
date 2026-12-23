---
title: "Lab: a pendulum at six lengths"
---

In Chapter 5 you timed one pendulum, and you found the centre of mass of the phone by balancing it on a pencil. A fit at several lengths finds that position by itself, from the intercept (@fig:lsq-lab-setup). Can one line give both $g$ and the hidden length, each with its uncertainty?

::: figure fig:lsq-lab-setup {fig=f2-09-lab-setup width=1}
The set-up of the lab, not to scale. (a) A heavy book holds the thread on a shelf, and the thread runs over the sharp edge. The phone in its zip bag hangs below and swings in a plane. A tape measures $L$ from the edge to the top of the bag. The centre of mass of the phone, marked by a cross, lies a distance $c$ below the top of the bag. (b) The six lengths, from 0.300 m to 1.500 m in steps of 0.240 m, drawn side by side as six threads of different length.
:::

::: lab lab:lsq-pendulum-lengths (A pendulum at six lengths) {kind=home kit=phone}
*Goal.* Measure the period of a phone pendulum at six lengths, and fit $T^2$ against $L$ with weights. Find $g$ from the slope and the offset $c$ from the intercept, with their uncertainties and their covariance.

*Kit.* A phone with an app that records the gyroscope with timestamps, such as phyphox [@staacks2018]. A zip bag. Thin strong thread, about 2 m. A steel tape. A heavy book, a shelf with a sharp edge, and a cushion.

*Steps.*

1. Seal the phone in the zip bag and tie the thread to the top of the bag. Lay the thread over the edge of the shelf and hold it with the heavy book (@fig:lsq-lab-setup). Put the cushion on the floor below.
2. Set $L = \qty{0.300}{m}$ from the edge to the top of the bag, and read $L$ with the tape.
3. Start the gyroscope recording. Pull the phone aside by one twentieth of $L$, about 3 degrees, and release it from rest. Let it swing for at least 22 periods.
4. From the record of the rotation rate, read the times of successive peaks, and skip the first swing. Take 20 periods, and find their mean $\bar{T}$ and their experimental standard deviation $s$.
5. Repeat steps 2 to 4 at $L = 0.540$, 0.780, 1.020, 1.260 and 1.500 m.
6. Find $u(\bar{T}) = s/\sqrt{20}$, $T^2$ and $u(T^2)$ by @eq:lsq-u-t2. Find $u(L)$ from the tape and your reading, and check $B\,u(L)$ against $u(T^2)$.
7. Subtract $(4\pi^2/g)\,r_\mathrm{g}^2/(L + c)$ from each $T^2$ for the size of the phone, with $r_\mathrm{g}^2$ and $c$ from Chapter 5 and $g = \qty{9.81}{m/s^2}$. Fit $T^2 = A + BL$ with the weights $1/u_\mathrm{eff}^2$ of @eq:lsq-effective-variance. Plot the residuals.
8. Find $g$, $c$ and their uncertainties. Predict the period at $L = \qty{0.900}{m}$ with its uncertainty, and then measure it.

::: safety
Hold the thread with a heavy book that cannot slide, and keep the cushion under the swing in case the knot slips. Keep faces and hands out of the path of the phone. Stand on the floor, not on a chair, to set the longer lengths. Do not swing the phone in a wide arc: small swings are also the ones the law needs.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. They were made for $g = \qty{9.8100}{m/s^2}$ and $c = \qty{0.0800}{m}$, with a scatter of 0.010 s in each period and of 0.5 mm in each length. The simulation ignores the size of the phone and the amplitude of the swing, so the analysis skips the correction of step 7. The mean periods are those of @sec:lsq-linear-laws:

| $L$ (m) | $\bar{T}$ (s) | $s$ (ms) | $u(\bar{T})$ (ms) | $u_\mathrm{eff}(T^2)$ (s²) |
| --- | --- | --- | --- | --- |
| 0.300 | 1.23700 | 9.25 | 2.07 | 0.00550 |
| 0.540 | 1.58315 | 10.43 | 2.33 | 0.00765 |
| 0.780 | 1.86170 | 7.69 | 1.72 | 0.00671 |
| 1.020 | 2.10435 | 8.15 | 1.82 | 0.00792 |
| 1.260 | 2.32310 | 9.92 | 2.22 | 0.01050 |
| 1.500 | 2.52130 | 7.96 | 1.78 | 0.00920 |

@fig:lsq-lab-periods shows the 20 periods at each length, with about the same spread at every length, as the simulation assumed. In your own record, look for a spread that changes with $L$ or a drift within one run.

::: figure fig:lsq-lab-periods {fig=f2-09-lab-periods width=1}
The 20 simulated periods at each of the six lengths, as dots, each minus the mean period at its length, in milliseconds. A short bar marks $\pm u(\bar{T})$ about zero at each length. The dots spread over about $\pm 20$ ms at every length.
:::

The weighted fit, with the effective variances, gives
$$ A = \qty{0.32704}{s^2} , \quad u(A) = \qty{0.00641}{s^2} , \quad B = \qty{4.02217}{s^2/m} , \quad u(B) = \qty{0.00753}{s^2/m} , $$
with $u(A, B) = \qty{-4.2515e-5}{s^4/m}$, so $r(A, B) = -0.881$. The residuals lie between $-0.64$ and $+0.96$ of their $u_\mathrm{eff}$, with no pattern (@fig:lsq-opening).

*The value of g.* $g = 4\pi^2/B = \qty{9.81520}{m/s^2}$, and $u(g) = g\,u(B)/B = \qty{0.01837}{m/s^2}$. So $g = 9.815(18)$ m/s².

*The offset c.* $c = A/B = \qty{0.081308}{m}$. It depends on both $A$ and $B$, so its uncertainty needs their covariance. With $\partial c/\partial A = 1/B$ and $\partial c/\partial B = -c/B$, @eq:cov-law gives
$$ u^2(c) = \frac{u^2(A) + c^2 u^2(B) - 2c\, u(A, B)}{B^2} , $$ {#eq:lsq-u-c}
and $u(c) = \qty{1.73}{mm}$, against 1.60 mm without the covariance. The covariance is negative, so the term with the minus sign adds, and the honest uncertainty is larger: $c = 81.3(1.7)$ mm.

*The covariance of g and c.* Both come from the same line, so they are correlated. Their correlation coefficient is $+0.90$: a fit that gives too large a $g$ tends to give too large a $c$ as well. @fig:lsq-lab-result shows the pair as an ellipse.

::: figure fig:lsq-lab-result {fig=f2-09-lab-result width=0.8}
The result of the simulated lab in the plane of $g$ (horizontal) and $c$ (vertical). The dot is the fit, $g = 9.8152$ m/s² and $c = 81.3$ mm. The ellipse of one standard uncertainty around it is tilted up to the right, for a correlation of $+0.90$. The values used to simulate the readings, 9.8100 m/s² and 80.0 mm, lie slightly outside the lower right edge of the ellipse, marked by a cross.
:::

*The milestone.* Predict the period at $L = \qty{0.900}{m}$. The line gives $T^2 = A + 0.900\,B = \qty{3.94699}{s^2}$, and @eq:lsq-band gives $u(T^2) = \qty{0.00323}{s^2}$, with the covariance. So $T = \qty{1.98670}{s}$ with $u(T) = u(T^2)/(2T) = \qty{0.00081}{s}$. If you used $g$ and $c$ as independent, you would find 0.00255 s, three times as large. Now set $L = \qty{0.900}{m}$, time 20 periods, and compare with the test of @sec:cmb-two-results.

## Comparison and limits

The simulated readings return $g$ within 0.28 standard uncertainties of the value used to make them, and $c$ within 0.76. One at a time, both are close. As a pair they lie slightly outside the ellipse of @fig:lsq-lab-result. With the correlation $+0.90$, a $c$ 0.76 of its $u$ low should come with a $g$ about 0.68 of its $u$ low, not 0.28. With real readings, compare $g$ with your pendulum of Chapter 5 and the falling ball of Chapter 8, by the test of compatibility. Compare $c$ with the balance line of Chapter 5.

The fit rests on a model, and the model has limits:

- The phone is not a point. A rigid body with the radius of gyration $r_\mathrm{g}$ adds $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$ to $T^2$, with $\ell = L + c$, most at the shortest length. The residual plot does not show it. For the phone of Chapter 5, the term would raise $g$ by $\qty{0.045}{m/s^2}$, 2.5 times $u(g)$, and $c$ by 7.9 mm. Yet no residual would move by more than 0.55 of its $u_\mathrm{eff}$, because the fit hides the term in $A$ and $B$. With a real phone, subtract the term before the fit, as in step 7 and @exr:lsq-phone-size.
- The period grows with the amplitude, by about $\theta_0^2/16$ for a swing of $\theta_0$ radians. At 3 degrees that is 0.017 percent, and it lowers $g$ by 0.034 percent if every swing has that amplitude.
- One tape reads all six lengths, so an error in its scale changes every $L$ in proportion. The fit cannot see it, because such errors of the $x_i$ are shared, not independent. It moves $g$ by the same relative amount, so add it as a Type B input.

A result far from the accepted value is not a failed lab. Look at the residual plot first: it shows one bad point, a wrong model or wrong uncertainties when the effect is large. A small smooth term, like the size of the phone, hides in the parameters, so check each term of the model as well.

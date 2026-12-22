---
title: "Lab: a torch and the inverse square"
---

This lab tests @eq:lit-inverse-square with the torch of one phone and the light sensor of a second phone. You read the illuminance at ten distances and at six angles. A straight line through the distances gives the luminous intensity of the torch, and it also tells you where the light seems to come from. The angles test the cosine law, and the sensor itself. @fig:lit-lab-setup shows the set-up. The tables and the graphs of this section show simulated readings, not a measurement.

::: figure fig:lit-lab-setup {fig=e3-01-lab-setup width=1}
(a) The set-up seen from the side. The torch phone stands on books with its LED at the height of the light sensor of the second phone, which faces it at the distance $r$ along a tape measure. The light seems to come from a point $r_0$ behind the glass of the torch. (b) Seen from above: for the angle part, the sensor phone turns about its sensor by the angle $\theta$ on a protractor printed on paper. The drawing is not to scale.
:::

## A straight line from the inverse square

Three effects move the readings away from $I_\mathrm{v}/r^2$. The room is not fully dark, so the sensor reads a background $E_\mathrm{b}$ with the torch off. You measure $r$ from the glass of the torch, but the light seems to come from a point $r_0$ behind it, inside the lens of the LED. And the torch is not a point at a short distance. The lab keeps $r$ at least \qty{0.20}{m}, twenty times the size of the LED, so that the third effect is small. With the first two,
$$ E_\mathrm{v} = \frac{I_\mathrm{v}}{(r + r_0)^2} + E_\mathrm{b} . $$ {#eq:lit-lab-model}

Subtract the background and take the inverse square root of both sides:
$$ y = \frac{1}{\sqrt{E_\mathrm{v} - E_\mathrm{b}}} = \frac{1}{\sqrt{I_\mathrm{v}}}\,r + \frac{r_0}{\sqrt{I_\mathrm{v}}} . $$ {#eq:lit-lab-line}
A plot of $y$ against $r$ is a straight line. Its slope gives the luminous intensity: $I_\mathrm{v}$ is one over the square of the slope. The ratio of the intercept to the slope gives $r_0$. If the light did not fall as the inverse square, the points would lie on a curve.

::: lab lab:lit-torch-inverse-square (A torch and the inverse square) {kind=home kit=phone}
*Goal.* Measure the illuminance of a phone torch at ten distances from \qty{0.20}{m} to \qty{1.50}{m}. Find its luminous intensity to a few percent and the distance $r_0$ of its effective source point. At \qty{0.50}{m}, measure the illuminance at six angles and compare it with the cosine law.

*Kit.* Two phones: one with a torch, and one with the phyphox app, which shows the reading of its light sensor in lux [@staacks2018]. A small LED torch can take the place of the first phone. A tape measure of \qty{2}{m}, tape, two stacks of books, a protractor printed on paper, and a table at least \qty{1.6}{m} long in a room that you can make dark.

*Steps.*

1. Find the light sensor of the second phone. Open the light sensor of phyphox, point the phone at a lamp, and cover small parts of the top of the screen with a finger. The reading falls most when you cover the sensor. Mark its place with a small piece of tape beside it.
2. Tape the tape measure along the table. Stand the torch phone on its books at the zero of the tape, with the glass of the torch at the zero and the torch facing along the tape.
3. Stand the sensor phone on its books, facing the torch, with the sensor at the height of the LED and over the tape. Move it until it reads the most light, and mark this line on the table with tape. Keep the phone on this line.
4. Make the room dark. With the torch off, read the sensor for about \qty{5}{s} and write down the mean. This is $E_\mathrm{b}$.
5. Switch the torch on. Put the sensor at $r = 0.20$, 0.25, 0.30, 0.40, 0.50, 0.60, 0.80, 1.00, 1.20 and \qty{1.50}{m}, measured from the glass of the torch to the sensor. At each distance, write down the mean of about \qty{5}{s} of readings.
6. At $r = \qty{0.50}{m}$, put the protractor under the sensor phone with its centre under the sensor. Turn the phone about the sensor to $\theta = 0$, 15, 30, 45, 60 and \qty{75}{°}, and write down the mean reading at each angle.
7. Read the first distance again. If the reading changed by more than 2 percent, the torch has dimmed as it became warm: let it cool and do the run again, faster.

::: safety
The LED of a phone torch is bright. Do not look into it from close, and point it along the table, away from faces. Switch it off between runs, because it gets warm. You work in a dark room: clear the floor of bags and cables first, and keep a second light at hand that you switch on when you move. Keep the phones on the books, away from the edge of the table.
:::
:::

## The analysis

*Simulated readings.* The readings in the tables of this section are simulated readings, not a measurement. They were computed from @eq:lit-lab-model with $I_\mathrm{v} = \qty{28.0}{cd}$, $r_0 = \qty{9}{mm}$ and $E_\mathrm{b} = \qty{0.8}{lx}$, with a random error of 2 percent of the signal plus \qty{0.2}{lx}, and rounded to \qty{0.1}{lx}. Make your own runs and use your own numbers.

The background is $E_\mathrm{b} = \qty{0.8}{lx}$. The table gives the readings at the ten distances, and $y$ of @eq:lit-lab-line.

| $r$ (m) | 0.20 | 0.25 | 0.30 | 0.40 | 0.50 | 0.60 | 0.80 | 1.00 | 1.20 | 1.50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 641.8 | 420.8 | 292.4 | 165.0 | 107.8 | 74.6 | 43.6 | 29.3 | 19.7 | 12.8 |
| $y$ ($\mathrm{lx^{-1/2}}$) | 0.0395 | 0.0488 | 0.0586 | 0.0780 | 0.0967 | 0.1164 | 0.1529 | 0.1873 | 0.2300 | 0.2887 |

In the first row, $y = 1/\sqrt{\qty{641.8}{lx} - \qty{0.8}{lx}} = \qty{0.0395}{lx^{-1/2}}$. An error $\sigma_E$ in a reading gives the error $\sigma_y = \tfrac{1}{2}\,y\,\sigma_E/(E_\mathrm{v} - E_\mathrm{b})$ in $y$, so a reading with an error of 2 percent gives $y$ with an error of 1 percent. The far points, where the background error of \qty{0.2}{lx} counts more, have larger errors. The straight line that fits best, with each point weighted by $1/\sigma_y^2$, has the slope $0.18975$ with a standard error of $0.00151$, in $\mathrm{lx^{-1/2}\,m^{-1}}$, and the intercept $0.00158$ with a standard error of $0.00052$, in $\mathrm{lx^{-1/2}}$. So
$$ I_\mathrm{v} = \frac{1}{0.18975^2}\ \mathrm{cd} = \qty{27.8}{cd} , \qquad r_0 = \frac{0.00158}{0.18975}\ \mathrm{m} = \qty{8}{mm} , $$
with the standard errors \qty{0.4}{cd} and \qty{3}{mm}. The relative error of $I_\mathrm{v}$, 1.6 percent, is twice the relative error of the slope. The slope has the unit $\mathrm{lx^{-1/2}\,m^{-1}}$, so one over its square has the unit $\mathrm{lx\,m^2}$, which is the candela. @fig:lit-lab-record shows the readings and the fit.

::: figure fig:lit-lab-record {fig=e3-01-lab-record width=1}
Simulated readings of the lab, not a measurement. (a) The illuminance against the distance, on logarithmic scales, with the background subtracted. The solid line is @eq:lit-lab-model with the fitted $I_\mathrm{v}$ and $r_0$; the dashed line is the best power law with no $r_0$, whose exponent is $-1.97$. (b) $y$ against $r$ with the straight line that fits best, drawn back to $r = 0$, where its intercept gives $r_0$. (c) The ratio of the reading at the angle $\theta$ to the reading at $\theta = 0$, with the background subtracted, against $\theta$, with $\cos\theta$ (dashed line).
:::

The line passes through all ten points within their errors: the sum of the squares of the residuals, each divided by its error squared, is 4.1 for 8 degrees of freedom. The inverse square law holds from \qty{0.2}{m} to \qty{1.5}{m}. The fitted $I_\mathrm{v}$ agrees with the value of the model, \qty{28.0}{cd}, within one standard error, and so does $r_0$.

The offset $r_0$ matters. A power law fitted to the same readings with no offset gives the exponent $-1.97$, not $-2$. This looks like a failure of the inverse square law, but it is only the wrong zero for $r$. With the offset, the exponent is $-2.00$. A source point some millimetres inside the torch is what you expect: the light leaves a small lens over the LED, and the lens moves the point where the rays seem to meet.

The table gives the readings at the six angles, at $r = \qty{0.50}{m}$.

| $\theta$ (°) | 0 | 15 | 30 | 45 | 60 | 75 |
| --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 110.0 | 106.0 | 94.6 | 75.3 | 53.4 | 26.5 |
| ratio | 1.000 | 0.963 | 0.859 | 0.682 | 0.482 | 0.235 |
| $\cos\theta$ | 1.000 | 0.966 | 0.866 | 0.707 | 0.500 | 0.259 |

The ratio is $(E_\mathrm{v} - E_\mathrm{b})$ at $\theta$ divided by the same at $\theta = 0$. Up to \qty{30}{°} it follows $\cos\theta$ within 1 percent. At \qty{45}{°} and \qty{60}{°} it is 4 percent low, and at \qty{75}{°} it is 9 percent low. The light is the same at all these angles, so the cause is the sensor. Its small window and the frame of the phone shade it at large angles. This is why the distance part of the lab keeps the sensor facing the torch, at $\theta = 0$.

## The uncertainty

The fit gives $I_\mathrm{v}$ to 1.6 percent, but three systematic errors can be larger. The calibration of a phone sensor is good to about 10 to 20 percent, and it moves all the readings by the same factor. It changes $I_\mathrm{v}$ by that factor, but not $r_0$ or the exponent. To test it, compare the readings of two phones at the same place. The background can change while you work, if a screen or a window lights the room. Read it again at the end. An error of \qty{0.5}{lx} in $E_\mathrm{b}$ moves the reading at \qty{1.5}{m} by 4 percent but the reading at \qty{0.2}{m} by less than 0.1 percent. Last, the torch dims as it warms, which step 7 tests.

::: check chk:lit-torch-lab
1. Why does the lab plot $1/\sqrt{E_\mathrm{v} - E_\mathrm{b}}$, and not $E_\mathrm{v}$, against $r$?
2. The sensor reads 15 percent high at all distances. How do the fitted $I_\mathrm{v}$ and $r_0$ change?
3. Use the fitted values to predict the reading at $r = \qty{2.00}{m}$, with the background.
:::

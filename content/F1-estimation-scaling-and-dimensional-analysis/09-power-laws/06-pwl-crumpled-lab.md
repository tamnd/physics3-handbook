---
title: "Lab: crumpled paper balls"
---

@sec:pwl-fractals gave a fractal dimension between 2 and 3 for crumpled paper. You can measure it with paper, scissors, a kitchen scale and a ruler. The lab is also a full test of the methods of this chapter: a fit on log axes, its uncertainty and its conditions.

::: lab lab:pwl-crumpled-paper (Crumpled paper balls) {kind=home kit=kitchen}
*Goal.* Crumple pieces of paper of five sizes into balls, and measure their diameters. Find the exponent of @eq:pwl-mass-diameter from a fit on log axes, with its uncertainty, and compare it with 2.5.

*Kit.* Ten sheets of printer paper of one kind, A4 of \qty{80}{g/m^2} or similar. Scissors. A kitchen scale. A caliper, or two set squares and a ruler. A pencil.

*Steps.*

1. Put 10 sheets on the scale together, and divide the reading by 10. This is the mass of one sheet. A scale that reads to 1 g gives it to about 0.05 g, or 1 %.
2. Take six of the sheets. Cut three of them as in @fig:pwl-lab-setup, into pieces of 1/2, 1/4, 1/8, 1/16 and 1/16 of the sheet. Keep three whole sheets. You now have three pieces of each of the five sizes, and three pieces of 1/16 to spare.
3. Crumple each piece into a ball between your hands. Press each ball in the same way, as firmly as you can, for about ten seconds.
4. Leave all the balls for the same time, such as one hour. A crumpled ball slowly opens a little.
5. Measure the diameter of each ball in three directions, and take the mean. With set squares, put the ball between them on the ruler and read the distance between them.
6. Find the mass of each piece from its fraction of a sheet. Plot $\log_{10} d$ against $\log_{10} m$, and fit a line by least squares.

::: safety
Cut away from your fingers. Keep the scissors closed when you do not use them.
:::
:::

::: figure fig:pwl-lab-setup {fig=f1-09-lab-setup width=0.8}
The set-up of @lab:pwl-crumpled-paper. A sheet is cut into pieces, and each piece is crumpled into a ball. The diameter of the ball is read between the jaws of a caliper. Not to scale.
:::

## Which way to fit

@eq:pwl-mass-diameter gives the mass from the diameter. In the lab, the masses come from the fractions of a sheet and are known to about 1 %. The diameters of balls of one mass scatter by several percent, because no two balls are crumpled in the same way. Least squares asks for the scatter in the quantity on the vertical axis, as @sec:pwl-least-squares showed. So fit
$$ \log_{10} d = k + s \log_{10} m , \qquad D_\text{f} = \frac{1}{s} , \qquad u(D_\text{f}) = \frac{u(s)}{s^{2}} . $$ {#eq:pwl-lab-fit}
The last form follows from $\mathrm{d}D_\text{f}/\mathrm{d}s = -1/s^{2}$.

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured, so use your own. They come from @eq:pwl-mass-diameter with $D_\text{f} = 2.5$ and a diameter of 60 mm for a whole sheet. The diameters have a random scatter of 5 %. A sheet has a mass of 4.99 g.

| Piece | $m$ (g) | Diameters of three balls (mm) |
| --- | --- | --- |
| 1/16 | 0.312 | 20.9, 19.5, 19.2 |
| 1/8 | 0.624 | 25.5, 23.8, 24.9 |
| 1/4 | 1.247 | 30.9, 35.9, 37.2 |
| 1/2 | 2.495 | 44.1, 46.1, 45.1 |
| 1 | 4.99 | 64.1, 61.9, 58.1 |

@fig:pwl-crumpled plots the 15 balls. The fit of @eq:pwl-lab-fit gives $s = 0.412 \pm 0.015$, so
$$ D_\text{f} = 2.43 \pm 0.09 . $$
The value 2.5 of the simulation lies within one uncertainty. With 15 simulated balls, the fit finds the exponent to about 4 %.

::: figure fig:pwl-crumpled {fig=f1-09-crumpled width=0.8}
The diameter of crumpled balls of paper against their mass, on log axes, from the simulated readings of this section. The line in the accent is the fit of @eq:pwl-lab-fit.
:::

## What your own balls may give

Real balls can give a different value, and the difference has causes. Hands do not press a small piece and a whole sheet in the same way. Thick paper folds less than thin paper. A ball keeps opening for days, so the time before you measure matters too. Hayase and colleagues left their balls for seven days, and found $D_\text{f} = 2.7 \pm 0.1$ for tracing paper [@hayase2021].

Check the conditions of the fit too. Plot the residuals against $\log_{10} m$, as in @sec:pwl-least-squares. A curve in the residuals says that one exponent does not fit all five sizes. A single point far from the line is often a misread caliper. Measure that ball again before you leave it out.

::: check chk:pwl-crumpled-lab
1. A fit gives $s = 0.38 \pm 0.02$. Find $D_\text{f}$ and its uncertainty.
2. Why should the fit put $\log_{10} d$, and not $\log_{10} m$, on the vertical axis?
3. Your largest balls give a diameter of 70 mm and your smallest 22 mm, for masses in the ratio 16. Find $D_\text{f}$ from these two sizes.
:::

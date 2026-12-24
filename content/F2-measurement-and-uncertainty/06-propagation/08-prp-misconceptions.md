---
title: Misconceptions
---

The law of propagation is one line of algebra, but its conditions are easy to forget. Six wrong ideas about it turn up in lab reports, and each comes here with the evidence against it.

::: misconception mis:prp-add-relative (The relative uncertainties of a product add)
For independent inputs the squares of the relative uncertainties add, each times its power squared (@eq:prp-power, @sec:prp-products). For the pendulum, $0.250 + 0.223 = 0.473$ percent overstates $u_\mathrm{r}(g) = 0.335$ percent by 41 percent. The plain sum bounds the relative error if no error exceeds its uncertainty. It is not a standard uncertainty.
:::

::: misconception mis:prp-square (A square has the relative uncertainty of its root)
Squaring doubles a relative uncertainty, because the power enters @eq:prp-power as a factor. A tile known to 1 part in 600 on its side has an area known to 2 parts in 600 (@ex:prp-tile). The period of a pendulum, known to 0.11 percent, gives 0.22 percent to $g$ (@sec:prp-products). That is the answer to the first question of the Predict: 2 percent.
:::

::: misconception mis:prp-small-inputs (Small uncertainties in every input give a small one in the output)
The output inherits each uncertainty times its sensitivity coefficient, and a coefficient can be large. An angle known to half a degree gives a height known to 1.8 percent at 40 degrees but to 10 percent at 85 degrees (@ex:prp-tree, @ex:prp-tower). A short time known to 0.01 s gives a speed known to 20 percent (@sec:prp-nonlinear). Look at $c_i u(x_i)$, not at $u(x_i)$.
:::

::: misconception mis:prp-exact (The law of propagation is exact)
The law keeps only the first-order term of a Taylor expansion (@eq:prp-taylor, @sec:prp-law). It is exact for a model that is linear in its inputs, and close for a model nearly straight across the uncertainties. For the tower at 85 degrees it is low by 4 percent, and the steps of $\pm u$ differ by 20 percent (@ex:prp-tower). Test it by stepping each input both ways.
:::

::: misconception mis:prp-angle (The angle at which you sight a tree does not matter)
The angle contributes $2u(\theta)/\sin 2\theta$ to $u_\mathrm{r}(H)$, which is smallest at 45 degrees and grows fast towards 0 and 90 degrees (@eq:prp-best-angle, @sec:prp-design). It is three times as large at 10 or 80 degrees. That is the answer to the second question of the Predict: stand where the angle is near 45 degrees, at a distance near the height. The lab at three distances shows it (@sec:prp-height-lab).
:::

::: misconception mis:prp-step (A step of one uncertainty always gives the same as the derivative)
The step $f(x + u) - f(x)$ and the product $f'(x) u$ agree only where the curve is nearly straight across the band. At 85 degrees the step up is 6.38 m and the step down 5.22 m, against 5.74 m from the derivative (@sec:prp-nonlinear). Where the slope is zero, as for $\sin\theta$ at 90 degrees, the derivative gives zero and the step does not. The difference between them is the test, not an error to hide.
:::

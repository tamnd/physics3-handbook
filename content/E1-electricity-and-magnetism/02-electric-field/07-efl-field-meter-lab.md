---
title: "Lab: a soda-can field meter"
---

Coulomb's law says that the field of a small charged body falls as $1/r^2$. Can you see this at home? An empty [soda can]{.idx key="field meter, soda-can"} and a strip of kitchen foil make a meter that shows the field of a rubbed balloon. You measure the angle of the foil at several distances and find the power of $r$. @fig:efl-can-meter shows the set-up.

::: figure fig:efl-can-meter {fig=e1-02-can-meter width=1}
The set-up. An empty can stands on an upside-down plastic cup. A foil leaf hangs from the top of the can on the side away from the balloon. The balloon hangs on a thread at the distance $r$ from the axis of the can, with its centre at the height of the middle of the can. The leaf stands out at the angle $\theta$.
:::

::: lab lab:efl-can-meter (A soda-can field meter) {kind=home kit=kitchen}
*Kit.* An empty aluminium drink can, clean and dry; a plastic cup; kitchen foil; tape; a balloon; thread; a ruler or a tape measure. You also need a paper protractor (print one, or draw lines every $5^\circ$ on a card), a phone camera and a wool sweater or dry hair. Work on a dry day.

*Steps.*

1. Turn the cup upside down on a table, at least \qty{50}{cm} from walls and metal objects, and stand the can on it. The cup insulates the can from the table.
2. Cut a strip of foil \qty{1}{cm} wide and \qty{5}{cm} long. Tape its top end to the side of the can near the top, so that the strip hangs down against the can. Tape the protractor to the can behind the strip, with its centre at the top of the strip.
3. Hang the balloon on a thread from a shelf or a stick, with its centre at the height of the middle of the can, on the side opposite the strip. Mark the distances $r = 16, 18, \ldots, \qty{28}{cm}$ from the axis of the can on the table.
4. Touch the can with your hand to remove any charge from it. Rub the balloon all over with the wool, and hang it at the farthest mark.
5. Wait until the leaf is still. Take a photo of the leaf and the protractor from the side, and read the angle $\theta$ of the leaf from the vertical.
6. Move the balloon to each nearer mark in turn, and repeat step 5. Then go back out to the far marks, to see if the balloon lost charge. If the balloon touches the can, touch the can with your hand, rub the balloon again and start again.

::: safety
Balloons and their pieces can choke a small child: keep them away from young children and pick up every piece of a burst balloon. Some people are allergic to latex; use balloons of another material if needed. Do not cut the can: a cut edge of a can is sharp. Use only a can that is empty and whole.
:::
:::

## How the meter works

Suppose that the balloon is negative. Its field pushes the free electrons of the can to the far side, so the far side of the can becomes negative and the near side positive. The leaf on the far side gets negative charge too, and the can pushes it away, like the leaves of the electroscope of Chapter 1. A stronger field pushes more charge to the far side, and the leaf stands out further.

For a numerical model we need two results of later chapters. A long metal cylinder in a uniform field at right angles to its axis carries the charge density $\sigma = 2\varepsilon_0 E$ on the line of its surface that faces away from the source of the field. We take this result without proof: it comes from the solution of [Laplace's equation]{.idx} outside a cylinder [@griffiths2017]. A charged metal surface feels an outward pressure $\sigma^2/(2\varepsilon_0)$ (Chapter 5). This pressure acts at right angles to the leaf, at its middle on average, and the weight acts at the middle too. Take the torques about the top of the leaf: the push of the field balances the part $\sin\theta$ of the weight that turns the leaf. For foil with the mass $\rho_A$ for each unit of area,
$$ \sin\theta = \frac{\sigma^2}{2\varepsilon_0\,\rho_A g} = \frac{2\varepsilon_0 E^2}{\rho_A g} . $$ {#eq:efl-can-meter}
Kitchen foil is $\qty{10}{µm}$ to $\qty{25}{µm}$ thick, by brand and grade. Take $\qty{16}{µm}$, a common value for standard foil. Then $\rho_A = \qty{2700}{kg/m^3} \times \qty{16e-6}{m} = \qty{0.043}{kg/m^2}$ and $\rho_A g = \qty{0.42}{N/m^2}$. The leaf stands out at $20^\circ$ in a field of $\qty{9.0e4}{N/C}$, far below the breakdown field of air. To find $\rho_A$ for your own foil, weigh a sheet of $\qty{0.30}{m} \times \qty{1.0}{m}$ on a kitchen scale and divide its mass by its area. At $\qty{16}{µm}$ the sheet has a mass of $\qty{13}{g}$.

The model is rough: the can is short, the balloon is not small, and once the leaf lifts it is no longer part of the surface of the can. But we use it only for one thing: $\sin\theta$ is in proportion to $E^2$. If the field falls as $E \propto r^n$, then $\sin\theta \propto r^{2n}$, and a log-log plot of $\sin\theta$ against $r$ is a straight line of slope $2n$. Coulomb's law predicts $n = -2$, a slope of $-4$.

## The analysis

If you did the lab, use your own readings. The readings in the table are simulated: we made them from @eq:efl-can-meter for a balloon with the charge $\qty{0.40}{µC}$, added reading errors of up to $1.5^\circ$, and rounded to whole degrees.

| $r$ (cm) | 16 | 18 | 20 | 22 | 24 | 26 | 28 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\theta$ | $57^\circ$ | $30^\circ$ | $20^\circ$ | $12^\circ$ | $10^\circ$ | $6^\circ$ | $6^\circ$ |
| $\sin\theta$ | 0.839 | 0.500 | 0.342 | 0.208 | 0.174 | 0.105 | 0.105 |

Take $x = \log_{10} r$ and $y = \log_{10}\sin\theta$, and fit a straight line by [least squares]{.idx} (math3:P2, Chapter 10). For these readings the slope is $-3.89 \pm 0.22$, so
$$ n = \frac{-3.89 \pm 0.22}{2} = -1.95 \pm 0.11 . $$
This agrees with $n = -2$ within one [standard error]{.idx} (@fig:efl-can-loglog).

::: figure fig:efl-can-loglog {fig=e1-02-can-loglog width=0.8}
The simulated readings of the can meter, $\sin\theta$ against $r$ on log-log axes, with error bars for a reading error of $2^\circ$. The least-squares line has the slope $-3.9$, so the field falls as $r^{-1.95}$.
:::

The error bars are not all the same. A reading error of $2^\circ$ is 2 % of $\sin\theta$ at $57^\circ$, but 33 % at $6^\circ$. So the far points tell you little. A fit that gives each point the weight $1/(\delta y)^2$, where $\delta y$ is its error bar, relies on the near points (math3:P2, Chapter 10). It gives a slope of $-4.09 \pm 0.23$, and the same conclusion. To improve the measurement, use a lighter leaf, such as a strip of the thin metal leaf that craft shops sell, so that the far points give larger angles.

::: check chk:efl-can-meter
1. With the readings of the table, the balloon gets twice the charge. What angle do you expect at \qty{24}{cm}?
2. What slope of the log-log plot would you expect if the field fell as $1/r$, as near a long charged line?
3. Why does the analysis use $\sin\theta$ and not $\theta$?
:::

---
title: Misconceptions
---

Combining results looks like arithmetic, and the arithmetic is short, so the mistakes come from the conditions. Here are six wrong ideas that turn up in lab reports and in the news, each with the evidence that settles it. Together they answer the Predict.

::: misconception mis:cmb-plain-mean (The plain mean is the fair way to combine results)
The plain mean gives a poor result as much say as a good one, and that is not fair to the good one. With the weights $1/u^2$ of @sec:cmb-weighted-mean, a result with half the uncertainty counts four times. This answers the first question of the Predict. The pendulum, 9.81 m/s² with $u = 0.02$, and the phone at rest, 9.78 m/s² with $u = 0.04$, combine to 9.804 m/s², near the pendulum (@exr:cmb-predict-check). For the three values of $g$ the plain mean has $u = \qty{0.0113}{m/s^2}$, worse than the classmate's pendulum by itself, and the weighted mean has 0.0091 m/s².
:::

::: misconception mis:cmb-large-u-useless (A result with a large uncertainty adds nothing)
It adds a little to the mean and much to the test. In the weighted mean of three values of $g$, the phone at rest has 6.8 percent of the weight. So it moves the mean a little and lowers its $u$ a little (@sec:cmb-weighted-mean). Its greater value is as a check on the others. A result by a different method has different errors, so its agreement says that the better results have no large hidden error. The silicon spheres were less precise than the best Kibble balance, but they revealed a gap of 3 standard uncertainties between the methods (@sec:cmb-planck).
:::

::: misconception mis:cmb-farthest-wrong (The result farthest from the others is the wrong one)
A far result is a signal to look for a cause, not a verdict. The far one may be right and the others share an error. Of the two farthest values of $G$, BIPM-14 lies 7.75 of its $u$ above the mean and JILA-18 6.80 below. Nobody knows which, if either, is wrong (@sec:cmb-big-g). That is why the third rule of @sec:cmb-consistency says: drop a result only for a cause you can name without looking at its value. In the lab the far result had a cause, the late sound, and it is corrected, not dropped (@sec:cmb-free-fall-lab).
:::

::: misconception mis:cmb-u-always-smaller (Combining results always makes the uncertainty smaller)
@eq:cmb-u-wmean always gives a smaller $u$, but only under its conditions. This answers the third question of the Predict. Adding the falling ball to the three values of $g$ lowers the formula's $u$ from 0.0091 to 0.0087 m/s². Yet the four values are not consistent, and the honest $u$, expanded by the Birge ratio, is 0.0207 m/s² (@sec:cmb-consistency). A shared error does not shrink either: no number of results read with one bent hook can know $g$ better than the hook allows (@sec:cmb-correlated).
:::

::: misconception mis:cmb-touching-bars (Bars of plus or minus u that touch, or do not overlap, show a disagreement)
The test is on the difference and its own uncertainty. This answers the second question of the Predict. For two independent results whose bars of $\pm u$ touch at their ends, $\lvert d \rvert = u(x_1) + u(x_2)$, and $\zeta$ is at most $\sqrt{2} = 1.41$. They are compatible (@sec:cmb-two-results). Bars that overlap can still fail if the results share an error, because the shared part cancels in $d$ (@fig:cmb-bars).
:::

::: figure fig:cmb-bars {fig=f2-08-bars width=0.8}
Two pairs of results with bars of $\pm u$, in a unit of your choice. (a) 10.0 with $u = 0.3$ and 10.7 with $u = 0.4$, independent: the bars touch at 10.3, and $\zeta = 1.4$, so the two are compatible. (b) 10.0 with $u = 0.3$ and 10.4 with $u = 0.4$, with $r = 0.9$: the bars overlap, but $u(d) = 0.184$, and $\zeta = 2.17$, so the two are not compatible. Treated as independent, the same pair would give $\zeta = 0.8$.
:::

::: misconception mis:cmb-correlated-independent (Results read with one instrument can be averaged as independent)
They share the error of that instrument, and the weighted mean of @eq:cmb-wmean counts it as if it averaged away. Then $u$ comes out too small, and the mean can be wrong as well (@sec:cmb-correlated). The three heights of the tree of Chapter 6 share the eye height and the zero of the phone. Treated as independent, their mean has $u = \qty{0.101}{m}$; with the covariances it has 0.130 m (@exr:cmb-tree). For the short and long pendulums with one bent hook, the mean even lies outside both values, and that is right.
:::

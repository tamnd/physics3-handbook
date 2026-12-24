---
title: "Lab: the height of a tree"
---

Now put the design of @sec:prp-design to work on a real object. You sight the top of a tree, or of a building, from three distances with the inclination of your phone. At each distance you find the height and its combined standard uncertainty by the law of propagation. Then you see which distance gives the smallest uncertainty (@fig:prp-lab-setup).

::: figure fig:prp-lab-setup {fig=f2-06-lab-setup width=1}
The set-up of the lab. (a) A tree on level ground, with three places to stand at 8, 15 and 40 m from its foot, measured along the ground with a tape. From each place a line of sight runs from the phone at eye height $h_\mathrm{e}$ to the top. (b) The phone held at the eye with its long edge along the line of sight to the top, and the angle $\theta$ between that edge and the horizontal. (c) The zero test: the phone lies on a table, is read, turned end for end, and read again.
:::

The model adds the height of the phone above the ground to the height of the top above the phone:
$$ H_\mathrm{tree} = h_\mathrm{e} + d \tan\theta . $$ {#eq:prp-height}
The inputs are the eye height $h_\mathrm{e}$, the distance $d$ along the ground to the point under the top, and the mean angle $\theta$ of five sightings. The angle has two parts in its uncertainty: the scatter of the five sightings, by Type A, and the error of the zero of the inclination, by Type B.

::: lab lab:prp-tree-height (The height of a tree) {kind=home kit=phone}
*Goal.* Measure the height of a tree from three distances, find $u_\mathrm{c}$ at each by the law of propagation, and compare the best distance with the prediction of @eq:prp-best-angle.

*Kit.* A phone with an app that shows its tilt, such as the inclination of phyphox [@staacks2018]. A tape of 10 m or longer, or a string marked every metre. A table or a flat floor. A friend helps but is not needed.

*Steps.*

1. Choose a tree with a clear top, on level ground, with open ground around it out to about three times its height.
2. Lay the phone on a table and read the inclination. Turn it end for end on the same spot and read again. Half the difference of the two readings is the error of the zero. Repeat twice, and take the largest error you find as the half-width of a rectangle.
3. Measure the height of your eye above the ground, $h_\mathrm{e}$, to about 2 cm.
4. Stand at about 8 m from the foot of the tree, and measure $d$ with the tape to the point on the ground under the top.
5. Hold the phone at your eye, with its long edge pointing at the top. Read the angle. Lower the phone, raise it again, and repeat for five sightings in all.
6. Repeat steps 4 and 5 at about 15 m and about 40 m, or at three distances where the angle is near 60, 45 and 20 degrees.
7. For each distance, find the mean angle $\bar{\theta}$, its $s$, and $u(\theta)$ from $s/\sqrt{5}$ and the zero. Find $H_\mathrm{tree}$, the three contributions and $u_\mathrm{c}$ by @eq:prp-law. Step each input by $\pm u$ as the test of @sec:prp-nonlinear.

::: safety
Sight from a pavement, a park or a garden, never from a road. Stand still while you sight: walking backwards while looking up is how people fall over kerbs. Do not climb anything to get a better view.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for a tree whose top is 16.50 m above level ground, sighted by a reader whose phone is at $h_\mathrm{e} = \qty{1.50}{m}$. Each sighting scatters by 0.6 degree about the true angle and is rounded to 0.1 degree. The tape on grass is read to $\pm 5$ cm, so $u(d) = \qty{0.05}{m}/\sqrt{3} = \qty{0.0289}{m}$. The zero test found at most 0.3 degree, so the zero contributes $0.3^\circ/\sqrt{3} = 0.173^\circ$ to $u(\theta)$. The eye height has $u(h_\mathrm{e}) = \qty{0.02}{m}$.

The five angles at each distance, in degrees:

| $d$ (m) | Sightings | $\bar{\theta}$ | $s$ | $u(\theta)$ |
| --- | --- | --- | --- | --- |
| 8.00 | 62.0, 62.5, 62.0, 62.8, 62.7 | 62.40 | 0.381 | 0.243 |
| 15.00 | 44.7, 45.8, 44.8, 45.3, 45.3 | 45.18 | 0.444 | 0.263 |
| 40.00 | 20.5, 20.8, 21.0, 19.4, 20.0 | 20.34 | 0.647 | 0.337 |

Here $u(\theta) = \sqrt{s^2/5 + 0.173^2}$, in degrees. At 8 m, for instance, $H_\mathrm{tree} = 1.50 + 8.00 \times \tan 62.40^\circ = \qty{16.8026}{m}$. The coefficients are $c_d = \tan\bar{\theta} = 1.9128$ and $c_\theta = d/\cos^2\bar{\theta} = \qty{37.271}{m/rad}$. The coefficient of $h_\mathrm{e}$ is 1. The budget at the three distances, in metres:

| $d$ (m) | $H_\mathrm{tree}$ | $u_{h_\mathrm{e}}$ | $u_d$ | $u_\theta$ | $u_\mathrm{c}$ |
| --- | --- | --- | --- | --- | --- |
| 8.00 | 16.803 | 0.020 | 0.055 | 0.158 | 0.169 |
| 15.00 | 16.595 | 0.020 | 0.029 | 0.139 | 0.143 |
| 40.00 | 16.328 | 0.020 | 0.011 | 0.268 | 0.269 |

The steps of $\pm u(\theta)$ agree with $c_\theta u(\theta)$ to within 1 percent at every distance, so the law holds. @fig:prp-lab-results plots the three heights.

::: figure fig:prp-lab-results {fig=f2-06-lab-results width=1}
The simulated readings of the lab. (a) The five sightings at each distance as dots against the distance, with the mean angle as a short line. (b) The three heights with error bars of $\pm u_\mathrm{c}$, against the distance: 16.80 m at 8 m, 16.59 m at 15 m and 16.33 m at 40 m. The true height of the simulation, 16.50 m, is a dashed line. (c) The contributions at each distance as grouped bars: the eye height, the distance and the angle.
:::

## What the budget says

The smallest uncertainty is at 15 m, where the angle is 45 degrees, as @eq:prp-best-angle predicts. At 40 m the angle contributes twice as much: the sightings scatter more at a shallow angle here, and $2u(\theta)/\sin 2\theta$ is larger. At 8 m the distance becomes the second contribution, because $c_d = \tan\theta$ is near 2.

The simulation knows the true height, 16.50 m. The three results lie 0.30, 0.09 and $-0.17$ m from it, which is 1.8, 0.7 and 0.6 times their $u_\mathrm{c}$. That is the spread one expects from three independent results. But the three are not independent. They share the eye height and the zero of the inclination, so their errors are correlated, and they cannot be averaged by the rules of this chapter. Chapter 7 treats the shared inputs, and Chapter 8 combines the three into one value.

The model also leaves out a source: it assumes that the top lies straight above the point to which you measure $d$. A leaning tree or a broad crown can move the top by half a metre. That error is in no line of the budget, so a real tree needs it as one more input.

::: check chk:prp-lab
1. At 15 m, find the contribution of the zero of the inclination to $u_\mathrm{c}$, in metres.
2. Why does $u_d$ fall from 0.055 m to 0.011 m as the distance grows?
3. Which input would you improve first at 40 m, and how?
:::

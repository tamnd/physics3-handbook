---
title: "Lab: read the limit from real molecules"
---

You do not have an oven for C70 at home. But the measured widths of the beam are open to everybody, and in them sits Planck's constant. In this lab you take them apart: how much is shadow, and how much is wave? A pocket calculator and paper with two logarithmic scales are enough.

::: lab lab:cmt-molecules (The momentum behind the slit) {kind=data data=nairz2002}
*Goal.* Find the momentum spread behind five slits, and test $a \cdot \Delta p \approx h$. Find out how far you can trust your own method.

*Where the numbers come from.* A laser beam scans the molecules $L = \qty{1.33}{m}$ behind the slit and counts them at each place. This gives a hill, and @tbl:cmt-beam holds its full width $W$ at half height for five slits [@nairz2002]. The shadow $S$ is calculated: it is the width that small balls would give, with the first slit and the laser beam included. The last column is calculated too, for waves. You need it only in step 6.

| Slit $a$ (µm) | Measured $W$ (µm) | Shadow $S$ (µm) | Waves (µm) |
| --- | --- | --- | --- |
| 0.067 | $42.0 \pm 5.9$ | 16.02 | 42.74 |
| 0.269 | $22.45 \pm 0.46$ | 16.03 | 19.18 |
| 0.479 | $18.25 \pm 0.23$ | 16.04 | 17.47 |
| 0.667 | $17.55 \pm 0.21$ | 16.05 | 17.00 |
| 1.371 | $16.64 \pm 0.23$ | 16.15 | 16.55 |

: The beam of C70 behind five slits. {#tbl:cmt-beam}

*Steps of the work.*

1. Look at the column $S$. Why does it hardly change, although the slit gets 20 times wider?
2. Take the shadow out. Two causes that have nothing to do with each other add in squares, so $q = \sqrt{W^2 - S^2}$. Do it for each row.
3. A molecule that lands at the distance $q$ from the middle got the sideways momentum $p\,q/L$, with $p = mv = \qty{2.79e-22}{kg.m/s}$. But $q$ is a width at half height. To get the step to the first dark place, divide by 0.89. So $\Delta p = p\,q/(0.89\,L)$.
4. Plot $\Delta p$ against $a$, both on logarithmic scales. Draw the line $\Delta p = h/a$ into the same graph.
5. Compute $a\,\Delta p/h$ for each slit. Estimate its error from the error of $W$: take $W$ once at the upper end and once at the lower end.
6. Test your method. Put the numbers of the last column in place of $W$, and do steps 2, 3 and 5 again. These numbers come from pure wave theory, so you know what should come out.
:::

## What you should see

The first four slits give momenta between 9 and $\qty{1.7e-27}{kg.m/s}$. They rise when the slit is closed, @fig:cmt-lab-momentum. Small balls would have the same sideways momentum behind every slit. Now the products.

| Slit $a$ (µm) | $q$ (µm) | $\Delta p$ ($10^{-27}\,\unit{kg.m/s}$) | $a\,\Delta p/h$ | Test with waves |
| --- | --- | --- | --- | --- |
| 0.067 | 38.8 | 9.15 | $0.93 \pm 0.15$ | 0.94 |
| 0.269 | 15.7 | 3.70 | $1.5 \pm 0.1$ | 1.0 |
| 0.479 | 8.7 | 2.05 | $1.5 \pm 0.1$ | 1.2 |
| 0.667 | 7.1 | 1.67 | $1.7 \pm 0.1$ | 1.3 |
| 1.371 | 4.0 | 0.94 | $2.0 \pm 0.5$ | 1.8 |

: The result of the five slits, worked out from the numbers of @tbl:cmt-beam. {#tbl:cmt-lab-result}

::: figure fig:cmt-lab-momentum {fig=q2-06-lab-momentum width=1}
The spread of the momentum behind the slit. The filled dots are the results of @tbl:cmt-lab-result, and the open dots are those of the authors. The line is $\Delta p = h/a$.
:::

Planck's constant stands there, measured with a slit and a laser, within a factor of two. The slit changes by a factor of 20, and the product by a factor of 2.

*Why does the product drift upwards?* The last column gives the answer. There you have put pure waves into your method, and it drifts as well, up to 1.8. So most of the drift comes from the method. Adding squares is exact for standard deviations, but you have used widths at half height. As long as $q$ is much larger than $S$, this does no harm. When $q$ is small beside $S$, you subtract two large numbers that are almost equal, and each small fault of the method gets big. At wide slits you should not trust this method.

*What is left?* At $\qty{0.27}{\micro m}$ the measurement has 1.5, and the test gives 1.0. The beam is $\qty{3}{\micro m}$ wider than our calculation, much more than its error of 0.5. The authors say that the width of the slit is uncertain by $\qty{0.03}{\micro m}$. This moves the calculated beam by about $\qty{1}{\micro m}$ and does not close the gap. What else is missing in our calculation we do not know. An honest report says so.

*What the authors did.* They did not subtract widths. They used the shape of the whole hill to take out the laser beam first, and they also took off the width of the slit. For the slits from 0.07 to $\qty{1.4}{\micro m}$ they get products between 0.7 and 1.2. With all their points they confirm $a\,\Delta p \approx h$.

*Has this tested the limit $\hbar/2$?* No. The product of these widths is $h$, and $h$ is 12.6 times as large as $\hbar/2$. Nobody has found a state below the limit, but this experiment could not have found one either. It tests how waves of matter spread behind a sharp edge.

::: check chk:cmt-lab
1. Why is $p\,q/L$ the sideways momentum? Which assumption about the angle is in it?
2. Take the slit of $\qty{0.067}{\micro m}$. Its true width may be smaller by $\qty{0.03}{\micro m}$. What does this do to the product?
3. The group wants to test $h$ to 5 %. Should they use narrower or wider slits, and what would be the difficulty?
:::

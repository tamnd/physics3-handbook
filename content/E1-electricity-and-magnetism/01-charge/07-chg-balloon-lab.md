---
title: "Lab: the charge on a balloon"
---

How much charge does a rubbed balloon carry? You can measure it at home with two balloons, a thread, a ruler and a [kitchen scale]{.idx}. The idea is that of Coulomb's balance, with gravity in place of the twisted wire. @fig:chg-balloon-setup shows the set-up.

::: figure fig:chg-balloon-setup {fig=e1-01-balloon-setup width=1 interactive=balloon-lab alt="Two equal balloons hang from one point on a shelf by threads of length L. After both are rubbed, they push each other apart, and each thread makes an angle theta with the vertical. The distance between the centres of the balloons is d. A ruler is held behind the balloons at the height of their centres, and a phone takes a photo from the front."}
The set-up. Two equal balloons hang from one point. After rubbing, each thread makes an angle $\theta$ with the vertical, and the centres are a distance $d$ apart. A photo with a ruler in the plane of the balloons gives $d$.
:::

::: lab lab:chg-balloon (The charge on a balloon) {kind=home kit=kitchen}
*Kit.* Two equal round balloons, about $\qty{25}{cm}$ across when blown up; strong thin thread; tape; a ruler or a tape measure; a kitchen scale that reads to $\qty{0.1}{g}$ or better. You also need a phone camera and a wool sweater or dry hair. Work on a dry day: humid air lets the charge leak away in seconds.

*Steps.*

1. Blow up the two balloons to the same size and tie them. Weigh each one on the scale. The reading $m$ gives $mg$, the weight of the balloon less the [buoyancy]{.idx key="buoyancy!of air"} of the air. This is the net downward force on the balloon in the room, and that is the force you need.
2. Tie a thread to each balloon and tape the two free ends to one point under a shelf, so that the balloons hang side by side and touch. Measure $L$, the distance from the point of support to the centre of each balloon.
3. Rub each balloon over its whole surface with the wool, the same number of strokes for both. Let them hang. They push each other apart and settle.
4. Hold the ruler behind the balloons, in their plane, and take a photo from at least $\qty{2}{m}$ away, at the height of the centres. Read $d$, the distance between the centres, from the photo.
5. Repeat steps 3 and 4 five times. Discharge the balloons between trials by touching them all over with a damp hand.

::: safety
Balloons and their pieces can choke a small child: keep them away from young children and pick up every piece of a burst balloon. Some people are allergic to latex; use balloons of another material if needed. Stand on the floor, not on a chair, to reach the shelf.
:::
:::

## The analysis

Each balloon is at rest, so the three forces on it add to zero, @fig:chg-balloon-fbd. The vertical part of the tension holds the weight, $F_T\cos\theta = mg$. The horizontal part balances the electric push, $F_T\sin\theta = F$. Divide the second equation by the first:

::: figure fig:chg-balloon-fbd {fig=e1-01-balloon-fbd width=1 alt="Left: the free-body diagram of the right balloon, with the tension F_T along the thread at angle theta to the vertical, the weight mg straight down, and the electric force F horizontal to the right. Right: the three forces drawn tip to tail form a closed right triangle, with mg vertical, F horizontal and F_T as the hypotenuse, and the angle theta between F_T and the vertical."}
(a) The forces on the right balloon: the tension $F_T$ of the thread, the weight $mg$ and the Coulomb push $F$ of the other balloon. (b) At rest the three forces add to zero, so they form a closed triangle, and $\tan\theta = F/(mg)$.
:::

$$
F = mg \tan\theta.
$$ {#eq:chg-balloon-force}

The geometry gives the angle: the two threads of length $L$ and the distance $d$ make a triangle with $\sin\theta = d/(2L)$. Treat the two balloons as point charges $q$ at their centres. Then $F = k q^2 / d^2$ by @eq:chg-coulomb-magnitude, and

$$
q = d \sqrt{\frac{mg\tan\theta}{k}}.
$$ {#eq:chg-balloon-charge}

::: example ex:chg-balloon-data (Data: one trial)
In one trial, each balloon has $m = \qty{3.0}{g}$, the threads are $L = \qty{1.00}{m}$, and the centres are $d = \qty{0.40}{m}$ apart. Find $q$.

<!-- phb:allow N001 phb cannot read a product of quantities in brackets without a multiplication sign -->
First $\sin\theta = 0.40/2.00 = 0.20$, so $\theta = 11.5^\circ$ and $\tan\theta = 0.204$. The push is $F = mg\tan\theta = (\qty{3.0e-3}{kg})(\const[3]{g})(0.204) = \qty{6.0e-3}{N}$. Then

$$
q = \qty{0.40}{m} \times \sqrt{\frac{\qty{6.0e-3}{N}}{\qty{8.99e9}{N m^2/C^2}}} = \qty{3.3e-7}{C},
$$

a third of a microcoulomb on each balloon, or about $2 \times 10^{12}$ extra electrons.
:::

## The uncertainty

How good is this number? First the measured inputs. For a small angle, $\tan\theta \approx d/(2L)$, and @eq:chg-balloon-charge becomes $q \approx \sqrt{mg/(2kL)}\, d^{3/2}$. So a relative error in $d$ counts one and a half times, and the relative errors in $m$ and $L$ count half:

<!-- phb:allow U003 delta d, delta m and delta L are the uncertainties of d, m and L, with the same units, and d is a distance, not a differential -->
$$
\frac{\delta q}{q} = \sqrt{\left(\frac{3}{2}\frac{\delta d}{d}\right)^2 + \left(\frac{1}{2}\frac{\delta m}{m}\right)^2 + \left(\frac{1}{2}\frac{\delta L}{L}\right)^2}.
$$ {#eq:chg-balloon-error}

With $\delta d = \qty{1}{cm}$, $\delta m = \qty{0.1}{g}$ and $\delta L = \qty{1}{cm}$, the three terms are 3.8, 1.7 and 0.5 percent, and $\delta q / q$ is about 4 percent.

The model is a larger source of error. The charge is not at the centre of each balloon: it sits on the rubbed rubber, and it cannot move over the rubber. But each balloon can turn on its thread until its more charged side faces away from the other balloon, so the real distance between the charges can be larger than $d$. Each balloon also polarizes the other a little (@sec:chg-conductors), and charge leaks away during the trial. The scatter of your five trials shows how much the rubbing changes from one trial to the next. Together these limit the result to about 20 percent. Report $q$ as the mean of your trials, with the larger of the two uncertainties.

## A check with air

Is $\qty{0.33}{µC}$ reasonable? Air stops being an insulator when the charge on a surface is too dense: [sparks]{.idx key="spark"} jump. For dry air this happens near $\qty{2.7e-5}{C/m^2}$ (Chapter 2 explains the number). A balloon of radius $\qty{12}{cm}$ has a surface of $4\pi r^2 = \qty{0.18}{m^2}$, so it can hold at most about $\qty{4.9}{µC}$. The measured charge is 7 percent of that limit. Even if all of it sat on a quarter of the surface, its density would be only about 27 percent of the limit. The result passes the check.

::: check chk:chg-balloon-lab
1. In @ex:chg-balloon-data, the balloons get twice the charge. Does $d$ double? Use $q \approx \sqrt{mg/(2kL)}\, d^{3/2}$.
2. Why does the scale reading of a blown-up balloon give the right downward force, although the air inside the balloon has weight?
:::

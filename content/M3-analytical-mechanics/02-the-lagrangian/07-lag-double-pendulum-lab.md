---
title: "Lab: the double pendulum of two rulers"
---

@sec:lag-worked-systems made two claims about the rulers of the opening, and a phone can test both. Small swings are a sum of two modes, with periods of \qty{1.28}{s} and \qty{0.479}{s} for rulers of \qty{30}{cm}. Large swings from almost the same start agree for a second and then part. In this lab you build the pendulum, film it at 240 frames a second and track it. How close does a toy of wood and bolts come to the equations? @fig:lag-lab-setup shows the set-up.

::: figure fig:lag-lab-setup {fig=m3-02-lab-setup width=1}
The set-up. (a) As the phone sees it: a broom handle rests on the backs of two chairs, taped down. A bolt through the handle carries the upper ruler on a bearing, and a second bolt carries the lower ruler. Dots of tape mark the top bolt O, the joint B and the lower end E. (b) From above: the phone films from about \qty{1.5}{m} in front, square to the plane of the swing.
:::

## What the model leaves out

The rulers of @ex:lag-rulers turn about their ends and have nothing at the joint. Yours cannot. A hole needs wood round it, so the holes sit about \qty{10}{mm} in from the ends. The pivots are \qty{0.280}{m} apart on rulers \qty{0.300}{m} long. The bolt, its nuts, a spacer and the bearing at the joint add a mass $m_\mathrm{j}$ there. The bearing at the top bolt sits on the axis and adds almost nothing. Both changes alter only the numbers in $\mathcal{L}$, not the method.

With the pivots $d$ apart on rulers of length $l$, and the mass $m_\mathrm{j}$ at the joint, the Lagrangian of @eq:lag-rulers-lagrangian becomes
$$ \mathcal{L} = \tfrac12\Bigl(\tfrac{1}{12}ml^2 + \tfrac14 md^2 + (m + m_\mathrm{j})\,d^2\Bigr)\dot\theta_1^2 + \tfrac12\Bigl(\tfrac{1}{12}ml^2 + \tfrac14 md^2\Bigr)\dot\theta_2^2 + \tfrac12 md^2\cos\Delta\,\dot\theta_1\dot\theta_2 + \bigl(\tfrac32 m + m_\mathrm{j}\bigr)gd\cos\theta_1 + \tfrac12 mgd\cos\theta_2 . $$
For $d = l$ and $m_\mathrm{j} = 0$ it is @eq:lag-rulers-lagrangian again. The small swings follow as in @ex:lag-ruler-modes, with these matrices in place of the old ones.

::: lab lab:lag-double-pendulum (The double pendulum of two rulers) {kind=home kit=extras}
*Goal.* Measure the periods of the two normal modes of a double pendulum of rulers, and compare them with the Lagrangian model. Then let it go from a large angle twice, and see how long two runs stay together.

*Kit.* Two wooden rulers of \qty{30}{cm}, the same kind. Two 625 ball bearings, with a bore of \qty{5}{mm} and \qty{16}{mm} across. An M5 bolt \qty{60}{mm} long and one \qty{30}{mm} long, two M5 nuts and two M5 lock nuts. Four thin shim rings for M5, at most \qty{8}{mm} across, and two nylon spacers for M5, \qty{8}{mm} and \qty{6}{mm} long. A drill with wood bits of \qty{5}{mm} and \qty{12}{mm}, and two-part epoxy glue. A broom handle and two sturdy chairs, with strong tape. A pocket scale that reads to \qty{0.1}{g}. Safety glasses. A phone that films slow motion at 240 frames a second, and a stand for it. A computer with Tracker, the free video analysis program. Coloured tape for marks.

*Steps.*

1. On the centre line of the upper ruler, drill a \qty{12}{mm} hole \qty{10}{mm} from the top end and a \qty{5}{mm} hole \qty{10}{mm} from the lower end. Drill a \qty{12}{mm} hole \qty{10}{mm} from one end of the lower ruler.
2. Weigh each ruler. Weigh together the parts of the joint: the short bolt, both lock nuts, the \qty{6}{mm} spacer, two shim rings and one bearing. Measure the length of a ruler and the distance between the holes of the upper ruler.
3. Put the long bolt through a shim ring, a bearing and a second shim ring, and screw on a nut. Now the bolt touches only the inner ring of the bearing.
4. Spread epoxy on the outer ring of the bearing only, and keep it off the inner ring and the seals. Set the bearing on the front face of the upper ruler, with the bolt in the middle of the top hole and the nut inside it. Let the glue set.
5. Glue the second bearing in the same way to the back face of the lower ruler, over its hole, centred with the short bolt, two shim rings and a nut. Take the short bolt out once the glue has set.
6. Drill the broom handle across its middle with the \qty{5}{mm} bit. Tighten the nut of the long bolt on the inner ring. Put the bolt through the \qty{8}{mm} spacer and the handle, and tighten the second nut behind. The bolt sticks out level, and the spacer keeps the ruler clear of the handle.
7. Lay the handle across the backs of the chairs, about \qty{1.3}{m} apart, and tape it down at both ends.
8. Put the short bolt from the back through the lower hole of the upper ruler, and tighten a lock nut on its front. Add the \qty{6}{mm} spacer and a shim ring, then the bearing of the lower ruler, a shim ring and the second lock nut, tight on the inner ring.
9. Wrap tape round the ends of both bolts. Turn the rulers slowly by hand through a full turn each. When the pendulum folds up, the lower ruler passes in front of the head of the top bolt, held clear by the \qty{6}{mm} spacer. Nothing may touch.
10. Put dots of tape on the head of the top bolt, on the taped end of the joint bolt and on the lower end of the lower ruler. Set up the phone square to the swing, about \qty{1.5}{m} in front, with a plain wall behind.
11. Slow mode: hold the upper ruler at about $6^\circ$ and the lower one at about $9^\circ$, the shape of the slow mode, and let go. Film for \qty{20}{s}. Repeat three times.
12. Fast mode: hold the upper ruler at about $4^\circ$ to one side and the lower one at about $10^\circ$ to the other, and let go. Film for \qty{5}{s}. Repeat three times.
13. Large swings: put on the safety glasses. Hold the lower end so that both rulers form one straight line $30^\circ$ above the level of the top bolt, and let go. Film for \qty{5}{s}. Repeat once, as alike as you can.

::: safety
Never hang the pendulum from a ceiling lamp, a curtain rail or a shelf. Do not stand on the chairs; weigh them down with books if they tip. In the large swings the lower end reaches about \qty{8}{m/s}. Wear safety glasses, keep your face and hands out of its plane after you let go, and keep others away.
:::
:::

## Angles from the video

Tracker gives the coordinates $(x, y)$ of each mark in each frame, with $y$ upward. With the top bolt at $O$, the joint at $B$ and the lower end at $E$, the angles from the downward vertical are

$$
\tan\theta_1 = \frac{x_B - x_O}{y_O - y_B} , \qquad \tan\theta_2 = \frac{x_E - x_B}{y_B - y_E} .
$$ {#eq:lag-lab-angles}

Use the function of two arguments, `atan2`, of a spreadsheet or of Tracker itself, so that angles beyond $90^\circ$ come out right. The angles need no scale in the picture, because they are ratios of lengths. The time does need the right frame rate. Many phones store slow motion as a video that plays at 30 frames a second, so set Tracker to 240 by hand.

To time a mode, count frames between crossings of the vertical. One swing is there and back, from a crossing to the next crossing in the same direction. In the slow mode, count ten swings of the lower ruler. In the fast mode the lower ruler turns against the upper one, so count five swings of the difference $\theta_2 - \theta_1$. The slow mode moves this difference much less.

## The readings

*Simulated readings.* The numbers below are simulated readings, not a measurement. They come from the model of this section with friction in the bolt, rounded to whole frames. Make your own run and use your own numbers.

Each ruler has $m = \qty{26}{g}$ and $l = \qty{0.300}{m}$, the pivots are $d = \qty{0.280}{m}$ apart, and the joint has $m_\mathrm{j} = \qty{13}{g}$.

| run | mode | swings | frames | time (s) | period (s) |
| --- | --- | --- | --- | --- | --- |
| 1 | slow | 10 | 2930 | 12.208 | 1.2208 |
| 2 | slow | 10 | 2928 | 12.200 | 1.2200 |
| 3 | slow | 10 | 2933 | 12.221 | 1.2221 |
| 4 | fast | 5 | 695 | 2.896 | 0.5792 |
| 5 | fast | 5 | 697 | 2.904 | 0.5808 |
| 6 | fast | 5 | 693 | 2.888 | 0.5775 |

The means are $T_1 = \qty{1.221}{s}$ and $T_2 = \qty{0.579}{s}$. Now compare them with three models of growing detail.

| model | $T_1$ (s) | $T_2$ (s) |
| --- | --- | --- |
| ideal rulers, @ex:lag-ruler-modes | 1.284 | 0.479 |
| holes \qty{10}{mm} in from the ends | 1.247 | 0.484 |
| holes in, and a joint of \qty{13}{g} | 1.220 | 0.575 |

The ideal rulers give a slow period 5 percent too long and a fast one 17 percent too short. Moving the holes in shortens $T_1$ and lengthens $T_2$ a little. The mass at the joint is what matters for the fast mode: it lengthens $T_2$ by almost a fifth. With both, the model agrees with the readings to 0.1 percent in $T_1$ and 0.7 percent in $T_2$. The Lagrangian took the two corrections in as two new terms, with no force at any joint.

The fast mode also dies within a few seconds, while the slow mode swings on for minutes, as @ex:lag-bolt-friction predicts. That is why the fast runs count only five swings. @fig:lag-lab-angles (a) shows the first seconds of run 1 against the model.

::: figure fig:lag-lab-angles {fig=m3-02-lab-angles width=1}
Simulated readings, not a measurement. (a) The angles $\theta_1$ and $\theta_2$ in run 1, every eighth frame (dots). The curves are the model with the holes in and a joint of \qty{13}{g}. (b) Two large runs from the straight line $30^\circ$ above level, $\theta_1 = \theta_2 = 120^\circ$, that differ at the start by $1^\circ$ in the lower ruler. The angle $\theta_2$ against time: the runs agree for about a second, and part after one and a half. The angle counts whole turns: each turn of the lower ruler over the top adds or takes $360^\circ$.
:::

## Large swings

The two large runs of @fig:lag-lab-angles (b) cannot start exactly alike, since your hand holds the rulers to about a degree. For the first second they agree, and the model follows both. After about \qty{1.5}{s} they differ by more than $10^\circ$, and soon they have nothing in common. A start at $90^\circ$, as in @fig:lag-parting, may stay regular for longer with the mass at the joint, so this lab starts higher.

The comparison with the model is fair only for the first second. After that, the model needs the start to a fraction of a degree, and no hand gives that. The equations are still right; what fails is the knowledge of the start.

## The uncertainty

Frames are counted to about two, out of 2930 for the slow mode and 695 for the fast one. That is 0.07 and 0.3 percent. The pocket scale reads to \qty{0.1}{g}, so $m_\mathrm{j}$ is good to 1 percent and $m$ to 0.4 percent. Together they move the model $T_2$ by about 0.1 percent. A kitchen scale that reads to \qty{1}{g} would leave 8 percent in $m_\mathrm{j}$, and nearly 1 percent in $T_2$. The distance between the pivots is good to \qty{1}{mm} in \qty{280}{mm}, worth 0.15 percent in $T_1$. Swings of finite size lengthen the periods over the small-angle model. The slow runs gain about 0.1 percent. The fast runs gain 1.4 percent at the start, where the lower ruler turns by $14^\circ$ against the upper one. They gain less as the swing dies away. That covers the 0.7 percent in $T_2$. The ideal model lies far outside all these limits.

::: check chk:lag-lab
1. Why do the angles from Tracker need no scale, while the periods need the right frame rate?
2. A kitchen scale gives the joint as \qty{13}{g}, but it is in fact \qty{15}{g}. Which of the two model periods changes more, and which way?
3. Why does the lab time the fast mode with $\theta_2 - \theta_1$ and not with $\theta_2$ by itself?
:::

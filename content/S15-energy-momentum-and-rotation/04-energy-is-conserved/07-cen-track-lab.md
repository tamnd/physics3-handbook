---
title: "Lab: a pendulum in Tracker"
---

@sec:cen-pendulum let a bob swing for ever, with no friction and no drag. A real pendulum swings a little lower each time, so its mechanical energy falls. How fast does it fall? In this lab you film a pendulum for about \qty{20}{s}, and you mark the bob with Tracker, as in S14 (@sec:vel-tracker-lab). A spreadsheet then gives $K$, $U_g$ and their sum at each mark, and the energy at each turning point.

## The lab

::: lab lab:cen-track (A pendulum in Tracker) {kind=home kit=phone}
*Goal.* Film a pendulum about \qty{1}{m} long for ten full swings. Find $K$, $U_g$ and their sum during the first two swings, and measure how much energy each swing loses.

*Kit.* A bob of 100 to \qty{200}{g}, such as a fishing weight or a small bag of coins, and a thin strong string. A firm support at least \qty{1.3}{m} above the floor, such as a hook in a door frame. A phone that films at 60 or 240 frames per second, on a stack of books or a small tripod. A metre stick, a kitchen scale and some masking tape. A computer with Tracker and a spreadsheet.

*Set-up.* @fig:cen-lab-setup shows the set-up. Tie the bob to the string, and hang it from the support. With the metre stick, set the length from the pivot to the centre of the bob to \qty{1.000}{m}. Put the phone about \qty{2}{m} away, level with the middle of the string. It must look square onto the plane of the swing. Check on the screen that the pivot and the whole swing are in the picture.

::: figure fig:cen-lab-setup {fig=s15-04-lab-setup width=0.9}
The set-up of the lab (not to scale). (a) What the phone sees. The bob hangs \qty{1.000}{m} below the pivot, and you let go of it at 20°, with its centre \qty{0.342}{m} to the side. (b) The set-up seen from above. The phone looks square onto the plane of the swing from about \qty{2}{m} away.
:::

*Steps.*

1. Before you start, write down your prediction. Will the sum $K + U_g$ stay the same over one swing, and over ten swings?
2. Weigh the bob on the kitchen scale, and write down its mass $m$ in kilograms.
3. Start the video, and film the bob at rest for two seconds.
4. Pull the bob aside with the string tight, until its centre is \qty{0.342}{m} to the side of its rest position. This gives an angle of 20°.
5. Let go without a push, and film for about \qty{20}{s}.
6. Open the video in Tracker, and check that Tracker uses the true frame rate. Set the step size so that Tracker shows one frame each \qty{0.1}{s}: every sixth frame at 60 frames per second.
7. Find a frame with the bob at rest. Set the calibration stick from the pivot to the centre of the bob, as \qty{1.000}{m}. Put the origin at the pivot, with the $y$ axis up.
8. Make a point mass track, and give time zero to the frame in which you let go. In each frame shown, shift-click on the centre of the bob.
9. Copy $t$, $x$ and $y$ into a spreadsheet. For each row, find the angle $\theta$ from $\tan\theta = x / (-y)$.
10. Find the height of each mark above the lowest point, $h = L(1 - \cos\theta)$, from @eq:cen-pendulum-height.
11. For each row except the first and the last, measure the straight distance between the marks above and below it. Divide that distance by \qty{0.2}{s} to get the speed $v$.
12. Find $K = \tfrac12 m v^2$, $U_g = m\,\const{g}\,h$ and their sum for each row. Plot all three against the time for the first \qty{4}{s}.
13. Step through the video frame by frame to each turning point on the side where you let go. Read the angle there, and find $U_g$, which is then the whole energy.

::: safety
Test the support with a firm pull before you hang the bob. Use a bob of at most \qty{200}{g}, and tie the knots tight. Keep faces, hands and the phone out of the path of the bob. Let go without a push, and never swing the bob round in a full circle.
:::
:::

Step 11 finds the mean speed over \qty{0.2}{s}. In the lab of Chapter 3 the acceleration was steady, so the mean speed was the speed at the middle time (@sec:kpe-fall-lab). The bob of a pendulum moves on an arc, and its acceleration changes all the time. At the bottom of the swing, the mean speed over \qty{0.2}{s} is then a little lower than the speed at the middle time. The last part of this section finds the size of that effect.

A ball that rolls to and fro on a curved track, such as a plastic strip bent into a U, also works. A rolling ball, though, stores part of its kinetic energy in its spin, as Chapter 11 explains. Its speed at the bottom is then lower than the speed that @sec:cen-roller-coaster gives, even with no loss. The bob of a pendulum does not spin, so its energy is simpler to count.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It took a bob of \qty{150}{g} on a string \qty{1.000}{m} long, let go at 20.0°. Its swings shrink by about 1 percent each, so its energy falls by about 2 percent in each swing. The computer used $g = \const{g}$, 60 frames per second and \qty{20.2}{s} of video. It added a scatter of about \qty{1.5}{mm} to each mark and rounded the marks to \qty{1}{mm}. Your own readings will differ.

A full swing, there and back, takes about \qty{2.0}{s}. At release the bob is $h = \qty{1.000}{m} \times (1 - \cos 20.0^\circ) = \qty{60.3}{mm}$ above the lowest point, so $U_g = \qty{88.7}{mJ}$. @fig:cen-lab-plot shows the three energies for the first \qty{4}{s}, which hold two full swings. $K$ and $U_g$ each rise and fall between zero and about \qty{88}{mJ}, twice in each swing. Their sum stays between \qty{81.9}{mJ} and \qty{88.9}{mJ}, close to the energy at release.

::: figure fig:cen-lab-plot {fig=s15-04-lab-plot width=1}
The energies of the pendulum against the time for its first two swings (simulated readings). Dots: $K$, which peaks each time the bob passes the bottom, and $U_g$, which peaks at each turning point. Squares: their sum, with error bars from the scatter of the marks. The dashed line marks the energy at release, \qty{88.7}{mJ}.
:::

::: example ex:cen-lab-row (One row of the spreadsheet)
Check the row at $t = \qty{0.5}{s}$, when the bob passes the bottom, and find the uncertainty of its sum.

Inputs: $m = \qty{0.150}{kg}$; $L = \qty{1.000}{m}$; the marks $(x, y)$ are $(\qty{0.106}{m}, \qty{-0.994}{m})$ at \qty{0.4}{s}, $(\qty{0.003}{m}, \qty{-1.001}{m})$ at \qty{0.5}{s} and $(\qty{-0.106}{m}, \qty{-0.996}{m})$ at \qty{0.6}{s}; each mark $\pm\qty{1.5}{mm}$.

Estimate: at the bottom almost all of the \qty{88.7}{mJ} should be kinetic energy, which needs a speed of $v = \sqrt{2 \times \const{g} \times \qty{0.0603}{m}} = \qty{1.09}{m/s}$.

*The speed.* Between \qty{0.4}{s} and \qty{0.6}{s} the bob moves \qty{0.212}{m} across and \qty{0.002}{m} up. The straight distance is $\sqrt{(\qty{0.212}{m})^2 + (\qty{0.002}{m})^2} = \qty{0.212}{m}$, so the speed is $v = \qty{0.212}{m} / \qty{0.2}{s} = \qty{1.06}{m/s}$.

*The energies.* The kinetic energy is $K = \tfrac12 \times \qty{0.150}{kg} \times (\qty{1.06}{m/s})^2 = \qty{0.0843}{J} = \qty{84.3}{mJ}$. The mark at \qty{0.5}{s} gives $\theta = 0.17^\circ$, and $h = \qty{1.000}{m} \times (1 - \cos 0.17^\circ)$ is less than \qty{0.01}{mm}. So $U_g$ is less than \qty{0.1}{mJ}, and the sum is \qty{84.3}{mJ}.

*The uncertainty.* The difference of two marks can be off by about $\sqrt2 \times \qty{1.5}{mm} = \qty{2.1}{mm}$. Over \qty{0.2}{s} that gives $\pm\qty{0.011}{m/s}$ in $v$. A small change $\delta v$ changes $K$ by about $m v\,\delta v = \qty{0.150}{kg} \times \qty{1.06}{m/s} \times \qty{0.011}{m/s} = \qty{1.7}{mJ}$. So the sum at \qty{0.5}{s} is $\qty{84.3}{mJ} \pm \qty{1.7}{mJ}$.

Units: kilograms times metres squared per second squared give joules.

Check: the sum is \qty{4.4}{mJ} below the \qty{88.7}{mJ} at release, more than its uncertainty. The last part of this section shows why: the step of \qty{0.2}{s} makes $K$ about 3 percent low at the bottom.
:::

Stepping to the turning points on the side of release gave the eleven rows of the table. At each of them the bob is at rest for an instant, so its energy is all $U_g$. Each energy is $m\,\const{g}\,h$ with the rounded height in the row.

| $n$ | $t$ (s) | $\theta$ (degrees) | $h$ (mm) | $E$ (mJ) |
| --- | --- | --- | --- | --- |
| 0 | 0.00 | 20.0 | 60.3 | 88.7 |
| 1 | 2.00 | 19.8 | 59.1 | 87.0 |
| 2 | 4.02 | 19.5 | 57.4 | 84.4 |
| 3 | 6.02 | 19.4 | 56.8 | 83.5 |
| 4 | 8.02 | 19.3 | 56.2 | 82.7 |
| 5 | 10.03 | 19.0 | 54.5 | 80.2 |
| 6 | 12.03 | 18.9 | 53.9 | 79.3 |
| 7 | 14.05 | 18.5 | 51.7 | 76.0 |
| 8 | 16.05 | 18.5 | 51.7 | 76.0 |
| 9 | 18.05 | 18.4 | 51.1 | 75.2 |
| 10 | 20.07 | 18.1 | 49.5 | 72.8 |

Here $n$ counts the full swings since release. @fig:cen-lab-loss plots the energy at the turning points against $n$. The points fall close to a straight line, which drops by \qty{1.55}{mJ} in each swing.

::: figure fig:cen-lab-loss {fig=s15-04-lab-loss width=0.9}
The energy of the pendulum at its turning points against the number of full swings $n$ (simulated readings), with error bars of \qty{0.8}{mJ}. The line is the best straight line through the points. It starts at \qty{88.3}{mJ} and drops by \qty{1.55}{mJ} in each swing. The vertical axis starts at \qty{70}{mJ}.
:::

::: example ex:cen-lab-loss (The loss in each swing)
Find the mean loss of energy in each swing, and the mean force that takes it.

Inputs: $E = \qty{88.7}{mJ}$ at 20.0° and $E = \qty{72.8}{mJ}$ at 18.1°, ten swings later; $L = \qty{1.000}{m}$; $m = \qty{0.150}{kg}$.

Estimate: about \qty{16}{mJ} in ten swings, so a little under \qty{2}{mJ} in each swing.

*The loss.* $(\qty{88.7}{mJ} - \qty{72.8}{mJ}) / 10 = \qty{1.59}{mJ}$ in each swing.

*The path.* In one full swing the bob goes out and back on both sides, a distance of four amplitudes along the arc. The mean amplitude is $(20.0^\circ + 18.1^\circ)/2 = 19.05^\circ$, so the path is $4 \times (19.05^\circ / 360^\circ) \times 2\pi \times \qty{1.000}{m} = \qty{1.330}{m}$.

*The force.* As for friction in @sec:cen-friction, the energy taken is the force times the path. So the mean force is $F = \qty{1.59}{mJ} / \qty{1.330}{m} = \qty{1.20}{mN}$. The weight of the bob is $\qty{0.150}{kg} \times \const{g} = \qty{1.4715}{N}$, so the force is 0.0008 of the weight.

Units: millijoules per metre give millinewtons.

Check: the straight line of @fig:cen-lab-loss gives \qty{1.55}{mJ} in each swing, close to \qty{1.59}{mJ}. The computer took a mean loss of \qty{1.61}{mJ} in each of these ten swings.
:::

## What the lab shows

Over one swing, the sum $K + U_g$ stayed close to the same value, while $K$ and $U_g$ each went from zero to about \qty{88}{mJ} and back. Kinetic energy peaks each time the bob passes the bottom, so it peaks twice in each full swing. This is the pendulum of @sec:cen-pendulum, and the readings support the conservation of mechanical energy (@law:cen-mechanical) over a single swing.

Over ten swings, though, the energy at the turning points fell from \qty{88.7}{mJ} to \qty{72.8}{mJ}, about 18 percent. The air drags on the bob and the string, the string bends at the pivot, and the pivot rubs. These turn the lost mechanical energy into thermal energy of the air, the string and the support, as @sec:cen-friction says. The mean force that takes the energy is less than a thousandth of the weight. In each swing it takes about 2 percent of the energy, a loss that hides in the scatter of a single row.

The size of the scatter explains how the lab measures the loss. A mark that is \qty{1.5}{mm} off moves the angle by about 0.09°. At a turning point that changes $U_g$ by about \qty{0.8}{mJ}, the error bars of @fig:cen-lab-loss. At the bottom, the same scatter gives $\pm\qty{0.011}{m/s}$ in the speed and $\pm\qty{1.7}{mJ}$ in $K$. So the turning points give the better readings, and ten swings give a loss of \qty{15.9}{mJ}, about twenty times the error of one point.

The step of \qty{0.2}{s} also brings a systematic error, which shifts every reading at the bottom the same way. Over that time the bob moves along the arc through about a tenth of a swing, and it slows on either side of the bottom. Its mean speed over the step is then about 1.6 percent below its speed at the bottom, so $K$ comes out about 3.2 percent low. This makes the sum dip a little each time the bob passes the bottom, as in @fig:cen-lab-plot. A shorter step makes this error smaller but the scatter larger, since the same error in the marks is then divided by a shorter time.

The frame rate matters too: at 60 frames per second the bob moves about \qty{18}{mm} between frames at the bottom. Its picture is then blurred and hard to click. At 240 frames per second it moves about \qty{4.5}{mm}, and the picture is sharper. A phone that does not look square onto the swing sees the swing narrower than it is. It then gives every angle too small, but the fraction of energy lost in each swing changes little.

::: check chk:cen-track-lab
1. Why does the lab read the loss of energy at the turning points and not at the bottom of the swing?
2. A bob of \qty{0.150}{kg} on a string \qty{1.000}{m} long swings out to 15.0°. Ten swings later it swings out to 14.0°. Find the mean loss of energy in each swing.
3. How many times in each full swing does the kinetic energy of the bob peak? Give the reason.
4. Why does the speed from two marks \qty{0.2}{s} apart come out low at the bottom of a swing?
5. Where does the energy that the pendulum loses go?
:::

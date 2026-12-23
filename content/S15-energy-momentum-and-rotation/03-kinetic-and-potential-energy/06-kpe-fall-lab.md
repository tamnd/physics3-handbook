---
title: "Lab: a falling ball on video"
---

@sec:kpe-bar-charts drew the bars of a falling ball and kept their total the same, with no drag. Does a real ball, with air around it, behave like that? In this lab you film a tennis ball as it falls \qty{2}{m}. You then mark its height in each frame with Tracker, as in S14 (@sec:vel-tracker-lab). A spreadsheet then gives $K$, $U_g$ and their sum at each moment.

## The lab

::: lab lab:kpe-fall (A falling ball on video) {kind=home kit=phone}
*Goal.* Film a tennis ball that falls from rest through about \qty{2}{m}. Find its kinetic energy and its gravitational potential energy at moments \qty{0.05}{s} apart, and test whether their sum stays the same within the uncertainty.

*Kit.* A tennis ball and a kitchen scale. A phone that films at 60 or 240 frames per second, on a stack of books or a small tripod. A metre stick, a tape measure, masking tape and a thick cushion. A computer with Tracker and a spreadsheet. A helper who can reach \qty{2.0}{m} while standing on the floor.

*Set-up.* @fig:kpe-lab-setup shows the set-up. Stand the metre stick upright on the floor against a wall, and tape it there. With the tape measure, put a tape mark on the wall \qty{2.00}{m} above the floor, and put the cushion on the floor below it. Set the phone about \qty{3}{m} from the wall, at about \qty{1}{m} above the floor, so that it looks at right angles to the wall. Check on the screen that the floor and the mark are both in the picture.

::: figure fig:kpe-lab-setup {fig=s15-03-lab-setup width=0.9}
The set-up of the lab, seen from the side (not to scale). A metre stick stands on the floor against the wall, below a tape mark \qty{2.00}{m} up. A hand holds the ball at the mark, and the ball falls onto a cushion. A phone on a stack of books films the drop from about \qty{3}{m} away.
:::

*Steps.*

1. Before you start, write down your prediction. Will the sum $K + U_g$ stay the same during the fall, grow, or fall?
2. Weigh the ball on the kitchen scale, and write down its mass $m$ in kilograms.
3. Start the video while your helper holds the ball a few centimetres in front of the stick, with its centre level with the tape mark. The helper lets go without a push, and you film three drops.
4. Open the best video in Tracker. Check that Tracker uses the true frame rate, because a phone can save a slow-motion video at a lower rate. Set the step size so that Tracker shows one frame each \qty{0.05}{s}: every third frame at 60 frames per second, or every twelfth at 240.
5. Set the scale with the calibration stick of Tracker along the metre stick, with its length as \qty{1.000}{m}. Put the origin at the floor, with the $y$ axis up the stick.
6. Make a point mass track, and give time zero to the first frame in which the ball moves. In each frame shown, shift-click on the centre of the ball. Stop at the last frame before the ball touches the cushion. Give each height an uncertainty of \qty{5}{mm}.
7. Copy the times and the heights $h$ into a spreadsheet. For each row except the first and the last, find the speed $v$ from the rows above and below it, $v = (h_\text{above} - h_\text{below}) / \qty{0.10}{s}$.
8. For each such row, find $K = \tfrac12 m v^2$, $U_g = m\,\const{g}\,h$ with the level of zero at the floor, and their sum. Plot all three against the time.

::: safety
Drop the ball from a standing height only: nobody stands on a chair, a table or a stool to reach the mark. If your helper cannot reach \qty{2.0}{m} from the floor, use a lower mark. Keep everyone's head and feet out from under the drop, and drop the ball onto the cushion so that it does not bounce away. Keep the cables of the phone and the computer off the floor near the drop.
:::
:::

Step 7 finds the speed from two marks \qty{0.10}{s} apart, which gives the mean velocity over that time. For a steady acceleration, the velocity changes at a steady rate. So the mean velocity over an interval equals the mean of the velocities at its two ends (@eq:acc-x-mean). That mean is the velocity at the middle time, so the speed of each row is the speed at the time of that row.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It took a tennis ball of \qty{57.6}{g} with a radius of \qty{3.35}{cm}, released from rest with its centre \qty{2.000}{m} above the floor. It used $g = \const{g}$ and the air drag of S14 (@sec:drg-raindrops). It added a scatter of about \qty{3}{mm} to each height and rounded the heights to \qty{1}{mm}. Your own readings will differ.

At 60 frames per second, marking every third frame gave 13 heights from $t = 0$ to \qty{0.60}{s}. The first mark reads \qty{1.997}{m}, so $U_g = \qty{1.128}{J}$ at release. The last mark, at \qty{0.60}{s}, reads \qty{0.246}{m}, a moment before the ball reaches the cushion. The table gives the eleven rows with a speed, and each sum in it adds the two rounded values beside it.

| $t$ (s) | $h$ (m) | $v$ (m/s) | $K$ (J) | $U_g$ (J) | $K + U_g$ (J) |
| --- | --- | --- | --- | --- | --- |
| 0.05 | 1.989 | 0.42 | 0.005 | 1.124 | 1.129 |
| 0.10 | 1.955 | 0.99 | 0.028 | 1.105 | 1.133 |
| 0.15 | 1.890 | 1.49 | 0.064 | 1.068 | 1.132 |
| 0.20 | 1.806 | 1.95 | 0.110 | 1.020 | 1.130 |
| 0.25 | 1.695 | 2.46 | 0.174 | 0.958 | 1.132 |
| 0.30 | 1.560 | 2.89 | 0.241 | 0.881 | 1.122 |
| 0.35 | 1.406 | 3.41 | 0.335 | 0.794 | 1.129 |
| 0.40 | 1.219 | 3.93 | 0.445 | 0.689 | 1.134 |
| 0.45 | 1.013 | 4.34 | 0.542 | 0.572 | 1.114 |
| 0.50 | 0.785 | 4.82 | 0.669 | 0.444 | 1.113 |
| 0.55 | 0.531 | 5.39 | 0.837 | 0.300 | 1.137 |

@fig:kpe-lab-plot plots the three energies against the time. As the ball speeds up, the kinetic energy grows faster and faster, and $U_g$ falls faster and faster. Their sum stays between \qty{1.113}{J} and \qty{1.137}{J}, close to the \qty{1.128}{J} at release.

::: figure fig:kpe-lab-plot {fig=s15-03-lab-plot width=1}
The energies of the falling tennis ball against the time (simulated readings). Dots: $K$, which grows, and $U_g$, which falls. Squares: their sum, with its error bars. The dashed line marks $U_g$ at release, \qty{1.128}{J}. Every error bar reaches the dashed line.
:::

::: example ex:kpe-lab (One row of the spreadsheet)
Check the row at $t = \qty{0.40}{s}$, and find the uncertainty of its sum.

Inputs: $m = \qty{0.0576}{kg}$; $h = \qty{1.406}{m}$ at \qty{0.35}{s}, \qty{1.219}{m} at \qty{0.40}{s} and \qty{1.013}{m} at \qty{0.45}{s}; each height $\pm\qty{5}{mm}$.

Estimate: the ball has fallen about \qty{0.8}{m} of its \qty{2}{m}, so $K$ should be about 0.4 of the \qty{1.13}{J}, near \qty{0.45}{J}.

*The speed.* $v = (\qty{1.406}{m} - \qty{1.013}{m}) / \qty{0.10}{s} = \qty{3.93}{m/s}$.

*The energies.* $K = \tfrac12 \times \qty{0.0576}{kg} \times (\qty{3.93}{m/s})^2 = \qty{0.445}{J}$, and $U_g = \qty{0.0576}{kg} \times \const{g} \times \qty{1.219}{m} = \qty{0.689}{J}$. The sum is \qty{1.134}{J}.

*The uncertainty.* Each height can be \qty{5}{mm} off, so the difference of two heights can be off by up to about $\sqrt2 \times \qty{5}{mm} = \qty{7.1}{mm}$. Over \qty{0.10}{s} that gives $\pm\qty{0.071}{m/s}$ in $v$. A small change $\delta v$ changes $K$ by about $m v\,\delta v = \qty{0.016}{J}$. The \qty{5}{mm} in $h$ changes $U_g$ by $m g \times \qty{0.005}{m} = \qty{0.003}{J}$. So the sum is $\qty{1.134}{J} \pm \qty{0.019}{J}$.

Units: kilograms times metres squared per second squared give joules.

Check: the sum differs from the \qty{1.128}{J} at release by \qty{0.006}{J}, well inside the uncertainty. Most of the uncertainty comes from the speed, because a speed found from two heights doubles their error and divides it by a short time.
:::

## What the lab shows

Within the uncertainty, the sum $K + U_g$ stayed the same during the fall, as the bar charts of @sec:kpe-bar-charts said it would. The kinetic energy that the ball gained matched the gravitational potential energy that it lost, mark by mark. The uncertainty of the sum grows as the ball speeds up, from about \qty{0.005}{J} to about \qty{0.025}{J}.

Air drag acts on the ball the whole way down, and it takes energy from the sum. How large is its effect? The drag force on a ball is about $b v^2$ with $b \approx \qty{0.30}{kg/m^3}$ times its cross-section (@sec:drg-raindrops). For a tennis ball, $b = \qty{0.00106}{kg/m}$. At \qty{6}{m/s} the drag is about \qty{0.04}{N}, about 7 percent of the weight of \qty{0.565}{N}. By the last speed, at \qty{0.55}{s}, drag has taken about \qty{0.02}{J} from the sum. That is about the size of the uncertainty there, so this lab cannot see the effect of drag. Chapter 4 follows the energy that drag takes.

The frame rate matters in two ways. At 60 frames per second the ball moves almost \qty{10}{cm} between frames near the bottom, so it is blurred and hard to click. At 240 frames per second it moves about \qty{2.4}{cm}, and the picture is sharper. Keep the time between the marks at \qty{0.05}{s}, though. Marks closer in time give a larger error in the speed, since the same error in the heights is then divided by a shorter time.

Three effects can change all the readings in the same way: they are systematic errors.

- A ball that falls nearer the phone than the stick looks larger, and its heights come out too large. A scale error changes $K$ more than $U_g$, since $K$ goes as the square of the lengths. The sum then drifts up or down with time.
- A wrong frame rate makes every speed wrong by the same factor, and the sum drifts in the same way.
- A wrong mass changes $K$ and $U_g$ by the same factor, so it moves the sum up or down but cannot make it drift.

::: check chk:kpe-fall-lab
1. Why is the speed from the marks at \qty{0.35}{s} and \qty{0.45}{s} the speed at \qty{0.40}{s}?
2. Use the table to check the row at $t = \qty{0.20}{s}$: find $v$ from the heights at 0.15 and \qty{0.25}{s}, then $K$ and $U_g$.
3. The kitchen scale reads \qty{2}{g} too high. Does the sum still stay the same during the fall? Give a reason.
4. Why does the uncertainty of the sum grow as the ball falls?
5. Why can this lab not show the effect of drag on the tennis ball?
:::

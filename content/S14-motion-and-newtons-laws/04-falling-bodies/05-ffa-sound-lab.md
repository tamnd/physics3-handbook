---
title: "Lab: $g$ from the sound of a fall"
---

A ball that falls \qty{1}{m} lands in less than half a second. A hand stopwatch adds the delay of the hand at the start and at the end. Chapter 1 showed that this delay changes by a few hundredths of a second from one try to the next. That is too much for a time of a few tenths of a second. The acoustic stopwatch of phyphox starts at one loud sound and stops at the next, with no hand in the loop [@phyphox-acoustic-stopwatch]. In this lab a tap starts the clock as the ball leaves a ledge, and the landing stops it.

Take the axis $y$ up, with the origin at the start of the ball, so $a_y = -g$. The ball starts from rest, and after the time $t$ it has fallen the height $h$. With $v_0 = 0$, @eq:acc-x gives $\Delta y = -\frac{1}{2} g t^2$, and $\Delta y = -h$, so
$$ 2h = g t^2. $$
This holds for a fall from rest at a constant acceleration, with the air left out (@sec:ffa-air). So a graph of $2h$ against $t^2$ is a straight line through the origin, and its slope is $g$ (math3:S14, Chapter 9).

## The lab

::: lab lab:ffa-acoustic-g (The acceleration of free fall from the sound of a fall) {kind=home kit=phone}
*Goal.* Time the fall of a ball from rest from five heights with the acoustic stopwatch, plot $2h$ against $t^2$, and find $g$ with an uncertainty from the slope.

*Kit.* A phone with phyphox and its experiment "Acoustic stopwatch". A small hard ball that is heavy for its size, such as a rubber ball or a marble. A tape measure. A cushion with a hard plate or a book on top, so that the landing is loud. A ruler to tap the ball off the edge, as in the lab of Chapter 1.

*Set-up.* @fig:ffa-lab-setup shows the set-up. Find five flat ledges at heights from about \qty{0.3}{m} to \qty{1.5}{m}, such as a box, a stool, a low table, a table and a shelf at the height of your shoulder. Put the cushion on the floor below the edge of the ledge, with the book on top, and the phone on the floor beside the cushion. Set the threshold of the stopwatch so that a tap of the ruler starts it and talking does not, and set the minimum delay to \qty{0.1}{s}. For each ledge, measure the height $h$ from the top of the book to the bottom of the ball on the ledge.

::: figure fig:ffa-lab-setup {fig=s14-04-lab-setup width=1}
The set-up of the lab (not to scale). A sharp tap of the ruler pushes the ball off the edge of a ledge, and the tap starts the acoustic stopwatch of the phone on the floor. The ball falls the height $h$ and lands on a book on a cushion, and the sound of the landing stops the stopwatch.
:::

*Steps.*

1. Before you start, write down your prediction: if the ball takes \qty{0.25}{s} to fall from the lowest ledge, about \qty{0.3}{m}, how long does it take to fall from \qty{1.2}{m}?
2. Put the ball on the edge of the lowest ledge. Tap it off with the ruler, with a short sharp tap from the side. The tap gives the ball a small sideways speed, but its vertical motion starts from rest, and Chapter 5 shows that the sideways motion does not change the time of the fall.
3. Read the time on the screen and write it down to \qty{0.001}{s}. Do three drops from each of the five ledges.
4. Find the mean time and half the range for each height. Use the largest half range of the five sets as the uncertainty $\delta t$ of every mean, as in the lab of Chapter 3.
5. The sound of the tap needs the time $h/c$ to reach the phone on the floor, where $c = \qty{343}{m/s}$ is the speed of sound in air at \qty{20}{°C}. The landing is beside the phone. So the stopwatch starts late by $h/c$: add $h/c$ to each mean time.
6. Work out $2h$ and $t^2$ for each height, and the uncertainty $2t\,\delta t$ of $t^2$. Plot $2h$ against $t^2$ with error bars.
7. Draw the best straight line through the origin, and find its slope. Then draw the steepest and the least steep lines through the origin that still pass through all the error bars. The slope is $g$, and half the difference of the extreme slopes is its uncertainty.

::: safety
Drop the ball only from a ledge that you reach while you stand on the floor, never from a chair, a stool or a stair that you stand on. Let the ball land on the book on the cushion, not on a glass table or a tile floor. Keep your feet and the feet of other people clear of the place where the ball lands, and keep the phone beside the cushion, not under the ball.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a true $g$ equal to \const{g}, a delay of the start sound of $h/c$, and a scatter of about \qty{0.003}{s} in each time. Your own readings will differ. The table gives the heights, the three times, their mean and half their range, the delay of the sound, the mean with the delay added, and its square.

| $h$ (m) | 0.315 | 0.452 | 0.628 | 0.786 | 1.497 |
| --- | --- | --- | --- | --- | --- |
| first time (s) | 0.253 | 0.305 | 0.352 | 0.394 | 0.549 |
| second time (s) | 0.257 | 0.300 | 0.356 | 0.401 | 0.546 |
| third time (s) | 0.249 | 0.298 | 0.353 | 0.398 | 0.549 |
| mean (s) | 0.2530 | 0.3010 | 0.3537 | 0.3977 | 0.5480 |
| half range (s) | 0.0040 | 0.0035 | 0.0020 | 0.0035 | 0.0015 |
| delay $h/c$ (ms) | 0.9 | 1.3 | 1.8 | 2.3 | 4.4 |
| $t$ with the delay (s) | 0.2539 | 0.3023 | 0.3555 | 0.4000 | 0.5524 |
| $t^2$ (s²) | 0.0645 | 0.0914 | 0.1264 | 0.1600 | 0.3051 |
| uncertainty of $t^2$ (s²) | 0.0020 | 0.0024 | 0.0028 | 0.0032 | 0.0044 |
| $2h$ (m) | 0.630 | 0.904 | 1.256 | 1.572 | 2.994 |

The largest half range is \qty{0.004}{s}, so each mean time has the uncertainty $\delta t = \qty{0.004}{s}$. The tape measure gives each height to about \qty{3}{mm}, so $2h$ has the uncertainty \qty{6}{mm}. @fig:ffa-lab-graph plots $2h$ against $t^2$.

::: figure fig:ffa-lab-graph {fig=s14-04-lab-graph width=1}
Twice the height of the fall against the square of the time, for a ball dropped from rest (simulated readings, from a true $g$ equal to \const{g}, with times that scatter by about \qty{0.003}{s}). The times include the delay of the start sound. The horizontal error bars are the uncertainties of $t^2$. The solid line through the origin has the slope \qty{9.83}{m/s^2}. The dashed lines are the steepest and the least steep lines through the origin and all the error bars.
:::

The points lie close to a straight line through the origin. So the height of a fall from rest grows as the square of the time, and the acceleration is constant. The best line through the origin has a slope of \qty{9.832}{m/s^2}.

The steepest line through the origin touches the left end of the bar of the highest point, at $t^2 = \qty{0.30069}{s^2}$ and $2h = \qty{3.000}{m}$. Its slope is $\qty{3.000}{m} / \qty{0.30069}{s^2} = \qty{9.977}{m/s^2}$. The least steep line touches the right end of the bar of the third point, at $t^2 = \qty{0.12922}{s^2}$ and $2h = \qty{1.250}{m}$. Its slope is $\qty{1.250}{m} / \qty{0.12922}{s^2} = \qty{9.673}{m/s^2}$. Half the difference of the two slopes is \qty{0.152}{m/s^2}, so the result is
$$ g = \qty{9.83}{m/s^2} \pm \qty{0.15}{m/s^2}. $$

## What the lab shows

The interval of the result, from \qty{9.68}{m/s^2} to \qty{9.98}{m/s^2}, contains $g = \const{g}$. The uncertainty is about 1.5 percent. A hand stopwatch, with a scatter of a few hundredths of a second in a time of a few tenths, gives a much larger uncertainty. The acoustic stopwatch removes the reaction time, because the same two sounds start and stop the clock at each drop.

The delay of the sound is small, but it is not random: it makes every time short, and most at the top. Without it, the best line through the origin has the slope \qty{9.97}{m/s^2}, about 1.4 percent larger than with the correction. Such an error, which pushes every reading the same way, is a systematic error. More drops do not remove it; only a better method, or a correction as in step 5, does. A phone held at the height of the ledge would hear the tap at once, but then the landing would reach it late.

The air has almost no effect here. For a small dense ball over \qty{1.5}{m}, @sec:ffa-air found that it makes the fall about 0.3 percent longer, less than the uncertainty. Do not use a table tennis ball: it is light for its size, and the air makes its value of $g$ several percent too low.

::: check chk:ffa-sound-lab
1. Why does the lab plot $2h$ against $t^2$, and not $h$ against $t$?
2. A ball falls from rest for \qty{0.452}{s}. Find the height of the fall, with $g = \const{g}$.
3. The phone is on the floor and the tap is \qty{1.0}{m} above it. By how much does the stopwatch start late?
:::

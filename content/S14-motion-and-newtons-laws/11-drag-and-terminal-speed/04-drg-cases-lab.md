---
title: "Lab: falling paper cases"
---

A paper cupcake case falls slowly and steadily, open side up, like a small parachute. Nest four cases into one stack, and the stack has four times the weight but the same shape and size. By @eq:drg-terminal its terminal speed should then be twice that of one case. In this lab you test that claim with a phone video, and you measure the drag factor $b$ of a case.

The test needs a straight-line graph. Square both sides of @eq:drg-terminal, and you get $v_t^2 = (g/b)\, m$. If every stack has the same $b$, a graph of $v_t^2$ against the mass $m$ of the stack is a straight line through the origin. Its slope is $g/b$, so the slope gives $b$.

## The lab

::: lab lab:drg-paper-cases (The terminal speed of stacked paper cases) {kind=home kit=phone}
*Goal.* Measure the terminal speed of stacks of one, two, three and four paper cases from a video. Test that $v_t^2$ against $m$ is a straight line through the origin, and find $b$ from its slope.

*Kit.* A pack of paper cupcake cases, all of one size, or paper coffee filters. A metre stick and masking tape. A phone or a tablet that films at 60 frames per second, on a table or a stack of books. A computer with Tracker. A kitchen scale. A bare wall with free floor in front of it.

*Set-up.* @fig:drg-lab-setup shows the set-up. Tape the metre stick upright to the wall, with its lower end on the floor. Put a strip of tape on the wall \qty{1.50}{m} above the floor. Set the phone about \qty{2.5}{m} from the wall, at a height of about \qty{0.75}{m}, so that it looks straight at the stick. Check on the screen that the picture shows the whole wall from the floor to the tape.

::: figure fig:drg-lab-setup {fig=s14-11-lab-setup width=1}
The set-up of the lab, seen from the side (not to scale). The stack falls from the tape mark, close in front of the metre stick on the wall. The phone films it from the other side of the room.
:::

*Steps.*

1. Before you start, write down your prediction. Will a stack of four cases fall faster than one case? How many times as fast?
2. Weigh the whole pack on the kitchen scale, and count the cases. Divide to find the mass of one case.
3. Hold one case open side up, with its bottom at the tape and about \qty{5}{cm} in front of the stick.
4. Start the video. Let go of the case without a push, and stop the video after it lands. Do five drops.
5. Press two cases tightly into each other, and do five drops of this stack. Then do the same with three and with four cases.
6. Open each video in Tracker, as in @sec:vel-tracker-lab. Set the step size to every third frame, one frame each \qty{0.05}{s} at 60 frames per second.
7. Set the calibration stick on the metre stick, with a length of \qty{1.000}{m}. Put the origin on the floor, with the $y$ axis pointing up.
8. Shift-click on the bottom of the stack in each frame, from the release to the landing. Tracker gives a table of $t$ and $y$.
9. Plot $y$ against $t$. Fit a straight line to the points below \qty{0.70}{m}, where the graph is straight. The terminal speed is the size of its slope.
10. For each stack, find the mean of the five speeds and half their range, as in @sec:msr-how-sure.
11. Plot $v_t^2$ against $m$ with error bars. Draw the best line through the origin, and the steepest and least steep lines through the origin and all the error bars.

::: safety
Drop the cases from a standing height only, with both feet on the floor. Never stand on a chair, a stool or a table to drop them, and never drop them from a stair or a balcony. Keep the floor under the drop and around the phone clear of people, toys and cables, so that nobody trips. Pick up the cases after each drop.
:::
:::

Write the prediction before the first drop. In classes where students wrote a prediction and then saw the result, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what this lab gives. It took cases of \qty{0.50}{g} each and one drag factor, $b = \qty{0.0050}{kg/m}$, for every stack. It made each drop a little different, with a scatter of 2 percent in the terminal speed, because a falling stack tilts and wobbles. It added a scatter of \qty{3}{mm} to each position, as your clicks give. Your own readings will differ.

The whole pack of 50 cases reads \qty{25}{g} on the scale, so one case has a mass of \qty{0.50}{g}. The scale reads to \qty{1}{g}, so this mass is sure to $\qty{1}{g} / 50 = \qty{0.02}{g}$, or 4 percent.

@fig:drg-lab-track shows the first drop of one case and the first drop of four cases. Each graph starts flat, because each stack starts from rest. It then bends and becomes a straight line: the stack stops speeding up and falls at its terminal speed. The four cases take a longer distance to reach their straight part. Below the \qty{0.70}{m} mark both graphs are straight, and the lines through these points have the slopes \qty{-1.01}{m/s} and \qty{-1.96}{m/s}.

::: figure fig:drg-lab-track {fig=s14-11-lab-track width=1}
The height of the stack against the time for the first drop of one case and of four cases (simulated readings, one point each \qty{0.05}{s}). The scatter of the positions is smaller than the dots. Each solid line is fitted to the points below the dashed mark. Follow each line back to the start, and see where the points leave it.
:::

The table gives the speed of every drop, read from the slope of its straight part.

| cases in the stack | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| mass $m$ (g) | 0.50 | 1.00 | 1.50 | 2.00 |
| drop 1 (m/s) | 1.01 | 1.43 | 1.74 | 1.96 |
| drop 2 (m/s) | 1.00 | 1.45 | 1.73 | 1.93 |
| drop 3 (m/s) | 0.99 | 1.40 | 1.73 | 2.02 |
| drop 4 (m/s) | 1.00 | 1.45 | 1.73 | 1.97 |
| drop 5 (m/s) | 0.98 | 1.37 | 1.68 | 1.97 |
| mean $v_t$ (m/s) | 0.996 | 1.420 | 1.722 | 1.970 |
| half the range (m/s) | 0.015 | 0.040 | 0.030 | 0.045 |
| $v_t^2$ (m²/s²) | 0.992 | 2.016 | 2.965 | 3.881 |
| uncertainty of $v_t^2$ (m²/s²) | 0.030 | 0.114 | 0.103 | 0.177 |

Four times the mass gives $1.970 / 0.996 = 1.98$ times the terminal speed, close to twice. At its terminal speed each stack moves at a steady velocity, so the forces on it balance (@law:inr-first-law). The drag of the air on it is as large as its weight, as @fig:drg-lab-balance shows. This gives $b$ from one stack.

::: figure fig:drg-lab-balance {fig=s14-11-lab-balance width=0.9}
One case at its terminal speed. (a) The case falls with the steady velocity $v_t$. (b) Its free-body diagram, with the weight and the drag of the air drawn to one scale. Compare the lengths of the two arrows.
:::

::: example ex:drg-lab-one-case (The drag factor of one case)
One case of mass $m = \qty{0.50}{g}$ falls at the terminal speed $v_t = \qty{0.996}{m/s}$, the mean of the five drops. Find its drag factor $b$.

*Estimate.* The weight is about $\qty{0.0005}{kg} \times \qty{10}{m/s^2} = \qty{0.005}{N}$. The speed is about \qty{1}{m/s}, so $v_t^2$ is about \qty{1}{m^2/s^2}, and $b$ is about \qty{0.005}{kg/m}.

*Result.* At the terminal speed the drag equals the weight, $b v_t^2 = m g$, so
$$ b = \frac{m g}{v_t^2} = \frac{\qty{5.0e-4}{kg} \times \const{g}}{(\qty{0.996}{m/s})^2} = \frac{\qty{4.905e-3}{N}}{\qty{0.992}{m^2/s^2}} = \qty{0.00494}{kg/m}. $$

To two figures, as the mass, $b = \qty{0.0049}{kg/m}$, near the estimate.

Check: the unit of $m g / v_t^2$ is $\mathrm{N}$ divided by $\mathrm{m^2/s^2}$. A newton is $\mathrm{kg\,m/s^2}$, so this is $\mathrm{kg/m}$, the unit of $b$.
:::

The squares in the table also carry an uncertainty. If $v_t$ is sure to $\Delta v$, then $v_t^2$ lies between $(v_t - \Delta v)^2$ and $(v_t + \Delta v)^2$. Half of this interval is $2 v_t \Delta v$, the last row of the table. For one case it is $2 \times \qty{0.996}{m/s} \times \qty{0.015}{m/s} = \qty{0.030}{m^2/s^2}$.

@fig:drg-lab-fit (a) plots the mean speeds against the mass. The points do not lie on a straight line through the origin: the speed grows more slowly than the mass. @fig:drg-lab-fit (b) plots $v_t^2$ against $m$, and now the four points lie close to a straight line through the origin.

::: figure fig:drg-lab-fit {fig=s14-11-lab-fit width=1}
The terminal speed of the four stacks against their mass (simulated readings), with half the range of the five drops as error bars. (a) $v_t$ against $m$, with a dashed line through the origin and the point of one case. (b) $v_t^2$ against $m$. The solid line is the best line through the origin. The dashed lines are the steepest and the least steep lines through the origin and all the error bars. Compare the shape of the points in the two panels.
:::

::: example ex:drg-lab-slope (The drag factor from the slope)
The best line through the origin in @fig:drg-lab-fit (b) has the slope \qty{1963}{m^2/(s^2 kg)}. The steepest line has the slope \qty{2029}{m^2/(s^2 kg)}, and the least steep line \qty{1924}{m^2/(s^2 kg)}. Find $b$ with its uncertainty.

*Estimate.* The slope is $g/b$, so $b = g/\text{slope}$, about $10/2000 = \qty{0.005}{kg/m}$.

*Result.* The best line gives
$$ b = \frac{g}{\text{slope}} = \frac{\const{g}}{\qty{1963}{m^2/(s^2 kg)}} = \qty{0.004998}{kg/m}. $$
The least steep line gives $\const{g} / \qty{1924}{m^2/(s^2 kg)} = \qty{0.005099}{kg/m}$, and the steepest line gives $\const{g} / \qty{2029}{m^2/(s^2 kg)} = \qty{0.004835}{kg/m}$. Half their difference is \qty{0.000132}{kg/m}, which rounds to \qty{0.0001}{kg/m}. So
$$ b = \qty{0.0050}{kg/m} \pm \qty{0.0001}{kg/m}. $$

Check: the slope has the unit $\mathrm{m^2/s^2}$ for each kilogram. Then $g/\text{slope}$ has the unit $(\mathrm{m/s^2}) \times (\mathrm{s^2\,kg/m^2}) = \mathrm{kg/m}$.
:::

## What the lab shows

Four cases fall at about twice the speed of one, not four times. This answers the Predict of the chapter opening. The four points of $v_t^2$ against $m$ lie on one straight line through the origin, so one drag factor holds for all four stacks. The model $F_D = b v^2$ of @eq:drg-quadratic fits these cases at speeds from 1 to \qty{2}{m/s}. One case gives \qty{0.0049}{kg/m}, and the line through all four stacks gives $\qty{0.0050}{kg/m} \pm \qty{0.0001}{kg/m}$. The two values agree, and the interval contains the value of the simulation, \qty{0.0050}{kg/m}.

How far must a stack fall before it reaches its terminal speed? A step-by-step computation, as in @sec:drg-terminal, answers this with $b = \qty{0.0050}{kg/m}$ and steps of \qty{0.01}{s}. One case reaches 99 percent of its terminal speed after a fall of about \qty{0.2}{m}, and four cases after about \qty{0.8}{m}. The distance grows in proportion to the mass. The \qty{0.70}{m} mark lies \qty{0.80}{m} below the release, so even the stack of four is at 99 percent of its terminal speed below the mark. A fit that starts higher would mix the curved part into the line and give a speed that is too small.

The drops scatter by a few percent from one to the next, and more drops make the mean more sure. Four effects shift all the drops in the same way. They are systematic errors, and more drops do not remove them.

- The stack falls about \qty{5}{cm} nearer the phone than the stick, so it looks about 2 percent larger. Every speed is then about 2 percent too large, $v_t^2$ about 4 percent too large, and $b$ about 4 percent too small. Drop the stacks as close to the stick as you can.
- The mass of one case is sure only to 4 percent. A wrong mass moves all four points sideways by the same factor. They still lie on a line through the origin, so the graph cannot show the error, but $b$ is wrong by the same 4 percent. Weigh a larger pack, or use a scale that reads to \qty{0.1}{g}.
- A stack of loose cases has a different shape from one case, and so a different $b$. Press the cases tightly into each other.
- Moving air from a fan, a heater or an open window adds to the speed or takes from it. Close the windows and switch off the fans.

Volume M1 does this lab with coffee filters in its Chapter 4. It tests $F_D = b v^2$ against a drag that grows in proportion to $v$, with a graph on logarithmic scales.

::: check chk:drg-cases-lab
1. Why is the graph of $y$ against $t$ curved at the start of each drop, and straight near the floor?
2. A stack of nine cases has nine times the mass of one case. Use the table to predict its terminal speed.
3. Why does the lab plot $v_t^2$ against $m$, and not $v_t$ against $m$?
4. A friend finds $v_t = \qty{1.10}{m/s}$ for one case of \qty{0.60}{g}. Find the drag factor of her case.
5. The phone stands \qty{2.5}{m} from the wall, and the stacks fall \qty{5}{cm} in front of the stick. Is your $b$ too large or too small?
:::

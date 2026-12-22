---
title: "Lab: a ball on a ramp"
---

A ball that falls speeds up too fast to time by hand. A ball that rolls down a gentle ramp speeds up slowly, and its motion takes a few seconds. In this lab you time a ball that rolls from rest over five distances on a long board. If the acceleration $a$ is constant, the equation $\Delta x = v_0 t + \tfrac12 a t^2$ of @sec:acc-equations, with $v_0 = 0$, gives
$$ \Delta x = \tfrac12 a t^2. $$
So a graph of $\Delta x$ against $t^2$ is a straight line through the origin, and its slope is $a/2$. The straight line is a test of the constant acceleration, and the slope gives its value.

## The lab

::: lab lab:acc-ramp (The acceleration of a ball on a ramp) {kind=home kit=phone}
*Goal.* Time a ball that rolls from rest down a board over five distances, plot the distance against the square of the time, and find the acceleration with an uncertainty from the slope.

*Kit.* A straight smooth board or shelf about \qty{2}{m} long. Books to raise one end. A hard ball, such as a golf ball or a large marble. A tape measure, masking tape and a ruler. A phone with a stopwatch. A shoe box to catch the ball. A friend to help is useful.

*Set-up.* @fig:acc-ramp-setup shows the set-up. Put the board on the floor and raise one end by about \qty{10}{cm} on books. Mark a start line with tape near the top. Mark the distances \qty{0.30}{m}, \qty{0.60}{m}, \qty{0.90}{m}, \qty{1.20}{m} and \qty{1.50}{m} from the start line. Put the box at the foot of the board. Roll the ball once and check that it runs straight down. If it runs off the side, roll it in a groove, such as the fold of a long strip of card.

::: figure fig:acc-ramp-setup {fig=s14-03-ramp-setup width=1}
The set-up of the lab, seen from the side. A board rests on a stack of books, with tape marks at the distances from the start line. The ball starts from rest at the line, and a box at the foot catches it. The drawing is not to scale: the slope of the board in the lab is much smaller.
:::

*Steps.*

1. Before you start, write down your prediction: if the ball takes \qty{1.2}{s} to roll \qty{0.30}{m}, how long does it take to roll \qty{1.20}{m}?
2. Hold the ruler across the board close in front of the ball at the start line. Lift the ruler quickly, so that the ball starts from rest, and start the stopwatch at the same moment.
3. Stop the stopwatch when the front of the ball passes the mark of \qty{0.30}{m}. Look at the mark from the side, at the height of the board.
4. Do three runs to each of the five marks, and write the times in a table.
5. Find the mean time and half the range for each mark, as in Chapter 1. Three readings give only a rough range, so use the largest half range of the five sets as the uncertainty $\delta t$ of every mean.
6. Work out $t^2$ for each mean time. Its uncertainty is $2t\,\delta t$, half the difference between $(t + \delta t)^2$ and $(t - \delta t)^2$.
7. Plot $\Delta x$ against $t^2$, with horizontal error bars. Draw a straight line through the error bars, or fit a trend line, and find its slope. Draw the steepest line and the least steep line that still pass through all the error bars, and find their slopes. The acceleration is twice the slope, and its uncertainty is the difference of the two extreme slopes.

::: safety
Tilt the board only a little: a few books are enough, and the ball must not fly off the end. Catch the ball in the box at the foot of the board, so that it does not roll across the floor where somebody can step on it. Keep the floor around the board clear of bags and cables. Pick up marbles at once after the lab, because a marble on the floor is easy to slip on, and a small child can swallow it.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a true acceleration of \qty{0.40}{m/s^2} and hand times that scatter by about \qty{0.05}{s}. Your own readings will differ. The table gives the three times for each distance, their mean, half their range, and the square of the mean. The means keep one more digit than the times, so that their squares pick up no rounding error.

| $\Delta x$ (m) | 0.30 | 0.60 | 0.90 | 1.20 | 1.50 |
| --- | --- | --- | --- | --- | --- |
| first time (s) | 1.22 | 1.75 | 2.12 | 2.42 | 2.73 |
| second time (s) | 1.17 | 1.69 | 2.15 | 2.48 | 2.75 |
| third time (s) | 1.27 | 1.72 | 2.11 | 2.43 | 2.73 |
| mean $t$ (s) | 1.220 | 1.720 | 2.127 | 2.443 | 2.737 |
| half range (s) | 0.05 | 0.03 | 0.02 | 0.03 | 0.01 |
| $t^2$ (s²) | 1.49 | 2.96 | 4.52 | 5.97 | 7.49 |
| uncertainty of $t^2$ (s²) | 0.12 | 0.17 | 0.21 | 0.24 | 0.27 |

The largest half range is \qty{0.05}{s}, so each mean time has the uncertainty $\delta t = \qty{0.05}{s}$. @fig:acc-ramp-graph plots the results.

::: figure fig:acc-ramp-graph {fig=s14-03-ramp-graph width=1}
The distance rolled by the ball against the time (simulated readings, from a true acceleration of \qty{0.40}{m/s^2} with hand times that scatter by about \qty{0.05}{s}). (a) The distance against the mean time, with error bars of \qty{0.05}{s}: the points lie on a curve. (b) The distance against the square of the mean time: the points lie on a straight line. The solid line is the trend line, with a slope of \qty{0.200}{m/s^2}. The dashed lines are the steepest and the least steep lines through all the error bars.
:::

In @fig:acc-ramp-graph (a) the points lie on a curve that gets steeper: the ball covers each \qty{0.30}{m} in less time than the one before, so it speeds up. In (b) the points lie on a straight line that passes close to the origin. The trend line has a slope of \qty{0.1998}{m/s^2} and meets the $\Delta x$ axis at \qty{0.004}{m}, which is zero within the error bars. The slope is $a/2$, so $a = 2 \times \qty{0.1998}{m/s^2} = \qty{0.400}{m/s^2}$.

The steepest line through all the error bars touches the right end of the bar at \qty{0.30}{m}, at \qty{1.610}{s^2}, and the left end of the bar at \qty{1.50}{m}, at \qty{7.216}{s^2}. Its slope is $\qty{1.20}{m} / \qty{5.606}{s^2} = \qty{0.214}{m/s^2}$. The least steep line touches the left end of the bar at \qty{0.30}{m}, at \qty{1.366}{s^2}, and the right end of the bar at \qty{1.50}{m}, at \qty{7.763}{s^2}. Its slope is $\qty{1.20}{m} / \qty{6.397}{s^2} = \qty{0.188}{m/s^2}$. Half the difference of the slopes is \qty{0.013}{m/s^2}, the uncertainty of $a/2$. The uncertainty of $a$ is twice that, \qty{0.026}{m/s^2}, so the result is
$$ a = \qty{0.40}{m/s^2} \pm \qty{0.03}{m/s^2}. $$

## What the lab shows

The straight line of $\Delta x$ against $t^2$ shows that the distance from rest grows as the square of the time, so the acceleration of the ball is constant. The interval of the result, from \qty{0.37}{m/s^2} to \qty{0.43}{m/s^2}, contains the true value of the simulation, \qty{0.40}{m/s^2}. The uncertainty is about 7 percent, and it comes from the hand times. A video of the run, read frame by frame as in Chapter 2, gives the times more precisely.

The ball rolls, and so it also spins. Part of the effect of the slope goes into the spin, so a rolling ball speeds up more slowly than a block that slides down the same slope with no friction. This lab measures the acceleration of the rolling ball only; M1 Mechanics, in its Chapter 8, finds how the two differ. A steeper board gives a larger acceleration, and Chapter 4 follows this to the vertical, where the ball falls freely.

## Galileo's odd numbers

Galileo did this experiment about four hundred years ago, and he describes it in the Third Day of his *Two New Sciences* of 1638 [@galilei1914]. His groove was about 12 cubits long, cut in a board and lined with parchment, and his ball was of hard, smooth and well rounded bronze. He raised one end of the board by one or two cubits. To measure the time, he let water run from a large vessel through a thin pipe into a glass while the ball rolled, and he weighed the water on an accurate balance. He found that the ball rolled a quarter of the groove in exactly half the time of the whole. After a hundred repeats, he wrote, "the spaces traversed were to each other as the squares of the times", and this held for all the slopes that he tried.

Galileo also gave a second form of the rule. Start the ball from rest and cut the time into equal parts. Then the distances that the ball rolls in the first, the second, the third and the fourth part go as the odd numbers 1, 3, 5 and 7 [@galilei1914]. @fig:acc-galileo-strips shows why, with the area under the velocity-time graph of @sec:acc-area. From rest at a constant acceleration, the graph is a straight line through the origin. A grid cuts the triangle under it into equal small triangles. The strip of the first equal time holds 1 of them, the second 3, the third 5 and the fourth 7. The totals, 1, 4, 9 and 16, are the squares of the times.

::: figure fig:acc-galileo-strips {fig=s14-03-galileo-strips width=1}
Galileo's odd numbers for a ball that starts from rest at a constant acceleration [@galilei1914]. (a) The places of the ball after 0, 1, 2, 3 and 4 equal times. The distances in the four times are 1, 3, 5 and 7 units, and the distances from the start are 1, 4, 9 and 16 units. (b) The velocity-time graph of the same motion. A grid cuts the triangle under it into 16 equal small triangles, and the strips of the four equal times hold 1, 3, 5 and 7 of them.
:::

::: check chk:acc-ramp-lab
1. A ball rolls from rest at a constant acceleration and covers \qty{0.40}{m} in the first \qty{1.0}{s}. How far does it roll in the first \qty{2.0}{s}? How far in the second second only?
2. Why does the lab plot $\Delta x$ against $t^2$ and not against $t$?
3. In a second run, the slope of $\Delta x$ against $t^2$ is \qty{0.15}{m/s^2}. Find the acceleration.
:::

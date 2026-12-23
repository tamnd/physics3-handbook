---
title: "Lab: a ramp against a lift"
---

@ex:wrk-ramps found that a smooth ramp needs the same work as a straight lift. No real ramp is smooth. In this lab you drag a bag of books up a board with a luggage scale. You then compare the work with the work to lift the bag straight up. The difference is the work done against friction.

## The lab

::: lab lab:wrk-ramp (A ramp against a lift) {kind=home kit=kitchen}
*Goal.* Measure the work to drag a bag up a board at four tilts, and the work to lift it to the same heights. Find how much more work the board takes, with and without a smooth sheet under the bag, and find $\mu_k$ from it.

*Kit.* A luggage scale or a spring force meter that reads up to at least \qty{20}{N}. A cloth bag with a few books in it, \qty{1.5}{kg} to \qty{2}{kg}. A stiff board about \qty{1.5}{m} long, such as a shelf. A pile of books. A tape measure. A smooth plastic sheet, such as a bin bag cut open, and masking tape. A notebook and a pen.

*Set-up.* @fig:wrk-lab-setup shows the set-up. Draw a mark across the board at $L = \qty{1.200}{m}$ from its lower end. Rest the lower end on the floor, and the mark on a stack of books. Many luggage scales read in kilograms. Then multiply each reading by $g = \qty{9.81}{m/s^2}$ to get newtons.

::: figure fig:wrk-lab-setup {fig=s15-02-lab-setup width=0.9}
The set-up of the lab (not to scale). The board rests on the floor at its lower end and on a stack of books at the mark, at the height $h$. A hand drags the bag up the board with a luggage scale held along the board.
:::

*Steps.*

1. Before you measure, write down your prediction. Does dragging the bag up the board take more work than lifting it, less, or the same?
2. Hang the bag from the scale, and lift it slowly at a steady speed. Write down the reading $F_\text{lift}$. It equals the weight of the bag.
3. Set the mark about \qty{20}{cm} above the floor. Measure the height $h$ of the mark from the floor to the underside of the board.
4. Put the bag at the lower end of the board. Pull it up to the mark at a slow, steady speed, with the scale along the board. Read the scale while the bag moves, not at the start. Do this three times, and write down the mean reading $F$.
5. Tape the plastic sheet flat along the board, and repeat step 4 with the bag on the sheet. Then take the sheet off.
6. Repeat steps 3 to 5 for heights near 30, 40 and \qty{50}{cm}.
7. For each height, find the work to lift, $W_\text{lift} = F_\text{lift}\,h$, and the work up the board, $W_\text{board} = F L$.
8. Plot $W_\text{board}$ against $W_\text{lift}$ for both surfaces, and draw the line on which the two works are equal.

::: safety
Keep the board low, with its lower end on the floor, and stack the books flat so that they cannot tip over. Use a bag of at most \qty{3}{kg}. Pull slowly and steadily, with the scale in line with the board, so that the bag cannot jerk free and fall. Do not stand on the board.
:::
:::

Read the scale while the bag moves at a steady speed. At the start the bag must speed up, and the scale then reads more than the pull of a steady drag. A jerky pull makes the needle swing, so take the middle of the swing, and repeat each drag.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It took a bag of \qty{1.80}{kg}, a mark at $L = \qty{1.200}{m}$, and $g = \qty{9.81}{m/s^2}$. It took $\mu_k = 0.30$ for the bag on the bare board and $\mu_k = 0.12$ on the plastic sheet. It added a scatter of about \qty{2}{mm} to each height and of about \qty{0.15}{N} to each reading, and rounded the readings to \qty{0.1}{N}. Your own readings will differ.

The slow lift gave $F_\text{lift} = \qty{17.7}{N}$. The table gives the readings at the four heights, with the works in joules. The extra work is $W_\text{board} - W_\text{lift}$.

| $h$ (m) | 0.200 | 0.301 | 0.398 | 0.502 |
| --- | --- | --- | --- | --- |
| $W_\text{lift}$ (J) | 3.54 | 5.33 | 7.04 | 8.89 |
| $F$, bare board (N) | 8.3 | 9.4 | 11.0 | 12.1 |
| $W_\text{board}$, bare board (J) | 9.96 | 11.28 | 13.20 | 14.52 |
| extra work, bare board (J) | 6.42 | 5.95 | 6.16 | 5.63 |
| $F$, plastic sheet (N) | 5.1 | 6.3 | 7.9 | 9.4 |
| $W_\text{board}$, plastic sheet (J) | 6.12 | 7.56 | 9.48 | 11.28 |
| extra work, plastic sheet (J) | 2.58 | 2.23 | 2.44 | 2.39 |

@fig:wrk-lab-plot shows the work up the board against the work to lift. Every point lies above the dashed line of equal work. The points of the bare board lie about \qty{6}{J} above it, and the points of the plastic sheet about \qty{2.4}{J} above it.

::: figure fig:wrk-lab-plot {fig=s15-02-lab-plot width=1}
The readings of the lab (simulated readings). The work to drag the bag up the board is plotted against the work to lift it to the same height. Dots: the bare board. Squares: the plastic sheet. The dashed line marks equal works. Look at the gap between each set of points and the dashed line.
:::

::: example ex:wrk-lab (Friction from the extra work)
Use the results to find $\mu_k$ for the bag on the bare board.

*Estimate.* The extra work is about \qty{6}{J} over \qty{1.2}{m}, so friction is about \qty{5}{N}. The weight is about \qty{18}{N}, so $\mu_k$ is near $5/18$, about 0.3.

*The model.* The bag moves at a steady speed, so the net work on it is zero (@sec:wrk-net-work). Three forces do work: the pull does $W_\text{board}$, gravity does $-W_\text{lift}$, and friction does $-F_{f,k}L$. The normal force does none. So the extra work is the work against friction:
$$ W_\text{board} - W_\text{lift} = F_{f,k}\,L = \mu_k F_\text{lift}\cos\alpha\,L , $$
since the normal force on the board is $F_g\cos\alpha$ (@eq:fan-normal).

*One row.* At $h = \qty{0.301}{m}$, $\sin\alpha = h/L = 0.2508$ and $\cos\alpha = 0.968$. Then
$$ \mu_k = \frac{\qty{5.95}{J}}{\qty{17.7}{N} \times 0.968 \times \qty{1.200}{m}} = 0.29 . $$

*All rows.* The same steps for the four rows give 0.31, 0.29, 0.31 and 0.29, with a mean of 0.30.

Units: joules over newtons times metres have no unit, as a coefficient of friction must.

Check: the mean agrees with the value of 0.30 that the computer used. The same steps for the plastic sheet give a mean of 0.12, also the value used.
:::

## What the lab shows

Dragging the bag up the board always took more work than lifting it to the same height. The extra work went into friction, and it was about \qty{6}{J} on the bare board at each tilt. On the plastic sheet the extra work fell to about \qty{2.4}{J}, and the two works came closer. With no friction at all, the points would lie on the dashed line, as @ex:wrk-ramps found for a smooth ramp.

The extra work should fall a little as the board gets steeper, since the normal force falls with $\cos\alpha$. Between the lowest and the highest tilt, $\cos\alpha$ falls from 0.986 to 0.908, by 8 %. The scatter of the readings hides this small change.

Four effects can change all the readings in the same way: they are systematic errors.

- A pull that is not along the board has a component across it. This lifts the bag a little and lowers the friction.
- A pull that speeds the bag up reads too high. Read the scale only while the bag moves steadily.
- A scale held at an angle to the board reads the whole pull. Only its component along the board does work over $L$, so $F L$ comes out too large.
- A board that bends under the bag is not straight, so its tilt differs a little from $h/L$.

::: check chk:wrk-ramp-lab
1. Why must the bag move at a steady speed while you read the scale?
2. A luggage scale reads \qty{1.25}{kg}. Find the pull in newtons.
3. In the simulated readings, the bare board at $h = \qty{0.502}{m}$ gave $F = \qty{12.1}{N}$. Find the work up the board and the extra work.
4. Why do the points of the plastic sheet lie closer to the dashed line than those of the bare board?
5. With a perfectly smooth board, where would the points lie in @fig:wrk-lab-plot?
:::

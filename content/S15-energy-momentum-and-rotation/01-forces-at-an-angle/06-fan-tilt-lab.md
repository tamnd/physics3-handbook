---
title: "Lab: $g$ from a phone on a tilted board"
---

In @sec:fan-slopes the weight of a body on a slope split into a component along the slope and one across it. This lab measures both components with the accelerometer of a phone, and finds $g$ from them. It needs only a board, some books and a tape measure.

First, what does the accelerometer measure? Inside the phone a tiny mass hangs on springs, and the sensor measures how hard the springs push it, per kilogram of the mass [@staacks2018]. A phone at rest on a table does not accelerate. So the table pushes it up with a force equal to its weight, and the sensor reads $g$, upward. In the same way, a phone at rest on a tilted board reads the push of the board per kilogram. This push balances the weight, so it is $g$ upward too. Its component along the board is $g\sin\theta$, and its component across the board is $g\cos\theta$, as in @fig:fan-slope-weight.

## The lab

::: lab lab:fan-tilt (A phone on a tilted board) {kind=home kit=phone}
*Goal.* Measure the two components of the reading of a phone at rest on a board, at five tilts. Show that the reading along the board grows in proportion to $h/L$, and find $g$ from the slope of a graph. Then check that the two components join by Pythagoras to $g$.

*Kit.* A phone with the free app phyphox [@staacks2018]. A stiff, flat board about \qty{1.2}{m} long, such as a shelf. A pile of books. A tape measure. Masking tape. A notebook and a pen.

*Set-up.* @fig:fan-lab-setup shows the set-up. Draw a mark across the board at $L = \qty{1.000}{m}$ from its lower end. In phyphox, open the experiment "Acceleration with g". It shows the reading along each of the three axes of the phone, with the pull of the Earth left in. Lay the phone flat on the board, screen up, with its long side along the board and its top towards the upper end. Then the axis $y$ points up along the board, and the axis $z$ points out of the screen, across the board. Stick a strip of masking tape across the board at the lower edge of the phone, so that the phone cannot slide.

::: figure fig:fan-lab-setup {fig=s15-01-lab-setup width=0.9}
The set-up of the lab (not to scale). The lower end of the board rests on the floor, and the mark at $L$ rests on a stack of books at the height $h$. The phone lies on the board, screen up, held by tape at its lower edge. Its axis $y$ points up the board, and its axis $z$ points out of the screen.
:::

*Steps.*

1. Before you measure, write down your prediction. What do the readings along $y$ and along $z$ show when the board is flat? What do they show when the board is steep?
2. Lay the board flat on the floor. Record for about \qty{10}{s}, and write down the mean of each reading. The mean along $y$ with the board flat is the offset of the sensor.
3. Put a few books under the mark, so that the mark is about \qty{8}{cm} above the floor. Measure the height $h$ from the floor to the underside of the board at the mark.
4. Record for about \qty{10}{s} without touching the phone, and write down the mean of each reading.
5. Add books, and repeat steps 3 and 4 for heights near 16, 24, 31 and \qty{39}{cm}.
6. For each height, find $h/L$. This is $\sin\theta$, by @eq:fan-slope-ratios.
7. Plot the mean reading along $y$ against $h/L$. Draw the best straight line through the points. Its slope is $g$.
8. Draw the steepest and the least steep lines that still pass through all the error bars. Half the difference of their slopes is the uncertainty of $g$.
9. For each height, find $\sqrt{(\text{reading along } y)^2 + (\text{reading along } z)^2}$, and compare it with $g$.

::: safety
Rest the board on the floor or on a low table, and stack the books flat so that they cannot tip over. Tape the phone so that it cannot slide off the board. Do not stand, sit or put heavy things on the board.
:::
:::

Write the prediction first, before you measure. In classes where students wrote predictions before they saw short experiments on force and motion, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It took a board with its mark at $L = \qty{1.000}{m}$ and $g = \qty{9.81}{m/s^2}$. It added an offset of \qty{0.03}{m/s^2} to each reading along the board. It added a scatter of about \qty{0.04}{m/s^2} to each mean reading, and a scatter of about \qty{1}{mm} to each height. Your own readings will differ.

The table gives the mean readings at the six heights. The angle comes from $\sin\theta = h/L$ with the inverse sine on a calculator.

| $h$ (m) | 0.000 | 0.079 | 0.157 | 0.236 | 0.314 | 0.392 |
| --- | --- | --- | --- | --- | --- | --- |
| $h/L$ | 0.000 | 0.079 | 0.157 | 0.236 | 0.314 | 0.392 |
| $\theta$ | \qty{0.0}{°} | \qty{4.5}{°} | \qty{9.0}{°} | \qty{13.7}{°} | \qty{18.3}{°} | \qty{23.1}{°} |
| along $y$ (m/s²) | 0.03 | 0.81 | 1.60 | 2.36 | 3.10 | 3.90 |
| along $z$ (m/s²) | 9.79 | 9.79 | 9.64 | 9.47 | 9.31 | 8.96 |
| Pythagoras (m/s²) | 9.79 | 9.82 | 9.77 | 9.76 | 9.81 | 9.77 |

@fig:fan-lab-plot (a) shows the readings along the board against $h/L$, each with an error bar of \qty{0.05}{m/s^2}. The points lie on a straight line, as $g\sin\theta = g\,h/L$ says. The line crosses the axis at the offset, near \qty{0.03}{m/s^2}, not at zero.

::: figure fig:fan-lab-plot {fig=s15-01-lab-plot width=1}
The readings of the lab (simulated readings). (a) The reading along the board against $h/L$, with the best line. The error bars, of \qty{0.05}{m/s^2}, are smaller than the dots. (b) The two readings at each height joined by Pythagoras. Look at the scale of (b): all six lie between 9.76 and \qty{9.82}{m/s^2}.
:::

::: example ex:fan-lab-g (Find g from the graph)
Use the best line of @fig:fan-lab-plot (a) to find $g$, with its uncertainty.

*Estimate.* At $h/L = 0.39$ the reading is about \qty{3.9}{m/s^2}. So the slope is about $3.9 / 0.39$, near \qty{10}{m/s^2}.

*The slope.* Read two points far apart on the best line. At $h/L = 0$ the line gives \qty{0.04}{m/s^2}, and at $h/L = 0.30$ it gives \qty{2.99}{m/s^2}. Its slope is
$$ \frac{\qty{2.99}{m/s^2} - \qty{0.04}{m/s^2}}{0.30} = \qty{9.83}{m/s^2} . $$
The reading along the board is $g\,h/L$, so the slope is $g$.

*The uncertainty.* The least steep line through all the error bars has a slope of \qty{9.62}{m/s^2}, and the steepest has \qty{10.10}{m/s^2}. Half their difference is \qty{0.24}{m/s^2}. So $g = \qty{9.8}{m/s^2} \pm \qty{0.2}{m/s^2}$.

Units: $h/L$ has no unit, so the slope has the unit of the reading, m/s².

Check: the usual value, $g = \qty{9.81}{m/s^2}$, lies inside this range. The two readings at each height give a second check. Joined by Pythagoras, in the last row of the table, all six lie between 9.76 and \qty{9.82}{m/s^2}.
:::

## What the lab shows

A phone at rest on a board reads the push of the board per kilogram. Along the board this is $g\sin\theta$, and across the board it is $g\cos\theta$. The reading along the board follows $h/L$ on a straight line with the slope $g = \qty{9.8}{m/s^2} \pm \qty{0.2}{m/s^2}$. The two readings join by Pythagoras to \qty{9.79}{m/s^2} on average, as @eq:fan-size says for any force and its components.

The slope is a better measure of $g$ than one reading divided by its $h/L$. At the lowest tilt, $\qty{0.81}{m/s^2} / 0.079$ gives \qty{10.25}{m/s^2}, far too high. The offset of \qty{0.03}{m/s^2} is a large part of a small reading. The offset moves the whole line up, but it does not change the slope.

Four effects can change all the readings in the same way: they are systematic errors, and more readings do not remove them.

- The accelerometer has an offset. It shows in the reading with the board flat and in the place where the line crosses the axis, not in the slope.
- A board that bends under its own weight is not straight, so the tilt under the phone differs from $h/L$. Use a stiff board.
- A phone that lies twisted on the board measures less than the full component along the board. A twist of \qty{5}{°} makes the readings along $y$ about 0.4 % too small.
- The tape lifts the phone a little at one edge, which tilts it further. A thin strip, flat on the board, keeps this effect small.

::: check chk:fan-tilt-lab
1. A phone lies at rest on a flat table, screen up. What does it read along its axis $z$, and why is it not zero?
2. The board is tilted so that $h/L = 0.50$. Predict the readings along the board and across it, with $g = \qty{9.81}{m/s^2}$.
3. Why does the line in @fig:fan-lab-plot (a) cross the axis near \qty{0.03}{m/s^2} and not at zero? Does this change the value of $g$?
4. At the lowest tilt, the reading along the board divided by $h/L$ gives \qty{10.25}{m/s^2}. Why is this worse than the slope of the line?
5. A classmate puts the phone on the board sideways, with its long side across the board. Which axis of the phone now reads $g\sin\theta$?
:::

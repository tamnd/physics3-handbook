---
title: "Lab: a cart and a rubber band"
---

The class experiment of @sec:snd-pull-and-response used a track, a force sensor and a motion sensor. This lab tests the same law at home, with a toy cart, a rubber band and a phone. A band that keeps the same stretch pulls with the same force. The phone rides on the cart and reads its acceleration. If the second law is right, @eq:snd-second-law, the same pull on a larger mass gives a smaller acceleration, and the graph of $a$ against $1/m$ is a straight line through the origin.

Why $1/m$? The second law gives $a = F/m = F \times (1/m)$. If you plot $a$ against $1/m$, the points lie on a straight line through the origin, and the slope of the line is the force $F$. So the lab measures the pull of the band in two ways: from the slope of the graph, and from a bottle that hangs on the band at the same stretch.

## The lab

::: lab lab:snd-band-cart (The acceleration of a cart under a steady pull) {kind=home kit=phone}
*Goal.* Pull a toy cart with a rubber band at one stretch, and measure its acceleration for three masses. Then test that $a$ against $1/m$ is a straight line through the origin, with the pull as its slope.

*Kit.* A toy cart or a skateboard with free wheels. A rubber band about \qty{10}{cm} long. A ruler. Masking tape. A phone with phyphox [@staacks2018]. A small box that holds the phone. Two books or two full bottles of water, as extra mass. A small plastic bottle, some water and a string. A kitchen scale. A cushion, and a wall or a heavy box behind it. A level floor about \qty{3}{m} long.

*Set-up.* @fig:snd-lab-setup shows the set-up. Tape the box to the cart, and lay the phone flat in it with its top edge pointing forward. Tie one end of the band to the front of the cart, at the height of the axles if you can. Tape the ruler to the cart so that it sticks out forward beside the band. Stretch the band by a few centimetres and mark the ruler where the free end of the band is. This mark is the stretch for every run. Put the cushion across the path about \qty{1}{m} ahead of the cart, with the wall or the box behind it.

::: figure fig:snd-lab-setup {fig=s14-07-lab-setup width=1}
The set-up of the lab, seen from the side (not to scale). The phone lies in a box on the cart. A ruler taped to the cart sticks out forward beside the band, and the hand keeps the free end of the band at the mark on the ruler. The cushion stops the cart at the end of each run.
:::

*Steps.*

1. Before you start, write down your prediction. While the stretch stays the same, does the phone read a constant acceleration or a growing one? If you add mass, how does the acceleration change?
2. Weigh the cart with the box, the ruler, the band and the phone on the kitchen scale. This is the moving mass $m$. The phone is part of it.
3. In phyphox, open the accelerometer tool that leaves out the pull of the Earth. Push the cart forward by hand once, and find the axis whose reading goes up: in most phones it is the $y$ axis. Use this axis for every run.
4. Start the recording. Pull the free end of the band forward, keep it at the mark, and walk beside the path so that the band stays level. Keep holding the band when the cart runs into the cushion. Stop the recording.
5. Do three runs. Then put one book in the box beside the phone, weigh again, and do three runs. Then add the second book, weigh again, and do three runs.
6. For each run, find the part of the graph where the reading is level, after the start of the pull and before the cushion. Export the readings, and take their mean over this part. This mean is the acceleration $a$ of the run.
7. For each mass, find $1/m$, the mean of the three accelerations and half their range. Plot the mean $a$ against $1/m$, with half the range as the error bar.
8. Draw the best straight line through the origin, and find its slope. Then draw the steepest and the least steep lines through the origin that still pass through all the error bars. The slope is the pull $F$, and half the difference of the extreme slopes is its uncertainty.
9. Check the pull another way. Tie the string to the plastic bottle and hang the bottle from the free end of the band. Add water until the band has the same stretch as in the runs. Weigh the bottle with its water and the string.

::: safety
A stretched rubber band can slip or break and snap back into an eye. Hold the band firmly at both ends: one end tied to the cart, the other end in your hand. Never let go of a stretched band, and keep it low and away from faces. The phone sits in a box taped to the cart, so that it cannot slide off. The cart stops on the cushion, and not on a wall or a foot.
:::
:::

Write the prediction first, before any run. In classes where students wrote predictions before they saw short experiments on force and motion, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a pull of \qty{1.20}{N} and moving masses of 0.812, 1.214 and \qty{1.607}{kg}. The pull changed by about 4 % from one run to the next, as a hand does. The phone gave 50 readings each second, each with a scatter of about \qty{0.06}{m/s^2}. Your own readings will differ.

@fig:snd-lab-trace shows the readings of the phone in the first run with the lightest load. Before the pull starts, the reading scatters about zero. As the band stretches, the reading rises within a tenth of a second. Then it stays level while the hand keeps the stretch, which is the first result of the lab: a steady pull gives a steady acceleration, not a steady velocity. The cushion stops the cart with a large negative acceleration. The mean over the level part, from 0.6 to \qty{1.2}{s}, is \qty{1.48}{m/s^2}.

::: figure fig:snd-lab-trace {fig=s14-07-lab-trace width=1}
The acceleration that the phone reads in the first run with the moving mass \qty{0.812}{kg}, against the time (simulated readings). The shaded strip is the part that gives the mean, marked by the dashed line. Compare the level part with the dip at the end, where the cart runs into the cushion.
:::

The table gives the acceleration of each run, its mean for each mass, and half the range.

| moving mass $m$ (kg) | 0.812 | 1.214 | 1.607 |
| --- | --- | --- | --- |
| $1/m$ (1/kg) | 1.232 | 0.824 | 0.622 |
| first run (m/s²) | 1.48 | 0.93 | 0.77 |
| second run (m/s²) | 1.41 | 0.98 | 0.75 |
| third run (m/s²) | 1.44 | 0.98 | 0.73 |
| mean $a$ (m/s²) | 1.443 | 0.963 | 0.750 |
| half range (m/s²) | 0.035 | 0.025 | 0.020 |
| $m a$ (N) | 1.17 | 1.17 | 1.21 |

@fig:snd-lab-fit plots the mean accelerations against $1/m$. The three points lie close to a straight line through the origin. The best line through the origin has the slope \qty{1.18}{N}. The steepest line through the origin and all the error bars has the slope \qty{1.200}{N}, and the least steep line \qty{1.173}{N}. Half the difference is \qty{0.013}{N}, so the pull from the graph is $F = \qty{1.18}{N} \pm \qty{0.01}{N}$.

::: figure fig:snd-lab-fit {fig=s14-07-lab-fit width=1}
The mean acceleration of the cart against $1/m$ for the three masses (simulated readings), with half the range of the three runs as error bars. The solid line is the best line through the origin. The dashed lines are the steepest and the least steep lines through the origin that pass through all the error bars.
:::

The bottle that stretches the band to the mark has a mass of \qty{0.122}{kg}. It hangs at rest, so by the first law, @law:inr-first-law, the band pulls it up as hard as its weight pulls it down. Its weight is $m g = \qty{0.122}{kg} \times \const{g} = \qty{1.20}{N}$, and Chapter 9 explains this rule for the weight.

## What the lab shows

The phone reads a level acceleration while the stretch is the same. A steady pull does not give a steady velocity. It gives a steady change of the velocity, as the second law says.

The bottom row of the table shows the second law in a short form. The mass grows by about twice from the first column to the third, and the acceleration falls by about half. The product $m a$ stays close to the same value, 1.17 to \qty{1.21}{N}. This is the pull of the band, because no other force along the path is large on a level floor.

The graph gives the pull as \qty{1.18}{N}, and the bottle gives \qty{1.20}{N}. The steepest line of the graph has the slope \qty{1.200}{N}, so the two values agree at the edge of the uncertainty. The bottle measures the pull of the band in a way that has nothing to do with the acceleration. So the agreement tests the second law: $F_\text{net} = m a$ holds with the force and the mass measured by different means.

Four effects can change all the runs in the same way. They are systematic errors, and more runs do not remove them.

- The wheels and the axles hold the cart back a little. The slope of the graph is the net force, the pull minus this backward force, so it comes out a little less than the pull of the band. A larger mass presses the wheels harder, so the effect grows with the mass.
- If the floor tilts a little, the weight of the cart pulls it along the slope. Run the cart in both directions, and use the mean.
- If the band is not level, only a part of its pull acts along the path. Keep the hand at the height of the hook.
- If the axis of the phone does not point along the path, the phone reads only a part of the acceleration. Check the axis with a push by hand, as in step 3.

Forgetting the mass of the phone is a mistake, not a systematic error, but it has a large effect. A phone has a mass of about \qty{0.2}{kg}, a quarter of the lightest moving mass. Without it, every value of $1/m$ is too large, and the points no longer lie on a line through the origin.

::: check chk:snd-cart-lab
1. Show that the slope of the graph of $a$ against $1/m$ has the unit of a force.
2. With the band at the same stretch, a student pulls a cart whose moving mass is \qty{0.60}{kg}. Which acceleration should the phone read? Use the pull from the bottle.
3. Why does the reading of a run come from the level part of the graph, and not from the start of the pull or from the end?
4. A student weighs the cart without the phone. Do her points of $a$ against $1/m$ move to the left or to the right? Does her slope come out too large or too small?
:::

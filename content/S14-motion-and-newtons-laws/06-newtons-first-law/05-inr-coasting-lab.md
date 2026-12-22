---
title: "Lab: a cart that coasts"
---

A toy cart that you push across the floor slows down and stops. Many people take this as a sign that motion needs a force, @sec:inr-misconceptions. Galileo asked a different question: does the cart slow down less on a smoother surface? If it does, a surface with no friction at all would let it roll on with no loss of speed. In this lab you push a cart on three surfaces and measure how fast it slows down on each.

After the hand lets go, the cart coasts: nothing pushes it forward. The velocity $v$ of the cart falls, so its acceleration $a$, the slope of the graph of $v$ against $t$, is negative. The size of $a$ tells how fast the cart slows down. If $a$ is constant, the graph is a straight line.

## The lab

::: lab lab:inr-coasting-cart (How fast a coasting cart slows down) {kind=home kit=phone}
*Goal.* Measure the acceleration of a toy cart that coasts after a push on three surfaces, from rough to smooth, and find out how the acceleration changes as the surface gets smoother.

*Kit.* A toy car or a small cart with free wheels. Three flat, level surfaces: a carpet, a wooden floor and a long smooth table. A phone or a tablet that films at 30 frames per second, on a stack of books. A computer with Tracker. A metre stick. Masking tape. A friend to catch the cart.

*Set-up.* @fig:inr-lab-setup shows the set-up. Mark a start line on the surface with masking tape. Lay the metre stick on the surface, beside the path of the cart and parallel to it, for the scale of the video. Set the phone on the books about \qty{1.5}{m} from the path, at right angles to it, so that it films about \qty{1.2}{m} of the path after the start line.

::: figure fig:inr-lab-setup {fig=s14-06-lab-setup width=1}
The set-up of the lab, seen from above (not to scale). The cart coasts from the start line past the metre stick, and the phone films it from the side, at right angles to the path. The friend waits at the end of the path to catch the cart.
:::

*Steps.*

1. Before you start, write down your prediction: on which of the three surfaces does the cart slow down most, and what would the cart do on a surface with no friction at all?
2. Start the video. Push the cart gently along the path beside the metre stick, and let go of it at the start line, so that it coasts at about \qty{1}{m/s} or less.
3. Let the cart coast for at least \qty{1.5}{s}, or until it stops. Then the friend catches it.
4. Do three runs on each of the three surfaces.
5. In Tracker, set the scale with the metre stick. Set $t = 0$ at the first frame after your hand leaves the cart. Mark the cart in every third frame, so that the marks are \qty{0.1}{s} apart, until \qty{1.5}{s} or until the cart stops.
6. Let Tracker plot the velocity $v$ of the cart against $t$, and fit a straight line to the graph. The slope of the line is the acceleration $a$ of the run.
7. For each surface, find the mean and half the range of the three accelerations. Use the largest half range of the three surfaces as the uncertainty of each mean, as in the lab of Chapter 3.
8. Plot the size of the mean acceleration for each surface, in the order from rough to smooth, with error bars.

::: safety
Push the cart gently, along the floor or the table and away from people and stairs. On the table, the friend catches the cart before it reaches the edge, so that it does not fall onto a foot. Pick up the cart after each run, because a toy on the floor can make a person fall.
:::
:::

Writing the prediction first is part of the lab. In classes where students wrote predictions before they saw short experiments on force and motion, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used constant accelerations of $-0.80$, $-0.25$ and \qty{-0.10}{m/s^2} on the carpet, the wooden floor and the table, and velocity readings that scatter by about \qty{0.02}{m/s}. Your own readings will differ.

@fig:inr-lab-vt shows the first run on each surface. The readings lie close to straight lines, so on each surface the acceleration is close to constant. The cart starts at different speeds, because each push is different.

::: figure fig:inr-lab-vt {fig=s14-06-lab-vt width=1}
The velocity of the coasting cart against the time, for the first run on each surface (simulated readings, with a scatter of about \qty{0.02}{m/s}). The lines are the straight lines fitted to the readings. Compare the slopes: the line for the carpet is the steepest, and the line for the table is the least steep.
:::

The table gives the acceleration of each run, from the slope of its fitted line.

| surface | carpet | wooden floor | smooth table |
| --- | --- | --- | --- |
| first run (m/s²) | $-0.820$ | $-0.249$ | $-0.094$ |
| second run (m/s²) | $-0.805$ | $-0.263$ | $-0.110$ |
| third run (m/s²) | $-0.807$ | $-0.242$ | $-0.087$ |
| mean $a$ (m/s²) | $-0.811$ | $-0.251$ | $-0.097$ |
| half range (m/s²) | 0.008 | 0.011 | 0.012 |

The largest half range is \qty{0.012}{m/s^2}, so each mean acceleration has the uncertainty \qty{0.012}{m/s^2}. @fig:inr-lab-decel plots the size of the three means.

::: figure fig:inr-lab-decel {fig=s14-06-lab-decel width=1}
The size of the mean acceleration of the coasting cart on the three surfaces, from rough to smooth (simulated readings). The error bars, \qty{0.012}{m/s^2}, are smaller than the dots. The open circle marks the prediction for a surface with no friction. The dashed line shows only the direction of the trend, because the order of the surfaces is not a measured number.
:::

## What the lab shows

On every surface the cart slows down, and on a smoother surface it slows down less. On the carpet the cart loses \qty{0.811}{m/s} of speed in each second, and on the table only \qty{0.097}{m/s}, more than eight times less. The differences between the three means are much larger than the uncertainty of \qty{0.012}{m/s^2}, so the trend is real.

After the hand lets go, nothing pushes the cart forward. Two forces from outside the cart point backward: the backward push of the surface on the wheels and the drag of the air. The surface pushes back on the wheels for two reasons. The wheels press into it as they roll, and the friction in the axles brakes the wheels. On a soft carpet the wheels sink in, and the backward push of the surface is large. On a hard, smooth table it is small. Chapter 10 shows how a surface pushes on a rolling wheel.

Now follow the trend one step beyond the data, as Galileo did. A smoother surface gives a smaller slowing. With no friction in the axles, no backward push of the surface and no air, the slowing would be zero, the open circle in @fig:inr-lab-decel. The cart would keep its velocity. This is the first law, @law:inr-first-law: with no net force, the velocity stays the same. The lab cannot reach this point, because every real surface and every real axle hold the cart back a little. @sec:inr-inertia gives the reason that the cart keeps moving at all.

The step to zero is an extrapolation, not a measurement. The order of the surfaces from rough to smooth is not a number on a scale, so the lab cannot tell where the line meets zero. It tells only the direction: the less the backward forces, the less the cart slows down.

Two effects can change all the accelerations on one surface in the same way. They are systematic errors, and more runs do not remove them. If the surface tilts a little, the weight of the cart pulls it along the slope, and the cart slows down more in one direction than in the other. Roll the cart in both directions, and use the mean of the two. If your hand still pushes after $t = 0$, the first readings are too high. So start the time after the hand leaves the cart.

::: check chk:inr-coasting-lab
1. Name the forces on the cart while it coasts on the carpet. Which of them point backward?
2. On the table, a cart coasts from \qty{0.65}{m/s} with the mean acceleration of the table, \qty{-0.097}{m/s^2}. How long does it roll before it stops?
3. A student finds that the cart slows down at \qty{0.13}{m/s^2} when it rolls along a table to the east, and at \qty{0.07}{m/s^2} when it rolls to the west. What does this tell her about the table? Which value of the slowing does she use?
:::

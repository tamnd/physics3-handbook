---
title: Describing motion
---

::: figure fig:opening-strobe {fig=m1-01-opening-strobe width=1.0}
A ball falls from rest, and a lamp flashes every \qty{0.05}{s}. (a) The ball at each flash, beside a ruler in centimetres. The gaps between the images grow. (b) The same ten positions as points on a graph of the distance fallen against the time. The picture is drawn from the model of free fall with $g = \qty{9.81}{m/s^2}$; it is not a photograph.
:::

You drop your phone from a table, and about half a second later it hits the floor. Where was it at each instant of that half second, and how fast did it move? Your eyes are too slow to tell. A camera and a flash lamp can give a part of the answer. In @fig:opening-strobe the lamp flashes every \qty{0.05}{s}, and each flash fixes one position of the ball at one time. Between two flashes the picture tells you nothing.

Look at the gaps between the images. They are \qty{1.2}{cm}, \qty{3.7}{cm}, \qty{6.1}{cm}, \qty{8.6}{cm}, and so on, so the ball goes farther in each flash interval than in the one before. You may have expected that. But the gaps also grow in a regular way: each is \qty{2.4}{cm} or \qty{2.5}{cm} longer than the last, \qty{2.45}{cm} if you keep one more digit. The step is the same each time because the ball speeds up by the same amount in each flash interval, as this chapter shows. To say this with numbers we need its position, its velocity and its acceleration. We also need the mathematics that connects them, which is the derivative and the integral.

We start from records of real motions: a sprinter's split times, the flashes of a falling ball, the samples of a phone sensor. A list of positions and times gives you velocities and accelerations. Then we go the other way, from an acceleration to the motion, which is how a phone can follow a ride in a lift. At the end you measure the acceleration of a falling ball with your phone, and you state your result with its uncertainty.

## Goals

After this chapter you can:

- compute the velocity and the acceleration from a record of positions, and the position from a record of accelerations;
- read and sketch the $x$-$t$, $v$-$t$ and $a$-$t$ graphs of a motion, and go from each graph to the others;
- derive the equations of motion with constant acceleration in two ways, from graphs and by integration;
- check an equation with its dimensions, and estimate a time or a distance to within a factor of 2;
- find $g$ from five timed falls to a few percent, with its uncertainty and a check of the fit;
- explain why the position from an integrated phone record drifts, and estimate the drift after \qty{10}{s}.

## Are you ready?

1. A straight line goes through the points $(1, 3)$ and $(4, 12)$. What is its slope? If you are not sure, read the school volume S14 again, the chapter on motion graphs.
2. A car starts from rest and speeds up at a constant $\qty{2}{m/s^2}$. How fast does it move after \qty{5}{s}, and how far has it gone? The school volume S14 has the equations of constant acceleration.
3. Find the derivative of $f(t) = 3t^2 - 5t + 2$ and of $\sin t$. Read math3:N1, Chapter 7, if you need to.
4. What is the area under the graph of $f(t) = 2t$ from $t = 0$ to $t = 3$? Give it as a triangle and as an integral. math3:N1, Chapters 10 and 11, cover the integral.

The answers are 3; \qty{10}{m/s} and \qty{25}{m}; $6t - 5$ and $\cos t$; 9.

## Predict

You throw a ball straight up. It slows down, stops for an instant at the top and falls back. Write down your answer to this question before you read on. At the top, where the velocity of the ball is zero, is the acceleration of the ball zero, up or down? @sec:acceleration answers the question, and @sec:free-fall measures the answer.

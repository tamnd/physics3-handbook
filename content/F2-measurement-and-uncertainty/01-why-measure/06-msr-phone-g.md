---
title: How well can a phone measure g?
---

This book asks one question from the first chapter to the last: how well can a phone measure the acceleration of free fall $g$? Each chapter adds one piece of the method to the answer, and the last chapter writes the full result and compares it with a model of the gravity of the Earth.

The measurand comes first (@sec:msr-measurement). The value of $g$ is not the same everywhere. It is about 9.780 m/s² at the equator and 9.832 m/s² at the poles, because the Earth spins and is flattened. It falls by about 3 parts in $10^7$ for each metre of height. A result "$g = 9.81$ m/s²" is incomplete without a place. So the measurand of this book is the local acceleration of free fall at the place where you do the experiment, on the day you do it. Within a room it changes by far less than any phone can see.

## Two routes

A phone can measure $g$ in two ways with no other instrument than a thread, a tape measure and a support (@fig:msr-two-routes).

The first route is a pendulum. Hang the phone on a thread and let it swing. For small swings of a point mass on a light thread with no drag, the period is
$$ T = 2\pi\sqrt{L/g} , $$ {#eq:msr-pendulum}
where $L$ is the length from the pivot to the centre of mass. So $g = 4\pi^2 L/T^2$. The phone times its own swings with its gyroscope, and a tape measures $L$. The conditions of @eq:msr-pendulum are never met exactly: the swing has a finite amplitude, the phone is not a point, the thread stretches, and the air drags. Each broken condition is a systematic effect that Chapter 12 corrects.

The second route is a free fall. A ball dropped from rest through a height $H$ takes the time $t$ with $H = \tfrac12 g t^2$, if the air drag is negligible, so $g = 2H/t^2$. The phone hears the click of the release and the bang of the landing and times the gap between them with its microphone.

::: figure fig:msr-two-routes {fig=f2-01-two-routes width=1}
Two routes from a phone to $g$. (a) A pendulum: the phone hangs on a thread of length $L$ from the pivot to its centre of mass and swings with the period $T$; then $g = 4\pi^2 L/T^2$. (b) A free fall: a ball falls from rest through the height $H$ in the time $t$, which the phone times from the click of the release to the bang of the landing; then $g = 2H/t^2$.
:::

::: example ex:msr-pendulum-sensitivity (How much does a small timing error matter?)
A phone pendulum has $L = \qty{0.800}{m}$. Find its period. Then suppose the measured period is 0.010 s too long, and find the value of $g$ that it gives.

*Estimate.* $L/g$ is about 0.08 s², whose square root is about 0.28 s, so $T$ is about 1.8 s. An error of 0.01 s in 1.8 s is about half a percent, and $g$ goes as $1/T^2$, so the error in $g$ is about twice as large.

*The period.* With $g = \const{g}$, @eq:msr-pendulum gives
$$ T = 2\pi\sqrt{L/g} = \qty{1.794}{s} . $$

<!-- phb:allow N004 a period 0.010 s longer than the computed one, on purpose -->
*A period that is too long.* Take $T = \qty{1.804}{s}$. Then
$$ 4\pi^2 L/T^2 = \qty{9.705}{m/s^2} , $$
which is 0.11 m/s² below the value of $g$ that gave the period, or 1.1 percent.

*Check.* The relative error in $g$, 1.1 percent, is twice the relative error in $T$, 0.56 percent, as the estimate guessed. A timing error of 0.01 s is small for a hand on a stopwatch, which is off by 0.1 s or more. So a pendulum timed by hand gives $g$ only to a few percent. The phone times better than a hand, and timing many swings at once divides the error of the start and the stop by the number of swings (Chapter 3).
:::

## The plan of the book

The example shows the pattern of the whole problem: every input carries an uncertainty, and the formula passes each one on to $g$ with its own weight. Chapter 2 gives the uncertainty of reading the tape and of the clock of the phone. Chapter 3 times many swings and finds the uncertainty of the mean period. Chapter 5 puts all the inputs in a budget and finds the one that dominates; Chapter 6 finds how strongly each input moves $g$. Chapter 7 deals with two lengths read with one tape, whose errors are shared. Chapter 8 combines the pendulum with the free fall, Chapter 9 fits $T^2$ against $L$ for several lengths, and Chapter 11 checks the method with a Monte Carlo simulation. Chapter 12 adds the corrections for the amplitude and for the centre of mass. Chapter 13 reports the result with an expanded uncertainty and compares it with the gravity that a standard model of the Earth, WGS 84, gives at your latitude and height.

The target is a relative standard uncertainty near 1 part in 1000, about 0.01 m/s². That is good enough to see the difference between the equator and the poles, 0.05 m/s², and to test the model of the Earth at your place. The difference between your place and a city 1000 km to the north or south is near the limit.

::: check chk:msr-phone-g
1. Why is "$g = 9.81$ m/s²" an incomplete measurand for this book? Name two things that the full measurand must fix.
2. A ball falls 1.50 m from rest in 0.553 s. Find $g$ from $H = \tfrac12 g t^2$. Which condition of the formula might fail for a ping-pong ball?
3. In @ex:msr-pendulum-sensitivity, the length was off by 1 cm instead of the period. By how many percent would $g$ change?
:::

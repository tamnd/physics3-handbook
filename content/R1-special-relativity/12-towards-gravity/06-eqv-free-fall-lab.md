---
title: "Lab: a phone in free fall"
---

By the equivalence principle, a frame that falls freely is inertial, and a room on the ground is a rocket with the proper acceleration $g$ (@sec:eqv-principle). A phone carries an accelerometer, which reads the proper acceleration (M1, @sec:accelerometer). In this lab you let a phone fall onto a cushion and watch its reading. At rest it reads $g$, and while it falls it reads nearly zero. M1 found $g$ from the sound of a fall (M1, @lab:free-fall-g). Here the phone times its own fall, and the time of each fall gives $g$.

## What the phone reads

The free app phyphox reads the sensors of a phone [@staacks2018]. Its experiment "Acceleration with g" gives the raw readings of the accelerometer, along three axes and as the absolute value [@phyphox-acceleration-g]. Inside the sensor, a tiny mass hangs on a spring, and the sensor measures how hard the case must push on it. So the reading is the push of everything but gravity on the phone, for each kilogram. That is the proper acceleration of @sec:eqv-acceleration. Use the absolute value, so that a small tilt of the phone does not matter. A phone that turns as it falls also reads $\omega^2 r$, where $r$ is the distance of the sensor from the centre of the phone. At one turn a second and \qty{5}{cm} that is \qty{2.0}{m/s^2}, more than the air gives. So let the phone go level, and repeat a drop in which you see it turn.

While the phone falls, gravity pulls the case and the tiny mass alike, and only the air pushes. The air pushes with the force $\tfrac{1}{2}\rho C_\mathrm{d} A v^2$, where $\rho = \qty{1.2}{kg/m^3}$ is the density of the air, $A$ the area of the phone and $C_\mathrm{d}$ about 1 for a flat plate. Take a phone of the mass $m = \qty{0.18}{kg}$, \qty{15}{cm} long and \qty{7.5}{cm} wide, that falls flat. Its reading is $kv^2$, with $k = \rho C_\mathrm{d} A/(2m) = \qty{0.0375}{m^{-1}}$. At the end of a fall of \qty{1}{m}, $v^2 = 2gh = \qty{19.6}{m^2/s^2}$. So the reading there is \qty{0.74}{m/s^2}, less than a tenth of $g$.

::: lab lab:eqv-fall (A phone in free fall) {kind=home kit=phone}
*Goal.* Watch the reading of a phone that falls freely, and find $g$ from the time of the fall.

*Kit.* A phone with phyphox, in its case. A thick cushion or a pillow, a tape measure and some sticky tape.

*Steps.*

1. Before you start, write down a prediction. What does the phone read while it falls? What does it read while it moves up after a gentle toss?
2. Put the cushion on the floor, away from furniture. Beside it, mark the heights \qty{0.50}{m}, \qty{0.75}{m} and \qty{1.00}{m} above the top of the cushion with tape, on a wall or the leg of a table.
3. In phyphox, open "Acceleration with g" and show the absolute value.
4. Hold the phone flat by its edges, with its lowest side at the mark of \qty{0.50}{m}, above the middle of the cushion. Start the recording. Hold the phone still for two seconds, then open your fingers without a push.
5. Stop the recording when the phone has come to rest. Make three drops from each mark.
6. Export the data as a table and open it in a spreadsheet. The times of the rows give the number of readings each second.
7. For each drop, find the first reading below $g/2$, \qty{4.9}{m/s^2}, and the next reading above it. The time between them is the fall time $T$.
8. Hold the phone flat over the cushion and start a recording. Toss it gently up by about \qty{20}{cm} and catch it. Look at the readings on the way up and on the way down.

::: safety
Drop the phone from at most \qty{1}{m}, onto a thick cushion, with the phone in its case. Toss it only a little, over the cushion, and catch it with both hands. Keep the floor round the cushion clear, and never stand on a chair or a table to drop it.
:::
:::

## The analysis

Before the drop the reading sits at $g$. It falls to nearly zero as soon as your fingers open, and rises slowly through the fall, as the air pushes harder on the faster phone. The landing gives a tall spike. Many phones read only up to $8g$ or $16g$, so the top of the spike is cut flat. Only the times count here, so the cut does no harm. A short bounce on the cushion reads nearly zero again (@fig:eqv-lab-record).

Each drop gives $g = 2h/T^2$. Take the rate of your phone from the table of step 6. At 200 readings a second the readings are \qty{5}{ms} apart, so each crossing of $g/2$ can be late by up to \qty{5}{ms}. For a fall from \qty{0.50}{m}, which lasts \qty{0.32}{s}, that is up to 1.6 per cent of $T$, and twice that in $g$. Many phones give about 100 readings a second, and then the error of one crossing doubles, to 3 per cent of $T$ at \qty{0.50}{m}. Take the mean of the nine values. Its uncertainty is $s/\sqrt{9}$, where $s$ is their standard deviation. A plot of $h$ against $T^2$ is a line through the origin with the slope $g/2$.

The air makes each fall last a little longer than $\sqrt{2h/g}$. For \qty{1.00}{m} the fall lasts \qty{0.454}{s} instead of \qty{0.452}{s}, so $2h/T^2$ gives \qty{9.69}{m/s^2}, 1.2 per cent low. A phone that falls on its edge meets less air.

::: figure fig:eqv-lab-record {fig=r1-12-lab-record width=1}
Simulated readings, not a measurement. The model phone of \qty{0.18}{kg} falls flat, and the air pushes it as in the text. The hand lets go over \qty{20}{ms}, and each height has a random error of \qty{1}{cm}. The cushion is a spring with damping. The sensor reads 200 times a second, up to $16g$, with a random error of \qty{0.03}{m/s^2}. (a) One drop from \qty{1.00}{m}. The reading sits at $g$, falls to nearly zero when the hand opens, and rises to about \qty{0.7}{m/s^2} by the end of the fall. The landing goes off the graph, and a short bounce reads nearly zero. The fall time between the two crossings of $g/2$ is \qty{0.455}{s}. (b) The height $h$ against $T^2$ for three drops from each mark. The line $h = \tfrac{1}{2}gT^2$ uses the mean of $2h/T^2$, \qty{9.76}{m/s^2}.
:::

## What the lab tests

In the simulated readings the nine drops give $g = \qty{9.76}{m/s^2}$, with the uncertainty \qty{0.06}{m/s^2}. The air makes the mean low by about 1 per cent, which is within twice the uncertainty. Your drops will scatter more, since a hand does not let go in the same way each time.

The readings test the equivalence principle in its simplest form. The phone at rest on the cushion reads $g$, as a phone on the floor of a rocket would. While it falls it reads nearly zero, so a freely falling phone is an inertial frame, to within the push of the air. The toss shows that free fall includes the way up. A toss of \qty{20}{cm} lasts \qty{0.40}{s}, and its reading stays below \qty{0.15}{m/s^2}, up and down alike. The effects of relativity are far too small here. Over \qty{1}{m} the rates of clocks differ by $gh/c^2 = 1.1 \times 10^{-16}$, and a ray across \qty{1}{m} drops by \qty{5.5e-17}{m}, far less than the size of a proton.

::: check chk:eqv-fall-lab
1. A phone falls \qty{0.60}{m}. How long does the fall last, and about how many readings at 200 a second lie below $g/2$?
2. What does the phone read at the top of a toss, where it stops for a moment?
3. A drop from \qty{1.00}{m} gives $T = \qty{0.445}{s}$. What value of $g$ does it give?
4. Why does the reading rise slowly during a fall?
:::

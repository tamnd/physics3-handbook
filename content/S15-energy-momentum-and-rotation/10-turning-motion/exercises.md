---
title: Problems
---

Give each answer with its unit and the number of significant figures that the data allow. For each turn, name the axis and the side you look from. Take a counterclockwise turn as positive unless the problem says otherwise. Use angles in radians in $s = r\theta$, $v = \omega r$ and $a_t = \alpha r$.

## Angles in radians

::: exercise exr:rot-both-ways (Degrees, radians and a string) {level=1 kind=computation}
(a) Change \qty{30}{°} and \qty{270}{°} to radians, as multiples of $\pi$ and as decimals. (b) Change \qty{0.25}{rad} and \qty{5.0}{rad} to degrees. (c) A pupil cuts pieces of string as long as the radius of a circle and lays them end to end along the circle. Find how many whole pieces fit, and the angle that is left over, in radians and in degrees. (d) Say why the answer to (c) is the same for a coin and for a bicycle wheel.
:::

::: exercise exr:rot-measuring-wheel (A measuring wheel) {level=2 kind=context}
A builder pushes a measuring wheel along the floor of a hall, @fig:rot-exr-measuring-wheel. The wheel has a radius of \qty{0.159}{m} and rolls to the right without slipping. Look at it from the side shown in the figure, and take a counterclockwise turn as positive. (a) Find the distance that the wheel rolls in one turn. (b) The hall is \qty{12.0}{m} long. Find the angular displacement of the wheel over its length, with its sign, in radians and in turns. (c) After years of use, the tyre wears down to a radius of \qty{0.155}{m}. The counter still adds the distance of (a) for each turn. Find its reading over a true distance of \qty{50.0}{m}, and say by how much it is wrong.
:::

::: figure fig:rot-exr-measuring-wheel {fig=s15-10-exr-measuring-wheel width=0.8}
The measuring wheel of @exr:rot-measuring-wheel, seen from the side. It rolls to the right along the floor, and the counter on the handle counts its turns.
:::

## Angular velocity

::: exercise exr:rot-drum (The drum of a washing machine) {level=1 kind=computation}
The drum of a washing machine has a radius of \qty{0.250}{m}. In the spin cycle it turns at 1400 rpm, clockwise seen from the front. Take a counterclockwise turn seen from the front as positive. (a) Find the frequency, the period and the angular velocity of the drum, with its sign. (b) Find the speed of the wall of the drum in m/s and in km/h. (c) In a gentle wash, the drum turns at 50 rpm. Find the speed of the wall, and compare it with the speed in (b).
:::

::: exercise exr:rot-earth-orbit (The Earth on its orbit) {level=2 kind=estimation}
The Earth goes round the Sun once in 365.25 days, on a near circle of radius \qty{1.50e11}{m}. Seen from above the north pole, it goes round counterclockwise. Treat the line from the Sun to the Earth as a spoke that turns about the Sun. (a) Find the angular velocity of this line. (b) Find the speed of the Earth on its orbit, in km/s. (c) Compare this speed with the speed of the ground at the equator, \qty{465}{m/s}, from @ex:rot-equator. (d) Find the angle through which the line turns in one day, in radians and in degrees. The Earth spins in the same sense, at the angular velocity of @ex:rot-equator. Find the time it takes to spin through this extra angle, and say what the answer explains.
:::

## Angular acceleration

::: exercise exr:rot-potter (A potter's wheel starts) {level=2 kind=computation}
A potter switches on a wheel at rest. It speeds up steadily to 90 rpm in \qty{4.0}{s}, counterclockwise seen from above. The round head of the wheel has a radius of \qty{0.15}{m}. (a) Find the final angular velocity of the wheel and its angular acceleration. (b) Find the angle that the wheel turns in the \qty{4.0}{s}, in radians and in turns. (c) Find the speed of the rim at the end, and its tangential acceleration. Check the tangential acceleration in a second way.
:::

::: exercise exr:rot-centrifuge (A centrifuge that stops) {level=3 kind=context}
A lab centrifuge is switched off and slows steadily to rest in \qty{10.0}{s}. A counter shows that its rotor turns 500 times as it stops. The rotor turns counterclockwise seen from above, and the bottom of a tube in it is \qty{0.080}{m} from the axis. (a) Find the angular velocity of the rotor at the start, in rad/s and in rpm. (b) Find its angular acceleration. (c) Find the speed and the tangential acceleration of the bottom of the tube at the start. (d) Find how many turns the rotor still makes after it passes 600 rpm, and how long they take.
:::

::: exercise exr:rot-spin-data (A wheel that runs down) {level=2 kind=data}
A bicycle stands upside down, and a pupil spins its front wheel by hand and lets go. A light gate counts the spokes as they pass, and a computer turns the counts into the angular velocity of the wheel. The wheel turns counterclockwise seen from the right of the bicycle. At $t = 0$, 2.0, 4.0, 6.0, 8.0 and \qty{10.0}{s} the readings are 12.1, 11.0, 10.2, 9.3, 8.3 and \qty{7.5}{rad/s}, @fig:rot-exr-spin-data. These readings are simulated: a computer made them to show what such a run gives. (a) Say whether the angular acceleration stays about constant, and why. (b) Draw the best straight line through the points, and find the angular acceleration from its slope. (c) Assume that the angular acceleration stays the same. Predict when the wheel stops, and how many turns it makes from $t = 0$. (d) Give one reason why the wheel may stop at a different time.
:::

::: figure fig:rot-exr-spin-data {fig=s15-10-exr-spin-data width=0.8}
The simulated readings of @exr:rot-spin-data: the angular velocity of a bicycle wheel that runs down, every \qty{2.0}{s}.
:::

::: exercise exr:rot-half-stop (The two halves of a stop) {level=3 kind=derivation}
A wheel slows steadily from the angular velocity $\omega_0$ to rest in the time $t$. (a) Show that in the first half of the time, the wheel turns three times as far as in the second half. (b) Check this result with the areas under the graph of $\omega$ against time, and with the fan of @ex:rot-fan. (c) Show that the last quarter of the time holds only 1/16 of the whole angle. (d) A driver brakes a car steadily to rest. Say what (a) tells about the distances in the two halves of the braking time.
:::

## The lab

::: exercise exr:rot-chair-data (An office chair runs down) {level=2 kind=data}
A student tapes a phone face up at the centre of the seat of an empty office chair. The student pushes the seat by hand, counterclockwise seen from above, and lets go at $t = 0$. The table gives $\omega_z$ once a second, with the offset taken away. The readings are simulated: a computer made them to show what such a run gives.

| $t$ (s) | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 |
| --- | --- | --- | --- | --- | --- | --- |
| $\omega_z$ (rad/s) | 3.01 | 2.46 | 2.05 | 1.51 | 1.03 | 0.51 |

(a) Find $\alpha$ from the first and the last readings, and say what its sign means. (b) Find when the chair stops, if $\alpha$ stays constant. (c) Find the number of turns from the let-go to the stop. (d) Say what in the readings shows that $\alpha$ stays nearly constant.
:::

::: exercise exr:rot-phone-grip (Why tape the phone?) {level=2 kind=estimation}
A student wants to lay a phone on the platter of a record player without tape. The coefficient of static friction on the mat is $\mu_s = 0.30$, for the phone and for a coin alike. A body at the distance $d$ from the axis needs an acceleration toward the centre of $\omega^2 d$ to stay on its circle. S17 shows why. Friction can give at most $\mu_s \const{g}$. (a) At 45 rpm, does a coin on the mat at $d = \qty{0.14}{m}$ slide? (b) Find the largest $d$ at which the coin stays at 45 rpm. (c) Find this distance at $33\frac13$ rpm, and compare it with \qty{0.15}{m}, the edge of a record. (d) The phone is too big to lie near the rim. The spindle keeps its middle about \qty{6}{cm} from the axis. Find the acceleration it needs there at 45 rpm, and say why you tape it all the same.
:::

::: exercise exr:rot-slow-record (A slow record player) {level=2 kind=computation}
A record player is set to 45 rpm, and it turns clockwise seen from above. A phone face up at its centre reads a mean of \qty{-4.60}{rad/s}. (a) Find the true rate in rpm. (b) Find by what per cent the player runs slow. (c) Find the time of 20 turns at this rate and at 45 rpm. A late start and an early stop can make the interval of the stopwatch wrong by about \qty{0.2}{s}. Can the stopwatch show the difference?
:::

::: exercise exr:rot-offset (An offset left in) {level=3 kind=derivation}
A student does the lab of @sec:rot-gyroscope-lab with a phone whose offset is \qty{0.05}{rad/s}, and forgets to take it away. Use the line of the section, with $\omega_0 = \qty{4.20}{rad/s}$ and $\alpha = \qty{-0.200}{rad/s^2}$. (a) Show that the slope of the line, and so $\alpha$, does not change. (b) Show that the line now reaches zero later, by the offset divided by the size of $\alpha$. Find the new stop time. (c) Find the angle from the area under the new line, in turns, and compare it with the 7.02 turns of the section. (d) Say what the raw readings show after the true stop.
:::

## Misconceptions

::: exercise exr:rot-mis-speeds (Two cups on a lazy Susan) {level=1 kind=context}
Two cups stand on a lazy Susan that turns at \qty{3.0}{rad/s}. One cup is \qty{0.10}{m} from the axis, and the other is \qty{0.20}{m} from it. A friend says that the cups move at the same speed, because they go round together. (a) Find the angular velocity of each cup. (b) Find the speed of each cup. (c) Find the time for one turn, and the distance that each cup moves in it. Say what is true in your friend's idea.
:::

::: exercise exr:rot-mis-radian (A big radian?) {level=2 kind=context}
A friend thinks that a radian on a big circle is bigger than a radian on a small one. (a) An arc of \qty{1.5}{m} lies on a hoop of radius \qty{1.0}{m}. An arc of \qty{1.5}{km} lies on a circle of radius \qty{1.0}{km}. Find each angle in radians and in degrees. (b) Write the arc and the radius of the hoop in kilometres, and find its angle again. (c) A wheel of radius \qty{0.35}{m} turns through \qty{10}{rad}. Find the arc of a point on its rim, in metres and in centimetres. Say why the unit rad does not appear in the arc.
:::

---
title: "Lab: a phone on a turntable"
---

A phone holds a gyroscope, a sensor that measures how fast the phone turns. Tape a phone flat on a turntable, give the turntable a push, and let it slow down by itself. The phone then records $\omega$ many times each second. The slope of $\omega$ against time gives $\alpha$, as in @sec:rot-angular-acceleration. A stopwatch and a count of turns check the phone.

## The phone as a gyroscope

The free app phyphox reads the sensors of a phone [@staacks2018]. Its experiment "Gyroscope (Rotation Rate)" gives the raw readings of the gyroscope, in rad/s, about the three axes of the phone [@phyphox-gyroscope]. The $x$ axis points to the right of the screen and the $y$ axis up its long side. The $z$ axis points out of the screen [@phyphox-sensors]. Lay the phone face up on a turntable. Its $z$ axis then points straight up, along the axis of the turntable. So the reading $\omega_z$ is the angular velocity of the turntable, with its sign.

On Android phones, $\omega_z$ is positive for a counterclockwise turn seen from above the screen [@android-motion-sensors]. This is the sign rule of @sec:rot-angle, seen from above. The handbook found no source for other phones, so check the sign once by turning the phone slowly by hand.

A typical gyroscope reads up to \qty{2000}{°/s}, about \qty{35}{rad/s}, and some phones read only up to \qty{1000}{°/s}, about \qty{17}{rad/s}. A push by hand gives 1 to \qty{6}{rad/s}. Records turn at $33\frac13$ rpm and 45 rpm, which are \qty{3.49}{rad/s} and \qty{4.71}{rad/s}. These rates lie well inside the range of any phone. The app shows how often the phone reads its sensor, typically between about 100 and 500 times a second. So a slow-down of 10 to \qty{30}{s} gives thousands of readings.

A gyroscope at rest does not read exactly zero. Its readings scatter, and they drift slowly about a small offset [@android-motion-sensors]. So record \qty{5}{s} at rest before each run, and take the mean of these readings away from all the others.

The bearing of a lazy Susan rubs with nearly the same friction at every speed. So $\alpha$ stays nearly constant, and @eq:rot-omega-t predicts a straight line of $\omega$ against time. At a high speed, the drag of the air adds to the friction. The graph then falls more steeply at the start, and it bends.

The phone must not slide. A phone \qty{0.10}{m} from the axis at \qty{4.71}{rad/s} needs an acceleration of \qty{2.2}{m/s^2} toward the centre to stay on its circle. S17 explains why. Friction can give it only $\mu_s \const{g}$, about 2.9 to \qty{3.9}{m/s^2} for $\mu_s$ from 0.3 to 0.4. This margin is too small, so tape the phone at the centre.

## The lab

::: lab lab:rot-gyroscope (A phone on a turntable) {kind=home kit=phone}
*Goal.* Measure the angular velocity of a turntable while it slows down by itself, and find $\alpha$ from the slope of $\omega$ against time.

*Kit.* A lazy Susan, the turntable of a kitchen table, or an office chair that swivels. A phone with phyphox, and masking tape. A stopwatch, on a second phone or a watch. A short strip of tape as a mark. A record player at $33\frac13$ or 45 rpm, if you have one, as a check.

*Set-up.* Set up the lab as in @fig:rot-lab-setup. Put the lazy Susan on a table, away from its edge. Tape the phone flat at the centre, with its screen up. Stick the tape mark on the rim. With a chair, tape the phone at the centre of the seat.

::: figure fig:rot-lab-setup {fig=s15-10-lab-setup width=0.9}
The set-up of the lab (not to scale). (a) The side view: the phone lies face up at the centre of the lazy Susan. Its $z$ axis points up along the axis of the turn. (b) The view from above, with the $x$ and $y$ axes of the phone and its $z$ axis out of the page. Look at the curved arrow: this sense of turn gives a positive $\omega_z$.
:::

*Steps.*

1. Write down your prediction. Does $\omega$ fall along a straight line or along a curve as the turntable slows?
2. In phyphox, open "Gyroscope (Rotation Rate)". Start it, and turn the turntable slowly counterclockwise by hand, seen from above. Check that $\omega_z$ is positive. If it is negative, change the sign of all your readings.
3. Start a new recording with the turntable at rest, and wait \qty{5}{s}.
4. Push the rim counterclockwise to about one turn in \qty{1.5}{s}, near \qty{4}{rad/s}, and let go. Start the stopwatch as you let go.
5. Count the turns of the tape mark until the turntable stops. Stop the stopwatch at the stop, and then stop the recording.
6. Do steps 3 to 5 three times.
7. Find the mean of the readings in the first \qty{5}{s}, the offset, and take it away from every reading.
8. Plot $\omega_z$ against $t$, from the moment you let go to just before the stop. Fit a straight line. Its slope is $\alpha$, and its value at the let-go is $\omega_0$.
9. Find the stop time from the line, and the angle $\frac{1}{2}\omega_0 t$ from @eq:rot-theta-mean. Divide the angle by $2\pi$, and compare it with your count of turns.
10. For the check, tape the phone at the centre of the platter of the record player, with no record on it. Run the player, and time 20 turns of a tape mark on the rim. Compare $2\pi \times 20$ divided by the time with the mean of $\omega_z$.

::: safety
Nobody sits on a chair that spins for this lab. Push the chair by a hand on its seat, and keep your fingers clear of its base. A lazy Susan stays on a table, away from the edge. A record player runs on mains power. Keep its tone arm and stylus away from the phone, and let it turn only at its own speed. Tape the phone well, and throw nothing.
:::
:::

A record player turns clockwise seen from above, so a phone face up on it reads about \qty{-3.49}{rad/s} at $33\frac13$ rpm, as in @ex:rot-record. At this rate, 20 turns take \qty{36.0}{s}, so $\omega = 2\pi \times 20/\qty{36.0}{s} = \qty{3.49}{rad/s}$. A phone of about \qty{0.2}{kg} adds friction at the bearing, and chapter 11 shows that a load can change a turn in other ways. So time the 20 turns with the phone on the platter.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. Its lazy Susan turns at \qty{4.20}{rad/s} as the hand lets go, and it slows with the constant angular acceleration \qty{-0.200}{rad/s^2}. Each reading has a random scatter of about \qty{0.03}{rad/s}. The model phone reads \qty{0.012}{rad/s} at rest, and this offset is taken away. Your own readings will differ.

| $t$ (s) | 0.0 | 2.0 | 4.0 | 6.0 | 8.0 | 10.0 | 12.0 | 14.0 | 16.0 | 18.0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\omega_z$ (rad/s) | 4.17 | 3.85 | 3.39 | 2.95 | 2.61 | 2.21 | 1.82 | 1.42 | 1.01 | 0.57 |

: The simulated readings of the phone, one in every \qty{2.0}{s} from the let-go, with the offset taken away. {#tbl:rot-lab-readings}

A straight line fits all ten readings within \qty{0.06}{rad/s}, @fig:rot-lab-plot. Its slope is $\alpha = \qty{-0.200}{rad/s^2}$, and it starts at $\omega_0 = \qty{4.20}{rad/s}$. The two end readings give the same slope, $(\qty{0.57}{rad/s} - \qty{4.17}{rad/s})/\qty{18.0}{s} = \qty{-0.200}{rad/s^2}$. The line reaches zero at $t = \qty{4.20}{rad/s}/\qty{0.200}{rad/s^2} = \qty{21.0}{s}$. By @eq:rot-theta-mean, the turntable turns through $\frac{1}{2} \times \qty{4.20}{rad/s} \times \qty{21.0}{s} = \qty{44.1}{rad}$, which is 7.02 turns. The simulated student counted 7 turns of the tape mark.

::: figure fig:rot-lab-plot {fig=s15-10-lab-plot width=0.9}
The simulated readings of @tbl:rot-lab-readings, with the straight line that fits them. The line reaches zero at \qty{21.0}{s}. Look at the slope of the line: it is $\alpha = \qty{-0.200}{rad/s^2}$.
:::

In the simulated check, the phone on the record player reads a mean of \qty{-3.47}{rad/s} at $33\frac13$ rpm. The 20 turns take \qty{36.2}{s}, so $\omega = 2\pi \times 20/\qty{36.2}{s} = \qty{3.47}{rad/s}$. The phone and the stopwatch agree.

## What the lab shows

The readings fall on a straight line, so $\alpha$ stayed constant while the turntable slowed. This agrees with a friction that is nearly the same at every speed. The slope is negative while $\omega$ is positive, so the turn slows, as @sec:rot-angular-acceleration says. The area under the line gives the angle, and it agrees with the count of turns.

The two methods differ in what they give. The phone gives $\omega$ at each moment, while the stopwatch gives only the mean over many turns. In the check, both give \qty{3.47}{rad/s}, about 0.6 per cent below \qty{3.49}{rad/s}. A start and a stop that are each about \qty{0.1}{s} late also make 0.6 per cent in \qty{36.2}{s}. So the stopwatch alone cannot tell whether the player runs slow, but the phone shows it at once.

The offset of \qty{0.012}{rad/s} matters little here. It moves the stop by only \qty{0.012}{rad/s} divided by \qty{0.200}{rad/s^2}, or \qty{0.06}{s}. A slow turn or a larger offset would make it matter more.

::: check chk:rot-gyroscope-lab
1. A record player turns at 45 rpm, clockwise seen from above. What does a phone face up at its centre read for $\omega_z$?
2. A tape mark on a turntable makes 20 turns in \qty{27.0}{s}. Find the angular velocity.
3. Why do you tape the phone at the centre of the turntable, and not near its edge?
4. A lazy Susan slows steadily from \qty{3.6}{rad/s} to rest in \qty{18}{s}. Find $\alpha$ and the number of turns.
5. A phone at rest on a table reads \qty{0.02}{rad/s}. What do you do with this number?
:::

---
title: Angular velocity
---

A record turns on its player at a steady rate. A speck of dust near the edge races round, while a speck near the label creeps along. Yet both specks go round once in the same time. Which single number tells how fast the whole disc turns?

## How fast a body turns

Draw a line on the disc from the axis to the edge, and watch it sweep through an angle as the disc turns. @sec:rot-angle measured this angle $\theta$ in radians, with @eq:rot-radian. In a time $\Delta t$ the line turns through an angular displacement $\Delta\theta$. The **angular velocity** $\omega$, the Greek letter omega, is the angular displacement divided by the time [@urone2022, Section 6.1]:
$$ \omega = \frac{\Delta\theta}{\Delta t} . $$ {#eq:rot-omega}
Its unit is the radian per second, rad/s. A radian is a ratio of two lengths, so rad/s equals 1/s, but we keep the "rad" to show that an angle turned. A door that swings through \qty{1.2}{rad} in \qty{2.0}{s} has an average angular velocity of \qty{0.60}{rad/s}.

Compare the average velocity of @sec:vel-average, a displacement along a line divided by a time. Here an angular displacement takes its place. Over a short time, @eq:rot-omega gives the angular velocity at an instant, as @sec:vel-instantaneous did for velocity.

Every line drawn on a rigid disc turns through the same angle in the same time. So the whole disc has one angular velocity, and that is the number we wanted. An angular velocity takes the sign of its angular displacement, with the rule of @sec:rot-angle. Seen from a stated side, a counterclockwise turn is positive and a clockwise turn is negative. The size of $\omega$, with no sign, is the angular speed.

## Turns per minute, period and frequency

Motors, drills and record players give their rate in **revolutions per minute**, rpm: the number of whole turns in one minute. One turn is $2\pi$ rad, @eq:rot-turn. The time for one turn is the period $T$. The number of turns in each second is the frequency $f = 1/T$, in hertz. One turn in the time $T$ gives
$$ \omega = \frac{2\pi}{T} = 2\pi f . $$ {#eq:rot-period}
To change rpm into rad/s, divide by 60 to get the frequency in hertz, then multiply by $2\pi$.

The hands of a clock turn slowly enough to watch, @fig:rot-clock. The minute hand goes round once in an hour, so $T = \qty{3600}{s}$ and its angular speed is $2\pi/\qty{3600}{s} = \qty{1.745e-3}{rad/s}$. The hour hand takes 12 hours, $T = \qty{43200}{s}$, so its angular speed is \qty{1.454e-4}{rad/s}, 12 times less. Seen from the front, both hands turn clockwise, so both angular velocities are negative. The tip of a minute hand \qty{0.15}{m} long creeps along at only \qty{0.26}{mm/s}.

::: figure fig:rot-clock {fig=s15-10-clock width=0.5}
A clock from 12:00 to 12:15. In the same time the minute hand turns through $\pi/2$ rad and the hour hand through $\pi/24$ rad. Compare the two arcs.
:::

## The speed of a point

Go back to the disc, which turns through an angle $\Delta\theta$ in a time $\Delta t$. A point at a distance $r$ from the axis moves along an arc of length $s = r\,\Delta\theta$, by @eq:rot-arc. Its speed is the arc divided by the time, $r\,\Delta\theta/\Delta t$, so
$$ v = \omega r , $$ {#eq:rot-speed}
with $\omega$ here the angular speed, in rad/s, and $v$ in m/s. A point twice as far from the axis moves twice as fast. Each point moves along the tangent to its circle, at right angles to the radius, @fig:rot-disc. Its velocity keeps its size on a steady disc, but its direction changes all the time. So the point still accelerates, toward the centre, and S17 treats that acceleration. This answers the question of @fig:rot-predict: points A and B share one angular velocity, but B on the rim moves faster.

::: example ex:rot-record (A record on its player)
A record of radius \qty{12}{cm} turns at $33\frac13$ rpm, clockwise seen from above. Find its angular velocity and the speed of a point on its edge.

Inputs: $33\frac13$ turns in \qty{60}{s}; $r = \qty{0.12}{m}$.

Estimate: about half a turn in each second, or about \qty{3}{rad/s}. The edge then moves at about $3 \times 0.12$, near \qty{0.4}{m/s}.

*The angular velocity.* The frequency is $f = 33\frac13/\qty{60}{s} = \qty{0.556}{Hz}$, so by @eq:rot-period
$$ \omega = 2\pi f = 2\pi \times \qty{0.556}{Hz} = \qty{3.49}{rad/s} . $$
The turn is clockwise seen from above, so $\omega = -\qty{3.49}{rad/s}$.

*The speed at the edge.* By @eq:rot-speed, with the angular speed,
$$ v = \omega r = \qty{3.49}{rad/s} \times \qty{0.12}{m} = \qty{0.419}{m/s} , $$
or \qty{0.42}{m/s} to two figures.

Units: $\mathrm{rad/s} \times \mathrm{m} = \mathrm{m/s}$, because the radian is a ratio.

Check: at the axis, $r = 0$ and the point does not move. Halfway out, at \qty{0.06}{m}, the speed is half, \qty{0.21}{m/s}. The edge, $2\pi \times \qty{0.12}{m} = \qty{0.754}{m}$ long, goes by once in $T = 1/f = \qty{1.80}{s}$, and $\qty{0.754}{m}/\qty{1.80}{s} = \qty{0.419}{m/s}$.
:::

::: figure fig:rot-disc {fig=s15-10-disc width=0.6 interactive=rot-disc}
The record of @ex:rot-record seen from above, turning clockwise at 3.49 rad/s. Points 4, 8 and 12 cm from the axis move along their tangents at 0.14, 0.28 and 0.42 m/s. Look at how the arrows grow with the distance from the axis.
:::

In the moving version of @fig:rot-disc, you can change the rate of the disc and move the points, and watch each speed follow @eq:rot-speed.

The same rule answers the question of the opening. At 1200 rpm, the wall of a washing machine drum, about \qty{0.25}{m} from the axis, moves at $\qty{125.7}{rad/s} \times \qty{0.25}{m} \approx \qty{31}{m/s}$. A drill bit at 1500 rpm turns faster, but the edge of a bit \qty{3}{mm} in radius moves at only $\qty{157}{rad/s} \times \qty{0.003}{m} \approx \qty{0.47}{m/s}$.

## The turning Earth

The Earth turns about its axis once in a day. Which day, though? A day of 24 hours is the time from noon to noon, a turn measured against the Sun. In that time the Earth also moves along its orbit, so it must turn a little more than once to face the Sun again. A turn measured against the stars takes \qty{86164}{s}, about \qty{4}{min} less. @ex:inr-earth-spin used this time for the speed at the equator. Here the angular velocity gives that speed in one step, and the speed at other latitudes too.

::: example ex:rot-equator (The ground at the equator and at 60°)
Find the angular speed of the Earth, and the speed of the ground at the equator and at latitude \qty{60}{°}.

Inputs: $T = \qty{86164}{s}$; $R_E = \const{R_E}$; latitude \qty{60}{°}.

Estimate: the equator, about \qty{4.0e7}{m} long, goes round once in about \qty{9e4}{s}. That gives a speed of about \qty{450}{m/s}.

*The angular speed.* By @eq:rot-period,
$$ \omega = \frac{2\pi}{T} = \frac{2\pi}{\qty{86164}{s}} = \qty{7.292e-5}{rad/s} . $$
The nominal value of the IERS is \qty{7.292115e-5}{rad/s} [@petit2010, Table 1.1], the same to four figures.

*At the equator.* A point on the equator goes round a circle of radius $R_E$. By @eq:rot-speed,
$$ v = \omega R_E = \qty{7.292e-5}{rad/s} \times \qty{6.378e6}{m} = \qty{465}{m/s} . $$

*At 60°.* Treat the Earth as a round ball. A point at latitude \qty{60}{°} goes round a smaller circle, of radius $r = R_E\cos\qty{60}{°}$, @fig:rot-earth. Set the calculator to degrees for this cosine. As in the table of @sec:fan-sine-cosine, $\cos\qty{60}{°} = 0.500$, so
$$ v = \omega R_E\cos\qty{60}{°} = \qty{7.292e-5}{rad/s} \times \qty{6.378e6}{m} \times 0.500 = \qty{233}{m/s} . $$

Units: $\mathrm{rad/s} \times \mathrm{m} = \mathrm{m/s}$; a cosine has no unit.

Check: at a pole, $\cos\qty{90}{°} = 0$, and the ground turns on the spot with no speed. At latitude \qty{30}{°}, the speed is \qty{403}{m/s}, between the two. With a day of 24 hours in place of \qty{86164}{s}, the speed at the equator would be \qty{464}{m/s}, only 0.3 percent less.
:::

::: figure fig:rot-earth {fig=s15-10-earth width=0.6}
The Earth cut through its axis. A point at latitude 30° or 60° goes round a smaller circle than a point on the equator, so it moves more slowly. Look at the radius of each circle and the speed beside it.
:::

All points of the Earth share one angular velocity, but their speeds differ, from \qty{465}{m/s} at the equator to zero at the poles. We do not feel this speed, because the ground, the air and our bodies all share it. Math 3.0 treats radians and arcs in math3:S19, Chapter 6. At university level, the angular velocity becomes a vector along the axis, as in Chapters 2 and 8 of M1.

::: check chk:rot-angular-velocity
1. A wheel turns steadily through \qty{6.0}{rad} in \qty{2.0}{s}. Find its angular velocity.
2. A drill turns at 3000 rpm. Find its frequency and its angular speed.
3. Find the angular speed of the second hand of a clock.
4. A point is \qty{0.30}{m} from the axis of a wheel that turns at \qty{4.0}{rad/s}. Find the speed of the point.
5. Two children sit on a roundabout, one \qty{1.0}{m} and one \qty{2.0}{m} from the axis. Compare their angular velocities and their speeds.
:::

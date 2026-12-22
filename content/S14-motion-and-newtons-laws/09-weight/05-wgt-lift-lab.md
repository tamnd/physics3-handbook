---
title: "Lab: a phone in a lift"
---

In @sec:wgt-lifts, @eq:wgt-lift gave the reading of a scale in a lift at each stage of a ride. This lab measures the acceleration of a real lift with a phone on its floor. From the acceleration it finds what a scale under you reads at each stage. The phone also has a barometer, which measures the pressure of the air. The air pressure falls as the phone goes up, so the phone also finds how high the lift went. You check this height against the height of the floors of the building.

Why does the pressure fall? Each square metre of the floor carries the weight of the air above it. The pressure is this force on each square metre, in pascals ($\qty{1}{Pa} = \qty{1}{N/m^2}$). Go up one metre, and a layer of air one metre thick is now below you, not above you. In a room near 20 °C, air has a density of about $\rho = \qty{1.20}{kg/m^3}$. So this layer has a mass of \qty{1.20}{kg} on each square metre, and a weight of $\rho g \times \qty{1}{m} = \qty{11.77}{N}$. The pressure falls by \qty{11.77}{Pa} for each metre up.

## The lab

::: lab lab:wgt-phone-lift (A phone on the floor of a lift) {kind=home kit=phone}
*Goal.* Record the acceleration of a lift and the air pressure while the lift rides up several floors. Find the apparent weight of a person of \qty{60}{kg} in each stage of the ride. Then find the height of the ride from the pressure, and check it against the height of the floors.

*Kit.* A phone with the free app phyphox [@staacks2018] and a barometer inside. Many phones have one: the sensor list of phyphox shows if yours does. A lift in a building with at least four floors above the ground floor. A friend who rides with you. A tape measure. A notebook and a pen.

*Set-up.* @fig:wgt-lab-setup shows the set-up. In phyphox, open the experiment "Elevator" [@phyphox-elevator]. It records the acceleration along the axis $z$ of the phone, 25 times each second, with the pull of the Earth taken away. The axis $z$ points out of the screen. The experiment also records the air pressure, as a mean over each second. Lay the phone flat on the floor of the lift, screen up, so that the axis $z$ points up. Then a positive reading is an acceleration up.

::: figure fig:wgt-lab-setup {fig=s14-09-lab-setup width=0.9}
The set-up of the lab (not to scale). (a) The lift rides up five floors; the dashed outline marks where it stops. The phone lies on the floor of the lift. (b) The phone lies flat with its screen up, so its axis $z$ points up.
:::

*Steps.*

1. Before you ride, write down your prediction. In which stages of a ride up does the phone read an acceleration up, and in which stages down? Does a scale under you read more or less than your weight in each stage?
2. Measure the height of one floor. Count the steps of the stairs from one floor to the next, and measure the height of one step. Multiply the two.
3. Go into the lift at the ground floor with your friend. Lay the phone flat on the floor, screen up, in a corner away from your feet. Start the record, and stand still for about \qty{3}{s}.
4. Press the button for a floor at least four floors up. Stand still during the ride, and do not touch the phone.
5. When the lift stops at the top, stand still for about \qty{5}{s} more, and stop the record. Ride down in the same way, and then up once more.
6. Export the data to a spreadsheet. On the graph of the acceleration, find the stages: at rest, speeding up, steady, slowing and at rest again. Find the mean of the readings in the flat part of each stage.
7. The mean at rest before the start is the offset of the sensor. Subtract it from each mean. Then use @eq:wgt-lift to find the reading of a scale under a person of \qty{60}{kg} in each stage.
8. Find the steady speed of the lift. It is the area under the hump of the speeding up (@sec:snd-changing-force). This area is about the height of the hump times its width at half its height.
9. Find the mean of the first three readings of the pressure and of the last three. Divide their difference by $\rho g = \qty{11.77}{Pa/m}$ to get the height of the ride. Compare it with the number of floors times the height of one floor.

::: safety
Ride the lift in the normal way, and always with another person. Do not jump, do not block the doors and do not press the emergency button. If the lift stops between floors, stay calm, press the alarm button and wait for help. Choose a quiet time, and let other people get in and out.
:::
:::

Write the prediction first, before any ride. In classes where students wrote predictions before they saw short experiments on force and motion, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It took a made-up ride up five floors of \qty{3.2}{m}, \qty{16.0}{m} in all. The lift speeds up smoothly to a steady speed, moves steadily, and slows smoothly to a stop. The computer added an offset of \qty{0.03}{m/s^2} and a scatter of about \qty{0.05}{m/s^2} to each reading of the acceleration. It added a scatter of about \qty{1}{Pa} to each reading of the pressure. Your own readings will differ.

@fig:wgt-lab-accel shows the 500 readings of the acceleration in \qty{20}{s}. The lift rests for \qty{3}{s}. Then the readings rise smoothly to a flat top, and fall back to near zero. For about \qty{7}{s} they stay near zero while the lift moves steadily. Then they fall to a flat bottom, and come back to near zero when the lift stops. The steps of the made-up ride of @fig:wgt-lift-ride have rounded edges here.

::: figure fig:wgt-lab-accel {fig=s14-09-lab-accel width=1}
The acceleration of the lift from the phone, on a ride up five floors (simulated readings). The thin line joins the readings. Each thick line marks the mean of the readings in one stage. Compare the means at rest with zero.
:::

The table gives the mean of each stage. The flat top and the flat bottom each hold 30 readings, and the steady part holds 166 readings. The mean at rest, \qty{0.02}{m/s^2}, is the offset of the sensor, so it is subtracted from each mean.

| stage | at rest | speeding up | steady | slowing |
| --- | --- | --- | --- | --- |
| mean reading (m/s²) | 0.02 | 0.93 | 0.03 | $-0.86$ |
| acceleration $a$ (m/s²) | 0 | 0.91 | 0.01 | $-0.88$ |
| $F_N = m(g + a)$ (N) | 588.6 | 643.2 | 589.2 | 535.8 |
| a scale in kilograms (kg) | 60.0 | 65.6 | 60.1 | 54.6 |

::: example ex:wgt-lab-trace (Read the record of the lift)
Use the flat top of @fig:wgt-lab-accel to find the reading of a scale under a person of \qty{60}{kg} while the lift speeds up. Then find the steady speed of the lift.

*Estimate.* The flat top is near \qty{0.9}{m/s^2}, about a tenth of $g$. So the scale reads about a tenth more than the weight, near \qty{650}{N}.

*The reading.* The mean of the flat top is \qty{0.93}{m/s^2}, and the offset is \qty{0.02}{m/s^2}, so $a = \qty{0.91}{m/s^2}$. By @eq:wgt-lift,
$$ F_N = m(g + a) = \qty{60}{kg} \times (\qty{9.81}{m/s^2} + \qty{0.91}{m/s^2}) = \qty{643.2}{N}. $$
A scale in kilograms shows $\qty{643.2}{N} / \const{g} = \qty{65.6}{kg}$.

*The speed.* The hump starts at \qty{3.0}{s}. It reaches half its height at about \qty{3.3}{s}, and falls back to half its height at about \qty{5.1}{s}. So its width at half its height is about \qty{1.8}{s}. The area under it is about $\qty{0.91}{m/s^2} \times \qty{1.8}{s} = \qty{1.6}{m/s}$. The lift starts at rest, so its steady speed is about \qty{1.6}{m/s}.

Check: the reading is \qty{54.6}{N} more than the weight, and $ma = \qty{60}{kg} \times \qty{0.91}{m/s^2} = \qty{54.6}{N}$. The area of the flat bottom gives the same speed, back to zero.
:::

The pressure gives the height. The second table gives the 20 readings of the pressure, each a mean over one second, at the middle of its second. Below each reading is its height above the start, $h = (p_\text{start} - p) / (\rho g)$. Here $p_\text{start} = \qty{100840}{Pa}$ is the mean of the first three readings.

| time (s) | 0.5 | 1.5 | 2.5 | 3.5 | 4.5 | 5.5 | 6.5 | 7.5 | 8.5 | 9.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $p$ (Pa) | 100840 | 100839 | 100841 | 100840 | 100832 | 100815 | 100796 | 100776 | 100758 | 100739 |
| $h$ (m) | 0.0 | 0.1 | $-0.1$ | 0.0 | 0.7 | 2.1 | 3.7 | 5.4 | 7.0 | 8.6 |

| time (s) | 10.5 | 11.5 | 12.5 | 13.5 | 14.5 | 15.5 | 16.5 | 17.5 | 18.5 | 19.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $p$ (Pa) | 100719 | 100704 | 100684 | 100665 | 100654 | 100651 | 100650 | 100652 | 100651 | 100652 |
| $h$ (m) | 10.3 | 11.6 | 13.3 | 14.9 | 15.8 | 16.1 | 16.1 | 16.0 | 16.1 | 16.0 |

The mean of the last three readings is \qty{100651.67}{Pa}. So the pressure fell by $\Delta p = \qty{188.33}{Pa}$, and the lift rose by
$$ \Delta h = \frac{\Delta p}{\rho g} = \frac{\qty{188.33}{Pa}}{\qty{11.77}{Pa/m}} = \qty{16.0}{m}. $$
Five floors of \qty{3.2}{m} give $5 \times \qty{3.2}{m} = \qty{16.0}{m}$, the same height. On the stairs, for example, 20 steps of \qty{16}{cm} make one floor of \qty{3.2}{m}. @fig:wgt-lab-height shows the heights against the time, with a dashed line at each floor.

::: figure fig:wgt-lab-height {fig=s14-09-lab-height width=0.9}
The height of the phone above its start, found from the air pressure (simulated readings). The dashed lines mark the floors. Look at the part where the dots lie on a straight line: its slope is the steady speed.
:::

In the steady part the heights lie on a straight line, and its slope is the speed. The readings at \qty{6.5}{s} and \qty{12.5}{s} both fall in the steady part. They give $(\qty{13.3}{m} - \qty{3.7}{m}) / \qty{6.0}{s} = \qty{1.6}{m/s}$, the same speed as the area under the hump.

## What the lab shows

The reading of a scale follows the acceleration, as @eq:wgt-lift says. While the lift speeds up upward, a scale under a person of \qty{60}{kg} reads \qty{643.2}{N}, more than the weight. During the steady part it reads \qty{589.2}{N}, the weight within the scatter: the speed of \qty{1.6}{m/s} does not change the reading. While the lift slows, the scale reads \qty{535.8}{N}, less than the weight. The two ways to find the speed agree, and the pressure gives the height of the floors to about \qty{0.1}{m}.

The scatter of single readings is large. One reading of the acceleration can differ from the mean of its stage by \qty{0.1}{m/s^2}. One reading of the pressure can be off by \qty{1}{Pa}, which is \qty{0.08}{m} of height. The means of many readings are much steadier, so the lab uses means.

Four effects can change all the readings in the same way. They are systematic errors, and more readings do not remove them.

- The accelerometer has an offset: it reads \qty{0.02}{m/s^2} at rest. The offset adds the same amount to each reading, so subtract the mean at rest. After the ride the mean at rest is \qty{0.03}{m/s^2}, so the offset is known to about \qty{0.01}{m/s^2}.
- A phone that is not flat measures only a part of the acceleration. At a tilt of \qty{10}{\degree} the readings are about 1.5 % too small. Lay the phone on a flat part of the floor.
- The density of air depends on its temperature and on the water vapour in it. The value \qty{1.20}{kg/m^3} holds for dry air near 20 °C. At 30 °C air is about 3 % less dense, and the true heights are about 3 % larger than those computed with \qty{1.20}{kg/m^3}.
- phyphox turns the pressure into a height with a formula for the air of a standard day, near 15 °C. This air is about 1.6 % denser than air at 20 °C. So the heights that the app shows here end at \qty{15.75}{m}, about 1.6 % less than \qty{16.0}{m}.

::: check chk:wgt-lift-lab
1. At rest, before the ride, the phone reads a mean of \qty{0.02}{m/s^2}. Why is this not zero, and what does the lab do with it?
2. In the steady part the mean reading is \qty{0.03}{m/s^2}. Does a scale under a person of \qty{60}{kg} read more than the weight? Use the offset and the scatter of the readings.
3. You ride down with the phone on the floor, screen up. Give the sign of the reading in each stage. In which stage does a scale under you read the most?
4. On another ride the pressure falls by \qty{47}{Pa} from one floor to the next. Find the height of one floor.
5. The app shows that the lift rose \qty{15.75}{m}, but the stairs give five floors of \qty{3.2}{m}. A classmate says that the barometer is wrong. Give a better reason for the difference.
:::

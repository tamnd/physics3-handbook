---
title: "Lab: a padded phone drop"
---

A phone carries its own accelerometer, so it can record its own crash pulse. In this lab you drop a phone in a small box onto a cushion, once with no padding and once with foam around the phone. The phone has the same change of velocity in both drops, so the area under the pulse should stay the same. The padding should make the pulse lower and wider, as a crumple zone does for a car (@sec:imp-crashes).

## What the phone measures

The free app phyphox reads the sensors of a phone [@staacks2018]. Its experiment "Acceleration with g" gives the raw readings of the accelerometer [@phyphox-acceleration-g]. Inside the sensor, a tiny mass hangs on a spring. The sensor measures how hard its case must push on this mass. A phone at rest on a table reads about \const{g} along the line up from the table. In free fall the case and the mass fall together, so the case does not push, and the reading is about zero.

So the reading is the push of the supports on the phone for each kilogram. Lay the phone flat with its screen up. Its $z$ axis then points out of the screen, straight up [@phyphox-sensors]. Take up as positive. The net force on the phone is the push of the supports minus the weight. So the acceleration of the phone is
$$ a = \text{reading} - g . $$ {#eq:imp-reading}
The change of velocity in the stop is the area under the graph of $a$, as in @sec:imp-crashes. Each strip gives $(\text{reading} - g)$ times the time of the strip. The box falls \qty{0.50}{m}, so it hits the cushion at $\sqrt{2 g h} = \qty{3.13}{m/s}$ (@eq:cen-conservation). The area should be this speed, plus the speed of any rebound.

Two limits of the phone matter. A phone samples its sensor between about 100 and 500 times a second, a typical rate. At 200 samples a second, a stop of \qty{50}{ms} holds 10 samples. Many phones also read only up to about $8g$ or $16g$, a typical range. A peak above the range is cut flat, so its area comes out too small. In this lab the cushion keeps the peaks below $16g$. Without padding, though, they can go above $8g$.

## The lab

::: lab lab:imp-drop (A padded phone drop) {kind=home kit=phone}
*Goal.* Record the pulse of a phone that falls in a box onto a cushion, with and without padding. Find the change of velocity from the area, and compare the peaks.

*Kit.* A phone with phyphox, in its case. A small strong box, such as a shoe box, and some tape. Foam or a folded towel to pad the phone. A thick cushion and a tape measure.

*Set-up.* @fig:imp-drop-setup shows the set-up. Put the cushion on the floor, away from stairs and furniture. Mark a height of \qty{0.50}{m} above the top of the cushion.

::: figure fig:imp-drop-setup {fig=s15-06-drop-setup width=0.9}
The set-up of the lab (not to scale). The closed box is held level, with its bottom a height $h$ above a thick cushion. The phone lies flat with its screen up, so its $z$ axis points up. (a) No padding: the phone is taped to the floor of the box. (b) Padding: the phone lies between two layers of foam.
:::

*Steps.*

1. Before you start, write down a prediction. Which drop gives the higher peak, and which gives the larger area?
2. Tape the phone flat to the floor of the box, with its screen up. In phyphox, open "Acceleration with g".
3. Start the recording and close the box.
4. Hold the box level, with its bottom at the mark. Hold it still for two seconds, and then let go.
5. Two seconds after the box comes to rest, stop the recording. Repeat until you have five drops.
6. Put a layer of foam under the phone and a layer on top of it, so that the phone cannot slide. Do five more drops.
7. Export the data as a table, and open it in a spreadsheet.
8. For each drop, find the highest $z$ reading. Then find the rows of the stop: from the last reading near zero to the first reading that stays near $g$.
9. For each row of the stop, put $(\text{reading} - g)$ times the time step into a new column. The sum of this column is $\Delta v$.
10. Find the mean, the range and the uncertainty of $\Delta v$ for each kind of drop, as in S14 (@sec:msr-how-sure).

::: safety
Drop the box from at most \qty{1}{m}, onto a thick cushion. Keep the phone in its case, and tape or pad it inside the closed box. Drop only over the floor, with nobody below, and never stand on a chair or a table.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what this lab gives. The model box falls from \qty{0.50}{m}, with a typical scatter of \qty{1}{cm} in the height. With no padding the stop takes about \qty{50}{ms}, and with padding about \qty{100}{ms}. The model box does not bounce. The model phone samples 200 times a second and reads up to $16g$, with a small noise. Your own readings will differ.

@tbl:imp-drop gives the change of velocity of each drop from its strips, and its peak.

| Drop | No padding: $\Delta v$ (m/s) | No padding: peak (m/s²) | Padding: $\Delta v$ (m/s) | Padding: peak (m/s²) |
| --- | --- | --- | --- | --- |
| 1 | 3.12 | 110 | 3.10 | 60 |
| 2 | 3.15 | 106 | 3.20 | 66 |
| 3 | 3.13 | 118 | 3.10 | 64 |
| 4 | 3.16 | 118 | 3.19 | 65 |
| 5 | 3.07 | 109 | 3.15 | 62 |

: Ten simulated drops from \qty{0.50}{m}. Each $\Delta v$ is the sum of the strips of $(\text{reading} - g)$ over the stop, with strips of \qty{5}{ms}. {#tbl:imp-drop}

::: figure fig:imp-drop-plot {fig=s15-06-drop-plot width=1}
The $z$ reading of drop 1 of each kind in @tbl:imp-drop against the time (simulated readings). The reading is $g$ while the hand holds the box, zero in free fall and $g$ again when the box rests. The dashed lines mark $g$ and $8g$.
:::

::: example ex:imp-drop-result (The change of velocity from five drops)
Find $\Delta v$ with its uncertainty for each kind of drop in @tbl:imp-drop, and compare it with the impact speed. Then compare the peaks.

Inputs: the ten values of $\Delta v$ and of the peak in @tbl:imp-drop; $h = \qty{0.50}{m}$; $g = \const{g}$.

Estimate: the box should lose its impact speed, about $\sqrt{2 \times 10 \times 0.5} \approx \qty{3}{m/s}$.

*No padding.* The mean is $(3.12 + 3.15 + 3.13 + 3.16 + 3.07) / 5 = \qty{3.126}{m/s}$. The range is $\qty{3.16}{m/s} - \qty{3.07}{m/s} = \qty{0.09}{m/s}$, and half of it is \qty{0.045}{m/s}, about \qty{0.05}{m/s}. So $\Delta v = \qty{3.13}{m/s} \pm \qty{0.05}{m/s}$.

*Padding.* The mean is $\qty{15.74}{m/s} / 5 = \qty{3.148}{m/s}$, and half the range is \qty{0.05}{m/s}. So $\Delta v = \qty{3.15}{m/s} \pm \qty{0.05}{m/s}$.

*The impact speed.* $\sqrt{2 \times \const{g} \times \qty{0.50}{m}} = \qty{3.1321}{m/s} \approx \qty{3.13}{m/s}$.

*The peaks.* The mean peaks are \qty{112.2}{m/s^2} and \qty{63.4}{m/s^2}. Divide by \const{g}: they are $11.4g$ and $6.5g$.

Units: an acceleration in $\mathrm{m/s^2}$ times a time in seconds gives a velocity in m/s.

Check: both results agree with the impact speed within their uncertainty, as they must for a box that does not bounce. The peak with padding is lower by a factor of $112.2 / 63.4 = 1.77$.
:::

## What the lab shows

The padding leaves the area about the same and makes the peak lower. With no padding the stop lasts about \qty{50}{ms}, with padding about \qty{100}{ms}. Twice the time does not halve the peak exactly, because the reading includes $g$ at all times. This is the crumple zone of @sec:imp-crashes on a small scale.

Three things change the area. If you forget to take $g$ away, drop 1 with no padding gives \qty{3.61}{m/s}. This is too large by $g$ times the time of the stop, \qty{0.49}{m/s}. On a phone that reads only up to $8g$, the peak of the same drop is cut flat. Its strips then add up to \qty{2.58}{m/s}, less than the impact speed. A box that bounces gives an area larger than the impact speed, by the speed of the rebound.

::: check chk:imp-drop-lab
1. What does "Acceleration with g" read when the phone lies still on a table, and when it falls freely?
2. A box falls \qty{0.80}{m} onto a cushion. Find its speed when it hits the cushion.
3. A phone samples 400 times a second. How many samples fall in a peak \qty{30}{ms} wide?
4. The strips of $(\text{reading} - g)$ of a drop from \qty{0.50}{m} add up to \qty{3.4}{m/s}. Give a reason why this is more than \qty{3.13}{m/s}.
5. The top of a peak is flat at $8g$. What is wrong with its area, and how can you fix the lab?
:::

---
title: "Lab: the speed of a pulse"
---

This lab tests @eq:weq-speed on a rope in a room. You set the tension with a bag of water, read it on a [luggage scale]{.idx}, and time a pulse over a measured distance with the [slow-motion video]{.idx} of a phone. Five tensions give five speeds. A straight line through $v^2$ against $F_\mathrm{T}$ gives the mass per length of the rope, which a [kitchen scale]{.idx} also gives. If the rope is an ideal string, the two values agree. @fig:weq-lab-setup shows the set-up. The tables and the graphs of this section show simulated readings, not a measurement.

::: figure fig:weq-lab-setup {fig=m2-06-lab-setup width=1}
(a) The set-up, to scale except for the luggage scale, the broom handle and the phone. The rope runs from a luggage scale on a door handle over a broom handle across two chair backs, and a bag of water hangs from its end. Two strips of tape on the floor mark $A$ and $B$. (b) The rope between $A$ and $B$ in three frames of the video, 10 frames apart.
:::

## A line through the origin

Square @eq:weq-speed:
$$ v^2 = \frac{1}{\mu}\,F_\mathrm{T} . $$ {#eq:weq-lab-line}
A plot of $v^2$ against $F_\mathrm{T}$ is a straight line through the origin with the slope $1/\mu$. A plot of $v$ against $F_\mathrm{T}$ would be a curve, which is harder to test by eye. The line tests two things. Its slope gives $\mu$, which you can compare with the kitchen scale. Its intercept tests the model: a rope with a stiffness of its own adds its own restoring force to the tension, and its line would meet the axis $F_\mathrm{T} = 0$ above the origin.

Two parts of the set-up need care. The first is the tension. The weight of the bag pulls on the hanging end, but the rope rubs on the broom handle where it turns, and friction there can hold a few percent of the weight. The luggage scale reads the tension of the level part itself, so the lab uses its reading. The second is the sag. The level part sags in the middle by $\mu g L^2/(8F_\mathrm{T})$, with $L = \qty{4.0}{m}$ (@sec:weq-string). At the smallest load of the run below this is $\qty{0.080}{kg/m} \times \const{g} \times (\qty{4.0}{m})^2/(8 \times \qty{9.4}{N}) = \qty{0.17}{m}$. The slope of the rope near its ends is then $4 \times \qty{0.17}{m}/\qty{4.0}{m} = 0.17$, small enough for @eq:weq-speed.

At 240 frames per second, one frame lasts \qty{4.2}{ms}. A pulse at \qty{20}{m/s} crosses \qty{2.00}{m} in \qty{0.10}{s}, which is 24 frames. If you read the frame of each pass to half a frame, the time of one pulse has an error of up to one frame in 20 to 44 frames, 2 to 5 percent. The mean of five pulses has a [random error]{.idx key="error!random"} about $\sqrt{5}$ times smaller, 1 to 2 percent.

::: lab lab:weq-pulse-speed (The speed of a pulse on a rope) {kind=home kit=phone}
*Goal.* Measure the speed of a pulse on a rope at five tensions. From a straight line through $v^2$ against $F_\mathrm{T}$, find the mass per length of the rope to about 2 percent, and compare it with the value from a kitchen scale.

*Kit.* A soft cotton rope or a thick clothesline, about \qty{12}{mm} thick and \qty{5}{m} long. A luggage scale that reads to \qty{0.01}{kg}. A strong bag and five bottles that each hold \qty{1}{L} of water. A broom, two chairs and a door with a handle. A kitchen scale. A tape measure and tape. A phone that films slow-motion video at 240 frames per second, and a stack of books.

*Steps.*

1. Weigh the whole rope on the kitchen scale and measure its length. Its mass divided by its length is $\mu$.
2. Hang the luggage scale on the door handle and tie one end of the rope to it. Lay the broom handle across the backs of two chairs, about \qty{4}{m} from the door, at the height of the door handle. Lay the rope over the broom handle and tie the bag to its end, so that the bag hangs clear of the floor.
3. Put two strips of tape on the floor under the rope: $A$ about \qty{1}{m} from the door and $B$ about \qty{2}{m} further on. Measure the distance between them to \qty{1}{cm}.
4. Put one bottle in the bag. Read the luggage scale.
5. Set the phone on the books, about \qty{2}{m} to the side of the rope, so that $A$ and $B$ are both in the picture. Start a slow-motion video.
6. Strike the rope sharply with the side of your hand, near the door. A sharp blow gives a short pulse, which is easier to follow. Send five pulses, a few seconds apart.
7. Add one bottle and repeat steps 4 to 6, up to five bottles.
8. With three bottles in the bag, send a small and a large pulse, then a wide and a narrow pulse. Time each one as in step 9.
9. Play the video one frame at a time. For each pulse, write down the frame in which its crest is above $A$ and the frame in which it is above $B$.

::: safety
Tie the knots well, and check that the door handle and the broom handle hold the bag before you let go. Keep your feet out from under the bag. A rope under tension can whip if a knot slips: keep your face out of the line of the rope.
:::
:::

## The analysis

*Simulated readings.* The readings in the table of this section are simulated readings, not a measurement. They were computed from @eq:weq-speed with a random error of 1.5 percent in each speed. Make your own runs and use your own numbers.

In the simulated run the rope has the mass \qty{0.400}{kg} for \qty{5.00}{m}, so the kitchen scale gives $\mu = \qty{0.0800}{kg/m}$. For each load, the table gives the reading of the luggage scale, the tension, the mean number of frames from $A$ to $B$ for five pulses, the speed and its square. The tension is the reading times $\const{g}$. The speed is \qty{2.00}{m} divided by the time, which is the number of frames divided by 240.

| load (kg) | scale (kg) | $F_\mathrm{T}$ (N) | frames | $v$ (m/s) | $v^2$ ($\mathrm{m^2/s^2}$) |
| --- | --- | --- | --- | --- | --- |
| 1.00 | 0.96 | 9.4 | 43.6 | 11.0 | 121 |
| 2.00 | 1.91 | 18.7 | 31.0 | 15.5 | 240 |
| 3.00 | 2.88 | 28.3 | 25.7 | 18.7 | 350 |
| 4.00 | 3.86 | 37.9 | 22.0 | 21.8 | 475 |
| 5.00 | 4.80 | 47.1 | 19.6 | 24.5 | 600 |

In the first row, $F_\mathrm{T} = \qty{0.96}{kg} \times \const{g} = \qty{9.4}{N}$, the time is $43.6/240 = \qty{0.182}{s}$, and $v = (\qty{2.00}{m})/(\qty{0.182}{s}) = \qty{11.0}{m/s}$. @fig:weq-lab-fit (a) shows $v^2$ against $F_\mathrm{T}$. An error of 1.5 percent in $v$ gives an error of 3 percent in $v^2$, the error bars of the figure. The straight line that fits best has the slope \qty{12.61}{m/kg}, with a [standard error]{.idx key="error!standard"} of \qty{0.21}{m/kg}, and the intercept \qty{0.6}{m^2/s^2}, with a standard error of \qty{6.5}{m^2/s^2}. The unit of the slope is $(\mathrm{m^2/s^2})/\mathrm{N}$, which is $\mathrm{m/kg}$, the unit of $1/\mu$. By @eq:weq-lab-line,
$$ \mu = \frac{1}{\qty{12.61}{m/kg}} = \qty{0.0793}{kg/m} , $$
with a standard error of $\qty{0.0793}{kg/m} \times 0.21/12.61 = \qty{0.0013}{kg/m}$. The kitchen scale gave \qty{0.0800}{kg/m}, less than one standard error away. The intercept is smaller than its own standard error, so the line passes through the origin, as @eq:weq-lab-line says.

::: figure fig:weq-lab-fit {fig=m2-06-lab-fit width=1}
Simulated readings of the lab, not a measurement. (a) The square of the speed against the tension, with the straight line that fits best, drawn back to zero tension. (b) The residuals, the differences between the points and the line, with the same error bars.
:::

The [residuals]{.idx key="residual"} in @fig:weq-lab-fit (b) lie on both sides of zero, each inside its error bar, with no pattern. If the rope stretched under the larger loads, its mass per length would fall, and the last points would lie above the line. If the rope were stiff, the points at small tension would lie above the line. Neither shows. Step 8 tests the answer to @fig:weq-predict. If the rope is an ideal string, the small and the large pulse take the same number of frames, and so do the wide and the narrow pulse, within the error of the timing.

## The uncertainty

The slope gives $\mu$ to 1.7 percent. Three [systematic errors]{.idx key="error!systematic"} can move it further. A luggage scale can read 1 or 2 percent high or low. This changes all the tensions by the same fraction, and $\mu$ by that fraction. To test the scale, hang one bottle from it, weighed first on the kitchen scale. The scale reads the tension at the end of the rope, but the tension of a sagging rope is smallest at its lowest point, by $\mu g$ times the sag. At the smallest load this is $\qty{0.080}{kg/m} \times \const{g} \times \qty{0.17}{m} = \qty{0.13}{N}$, 1.4 percent of the tension. At larger loads the sag is smaller, and this fraction falls as $1/F_\mathrm{T}^2$. Last, the kitchen scale weighs the rope with no load, and a cotton rope stretches under tension. To test this, mark two points \qty{1}{m} apart on the rope with no load, and measure them again under the largest load.

::: check chk:weq-pulse-speed
1. Why does the lab plot $v^2$, and not $v$, against $F_\mathrm{T}$?
2. The luggage scale reads 2 percent high at every load. How do the slope and the value of $\mu$ from the fit change?
3. How many frames does a pulse on the rope of the simulated run take from $A$ to $B$ at the tension \qty{40}{N}?
:::

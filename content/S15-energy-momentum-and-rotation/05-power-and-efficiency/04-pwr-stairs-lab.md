---
title: "Lab: your power on the stairs"
---

Walk up a flight of stairs slowly, then walk up it briskly. You lift the same body through the same height, so the gain in gravitational potential energy is the same. But the brisk climb gives it in less time, so its power is larger. In this lab you measure the power with which you lift yourself up a flight of stairs, and you find how sure the result is.

At a steady pace your speed at the top is about the same as at the bottom, so your kinetic energy hardly changes. The useful energy of the climb is then the gain in $U_g$, which is $m g \Delta h$ (@eq:kpe-gravity). Divide it by the time of the climb, and you have the power:
$$ P = \frac{m g \Delta h}{t} . $$ {#eq:pwr-stairs}

## The lab

::: lab lab:pwr-stairs (Your power on the stairs) {kind=home kit=phone}
*Goal.* Find the power with which you lift yourself up a flight of stairs at a steady pace, with its uncertainty.

*Kit.* A flight of at least 12 steps with a handrail. A tape measure, a bathroom scale, and a stopwatch or a phone with phyphox. A partner to time you.

*Set-up.* @fig:pwr-lab-setup shows the set-up. Agree with your partner on the start and the stop. The watch starts when your first foot leaves the floor, and it stops when your second foot lands on the top step.

::: figure fig:pwr-lab-setup {fig=s15-05-lab-setup width=1}
The set-up of the lab (not to scale). You climb the flight at a steady pace while a partner at the foot of the stairs times the climb. The height of the flight, $\Delta h$, is the number of steps times the height of one step.
:::

*Steps.*

1. Before you start, write down a guess of your power in watts.
2. Stand on the bathroom scale in the clothes and shoes that you climb in. Write down your mass $m$ in kilograms.
3. Count the steps of the flight, from the floor to the top step.
4. Measure the height of one step with the tape measure, to the nearest millimetre. Measure two more steps to check that they agree.
5. Find the height of the flight, $\Delta h$: the number of steps times the height of one step.
6. Stand at the foot of the stairs, with one hand near the rail. On the word "go", climb at a steady pace that you can keep, one step at a time.
7. Walk down slowly, and rest until your breath is calm. Repeat until you have five times at the same pace.
8. Find the mean time, the range and the uncertainty, as in S14 (@sec:msr-how-sure).
9. Find your power from @eq:pwr-stairs with the mean time, and give its uncertainty.

::: safety
Use dry stairs with a handrail, and keep a hand near the rail. Walk or climb steadily: never run, and never take two steps at once. Your partner times the climb, so you watch the stairs and not a screen. Stop if you feel dizzy or short of breath.
:::
:::

The steps of a flight do not always have the same height, which is why step 4 checks three of them. If they differ, measure the height of the whole flight from the floor to the top step in two or three parts, and add the parts.

## Results

The readings in this section are simulated: a computer made them to show what this lab gives. The model is a pupil of \qty{55.0}{kg} who climbs 16 steps, each \qty{0.170}{m} high. At a steady pace one climb takes \qty{8.0}{s}. Each simulated time differs from \qty{8.0}{s} by a random amount, with a typical size of \qty{0.25}{s}, for small changes of pace and of the timing by hand. The times are rounded to \qty{0.01}{s}. Your own readings will differ.

@tbl:pwr-lab-times gives the five times, and the power of each climb from @eq:pwr-stairs.

| Climb | Time (s) | Power (W) |
| --- | --- | --- |
| 1 | 8.19 | 179 |
| 2 | 8.33 | 176 |
| 3 | 7.81 | 188 |
| 4 | 7.79 | 188 |
| 5 | 8.09 | 181 |

: The five simulated climbs, with the power of each from $m = \qty{55.0}{kg}$ and $\Delta h = \qty{2.72}{m}$. {#tbl:pwr-lab-times}

::: example ex:pwr-stairs-result (The power from five climbs)
Find the power of the pupil from the five times of @tbl:pwr-lab-times, with its uncertainty.

Inputs: $m = \qty{55.0}{kg}$; $N = 16$ steps, each \qty{0.170}{m} high; $g = \const{g}$.

Estimate: the weight is about \qty{550}{N}, the height about \qty{2.7}{m} and the time about \qty{8}{s}. So $P \approx 550 \times 2.7 / 8 = \qty{186}{W}$, near \qty{190}{W}.

*The height.* $\Delta h = 16 \times \qty{0.170}{m} = \qty{2.72}{m}$.

*The mean time.* The mean of the five times is
$$ \frac{\qty{8.19}{s} + \qty{8.33}{s} + \qty{7.81}{s} + \qty{7.79}{s} + \qty{8.09}{s}}{5} = \frac{\qty{40.21}{s}}{5} = \qty{8.042}{s} . $$
The range is $\qty{8.33}{s} - \qty{7.79}{s} = \qty{0.54}{s}$, and half of it is \qty{0.27}{s}, which rounds to \qty{0.3}{s}. The mean is rounded to the same place, so the time is $\qty{8.0}{s} \pm \qty{0.3}{s}$.

*The energy.* The gain in $U_g$ is
$$ \Delta U_g = m g \Delta h = \qty{55.0}{kg} \times \const{g} \times \qty{2.72}{m} = \qty{1467.6}{J} . $$

*The power.* By @eq:pwr-stairs,
$$ P = \frac{\Delta U_g}{t} = \frac{\qty{1467.6}{J}}{\qty{8.0}{s}} = \qty{183.45}{W} . $$

*The uncertainty.* The time is uncertain by $\qty{0.3}{s} / \qty{8.0}{s} = 0.0375$, or 3.75 %. The scale reads to \qty{0.5}{kg}, which is 0.9 % of the mass, and each step is measured to \qty{1}{mm}, 0.6 % of its height. The time gives by far the largest part. So the power is uncertain by about 3.75 % too, as in S14 (@ex:msr-speed-figures), and $0.0375 \times \qty{183.45}{W} = \qty{6.88}{W}$, which rounds to \qty{7}{W}. The result is
$$ P = \qty{183}{W} \pm \qty{7}{W} . $$

Units: a kilogram times $\mathrm{m/s^2}$ times a metre is a joule, and a joule per second is a watt.

Check: the power of each climb in @tbl:pwr-lab-times lies between \qty{176}{W} and \qty{190}{W}, the range of the result. A pupil who climbed twice as fast would need half the time, and the power would double.
:::

::: figure fig:pwr-lab-plot {fig=s15-05-lab-plot width=1 interactive=pwr-stairs}
The five climbs of @tbl:pwr-lab-times (simulated readings). (a) The time of each climb. The dashed line marks the mean, \qty{8.042}{s}, and the bracket marks the range, from \qty{7.79}{s} to \qty{8.33}{s}. (b) The power of each climb. The dashed line marks the result, \qty{183}{W}, and the band marks its uncertainty, \qty{7}{W} on each side.
:::

In the moving version of @fig:pwr-lab-plot, you set the pace of the climb, and the times, the power and its uncertainty update.

## What the lab shows

The time is the weak point of this lab. A hand on a stopwatch is late by a different amount at each start and each stop, and the pace itself changes a little. To make the result more sure, time a longer climb, such as two or three flights. The scatter of the hand stays about the same, so it becomes a smaller part of a longer time.

The power of @eq:pwr-stairs leaves out some energy. At a steady walk up the stairs your speed is less than \qty{1}{m/s}, so your kinetic energy at the top is less than $\frac{1}{2} \times \qty{55.0}{kg} \times (\qty{1}{m/s})^2 = \qty{27.5}{J}$. That is under 2 % of \qty{1467.6}{J}, so it hardly changes the result. Your legs and arms also swing up and down at each step, and that energy is not in $m g \Delta h$ either.

The power of the lab is the useful power out of your muscles. Your body takes in far more. Muscles that climb turn about 20 % of the chemical energy of food into work (@tbl:pwr-efficiencies). So the body of the pupil uses about $\qty{183.45}{W} / 0.20 = \qty{917}{W}$ on the stairs, and most of it warms the body. @urone2022 gives \qty{685}{W} for the body of a person who climbs 116 steps a minute. The simulated pupil climbs 120 steps a minute, so the two values have the same size.

::: check chk:pwr-stairs-lab
1. A pupil of \qty{50}{kg} climbs stairs \qty{3.0}{m} high in \qty{5.0}{s} at a steady pace. Find the power.
2. Five times of the same climb are \qty{6.1}{s}, \qty{6.6}{s}, \qty{6.0}{s}, \qty{6.4}{s} and \qty{6.4}{s}. Write the time with its uncertainty.
3. Give two reasons why the lab asks you to climb steadily and not to run.
4. In the simulated lab, which reading limits the result, and how can you make its effect smaller?
5. Two pupils of the same mass climb the same flight. One takes \qty{6.0}{s} and the other \qty{9.0}{s}. Compare the energy that each gains and the power of each.
:::

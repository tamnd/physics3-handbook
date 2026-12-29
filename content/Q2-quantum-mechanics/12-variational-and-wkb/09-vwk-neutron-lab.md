---
title: "Lab: the lowest bounce"
---

In @sec:vwk-neutrons you calculated that a neutron on a mirror needs at least $\qty{13.7}{\micro m}$. In this lab you get the counts of the group in Grenoble. You decide whether they show this height, and how well.

::: lab lab:vwk-neutrons (A slit that lets nothing through) {kind=data data=nesvizhevsky2005}
*Goal.* Compare the count of neutrons behind a slit with two ideas. In the first one neutrons are small balls. In the second one they have a lowest level.

*Where the numbers come from.* @tbl:vwk-counts gives the rate behind the slit of @fig:vwk-slit for 22 heights of the rough plate [@nesvizhevsky2005]. The numbers are read from a figure of the paper. Each rate contains a background: the detector also counts $\qty{0.0006}{s^{-1}}$ without the beam.

| $h$ (µm) | Rate | Error | $h$ (µm) | Rate | Error |
| --- | --- | --- | --- | --- | --- |
| 9.0 | 0.3 | 0.7 | 20.4 | 19.4 | 0.9 |
| 10.3 | 0.5 | 0.7 | 21.3 | 25.9 | 1.1 |
| 11.4 | 0.3 | 0.7 | 22.3 | 26.7 | 1.1 |
| 12.4 | 0.9 | 0.7 | 23.3 | 30.3 | 1.1 |
| 13.5 | 1.0 | 0.7 | 24.2 | 34.1 | 1.2 |
| 14.5 | 2.0 | 0.7 | 25.1 | 40.0 | 1.3 |
| 15.5 | 3.1 | 0.7 | 26.0 | 46.0 | 1.4 |
| 16.5 | 5.6 | 0.7 | 27.0 | 51.4 | 1.5 |
| 17.5 | 8.4 | 0.7 | 28.0 | 53.8 | 1.5 |
| 18.5 | 13.2 | 0.7 | 28.9 | 57.2 | 1.5 |
| 19.4 | 17.5 | 0.9 | 29.8 | 62.3 | 1.6 |

: Neutrons behind the slit for each height $h$ of the slit. The rate and its error are in counts per 1000 seconds. {#tbl:vwk-counts}

*The idea with balls.* Balls come in with all heights and all directions. The slit lets those pass that never rise above $h$. Their number is proportional to an area in the plane of place and momentum, as in @fig:vwk-area. This area goes with $h^{3/2}$, so the rate would be
$$ N = c\,h^{3/2} . $$ {#eq:vwk-balls}

*The idea with a lowest level.* Below the first level nothing comes through. Far above it there are many levels, and neutrons act like balls again. The authors join the two with a simple formula:
$$ N = c\,(h - X)^{3/2} \quad \text{for } h > X , \qquad N = 0 \quad \text{for } h < X . $$ {#eq:vwk-gap}

*Steps of the work.* You need graph paper and a calculator.

1. Subtract the background, 0.6, from each rate.
2. Look at the last five rows. For each one calculate $c = N/h^{3/2}$. Take the mean.
3. With this $c$ calculate the rate of @eq:vwk-balls at $h = 12.4$, 15.5 and $\qty{18.5}{\micro m}$. Compare it with the table.
4. Now raise each $N$ to the power $\frac23$. By @eq:vwk-balls these numbers lie on a straight line through zero. By @eq:vwk-gap they lie on a straight line that starts at $X$.
5. Plot $N^{2/3}$ against $h$. Draw the best straight line through the points above $\qty{14}{\micro m}$.
6. Read $X$ where the line meets the axis. Try the steepest and the flattest line that you would still accept. They give you the error.
7. Look at the points on both sides of your line. Do they jump about, or is there a pattern?
:::

At the widest slit one neutron arrives in 16 seconds. At $\qty{15.5}{\micro m}$ it is one in seven minutes. The group measured for days, and you need an hour.

## What you should see

The last five rows give $c = 0.36$, in counts per 1000 seconds and $\mathrm{\micro m^{3/2}}$. @tbl:vwk-balls shows what balls would do.

| $h$ (µm) | Balls | Measured, without background |
| --- | --- | --- |
| 12.4 | 15.7 | $0.3 \pm 0.7$ |
| 15.5 | 22.0 | $2.5 \pm 0.7$ |
| 18.5 | 28.6 | $12.6 \pm 0.7$ |

: The rate in counts per 1000 seconds. {#tbl:vwk-balls}

At $\qty{12.4}{\micro m}$ balls would give about 16 counts in 1000 seconds. There is nothing but background. The two numbers are 15.4 apart, and the error is only 0.7. So the distance is more than 20 times the error. Neutrons are not balls. The slit is thousands of millions of times as high as a neutron is large, and still it is closed.

::: figure fig:vwk-counts {fig=q2-12-counts width=1}
The rate behind the slit against its height, without the background. The grey curve is @eq:vwk-balls, and the red one is @eq:vwk-gap with $X = \qty{13}{\micro m}$. The dotted lines show the first two levels of @ex:vwk-neutron.
:::

The straight line of step 5 meets the axis near $\qty{13}{\micro m}$, @fig:vwk-counts-read. Lines between 12 and $\qty{14}{\micro m}$ still look good. So
$$ X = (13 \pm 1)\ \unit{\micro m} , $$
and the first level at $\qty{13.7}{\micro m}$ lies inside the error. For balls the line would have to go through zero.

::: figure fig:vwk-counts-read {fig=q2-12-counts-read width=1}
The reading of the lab. The power $\frac23$ of the rate against the height of the slit, with the best straight line for the points above $\qty{14}{\micro m}$. Balls would lie on the grey line through zero.
:::

Now step 7. The points do not jump about. They lie above the line near $\qty{20}{\micro m}$, below it near $\qty{24}{\micro m}$, above it again near 26 and below it at the end. With levels you expect such a wave. At each new level the rate should make a step, and the second level is at $\qty{24}{\micro m}$. But the wave is weak, not much larger than the errors. Call it a hint and not a proof.

## Why are there no sharp steps?

If the plate cut off everything that touches it, the rate would jump at each level. In the data the start is soft. The reason is in this chapter. The states have tails, as you see in @fig:vwk-bouncer. A neutron in the lowest level can be found at $\qty{20}{\micro m}$, although a ball with its energy would turn back at 13.7. So the rough plate catches some of these neutrons even when it hangs higher than $h_1$. It takes $\qty{20}{ms}$ to fly through the slit, and in this time a thin tail is enough to lose them.

The authors made a full calculation with these losses. They found $h_1 = 12.2$ and $h_2 = \qty{21.6}{\micro m}$, with errors of about $\qty{2}{\micro m}$. Most of this error comes from the height of the slit. It is hard to set when a grain of dust between the plates is a few micrometres large. The shaken mirror of @sec:vwk-neutrons does not need this height. It measures the steps between the levels to a few parts in a thousand.

*What the lab does not show.* It shows that a neutron needs a least height, and how large it is. It does not show that there are more levels. For this you need the resonance.

*What can go wrong.* If your line meets the axis below $\qty{12}{\micro m}$, you may have used the points below 14. They are background, and the power $\frac23$ makes small numbers large.

::: check chk:vwk-lab
1. A friend forgets to subtract the background. In which direction does this move $X$?
2. Could an error of the height of the slit explain the whole result for balls? How large would it have to be?
3. The experiment is repeated with neutrons that fly half as fast. What changes at the soft start?
:::

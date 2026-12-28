---
title: "Lab: sunlight on a black can"
---

The sunlight of this chapter so far comes from radiometers in space. In this lab you measure it at the ground, with two black cans of water and two thermometers. One can sits in the sun and one in the shade. The difference of their warming gives the power of the direct sunlight. Runs at several hours of one day show how much of it the air takes away, and point back to the flux at the top of the air.

::: lab lab:ebl-black-can (Sunlight on a black can) {kind=home kit=maker}
*Goal.* Find the flux of direct sunlight at the ground from the warming of a black can of water in the sun. Repeat it at five heights of the Sun, and extrapolate the flux to a path with no air.

*Kit.* Two empty drink cans of $\qty{330}{mL}$, painted matt black. A measuring jug, and water from the tap. Two waterproof DS18B20 probes on an Arduino or an ESP32, as in the labs of T1, with a laptop or a phone to log. Tape and a lump of putty. Two blocks of foam plastic about $\qty{10}{cm}$ wide. A sheet of card to make shade, a ruler of $\qty{30}{cm}$, a set square and a tape measure of at least $\qty{1}{m}$.

::: safety
Never look at the Sun, not even through a phone or a camera; read its height from a shadow. Paint the cans outdoors, with an adult, and let them dry for a day. Work in a hat, drink water, and wait in the shade between runs. The noon sun burns skin fast. Keep the board, the cable and the laptop dry and out of the sun, and power the board from a battery pack or a laptop, never from the mains outdoors.
:::

*Method.* @fig:ebl-lab-kit shows the set-up.

1. *The cans.* Keep one jug of water in the shade. Before each run, fill both cans from it with $\qty{330}{mL}$ each, so that each holds $\qty{0.330}{kg}$ and both start at the same temperature. Push a probe through the opening until its tip is in the middle of the water. Seal the opening around the cable with putty and tape. Before you go out, hold each can on its side over a sink for a minute to test the seal for leaks.
2. *The place.* Lay each can on its side on a block of foam, on open ground away from walls. Turn the can so that the opening is at the top of the lid. Stand the card so that its shadow covers the second can and its block.
3. *The angle.* Stand the ruler upright on level ground with the set square, and measure its shadow with the tape measure. At 7:00 the shadow is almost a metre long. The height $e$ of the Sun above the horizon follows from $\tan e = \qty{30}{cm}/\text{shadow}$.
4. *The aim.* Turn the can in the sun so that its axis lies square to the shadow of the ruler. The Sun then sees the can as a rectangle of the diameter times the length, $d \times h$, at any height.
5. *The run.* Log both probes every 10 s for 15 minutes. Rock each can gently once a minute to stir the water. Measure the shadow of the ruler again at the end, and take the mean of the two heights.
6. *The day.* After a run the can in the sun is about $\qty{4.5}{K}$ warmer than at the start, and the shade cools it only over more than an hour. So empty both cans and refill them from the jug before each run. Repeat steps 1 to 5 at five times of one clear day, for example at 7:00, 8:00, 9:00, 10:00 and 12:00 by the Sun.

::: figure fig:ebl-lab-kit {fig=b2-02-lab-kit width=0.95}
The set-up of @lab:ebl-black-can, to scale. Two black cans of $\qty{330}{mL}$, $\qty{66}{mm}$ across and $\qty{115}{mm}$ long, lie on blocks of foam with a probe in each. They are seen end on, with their axes square to the page. The card shades the right can. A ruler of $\qty{30}{cm}$ casts the shadow that gives the height $e$ of the Sun. The rays are drawn for $e = \qty{45}{°}$.
:::

*Analysis.* In its first minutes each can is at the temperature of the air, so neither loses much heat. Both take in the light of the sky. Only the can in the sun also takes in the direct sunlight, over the area $A = d \times h$. With the mass $m$ of water, its specific heat capacity $c$ and the absorptance $a$ of the paint, the difference of the two warming rates $r$ gives the flux of the direct sunlight:
$$ S = \frac{m c\,(r_\text{sun} - r_\text{shade})}{a A} . $$ {#eq:ebl-can}
Find each rate as the slope of a straight line through the readings of the first five minutes. Later the can in the sun is warmer than the air and loses more heat, so its curve bends.

Here $A = \qty{0.066}{m} \times \qty{0.115}{m} = \qty{7.59e-3}{m^2}$ and $m c = \qty{0.330}{kg} \times \qty{4180}{J/(kg K)} = \qty{1379}{J/K}$. Take $a = 0.95$ for matt black paint, a model value.

*Sample record.* The records below are simulated, not measured. They come from a model of a clear day in Hanoi on 15 April, when the Sun stands $\qty{78.5}{°}$ high at noon. Use them to test your analysis before you take your own data. The noon run gave these readings, one each minute.

| Time (min) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sun (°C) | 30.00 | 30.31 | 30.69 | 31.00 | 31.31 | 31.62 | 31.94 | 32.25 |
| Shade (°C) | 30.00 | 30.06 | 30.06 | 30.12 | 30.12 | 30.19 | 30.19 | 30.25 |

| Time (min) | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sun (°C) | 32.50 | 32.81 | 33.12 | 33.38 | 33.69 | 33.94 | 34.25 | 34.50 |
| Shade (°C) | 30.25 | 30.31 | 30.31 | 30.38 | 30.38 | 30.44 | 30.44 | 30.50 |

The readings move in steps of $\qty{0.0625}{K}$, the resolution of the probe, rounded to two decimals. @fig:ebl-lab-curves draws all the readings of the run. The line through the first six readings of the sun has the slope $\qty{0.326}{K/min}$, and that of the shade $\qty{0.034}{K/min}$. By @eq:ebl-can,
$$ S = \frac{\qty{1379}{J/K} \times (\qty{0.326}{K/min} - \qty{0.034}{K/min})}{\qty{60}{s/min} \times 0.95 \times \qty{7.59e-3}{m^2}} = \qty{931}{W/m^2} . $$
That is 68 percent of the $\qty{1361}{W/m^2}$ at the top of the air.

::: figure fig:ebl-lab-curves {fig=b2-02-lab-curves width=0.9}
The simulated readings of the noon run of @lab:ebl-black-can, every 10 s for 15 minutes. The upper dots are the can in the sun, the lower dots the can in the shade. The lines are fitted to the first five minutes and extended, with the slopes $\qty{0.326}{K/min}$ and $\qty{0.034}{K/min}$. The readings are simulated, not measured.
:::

The other runs give the table below. The air mass $m_\text{air} = 1/\sin e$ is the length of the path of the sunlight through the air, in units of the path with the Sun overhead.

| Solar time | 7:00 | 8:00 | 9:00 | 10:00 | 12:00 |
| --- | --- | --- | --- | --- | --- |
| Shadow of the ruler (cm) | 96.2 | 49.3 | 29.7 | 18.1 | 6.1 |
| Height of the Sun $e$ | $\qty{17.3}{°}$ | $\qty{31.3}{°}$ | $\qty{45.3}{°}$ | $\qty{58.9}{°}$ | $\qty{78.5}{°}$ |
| Air mass $m_\text{air}$ | 3.36 | 1.92 | 1.41 | 1.17 | 1.02 |
| $r_\text{sun}$ (K/min) | 0.164 | 0.241 | 0.284 | 0.304 | 0.326 |
| $r_\text{shade}$ (K/min) | 0.032 | 0.034 | 0.039 | 0.034 | 0.034 |
| $S$ ($\mathrm{W/m^2}$) | 421 | 660 | 781 | 861 | 931 |

: The five simulated runs of @lab:ebl-black-can. The flux $S$ is @eq:ebl-can. {#tbl:ebl-lab-runs}

*Model.* If each air mass lets through the same share $k$ of the sunlight, then $S = S_\text{top}\,k^{m_\text{air}}$, and $\ln S$ falls in a straight line with the air mass. @fig:ebl-lab-angle draws $S$ on a scale of logarithms against $m_\text{air}$. The straight line through the five runs meets $m_\text{air} = 0$, a path with no air, at $S_\text{top} = \qty{1270}{W/m^2}$, with $k = 0.72$. That is 7 percent below the $\qty{1361}{W/m^2}$ of the satellites. Astronomers call this method the Langley plot.

::: figure fig:ebl-lab-angle {fig=b2-02-lab-angle width=0.9}
The flux of direct sunlight from the five simulated runs of @lab:ebl-black-can against the air mass, on a scale of logarithms. The line through the runs, extended to no air, meets $\qty{1270}{W/m^2}$. The dashed line marks the $\qty{1361}{W/m^2}$ measured from space. The readings are simulated, not measured.
:::

The can finds less than the satellites for several reasons. It loses a little heat even in the first minutes, so each rate comes out low. The absorptance of the paint is a guess. The thin aluminium of the can, about $\qty{13}{g}$, also needs heat, which adds about 1 percent to $m c$. The steps of $\qty{0.0625}{K}$ matter most at 7:00, when the can warms by less than a kelvin in five minutes. And a real day is not the same at 7:00 as at noon: haze and water vapour change through the morning.

*Questions.* Find the flux at noon from your own runs, and compare it with the sample record. Find $S_\text{top}$ and $k$ from your five runs. Find by how much $S_\text{top}$ changes if you leave out the run at 7:00. Repeat the noon run on a hazy day, and compare $k$.
:::

The lab gives two numbers that the exercises use. On the model clear day the direct sunlight at noon is $\qty{931}{W/m^2}$, and each air mass lets through 72 percent of it.

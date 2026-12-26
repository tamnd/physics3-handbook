---
title: "Lab: a cup that cools"
---

Steam rises from a mug of tea, and that steam has a price. Every gram of water that leaves as vapour takes over \qty{2}{kJ} with it, the energy that keeps the molecules in the liquid. How much of the cooling is due to this, and how much to the ways of heat in this chapter? Put a lid on one of two equal mugs, and the difference tells (@fig:htr-lab-setup).

::: figure fig:htr-lab-setup {fig=t1-05-lab-setup width=0.95}
The two mugs of @lab:htr-cup-cooling, each with a probe in the middle of the water. The lid stops the vapour. Both probes are joined to one Arduino, which prints the two temperatures once a minute.
:::

::: lab lab:htr-cup-cooling (A cup that cools) {kind=home kit=maker}
*Goal.* Log the cooling of two equal mugs of hot water, one with a lid. Fit Newton's law of cooling to the first. Find what share of the heat the second loses by evaporation.

*Kit.* You need two equal glass or china mugs, a lid of plastic or cork that covers one of them, and a kettle. For the readings take the two DS18B20 probes and the Arduino of @lab:tem-jar-zero. Add a kitchen scale, two wooden boards, a thermometer for the room and a clock. For the last step you also need an infrared thermometer, a pan of bright steel and some paper tape.

*Steps.*

1. Load the sketch of @lab:tem-jar-zero, and let it print both temperatures once a minute. Put both probes in one glass of water for five minutes, and write down their difference. Take it off the readings of the second probe later.
2. Make a hole in the lid for the first probe. Fix the second probe with a clip, so that its tip hangs in the middle of the other mug and touches no wall.
3. Weigh both mugs empty. Stand them on the boards, \qty{30}{cm} apart and away from the window and from any draught.
4. Heat water to about \qty{80}{°C}, no hotter. Fill each mug with \qty{250}{g}, and put the lid on the first.
5. Wait two minutes until the mugs are as warm as the water, then log for \qty{90}{min}. Stay away from the table, since a person who walks past stirs the air.
6. Weigh the open mug again at the end. Note the temperature of the room at the start and at the end.
7. Pour hot water into the steel pan. Read the bright outside with the infrared thermometer, then stick a piece of tape there and read the tape. Read the water with a probe.

::: safety
Water at \qty{80}{°C} scalds. Keep the mugs in the middle of a stable table, out of the reach of children. Lay the cables where nobody can catch on them. Many infrared thermometers mark their spot with a laser. Never point it at an eye. On the bright pan the beam is thrown back, so hold the device aslant and look from behind it.
:::
:::

## The analysis

*Simulated readings.* The readings below are simulated, not measured. They belong to \qty{0.25}{kg} of water in each mug, the glass mugs of @ex:htr-tea and a room at $T_\mathrm{a} = \qty{21.0}{°C}$. Each is rounded to the step of the probe, \qty{0.0625}{K} [@maxim2019ds18b20]. The table shows every tenth minute.

| $t$ (min) | with the lid (°C) | open (°C) |
| --- | --- | --- |
| 0 | 74.06 | 72.94 |
| 10 | 67.31 | 62.50 |
| 20 | 61.63 | 54.69 |
| 30 | 56.63 | 48.75 |
| 40 | 52.25 | 43.88 |
| 50 | 48.44 | 40.00 |
| 60 | 44.88 | 36.81 |
| 70 | 41.94 | 34.19 |
| 80 | 39.44 | 32.00 |
| 90 | 37.13 | 30.13 |

The open mug starts a degree lower, for it has already lost more while the mugs warmed.

*The mug with the lid.* Newton's law (@eq:htr-cooling) says that the logarithm of the excess falls along a straight line,
$$ \ln\frac{T - T_\mathrm{a}}{\qty{1}{K}} = \ln\frac{T_0 - T_\mathrm{a}}{\qty{1}{K}} - \frac{t}{\tau} . $$ {#eq:htr-lab-line}
The readings do so (@fig:htr-lab-curves). The least-squares slope gives $\tau = \qty{75.7}{min}$. The heat capacity of the water and the glass is \qty{1270}{J/K}, as in @ex:htr-tea. So $hA = C/\tau = \qty{0.280}{W/K}$. For each kelvin above the room the mug loses a little over a quarter of a watt, by convection and radiation together. The fit by itself is good to \qty{0.1}{\%}. The heat capacity is not, because part of the glass is cooler than the water, and it makes the result uncertain by some \qty{5}{\%}.

::: figure fig:htr-lab-curves {fig=t1-05-lab-curves width=1 interactive=htr-cooling-fit}
Simulated readings of @lab:htr-cup-cooling, every fifth minute. (a) The temperatures of the two mugs, with the fit of Newton's law to the mug with the lid. (b) The logarithm of the excess over the room. The mug with the lid gives a straight line; the points of the open mug bend away from it. In the moving figure you adjust the line yourself.
:::

*The open mug.* Its points bend. They fall steeply at first, with a time constant of 44 minutes over the first ten, and of 54 minutes at the end. No single $\tau$ fits them, so @eq:htr-cooling fails here. The law asks for a loss that grows in proportion to the excess, and evaporation grows faster than that. Hot water gives off far more vapour than warm water, as Chapter 12 will show.

*The share of evaporation.* The two mugs hold the same water, and their walls lose heat to the same air. So compare them not at the same time but at the same temperature. At \qty{67.5}{°C} the open mug cools by \qty{1.05}{K/min}, the slope over its first ten minutes. The other mug cools at this temperature by $(67.5 - 21.0)/75.7 = \qty{0.61}{K/min}$. The rest, \qty{0.43}{K/min}, is the work of evaporation: \qty{41}{\%} of the loss. Do the same at lower temperatures, and the share shrinks to \qty{32}{\%} at \qty{52}{°C} and to \qty{28}{\%} at \qty{35}{°C} (@fig:htr-lab-share).

::: figure fig:htr-lab-share {fig=t1-05-lab-share width=0.85}
How fast the open mug cools, against its temperature, from slopes over ten minutes of the simulated readings. The dashed line is the mug with the lid, $(T - T_\mathrm{a})/\tau$. The gap between them is the cooling by evaporation.
:::

::: simulation sim:htr-cooling (Two models for one log) {sim=cooling}
The program `sims/T1/cooling` reads the log of the two mugs, every minute of it, and fits two models to each curve. The first is Newton's law. The second adds a loss by evaporation. It is in proportion to the difference between the vapour pressure of the water and the pressure of the vapour in the room. That model has no closed form, so the program goes along the curve in small steps. The mug with the lid needs only Newton's law. The fit gives $\tau = \qty{75.7}{min}$, and the readings scatter about it by \qty{0.04}{K}. The second model finds no evaporation there. For the open mug, Newton's law misses the readings by \qty{0.41}{K} on average, ten times the scatter of the probe. With evaporation the misfit falls to \qty{0.04}{K}. The loss to the air is then \qty{0.279}{W/K}, within a percent of the other mug. The share of evaporation is \qty{43}{\%} at \qty{69}{°C} and falls to \qty{28}{\%} near \qty{35}{°C}. Below that the model lets it grow again, to \qty{37}{\%} at \qty{25}{°C}. Close to room temperature the wall loses almost nothing, but the water still evaporates into air that is only half damp. Give the program your own log with the flag `-log`. The flag `-ta` sets the temperature of the room, `-c` the heat capacity and `-rh` the humidity.
:::

*What can go wrong.* Compare the rates only if the walls of the two mugs lose heat alike. A draught, a different mug or a mug beside the window spoils this. Change the lid from one mug to the other and repeat the run: the result should follow the lid. An offset of a probe matters more near the end, when the excess is small. An error of \qty{0.5}{K} changes the excess by \qty{1}{\%} at the start and by \qty{5}{\%} at \qty{31}{°C}. The scale gives an independent test, which @exr:htr-lab-scale works out.

*The pan.* In our simulated run the probe reads \qty{70.0}{°C} in the water. The infrared thermometer shows \qty{69}{°C} on the tape and \qty{29}{°C} on the bare steel. By the balance of @sec:htr-radiation, with the device set to 0.95,
$$ \varepsilon = 0.95 \times \frac{302.15^4 - 294.15^4}{343.15^4 - 294.15^4} = 0.13 , $$
which lies in the range of the table for polished stainless steel.

*What the lab shows.* Put a saucer on your mug. While the tea is hot, the saucer takes away a third to two fifths of the loss. Convection and radiation from the wall do the rest.

::: check chk:htr-cup-lab
1. Why do we compare the two mugs at the same temperature and not at the same time?
2. Use the table to find how long each mug takes to fall from \qty{61.6}{°C} to \qty{48.5}{°C}.
3. Someone fills the mug with the lid only half full. Does its time constant get longer or shorter, and why?
4. Both mugs stay on the table until the next day. To which temperature does the water with the lid go? Does the open one end at the same temperature?
:::

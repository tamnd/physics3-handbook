---
title: "Lab: the coefficient of a home fridge"
---

The fridge in your kitchen hides its coefficient of performance, but a meter at its plug and a load of warm water can find it. The fridge must take the heat of the water out of its box. The meter shows the extra electrical energy that this costs. @fig:frg-lab-setup shows the kit.

::: figure fig:frg-lab-setup {fig=t1-09-lab-setup width=0.8}
The kit of @lab:frg-fridge-cop, not to scale. An energy meter sits between the wall socket and the plug of the fridge. Six bottles of warm water stand in the box, with the probe of a kitchen thermometer in the middle one. Its thin cable runs out under the seal of the door.
:::

::: lab lab:frg-fridge-cop (The coefficient of a kitchen fridge) {kind=home kit=kitchen}
*Goal.* Find the heat that a kitchen fridge takes from a load of warm water, and the extra electrical energy that this costs. Their ratio is $K_\mathrm{fr}$ of the fridge, at the temperatures of your kitchen.

*Kit.* You need a plug-in energy meter that reads to \qty{0.01}{kW.h}, and a kitchen thermometer with its probe on a thin cable. Add six plastic bottles of \qty{1.5}{L}, a kitchen scale and a kettle. Use a fridge without a freezer box if you can, or leave the freezer box empty and closed.

*Steps.*

1. Move milk, meat and fish to another fridge or a cool box, since the warm bottles will warm the food beside them. Plug the fridge into the meter, and the meter into the wall. Leave the fridge with the rest of its contents for a full day, with the door shut, and read the meter. This is the base use of the fridge for a day.
2. Fill the six bottles from the kettle and the cold tap, so that the water is at about \qty{40}{°C}. Weigh them together, then take off the mass of six empty bottles.
3. Push the probe into the middle bottle through a hole in its cap, and read the water temperature.
4. Set the meter to zero. Put the bottles in the fridge at once, and run the cable under the seal of the door.
5. Read the temperature and the meter every two hours while you are awake, without opening the door, for a day.
6. Write down the temperature of the kitchen at the start and at the end.

::: safety
Warm water at \qty{40}{°C} does not scald, but water straight from the kettle does, so mix it in a jug first. Use an energy meter rated for the current of a fridge, and keep water away from it and from the plug. Never open the back of a fridge or bend its tubes. The isobutane inside burns, and the coils at the back can be hot.
:::
:::

## The analysis

*Simulated readings.* The readings of @tbl:frg-lab are simulated readings, not a measurement. They come from a model of a fridge with a base use of \qty{0.60}{kW.h} a day and $K_\mathrm{fr} = 1.6$. Its box is at \qty{4.0}{°C}, and \qty{9.0}{kg} of water cools towards it with a time constant of \qty{4.0}{h}. The probe reads in steps of \qty{0.1}{°C} and the meter in steps of \qty{0.01}{kW.h}.

| $t$ (h) | water (°C) | meter (kW.h) |
| --- | --- | --- |
| 0 | 40.0 | 0.00 |
| 2 | 25.8 | 0.14 |
| 4 | 17.2 | 0.25 |
| 6 | 12.0 | 0.33 |
| 8 | 8.9 | 0.40 |
| 10 | 7.0 | 0.47 |
| 12 | 5.7 | 0.52 |
| 14 | 5.1 | 0.58 |
| 16 | 4.7 | 0.63 |
| 18 | 4.4 | 0.68 |
| 20 | 4.2 | 0.74 |
| 22 | 4.2 | 0.79 |
| 24 | 4.1 | 0.84 |

: The water in the fridge and the reading of the meter over a day, with a base use of \qty{0.60}{kW.h} a day. Simulated readings. {#tbl:frg-lab}

*The heat moved.* The water cooled from \qty{40.0}{°C} to \qty{4.1}{°C}, by \qty{35.9}{K}. With the specific heat of @sec:cal-heat-capacity, it lost
$$ Q_\mathrm{c} = 9.0 \times 4186 \times 35.9 = \qty{1.35}{MJ} = \qty{0.376}{kW.h} . $$
The plastic of the bottles holds about \qty{1}{\%} as much heat, and we leave it out.

*The work in.* In the day the meter counted \qty{0.84}{kW.h}, against the base use of \qty{0.60}{kW.h}. The extra \qty{0.24}{kW.h} went to the heat of the water, so
$$ K_\mathrm{fr} = \frac{0.376}{0.24} = 1.57 . $$

@fig:frg-lab-readings draws the readings. The water falls fast at first, while it is far above the box, and the meter climbs fast with it. By the end of the day the water sits at the temperature of the box, and the meter climbs at the base rate.

::: figure fig:frg-lab-readings {fig=t1-09-lab-readings width=1}
Simulated readings of @lab:frg-fridge-cop. (a) The temperature of the water against the time, falling towards the box at \qty{4.0}{°C}. (b) The reading of the meter, with the base use of the fridge as a dashed line. The gap between them at the end is the work spent on the heat of the water.
:::

*The errors.* The meter reads in steps of \qty{0.01}{kW.h}, so the extra \qty{0.24}{kW.h} may be off by about \qty{0.01}{kW.h}, about \qty{4}{\%}. The base use is the larger doubt. It changes with the kitchen and with how often the door opens, and a change of \qty{0.02}{kW.h} in a day moves $K_\mathrm{fr}$ by about 0.1. So the fridge has $K_\mathrm{fr} = 1.6 \pm 0.1$.

*Against the limits.* The box is near \qty{5}{°C} and the kitchen near \qty{21}{°C}. By @eq:sdl-fridge-limit, a reversible fridge between them would reach $278.15/16 = 17.4$. The fluid of a real fridge runs much colder than the box and much warmer than the kitchen. For such a fluid the ideal cycle of @ex:frg-isobutane gives 2.75. The fridge reaches about \qty{57}{\%} of that. The rest goes to the compressor, its motor and the warm vapour of @sec:frg-vapour-compression.

::: check chk:frg-fridge-lab
1. Why must you measure the base use of the fridge before you add the water?
2. Use @tbl:frg-lab to find the heat that the fridge took from the water in the first two hours. Find also the extra electrical energy in that time.
3. Find the net energy that the fridge gave to the air of the kitchen in the whole day, with the heat of the water.
4. Your kitchen warms by \qty{3}{K} on the day of the test. Does that make $K_\mathrm{fr}$ larger or smaller, and why?
:::

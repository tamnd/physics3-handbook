---
title: Real machines
---

A heat pump is sold on a number measured in a test room, at one fixed pair of temperatures. A house lives through a winter of changing weather, with hot water on top. The fair measure is then the whole year. The seasonal performance factor is the heat that a heat pump gives in a year, divided by its electrical energy in that year. It is a coefficient of performance averaged over the weather.

Many owners now measure it. On the open site heatpumpmonitor.org, they share the readings of two meters, minute by minute [@heatpumpmonitor2026]. A heat meter sits on the water that leaves the heat pump, and an electricity meter on its supply. The meters count the pumps and any electric backup heater as well as the heat pump. The trade calls that the H4 boundary. We took the year from 1 December 2025 to 30 November 2026. We kept the systems with a full year and nearly no gaps in either meter. Of 421 such systems, 414 take their heat from the air. Of these, 356 report at the H4 boundary, and @fig:frg-annual shows how their seasonal performance factors spread.

::: figure fig:frg-annual {fig=t1-09-annual width=0.8}
The seasonal performance factors of 356 air source heat pumps on heatpumpmonitor.org, at the H4 boundary [@heatpumpmonitor2026]. The year runs from 1 December 2025 to 30 November 2026. The median is 3.94, and half of the systems lie between 3.59 and 4.28. The marks show the medians of two British trials with a wider mix of homes, 2.80 and 2.44 [@eoh2023].
:::

The median is 3.94. Half of the heat pumps lie between 3.59 and 4.28, and the worst one tenth give less than 3.28. The median system reached \qty{48}{\%} of the Carnot limit of its flow and outside temperatures, so the rule of thumb of @sec:frg-carnot-limits holds. Most of the systems use propane, R290, and their median is 4.04. The six ground source systems have a median of 4.41, since the ground stays warmer than the winter air.

These owners chose to measure and to share, and many of them tuned their systems with care. They are not a fair sample of all heat pumps. The Electrification of Heat project measured 742 heat pumps in a wide mix of British homes, fitted in 2020 and 2021. The Energy Systems Catapult ran it. Its air source systems had a median of 2.80 at the H4 boundary, with half between 2.53 and 3.09 [@eoh2023]. The same report quotes 2.44 for an older British trial. Even these heat pumps give between 2 and 3 joules of heat for each joule, where an electric heater gives one.

## A year of one heat pump

How does one heat pump fare as the weather changes? System 372 on the site warms a house in Northumberland, in the north of England, through floors with water pipes in them. Its daily readings, in @fig:frg-daily, show both sides of the trade [@heatpumpmonitor2026]. On the coldest day, 5 January 2026, the mean outside temperature was \qty{-1.8}{°C}. The heat pump gave \qty{142}{kW.h} of heat for \qty{54.8}{kW.h}, a coefficient of 2.59. On mild days near \qty{10}{°C} the house needed less than half as much heat, and the coefficient rose to about 4.6.

::: figure fig:frg-daily {fig=t1-09-daily width=1}
The daily readings of system 372 on heatpumpmonitor.org, from 1 December 2025 to 30 November 2026 [@heatpumpmonitor2026]. It is an air source heat pump with underfloor heating in Northumberland. (a) The coefficient of each day with at least \qty{3}{kW.h} of heat, against the mean outside temperature. (b) The heat of each day. In summer the heat pump heats water for the taps, at a higher temperature, and its coefficient falls again.
:::

In summer the house needs no heat for its rooms, and the heat pump only heats water for the taps. The water must reach about \qty{50}{°C}, so the lift grows again and the coefficient falls to between 3 and 4. Over the year the system gave \qty{19481}{kW.h} of heat for \qty{4968}{kW.h} of electrical energy, a seasonal performance factor of 3.92.

A simple model shows where the shape comes from. Take a house that loses heat at \qty{250}{W} for each kelvin between its inside at \qty{21}{°C} and the air. The water flows to the floors at a fixed temperature, and the hot side of the fluid runs \qty{5}{K} warmer than that. The cold coils run \qty{6}{K} colder than the air. Let the machine reach \qty{45}{\%} of its Carnot limit, near what system 372 reaches. @fig:frg-winter-day follows such a house through a winter day.

::: figure fig:frg-winter-day {fig=t1-09-winter-day width=1 interactive=frg-winter}
A model of a winter day, with the outside air at a mean of \qty{-2}{°C} and \qty{4}{K} warmer at three in the afternoon. The house loses \qty{250}{W/K} and the water flows to the floors at \qty{35}{°C}. (a) The heat that the house needs and the electrical power of the heat pump through the day. (b) The coefficient of performance, from 2.7 at three in the morning to 3.2 in the afternoon. The curves are a model, not readings.
:::

Over the model day the house needs \qty{138}{kW.h} of heat, and the heat pump takes \qty{47.3}{kW.h}, a mean coefficient of 2.9. That is close to the coldest days of system 372. With radiators that need water at \qty{55}{°C}, the electrical energy rises to \qty{62.9}{kW.h} and the coefficient falls to 2.2. A day at a mean of \qty{-10}{°C} with the floor heating needs \qty{186}{kW.h} of heat and \qty{74.3}{kW.h} of electrical energy, a coefficient of 2.5. A heat pump works hardest when it works worst, but it still beats an electric heater.

::: example ex:frg-saved (The heat that came from the air)
System 372 gave \qty{19481}{kW.h} of heat in the year for \qty{4968}{kW.h} of electrical energy. How much of the heat came from the outside air? How much electrical energy would an electric heater need for the same heat?

*Solve.* By @eq:frg-first-law, the heat from the air is $Q_\mathrm{c} = Q_\mathrm{h} - W_\mathrm{in} = 19481 - 4968 = \qty{14513}{kW.h}$. That is \qty{74.5}{\%} of the heat. An electric heater has $K_\mathrm{hp} = 1$, so it would need \qty{19481}{kW.h}, nearly four times as much.

*Check.* The ratio $19481/4968 = 3.92$ is the seasonal performance factor, and $1 - 1/3.92 = 0.745$ is the share that came from the air.
:::

## Cooling

An air conditioner is the same machine as a heat pump with its job reversed, and some of the systems on the site do both. Their owners pipe cooled water through the same floors or fan coils in summer. In the year, 31 of the systems moved more than \qty{500}{kW.h} of heat out of their houses. Together they took \qty{79029}{kW.h} out for \qty{15204}{kW.h} of electrical energy. Their median cooling coefficient $K_\mathrm{fr}$ was 5.29, with half between 4.52 and 5.93 [@heatpumpmonitor2026].

Those numbers are higher than the heating ones for a reason that @fig:frg-carnot-cop makes plain. The cooled water left the heat pump at a median of \qty{14.3}{°C}, cool enough for a room. Outside, the air averaged \qty{22.6}{°C} while they cooled. The lift was small, and the limit was large. A fridge has the harder job, with a box well below freezing in a warm kitchen.

Not every fridge compresses a vapour. The gas fridge of @ex:ent-gas-fridge has no compressor, and runs on heat from a flame or an electric heater. Such absorption fridges are silent, and they cool caravans and hotel rooms. The Peltier module of @lab:sdl-peltier has no moving parts at all, but reached about \qty{5}{\%} of its limit. It suits small cool boxes, not kitchens. Other solid machines, which use magnets or stretched rubber, are still being built in laboratories.

::: check chk:frg-real
1. A heat pump gives \qty{12000}{kW.h} of heat in a year for \qty{3500}{kW.h} of electrical energy. Find its seasonal performance factor and the heat that it took from the air.
2. Why is the median of heatpumpmonitor.org higher than the median of the Electrification of Heat project?
3. Why did system 372 have its lowest coefficient on the coldest day of the year?
4. Why does an air conditioner that cools water to \qty{14}{°C} have a higher coefficient than a freezer?
:::

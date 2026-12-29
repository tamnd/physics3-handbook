---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\qty{0}{°C} = \qty{273.15}{K}$. Take the machine from @tbl:bld-daikin and the surface resistances from @sec:bld-walls unless the problem says otherwise. A value marked as a model value is a round number for a model, not a measurement.

## Moving heat uphill

::: exercise exr:bld-street-heat (The heat of a street) {level=1 kind=computation}
A block of flats has 40 air conditioners like the one of @fig:bld-opening, all at their rated point on a day at $\qty{35}{°C}$. (a) Find the heat that the block takes from its flats and the heat that it gives to the street. (b) What share of the heat to the street is electricity?
:::

::: exercise exr:bld-dream-cop (A machine that reaches 15) {level=1 kind=estimation}
An advert claims that an air conditioner moves 15 joules of heat out of a room at $\qty{27}{°C}$ for each joule, on a day at $\qty{35}{°C}$. (a) Does the Carnot limit of the room and the street allow it? (b) Real machines reach about 0.45 of the limit of their coils. Take the coil indoors at $\qty{290}{K}$, and find the lift between the coils that such a machine would need. (c) Compare that lift with the $\qty{8}{K}$ between the room and the street, and judge the advert.
:::

::: exercise exr:bld-coil-size (Larger coils) {level=2 kind=computation}
A maker fits the machine of @tbl:bld-daikin with larger coils. At the rated point the coil indoors now runs at $\qty{14}{°C}$ and the coil outdoors at $\qty{41}{°C}$, model values. (a) Find the new limit of the coils. (b) The machine keeps 0.454 of the limit of its coils. Find its new $K_\mathrm{fr}$ and the power that it needs for $\qty{3.52}{kW}$. (c) The dew point of the room is $\qty{14.6}{°C}$. What does the room lose?
:::

## Seasons and labels

::: exercise exr:bld-three-bins (A season of three bins) {level=2 kind=data}
A short season has 600 hours at $\qty{25}{°C}$, 400 hours at $\qty{30}{°C}$ and 100 hours at $\qty{35}{°C}$, model values. The machine of @tbl:bld-daikin runs at one speed, with the load of @eq:bld-load and $C_\mathrm{D} = 0.25$. (a) In each bin, find the load, $X$, the part load factor and the coefficient. (b) Find the heat and the electrical energy of the season, and the CSPF. (c) How many stars does the result give a split machine below $\qty{4.5}{kW}$?
:::

::: figure fig:bld-ex-bins {fig=b2-05-ex-bins width=0.78}
The season of @exr:bld-three-bins: the hours of its three bins as bars, with the load of @eq:bld-load and the full capacity of @tbl:bld-daikin at the three temperatures.
:::

::: exercise exr:bld-label-cost (Three stars or five) {level=1 kind=computation}
A family needs $\qty{1500}{kW.h}$ of cooling in a year. It can buy a split machine that just reaches three stars or one that just reaches five, both below $\qty{4.5}{kW}$ (@tbl:bld-tcvn). (a) Find the electrical energy of each in a year. (b) At a round price of 3000 đồng for each kilowatt hour, find the saving in a year.
:::

## Walls and roofs

::: exercise exr:bld-hollow-wall (Hollow brick and aerated concrete) {level=2 kind=computation}
A room at $\qty{26}{°C}$ has $\qty{12}{m^2}$ of outer wall, with $\qty{15}{mm}$ of cement plaster on each side, on a day at $\qty{35}{°C}$. Take the conductivities of @tbl:bld-u-values. (a) Find the U-value and the heat flow for a wall of hollow brick, $\qty{220}{mm}$ thick. (b) Repeat for blocks of aerated concrete, $\qty{200}{mm}$ thick. (c) Which of the two meets the limit of QCVN 09 for walls, and by how much does each beat solid brick of $\qty{220}{mm}$?
:::

::: figure fig:bld-ex-wall {fig=b2-05-ex-wall width=0.82}
The two walls of @exr:bld-hollow-wall in section, drawn to scale: hollow brick of $\qty{220}{mm}$ and blocks of aerated concrete of $\qty{200}{mm}$, each with $\qty{15}{mm}$ of plaster on both sides, the street on the left and the room on the right.
:::

::: exercise exr:bld-metal-roof (A metal roof) {level=2 kind=computation}
A workshop of $\qty{20}{m^2}$ has a roof of thin steel sheet and no ceiling. The steel has almost no resistance, so only the two faces count, with the heat flowing down. The air is at $\qty{35}{°C}$, the sun gives $\qty{900}{W/m^2}$ and $\varepsilon \Delta R = \qty{60}{W/m^2}$. The room is kept at $\qty{26}{°C}$. (a) Find the U-value of the roof. (b) Find the sol-air temperature and the heat that comes in when the sheet is black, $a = 0.86$, and when it is light, $a = 0.26$. (c) With $K_\mathrm{fr} = 3.67$, find the electrical power that each roof costs at noon.
:::

::: exercise exr:bld-harmonic (Why the seasonal factor is a harmonic mean) {level=3 kind=derivation}
A season has bins $j$ with hours $n_j$, loads $L_j$ and coefficients $K_j$. (a) Starting from the heat and the electrical energy of each bin, derive @eq:bld-cspf, and show that it is the mean of the $K_j$ with weights $w_j = n_j L_j$ in which the inverses are averaged. (b) Show that the CSPF is never larger than the weighted arithmetic mean $\sum_j w_j K_j / \sum_j w_j$, and say when the two are equal. (c) Two bins carry $\qty{1000}{kW.h}$ of heat each, one with $K = 6$ and one with $K = 3$. Find the CSPF and the arithmetic mean. (d) Use (c) to say why a label must not simply average the coefficients of the tests.
:::

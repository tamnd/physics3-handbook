---
title: Exercises
---

## Coefficients of performance

::: exercise exr:frg-label {level=1 kind=computation}
The label of a heat pump says that it gives \qty{8.0}{kW} of heat to a house for \qty{2.0}{kW} of electrical power. The outside air is at \qty{7}{°C}. (a) Find $K_\mathrm{hp}$. (b) Find the heat that it takes from the air each second. (c) The same unit runs backward as an air conditioner between the same two temperatures, with the same work. Find its $K_\mathrm{fr}$.
:::

::: exercise exr:frg-claims {level=1 kind=context}
@fig:frg-exr-claims shows three heat pumps that inventors claim to have built. Each warms a house at \qty{315}{K} from the air at \qty{280}{K}. (a) Find $K_\mathrm{hp}$ for each claim. (b) Which one breaks the first law? (c) Which one passes the first law but breaks the limit of @eq:frg-hp-limit? (d) Which one could be built?
:::

::: figure fig:frg-exr-claims {fig=t1-09-exr-claims width=1}
Three claimed heat pumps between the air at \qty{280}{K} and a house at \qty{315}{K}, with the energies of one cycle. (a) \qty{100}{J} of work and \qty{300}{J} from the air, \qty{400}{J} to the house. (b) \qty{100}{J} of work and \qty{900}{J} from the air, \qty{1000}{J} to the house. (c) \qty{100}{J} of work and \qty{400}{J} from the air, \qty{450}{J} to the house.
:::

::: exercise exr:frg-ice {level=2 kind=computation}
A freezer with $K_\mathrm{fr} = 2.0$ makes ice from \qty{1.0}{kg} of water at \qty{20}{°C}. Take $L_\mathrm{f} = \qty{334}{kJ/kg}$ for the ice at \qty{0}{°C}. (a) Find the heat that it must take from the water. (b) Find the work, in joules and in kilowatt hours. (c) Find the heat that it gives to the kitchen.
:::

## The Carnot limits

::: exercise exr:frg-limits-table {level=1 kind=computation}
A house is kept at \qty{20}{°C}. (a) Find the Carnot limit of a heat pump that warms it from air at \qty{10}{°C}, \qty{0}{°C}, \qty{-10}{°C} and \qty{-20}{°C}. (b) Find the Carnot limit of a fridge between the same pairs. (c) What happens to both limits as the air grows colder, and which one stays above 1?
:::

::: exercise exr:frg-limit-derive {level=2 kind=derivation}
For a reversible machine between two reservoirs, $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$. (a) From that ratio and @eq:frg-first-law, derive the limit of @eq:frg-hp-limit without using @eq:sdl-fridge-limit. (b) Show that the two Carnot limits differ by exactly 1. (c) Find what the limit of a heat pump tends to as $T_\mathrm{c}$ tends to $T_\mathrm{h}$, and as $T_\mathrm{c}$ tends to zero.
:::

::: exercise exr:frg-ground {level=2 kind=computation}
A heat pump sends water at \qty{35}{°C} to the floors of a house, and its hot side runs at \qty{40}{°C}. Its cold side runs \qty{6}{K} below its source. Let it reach \qty{45}{\%} of its Carnot limit. (a) Find its coefficient when the source is the ground at \qty{8}{°C}. (b) Find it when the source is air at \qty{-5}{°C}. (c) Find the electrical energy that each needs for \qty{100}{kW.h} of heat.
:::

::: exercise exr:frg-box-and-fluid {level=1 kind=computation}
A fridge keeps its box at \qty{4}{°C} in a kitchen at \qty{20}{°C}. Its fluid boils at \qty{-10}{°C} and condenses at \qty{30}{°C}. (a) Find the Carnot limit between the box and the kitchen. (b) Find it between the two temperatures of the fluid. (c) Why must the fluid run so far outside the two temperatures that it serves?
:::

## The vapour-compression cycle

::: exercise exr:frg-cycle-30 {level=2 kind=computation}
An ideal isobutane fridge boils its fluid at \qty{-10}{°C} and condenses it at \qty{30}{°C}. The NIST tables give, in kJ/kg and kJ/(kg K) [@lemmon2026]:

| $T$ (°C) | $h_\mathrm{l}$ | $s_\mathrm{l}$ | $h_\mathrm{v}$ | $s_\mathrm{v}$ |
| --- | --- | --- | --- | --- |
| $-10$ | 177.40 | 0.91601 | 540.93 | 2.2975 |
| 30 | 271.24 | 1.2458 | 594.57 | 2.3123 |

: Saturated isobutane at the two temperatures of @exr:frg-cycle-30, from the NIST tables [@lemmon2026]. {#tbl:frg-exr-states}

The vapour leaves the evaporator saturated, and the compressor keeps its entropy. (a) Find the vapour fraction and the enthalpy after the compressor. (b) Find $q_\mathrm{c}$, $w$ and $K_\mathrm{fr}$. (c) Compare $K_\mathrm{fr}$ with the Carnot limit of the two temperatures. (d) Find the flow of isobutane that takes \qty{60}{W} from the box.
:::

::: exercise exr:frg-throttle-loss {level=2 kind=computation}
Take the cycle of @exr:frg-cycle-30. (a) Find the vapour fraction and the specific entropy after the throttle. (b) Find the entropy that the throttle makes for each kilogram, and the cooling that it costs. (c) Find $K_\mathrm{fr}$ if a reversible turbine took the place of the throttle, and compare it with the Carnot limit.
:::

::: exercise exr:frg-compressor {level=1 kind=computation}
Isobutane enters the compressor of a real fridge at \qty{520.99}{kJ/kg} and leaves it, hot, at \qty{640}{kJ/kg}. It flows at \qty{0.30}{g/s}, and the compressor loses \qty{2}{W} of heat to the air around it. Use @eq:frg-steady-flow to find the work done on the fluid each second.
:::

::: exercise exr:frg-low-pressure {level=1 kind=context}
In the freezer of @tbl:frg-states, the fluid boils at \qty{0.058}{MPa}, about half of the pressure of the air. (a) Why must the pressure be so low? (b) A small hole opens in the tube of the evaporator. Which way does gas flow through it, and what happens to the fridge?
:::

::: exercise exr:frg-cycle-program {level=2 kind=computation}
Write a short program, in Go or in another language, that reads the saturated isobutane of the NIST tables. Let it compute the ideal cycle of @sec:frg-vapour-compression. Hold the condenser at \qty{40}{°C}, and run the evaporator from \qty{-30}{°C} to \qty{0}{°C} in steps of \qty{5}{K}. (a) Find $K_\mathrm{fr}$ and the Carnot limit at each step. (b) How does the share of the limit change as the evaporator warms? (c) Explain the trend with the throttle.
:::

## Real machines

::: exercise exr:frg-coldest-day {level=1 kind=data}
On its coldest day, system 372 had a mean outside temperature of \qty{-1.8}{°C} and a mean flow at \qty{35.2}{°C}. It gave \qty{142.1}{kW.h} of heat for \qty{54.8}{kW.h} [@heatpumpmonitor2026]. (a) Find its coefficient that day. (b) Take the hot side \qty{5}{K} above the flow and the cold side \qty{6}{K} below the air. Find the Carnot limit and the share of it that the heat pump reached.
:::

::: exercise exr:frg-two-samples {level=2 kind=data}
A house needs \qty{12000}{kW.h} of heat in a year. (a) Find the electrical energy for a heat pump at the median of heatpumpmonitor.org, 3.94. (b) Find it for the median of the Electrification of Heat project, 2.80. (c) Find it for an electric heater. (d) Give two reasons why the owners on heatpumpmonitor.org may do better than the homes of the project.
:::

::: exercise exr:frg-air-con {level=1 kind=estimation}
An air conditioner keeps a room cool by taking out \qty{1.5}{kW} of heat. Its $K_\mathrm{fr}$ is 3.5. (a) Find its electrical power. (b) Find the heat that it gives to the street. (c) Why does it work harder on a hotter day?
:::

::: exercise exr:frg-cooling-data {level=2 kind=data}
The 31 heat pumps that cooled took \qty{79029}{kW.h} of heat out of their houses for \qty{15204}{kW.h} [@heatpumpmonitor2026]. (a) Find their coefficient taken as one machine, and compare it with their median of 5.29. (b) Their cool water left at a median of \qty{14.3}{°C}, with the air at \qty{22.6}{°C}. Take the cold side \qty{5}{K} below the water and the hot side \qty{6}{K} above the air, and find the Carnot limit. (c) What share of it did they reach?
:::

## The lab

::: exercise exr:frg-lab-cooler {level=2 kind=data}
Suppose that you fill the bottles of @lab:frg-fridge-cop at \qty{20}{°C} instead of \qty{40}{°C}, and the water cools to \qty{4}{°C} again. (a) Find the heat that the fridge takes from the water. (b) With $K_\mathrm{fr} = 1.6$, find the extra reading of the meter. (c) The meter reads in steps of \qty{0.01}{kW.h}. Why does the warmer start give a better result?
:::

::: exercise exr:frg-winter-model {level=3 kind=computation}
Use the model of @fig:frg-winter-day. A house at \qty{21}{°C} loses \qty{250}{W/K}, the hot side runs \qty{5}{K} above the flow and the cold side \qty{6}{K} below the air. The machine reaches \qty{45}{\%} of the Carnot limit. Let the air stay at \qty{0}{°C} all day. (a) Find the heat that the house needs in a day. (b) Find the coefficient and the electrical energy of the day with the flow at \qty{35}{°C}. (c) Repeat with the flow at \qty{45}{°C}. (d) How much electrical energy does the cooler flow save?
:::

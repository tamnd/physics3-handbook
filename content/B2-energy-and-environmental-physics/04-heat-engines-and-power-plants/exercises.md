---
title: Problems
---

Give each answer with the number of significant figures of the data. Take the steam tables from @tbl:pwp-states, or from the problem. Treat air as an ideal gas with $\gamma = 1.4$ unless the problem says otherwise. A value marked as a model value is a round number for a model, not a measurement.

## The limit of a power station

::: exercise exr:pwp-older-plant (An older plant) {level=1 kind=computation}
An older coal plant makes steam at $\qty{538}{°C}$ and cools it with a river at $\qty{30}{°C}$. Its net efficiency is 36 percent. (a) Find its Carnot efficiency and its Curzon-Ahlborn efficiency. (b) What share of each limit does the plant reach?
:::

::: exercise exr:pwp-flame (How hot is a coal flame?) {level=2 kind=computation}
Burn one mole of carbon in air, $\mathrm{C} + \mathrm{O_2} \to \mathrm{CO_2}$, with $\qty{393.5}{kJ}$ of heat. Take air as $3.76$ moles of nitrogen for each mole of oxygen, a model value. No heat escapes. The JANAF tables give the enthalpy above $\qty{298.15}{K}$ of one mole of each gas [@chase1998].

| $T$ | $\mathrm{CO_2}$ | $\mathrm{N_2}$ |
| --- | --- | --- |
| $\qty{2400}{K}$ | $\qty{115.779}{kJ}$ | $\qty{70.640}{kJ}$ |
| $\qty{2500}{K}$ | $\qty{121.917}{kJ}$ | $\qty{74.296}{kJ}$ |

: The enthalpy of one mole of gas above $\qty{298.15}{K}$, from the JANAF tables [@chase1998]. {#tbl:pwp-ex-flame}

(a) Find the enthalpy of the gas that one mole of carbon makes, at each temperature of the table. (b) Find the temperature of the flame, with a straight line between the two rows. (c) Find the Carnot efficiency for the first joule of heat that leaves this flame, with a river at $\qty{303.15}{K}$. (d) In a real furnace the gas starts near $\qty{2160}{K}$. Take its heat capacity $C$ as constant. The gas cools to $\qty{303.15}{K}$ and gives all this heat to an engine. Show that it gives its heat at the mean temperature $\bar T = (T_\mathrm{h} - T_\mathrm{c})/\ln(T_\mathrm{h}/T_\mathrm{c})$, and find the most work for each joule. (e) Give one reason why a real furnace is cooler than your answer to (b).
:::

::: exercise exr:pwp-hotter-steam (Less work lost to the steam) {level=2 kind=computation}
Heat leaves the gas of a flame while the gas is still at $\qty{2160}{K}$, and flows to steam. A river at $\qty{303.15}{K}$ is nearby. (a) Find the entropy made and the work lost for each joule when the steam is at $\qty{620}{°C}$. (b) Repeat for steam at $\qty{760}{°C}$. (c) Compare with the $\qty{0.221}{J}$ of steam at $\qty{565}{°C}$ in Section 1, and say what hotter steam gains.
:::

::: exercise exr:pwp-heating-values (Two heating values) {level=1 kind=computation}
The subcritical design of @tbl:pwp-plants has a net efficiency of 0.386 against the higher heating value of its coal and 0.401 against the lower. (a) Find the ratio of the higher heating value to the lower. (b) A new plant burns the same coal and quotes 45 percent against the lower heating value. Find its efficiency against the higher heating value.
:::

## The Rankine cycle

::: exercise exr:pwp-pump-25 (A pump for supercritical steam) {level=1 kind=computation}
A supercritical plant pumps water from the condenser at $\qty{10}{kPa}$ to $\qty{25}{MPa}$. Take $v = \qty{0.00101027}{m^3/kg}$. (a) Find the work of an ideal pump. (b) The ideal turbine of the same cycle gives $\qty{1479.0}{kJ/kg}$. What share of it runs the pump?
:::

::: exercise exr:pwp-cold-sea (A plant on a cold sea) {level=2 kind=computation}
The plant of @ex:pwp-rankine moves to a cold sea, and its condenser now runs at $\qty{5}{kPa}$. The steam tables give, for water boiling at $\qty{5}{kPa}$, $T = \qty{32.87}{°C}$, $v_\mathrm{l} = \qty{0.00100533}{m^3/kg}$, $h_\mathrm{l} = \qty{137.75}{kJ/kg}$, $h_\mathrm{v} = \qty{2560.73}{kJ/kg}$, $s_\mathrm{l} = \qty{0.4762}{kJ/(kg K)}$ and $s_\mathrm{v} = \qty{8.3938}{kJ/(kg K)}$ [@lemmon2026]. The boiler still makes steam at $\qty{10}{MPa}$ and $\qty{500}{°C}$. (a) Find the share of vapour at the exit of the turbine. (b) Find the work of the pump, the work of the turbine and the heat in. (c) Find the efficiency, and compare it with @ex:pwp-rankine.
:::

::: exercise exr:pwp-600 (Steam at 600 °C) {level=1 kind=computation}
The boiler of @ex:pwp-rankine is changed to make steam at $\qty{600}{°C}$, still at $\qty{10}{MPa}$. There the tables give $h_3 = \qty{3625.76}{kJ/kg}$ and $s_3 = \qty{6.9045}{kJ/(kg K)}$ [@lemmon2026]. The condenser stays at $\qty{10}{kPa}$. (a) Find the share of vapour and the enthalpy at the exit of the turbine. (b) Find the efficiency. (c) Find the mean temperature of the heat input.
:::

::: exercise exr:pwp-reheat (Reheat on the diagram) {level=2 kind=data}
@fig:pwp-ex-reheat draws the cycle of @ex:pwp-rankine with reheat. The steam leaves the boiler at state 3 and expands to $\qty{2}{MPa}$ at state 4. It goes back to the boiler and is heated to $\qty{500}{°C}$ at state 5. Then it expands to the condenser at state 6. The tables give $h_4 = \qty{2930.74}{kJ/kg}$, $h_5 = \qty{3468.24}{kJ/kg}$ and $s_5 = \qty{7.4337}{kJ/(kg K)}$ [@lemmon2026]. Take the other states from @tbl:pwp-states. (a) Read the temperature of state 4 from the figure. (b) Find the share of vapour and the enthalpy at state 6. (c) Find the work of the two turbines, the heat in and the efficiency. (d) What does reheat gain, and what does it not gain?
:::

::: figure fig:pwp-ex-reheat {fig=b2-04-ex-reheat width=0.81}
The ideal Rankine cycle of @ex:pwp-rankine with reheat at $\qty{2}{MPa}$ to $\qty{500}{°C}$, on a temperature-entropy diagram, from the NIST tables of water [@lemmon2026]. The numbers mark the states of @exr:pwp-reheat.
:::

::: exercise exr:pwp-netl-chain (From the coal to the grid) {level=1 kind=computation}
The design study gives a heat rate of $\qty{7770}{kJ/(kW h)}$ for the steam cycle of its subcritical unit [@netl2019, p. 376]. That is the heat of the steam for each kilowatt-hour made. (a) Find the efficiency of the steam cycle. (b) With the boiler at 0.881 and $\qty{37}{MW}$ of the $\qty{687}{MW}$ for the plant's own use, find the net efficiency. (c) Find the net efficiency if better fans and pumps cut the own use to $\qty{20}{MW}$, a model value.
:::

::: exercise exr:pwp-vietnam-coal (The coal of a country) {level=2 kind=data}
In 2023 the coal plants of Vietnam took in $\qty{1430323}{TJ}$ of heat in their coal [@unsd2025balances, p. 349]. They made $\qty{129.8}{TW h}$ of electricity [@owid2026energy]. (a) Find the ratio of the electricity to the heat. (b) What share of the coal would the same electricity need if every plant reached 0.40? (c) Give two reasons why the ratio of (a) is rough.
:::

## Gas turbines

::: exercise exr:pwp-ratio-10 (A smaller pressure ratio) {level=1 kind=computation}
An ideal Brayton cycle takes in air at $\qty{288.15}{K}$ with $r_p = 10$, and the gas leaves the burner at $\qty{1644}{K}$. (a) Find the temperature after the compressor and after the turbine. (b) Find the efficiency. (c) Find the share of the work of the turbine that drives the compressor.
:::

::: exercise exr:pwp-cool-gas (A turbine that runs cool) {level=2 kind=computation}
Each machine of a gas turbine loses 10 percent, a model value. The compressor needs $1/0.9$ of its ideal work, and the turbine gives 0.9 of its ideal work. The air enters at $\qty{288.15}{K}$ and $r_p = 20$. (a) Find the efficiency for gas at $\qty{1644}{K}$ out of the burner. (b) Repeat for gas at $\qty{1200}{K}$. (c) Explain with the back work why the cooler gas loses more.
:::

::: exercise exr:pwp-best-ratio (The best pressure ratio) {level=3 kind=derivation}
The net work of each kilogram of the ideal Brayton cycle is $w = c_p[(T_3 - T_4) - (T_2 - T_1)]$. Let $T_1$ and $T_3$ be fixed. (a) Write $w$ in terms of $k = T_2/T_1 = T_3/T_4$, and show that it is largest when $k = \sqrt{T_3/T_1}$. (b) Show that then $T_2 = T_4 = \sqrt{T_1 T_3}$, and derive @eq:pwp-best-ratio. (c) Show that the largest work is $w = c_p T_1(\sqrt{T_3/T_1} - 1)^2$. (d) For $T_1 = \qty{288.15}{K}$, find the best ratio, the efficiency and $w/(c_p T_1)$ at $\qty{1200}{K}$ and at $\qty{1644}{K}$. Check them on @fig:pwp-ex-best-ratio.
:::

::: figure fig:pwp-ex-best-ratio {fig=b2-04-ex-best-ratio width=0.82}
The net work of each kilogram of the ideal Brayton cycle, in units of $c_p T_1$, against the pressure ratio. The air enters at $\qty{288.15}{K}$, and the gas leaves the burner at $\qty{1200}{K}$, $\qty{1373}{K}$ or $\qty{1644}{K}$.
:::

::: exercise exr:pwp-exhaust-boiler (A boiler on the exhaust) {level=2 kind=estimation}
The OGT5-4000F sends out $\qty{724}{kg/s}$ of exhaust at $\qty{599}{°C}$ and burns fuel at $\qty{802}{MW}$ to make $\qty{329}{MW}$ [@omterra2026ogt5]. Take the exhaust as nitrogen, with $M = \qty{28.0}{g/mol}$. The JANAF tables give its enthalpy above $\qty{298.15}{K}$ as $\qty{17.34}{kJ/mol}$ at $\qty{872}{K}$ and $\qty{2.19}{kJ/mol}$ at $\qty{373}{K}$ [@chase1998]. (a) Find the heat that a boiler takes from the exhaust if it cools the gas to $\qty{100}{°C}$. (b) A steam cycle turns one third of that heat into work, a model value. Find the work, and the efficiency of the gas turbine and the steam cycle together.
:::

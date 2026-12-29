---
title: Summary
---

- The rated point. A split air conditioner of $\qty{3.5}{kW}$ takes $\qty{3.52}{kW}$ of heat from a room at $\qty{27}{°C}$ for $\qty{0.96}{kW}$ of electricity, and gives $\qty{4.48}{kW}$ to a street at $\qty{35}{°C}$ (@fig:bld-opening). Its $K_\mathrm{fr}$, which makers call the EER, is 3.67.
- The Carnot limit. Between the room and the street, $K_\mathrm{fr} \le 300.15/8 = 37.5$. A heat pump that warms a floor to $\qty{35}{°C}$ from air at $\qty{0}{°C}$ has $K_\mathrm{hp} \le 8.80$ (@ex:bld-carnot).
- The coils. The coil indoors must be colder than the room, and below its dew point to dry the air; the coil outdoors must be hotter than the street. With coils at $\qty{10}{°C}$ and $\qty{45}{°C}$ the lift is $\qty{35}{K}$ and the limit 8.09 (@fig:bld-ladder). The machine reaches 0.45 of it.
- A real machine. As the street warms from $\qty{20}{°C}$ to $\qty{40}{°C}$, the capacity falls from 4.01 to $\qty{3.36}{kW}$ and $K_\mathrm{fr}$ from 5.42 to 3.23 (@tbl:bld-daikin). Of the $\qty{3.52}{kW}$, $\qty{2.80}{kW}$ cools the air and the rest condenses water. The fans take $\qty{75}{W}$.
- Part load. The standard load is zero at $\qty{20}{°C}$ and the full capacity at $\qty{35}{°C}$ (@eq:bld-load). A machine of one speed loses by switching, with $\mathrm{PLF} = 1 - C_\mathrm{D}(1 - X)$ and $C_\mathrm{D} = 0.25$ (@eq:bld-plf). An inverter gains at part load, since its coils work across smaller gaps.
- The seasonal factor. The CSPF is the heat of a season over its electrical energy, a mean of the coefficients of the bins weighted by their heat, in which the inverses are averaged (@eq:bld-cspf). Low coefficients count more.
- The standard season. ISO 16358-1 has 1817 hours from $\qty{21}{°C}$ to $\qty{35}{°C}$; Nội Bài had 6494 such hours in 2024, and warmer ones (@fig:bld-bins). The machine of @tbl:bld-daikin, run at one speed, has a CSPF of 3.82 over the standard season and 3.79 over the year of Hanoi (@ex:bld-cspf).
- Labels. TCVN 7830:2021 gives one to five stars by the CSPF; a split machine below $\qty{4.5}{kW}$ needs 3.10 to be sold and 5.20 for five stars (@tbl:bld-tcvn). The European label uses SEER for cooling and SCOP for heating, on other bins.
- The season in money. For $\qty{2400}{kW.h}$ of cooling, a CSPF of 3.10 needs $\qty{774}{kW.h}$ and one of 5.00 needs $\qty{480}{kW.h}$ (@ex:bld-season).
- The U-value. $U = 1/(R_\mathrm{si} + \sum d_i/k_i + R_\mathrm{se})$, with $R_\mathrm{si} = 0.13$, or 0.17 for heat flowing down, and $R_\mathrm{se} = \qty{0.04}{m^2 K/W}$ (@eq:bld-u). Solid brick of $\qty{220}{mm}$ has $U = 2.11$; with $\qty{50}{mm}$ of foam it has 0.58 (@ex:bld-brick-wall).
- Windows. One pane has $U = 5.6$ and two have 2.9. In the sun, the light through the glass is the larger load, and the SHGC and shading outside count most.
- The sun on a roof. $T_\mathrm{sa} = T_\mathrm{o} + (aI - \varepsilon \Delta R)/h_\mathrm{o}$ (@eq:bld-sol-air). A bare concrete roof in air at $\qty{35}{°C}$ under $\qty{900}{W/m^2}$ reaches $\qty{56}{°C}$ and lets in $\qty{103}{W/m^2}$; white tile cuts it to 55, and $\qty{50}{mm}$ of foam to $\qty{20}{W/m^2}$ (@ex:bld-roof).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| coefficient of cooling | $K_\mathrm{fr}$ | $Q_\mathrm{c}/W_\mathrm{in}$ | 1 |
| Carnot limit of cooling | $K_\mathrm{fr}$ | $\le T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c})$ | 1 |
| standard load | $L$ | $\phi_{35}(t - 20)/(35 - 20)$ | $\mathrm{W}$ |
| part load factor | $\mathrm{PLF}$ | $1 - C_\mathrm{D}(1 - X)$ | 1 |
| cooling seasonal performance factor | $\mathrm{CSPF}$ | $\sum_j n_j L_j / \sum_j (n_j L_j/K_j)$ | 1 |
| U-value | $U$ | $1/(R_\mathrm{si} + \sum_i d_i/k_i + R_\mathrm{se})$ | $\mathrm{W/(m^2\,K)}$ |
| heat flow through a wall | $\dot Q$ | $UA(T_\mathrm{o} - T_\mathrm{i})$ | $\mathrm{W}$ |
| sol-air temperature | $T_\mathrm{sa}$ | $T_\mathrm{o} + (aI - \varepsilon \Delta R)/h_\mathrm{o}$ | $\mathrm{K}$ |

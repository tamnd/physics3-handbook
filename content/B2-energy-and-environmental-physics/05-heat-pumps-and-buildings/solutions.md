---
title: Solutions
---

## Check yourself

::: answer chk:bld-ready
1. $K_\mathrm{fr} = \qty{150}{W}/\qty{100}{W} = 1.5$.
2. $K_\mathrm{hp} = K_\mathrm{fr} + 1 = 2.5$. The machine gives out $\qty{250}{W}$.
3. $\qty{270}{K}/\qty{30}{K} = 9.0$.
4. The resistances add to $\qty{0.40}{K/W}$, so $\dot Q = \qty{8}{K}/\qty{0.40}{K/W} = \qty{20}{W}$.
:::

::: answer chk:bld-cop
1. $K_\mathrm{fr} = 3.68/0.89 = 4.13$ and $K_\mathrm{hp} = 5.13$. The street gets $3.68 + 0.89 = \qty{4.57}{kW}$.
2. $\qty{298.15}{K}/\qty{10}{K} = 29.8$.
3. Water condenses only on a surface below the dew point. A coil that is colder than the room but warmer than the dew point cools the air without drying it.
4. The coil outdoors must run hotter than the street, so on a hot day the lift between the coils grows. The liquid that reaches the throttle is then hotter, more of it boils in the throttle, and less is left to take heat from the room. Each kilogram of refrigerant carries less heat, and the compressor needs more work to raise it to the higher pressure.
:::

::: answer chk:bld-labels
1. $L = 3.52 \times 10/15 = \qty{2.35}{kW}$.
2. $\mathrm{PLF} = 1 - 0.25 \times 0.60 = 0.85$.
3. Let each bin carry the heat $Q$. The energy is $Q/3 + Q/6 = Q/2$, so the factor is $2Q/(Q/2) = 4$, not 4.5.
4. Three stars: 4.5 is at least 3.60 but below 4.80.
:::

::: answer chk:bld-walls
1. $R = 0.13 + 0.100/0.04 + 0.04 = \qty{2.67}{m^2 K/W}$, so $U = \qty{0.37}{W/(m^2 K)}$.
2. $\dot Q = 2 \times 15 \times 10 = \qty{300}{W}$.
3. $T_\mathrm{sa} = 35 + (0.86 \times 900 - 60)/25 = \qty{63.6}{°C}$.
4. Sunlight passes through clear glass, one pane or two. The second pane adds resistance to the flow driven by the difference of temperature, but it stops little of the light, so the SHGC barely changes.
:::

## Problems

::: answer exr:bld-street-heat
(a) $\qty{141}{kW}$ from the flats and $\qty{179}{kW}$ to the street. (b) 21 percent.
:::

::: solution exr:bld-street-heat
(a) $40 \times \qty{3.52}{kW} = \qty{141}{kW}$ comes out of the flats, and $40 \times \qty{4.48}{kW} = \qty{179}{kW}$ goes to the street. (b) The electricity is $40 \times \qty{0.96}{kW} = \qty{38}{kW}$, and $0.96/4.48 = 0.21$. The street gets the heat of the flats and the electricity too.
:::

::: answer exr:bld-dream-cop
(a) Yes, the limit is 37.5. (b) About $\qty{8.7}{K}$. (c) The two coils would have to share a gap of $\qty{0.7}{K}$, so the advert is not believable.
:::

::: solution exr:bld-dream-cop
(a) By @ex:bld-carnot the limit is 37.5, and 15 is below it. (b) The machine reaches $0.45 \times T_\mathrm{c}/\Delta T$. Setting this to 15 gives $\Delta T = 0.45 \times \qty{290}{K}/15 = \qty{8.7}{K}$. (c) The coil indoors must be colder than the room and the coil outdoors hotter than the street, so the lift between the coils is the $\qty{8}{K}$ of the air plus the two gaps. The gaps would add up to $\qty{0.7}{K}$, against about $\qty{27}{K}$ in @fig:bld-ladder. Coils that pass $\qty{3.5}{kW}$ across such small gaps would be dozens of times larger than any on sale. The claim must come from some other test, or be false.
:::

::: answer exr:bld-coil-size
(a) 10.6. (b) $K_\mathrm{fr} = 4.83$ and $\qty{0.73}{kW}$. (c) Most of its drying.
:::

::: solution exr:bld-coil-size
(a) The lift is $41 - 14 = \qty{27}{K}$, so the limit is $\qty{287.15}{K}/\qty{27}{K} = 10.6$. (b) $0.454 \times 10.64 = 4.83$, and $\qty{3.52}{kW}/4.83 = \qty{0.73}{kW}$, against $\qty{0.96}{kW}$ before. (c) The coil at $\qty{14}{°C}$ is only just below the dew point of $\qty{14.6}{°C}$, so little water condenses on it. The room is cooled but stays damp. Makers trade the two, and many let the user choose a drying mode that runs the coil colder.
:::

::: answer exr:bld-three-bins
(a) At $\qty{25}{°C}$: $\qty{1.17}{kW}$, 0.305, 0.826, 3.88. At $\qty{30}{°C}$: $\qty{2.35}{kW}$, 0.638, 0.909, 3.76. At $\qty{35}{°C}$: $\qty{3.52}{kW}$, 1.00, 1.00, 3.67. (b) $\qty{1995}{kW.h}$, $\qty{527}{kW.h}$ and a CSPF of 3.78. (c) Three stars.
:::

::: solution exr:bld-three-bins
(a) By @eq:bld-load, the loads are $3.52 \times 5/15 = \qty{1.17}{kW}$, $3.52 \times 10/15 = \qty{2.35}{kW}$ and $\qty{3.52}{kW}$. The capacities are 3.85, 3.68 and $\qty{3.52}{kW}$, so $X$ is 0.305, 0.638 and 1.00. By @eq:bld-plf, the factors are 0.826, 0.909 and 1.00. The coefficients at full load are 4.70, 4.13 and 3.67, so at part load they are 3.88, 3.76 and 3.67. (b) The heats are $600 \times 1.17 = \qty{704}{kW.h}$, $400 \times 2.35 = \qty{939}{kW.h}$ and $100 \times 3.52 = \qty{352}{kW.h}$, $\qty{1995}{kW.h}$ in all. The energies are $704/3.88 = 181.5$, $939/3.76 = 249.6$ and $352/3.67 = \qty{96.0}{kW.h}$, $\qty{527}{kW.h}$ in all. By @eq:bld-cspf, $\mathrm{CSPF} = 1995/527 = 3.78$. (c) It is at least 3.60 and below 4.80, so three stars.
:::

::: answer exr:bld-label-cost
(a) $\qty{417}{kW.h}$ and $\qty{288}{kW.h}$. (b) About $\qty{128}{kW.h}$, or 0.38 million đồng.
:::

::: solution exr:bld-label-cost
(a) Three stars need a CSPF of 3.60 and five stars 5.20. So $1500/3.60 = \qty{417}{kW.h}$ and $1500/5.20 = \qty{288}{kW.h}$. (b) The saving is $\qty{128}{kW.h}$, and $128 \times 3000 = 384000$ đồng, about 0.38 million đồng a year.
:::

::: answer exr:bld-hollow-wall
(a) $U = \qty{1.60}{W/(m^2 K)}$, $\qty{173}{W}$. (b) $U = \qty{0.66}{W/(m^2 K)}$, $\qty{72}{W}$. (c) Both. Solid brick lets in $\qty{228}{W}$, so the hollow brick saves 24 percent and the aerated concrete 69 percent.
:::

::: solution exr:bld-hollow-wall
The two layers of plaster add $2 \times 0.015/0.93 = \qty{0.032}{m^2 K/W}$ and the faces $\qty{0.17}{m^2 K/W}$. (a) $R = 0.17 + 0.032 + 0.220/0.52 = \qty{0.625}{m^2 K/W}$, so $U = \qty{1.60}{W/(m^2 K)}$ and $\dot Q = 1.60 \times 12 \times 9 = \qty{173}{W}$. (b) $R = 0.17 + 0.032 + 0.200/0.153 = \qty{1.509}{m^2 K/W}$, so $U = \qty{0.66}{W/(m^2 K)}$ and $\dot Q = \qty{72}{W}$. (c) The code asks for $R \ge \qty{0.56}{m^2 K/W}$, and both pass, the hollow brick only just. Solid brick has $U = \qty{2.11}{W/(m^2 K)}$ and lets in $2.11 \times 12 \times 9 = \qty{228}{W}$.
:::

::: answer exr:bld-metal-roof
(a) $U = \qty{4.76}{W/(m^2 K)}$. (b) Black: $\qty{63.6}{°C}$, $\qty{179}{W/m^2}$, $\qty{3.58}{kW}$. Light: $\qty{42.0}{°C}$, $\qty{76}{W/m^2}$, $\qty{1.52}{kW}$. (c) $\qty{0.98}{kW}$ and $\qty{0.41}{kW}$.
:::

::: solution exr:bld-metal-roof
(a) With the heat flowing down, $R = 0.17 + 0.04 = \qty{0.21}{m^2 K/W}$ and $U = \qty{4.76}{W/(m^2 K)}$. (b) By @eq:bld-sol-air, the black sheet has $T_\mathrm{sa} = 35 + (774 - 60)/25 = \qty{63.6}{°C}$, so $q = 4.76 \times 37.6 = \qty{179}{W/m^2}$ and $\qty{3.58}{kW}$ for the roof. The light sheet has $T_\mathrm{sa} = 35 + (234 - 60)/25 = \qty{42.0}{°C}$, $q = 4.76 \times 16.0 = \qty{76}{W/m^2}$ and $\qty{1.52}{kW}$. (c) $3.58/3.67 = \qty{0.98}{kW}$ and $1.52/3.67 = \qty{0.41}{kW}$. A tin of light paint saves more than half a kilowatt at noon. A ceiling with still air above it would save more.
:::

::: answer exr:bld-harmonic
(c) CSPF 4.0, arithmetic mean 4.5.
:::

::: hint exr:bld-harmonic
For (a), the heat of bin $j$ is $w_j = n_j L_j$ and its energy is $w_j/K_j$. Divide the sums, then divide top and bottom by $\sum_j w_j$. For (b), write $\sum_j w_j = \sum_j \sqrt{w_j K_j}\,\sqrt{w_j/K_j}$ and use the Cauchy-Schwarz inequality; equality needs every $K_j$ to be the same. For (c), the energy is $1000/6 + 1000/3 = \qty{500}{kW.h}$ for $\qty{2000}{kW.h}$ of heat. For (d), think of who pays for the electricity of the bin with the low coefficient.
:::

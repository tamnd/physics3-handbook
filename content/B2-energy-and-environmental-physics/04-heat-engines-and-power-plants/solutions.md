---
title: Solutions
---

## Check yourself

::: answer chk:pwp-ready
1. $\eta_\mathrm{C} = 1 - \qty{300}{K}/\qty{500}{K} = 0.40$.
2. With no work, $q = h_\mathrm{out} - h_\mathrm{in} = \qty{400}{kJ/kg} - \qty{100}{kJ/kg} = \qty{300}{kJ/kg}$.
3. $x = (6.00 - 0.649)/(8.149 - 0.649) = 5.351/7.500 = 0.713$.
4. $T = \qty{300}{K} \times 10^{0.4} = \qty{300}{K} \times 2.512 = \qty{754}{K}$.
:::

::: answer chk:pwp-carnot-limit
1. $1 - \qty{303.15}{K}/\qty{873.15}{K} = 0.653$.
2. The steam cannot be as hot as the flame. The steel of the tubes and the blades must last for decades, so the steam stays far below the flame. The steam is what does the work.
3. $1 - \sqrt{303.15/873.15} = 1 - 0.589 = 0.411$.
4. Smaller. The higher heating value is the larger amount of heat, so the same electricity is a smaller share of it.
:::

::: answer chk:pwp-rankine
1. The water takes in work in the pump and gives out work in the turbine.
2. $w_\mathrm{p} = \qty{0.001}{m^3/kg} \times (\qty{15000}{kPa} - \qty{5}{kPa}) = \qty{15.0}{kJ/kg}$.
3. $\eta = 1 - \qty{310}{K}/\qty{550}{K} = 0.436$.
4. Reheat raises the entropy of the steam before its last expansion. The ideal turbine keeps the entropy. So the steam reaches the pressure of the condenser further to the right in the dome, where more of it is vapour.
:::

::: answer chk:pwp-brayton
1. $\eta = 1 - 10^{-0.2857} = 1 - 0.518 = 0.482$.
2. No. By @eq:pwp-brayton it depends only on $r_p$ and $\gamma$.
3. $w_\mathrm{c}/w_\mathrm{t} = T_2/T_3 = \qty{600}{K}/\qty{1500}{K} = 0.40$.
4. $r_p = 4^{1.4/0.8} = 4^{1.75} = 11.3$.
:::

::: answer chk:pwp-combined
1. $\eta = 0.38 + 0.35 \times 0.62 = 0.597$.
2. $\eta = 0.38 + 0.85 \times 0.35 \times 0.62 = 0.564$.
3. Heat flows only from hot to cold, so the gas must stay hotter than the water at each point of the boiler. Where the water starts to boil, the gas must still be hotter than the boiling point. Below that point the gas only warms the liquid that will become this steam, and that liquid takes too little heat to cool the gas to the air.
4. $\eta_\mathrm{C} = 1 - \qty{300}{K}/\qty{1800}{K} = 0.833$.
:::

::: answer chk:pwp-cooling
1. $\eta = 3600/7200 = 0.50$.
2. $\dot m = \qty{6.0e8}{W}/(\qty{4180}{J/(kg K)} \times \qty{10}{K}) = \qty{1.44e4}{kg/s}$.
3. The coal plant. For each unit of electricity it gives out $1/0.38 - 1 = 1.6$ units of heat, and the combined cycle only $1/0.60 - 1 = 0.67$. Part of that goes up the stack of the combined cycle, and only its steam cycle has a condenser.
4. Its turbine stops at a higher pressure, so the steam gives out its heat at about $\qty{100}{°C}$ instead of $\qty{46}{°C}$. A cycle that gives out its heat at a higher temperature turns a smaller share of its heat into work, by @eq:pwp-mean-temp.
:::

## Problems

::: answer exr:pwp-older-plant
(a) $\eta_\mathrm{C} = 0.626$, $\eta_\mathrm{CA} = 0.389$. (b) 58 percent of the Carnot efficiency and 93 percent of the Curzon-Ahlborn efficiency.
:::

::: solution exr:pwp-older-plant
(a) $T_\mathrm{h} = \qty{811.15}{K}$ and $T_\mathrm{c} = \qty{303.15}{K}$, so $T_\mathrm{c}/T_\mathrm{h} = 0.3737$. Then $\eta_\mathrm{C} = 1 - 0.3737 = 0.626$ and $\eta_\mathrm{CA} = 1 - \sqrt{0.3737} = 1 - 0.6113 = 0.389$. (b) $0.36/0.626 = 0.58$ and $0.36/0.389 = 0.93$. Like the plants of @tbl:pwp-plants, it lies far below the Carnot limit and a little below the endoreversible efficiency.
:::

::: answer exr:pwp-flame
(a) $\qty{381.4}{kJ}$ at $\qty{2400}{K}$ and $\qty{401.3}{kJ}$ at $\qty{2500}{K}$. (b) About $\qty{2461}{K}$. (c) 0.877. (d) $\bar T = \qty{946}{K}$; at most 0.68 of each joule. (e) The flame gives heat to the walls as it burns, and a furnace uses extra air.
:::

::: solution exr:pwp-flame
(a) The gas is 1 mole of carbon dioxide and 3.76 moles of nitrogen. At $\qty{2400}{K}$ its enthalpy is $115.779 + 3.76 \times 70.640 = \qty{381.4}{kJ}$. At $\qty{2500}{K}$ it is $121.917 + 3.76 \times 74.296 = \qty{401.3}{kJ}$. (b) With no loss, the gas takes all the $\qty{393.5}{kJ}$. The step of $\qty{100}{K}$ adds $\qty{19.9}{kJ}$, and $\qty{393.5}{kJ} - \qty{381.4}{kJ} = \qty{12.1}{kJ}$ of it is needed, so $T = \qty{2400}{K} + 0.609 \times \qty{100}{K} = \qty{2461}{K}$. This is the $\qty{2460}{K}$ of Section 1. (c) $1 - 303.15/2461 = 0.877$. This holds only for the first joule, which leaves the gas at its hottest. (d) The gas gives the heat $Q = C (T_\mathrm{h} - T_\mathrm{c})$. It loses the entropy $\int C\,\mathrm{d}T/T = C \ln(T_\mathrm{h}/T_\mathrm{c})$. A reversible engine makes no entropy, so it must give the river at least $T_\mathrm{c} C \ln(T_\mathrm{h}/T_\mathrm{c})$. The work is then at most $Q (1 - T_\mathrm{c}/\bar T)$, with $\bar T = Q/[C \ln(T_\mathrm{h}/T_\mathrm{c})] = (T_\mathrm{h} - T_\mathrm{c})/\ln(T_\mathrm{h}/T_\mathrm{c})$. For $T_\mathrm{h} = \qty{2160}{K}$, $\bar T = \qty{1856.85}{K}/1.9637 = \qty{946}{K}$, and the work is at most $1 - 303.15/946 = 0.68$ of the heat. (e) The burning gas sends heat to the tubes in the walls while it burns. The furnace also uses about 20 percent more air than it needs, and that air must be heated too.
:::

::: answer exr:pwp-hotter-steam
(a) $\qty{6.57e-4}{J/K}$ and $\qty{0.199}{J}$. (b) $\qty{5.05e-4}{J/K}$ and $\qty{0.153}{J}$. (c) Hotter steam takes the heat across a smaller gap, so less work is lost in the boiler.
:::

::: solution exr:pwp-hotter-steam
(a) At $\qty{893.15}{K}$, $S_\mathrm{made} = \qty{1}{J}/\qty{893.15}{K} - \qty{1}{J}/\qty{2160}{K} = (11.196 - 4.630) \times \qty{1e-4}{J/K} = \qty{6.57e-4}{J/K}$. By T1, @eq:ent-lost-work, $W_\mathrm{lost} = \qty{303.15}{K} \times \qty{6.57e-4}{J/K} = \qty{0.199}{J}$. (b) At $\qty{1033.15}{K}$, $S_\mathrm{made} = (9.679 - 4.630) \times \qty{1e-4}{J/K} = \qty{5.05e-4}{J/K}$, and $W_\mathrm{lost} = \qty{0.153}{J}$. (c) The loss falls from $\qty{0.221}{J}$ to $\qty{0.199}{J}$ and $\qty{0.153}{J}$ for each joule. The flame stays the same, but the heat crosses a smaller difference of temperature.
:::

::: answer exr:pwp-heating-values
(a) 1.039. (b) 43.3 percent.
:::

::: solution exr:pwp-heating-values
(a) The same electricity is 0.386 of the higher value and 0.401 of the lower. So the higher value is $0.401/0.386 = 1.039$ times the lower. (b) $0.45/1.039 = 0.433$, or 43.3 percent. The plant is the same; only the measure of the heat changes.
:::

::: answer exr:pwp-pump-25
(a) $\qty{25.2}{kJ/kg}$. (b) 1.7 percent.
:::

::: solution exr:pwp-pump-25
(a) By @eq:pwp-pump, $w_\mathrm{p} = \qty{0.00101027}{m^3/kg} \times (\qty{25000}{kPa} - \qty{10}{kPa}) = \qty{25.2}{kJ/kg}$. (b) $25.2/1479.0 = 0.017$. The pump needs two and a half times the work of @ex:pwp-rankine, yet still less than 2 percent of the work of the turbine.
:::

::: answer exr:pwp-cold-sea
(a) 0.773. (b) $w_\mathrm{p} = \qty{10.05}{kJ/kg}$, $w_\mathrm{t} = \qty{1363.4}{kJ/kg}$, $q_\mathrm{in} = \qty{3227.3}{kJ/kg}$. (c) 0.419, against 0.402.
:::

::: solution exr:pwp-cold-sea
(a) The turbine keeps $s = \qty{6.5995}{kJ/(kg K)}$, so $x_4 = (6.5995 - 0.4762)/(8.3938 - 0.4762) = 6.1233/7.9176 = 0.7734$. (b) By @eq:pwp-mix-state, $h_4 = 137.75 + 0.7734 \times 2422.98 = \qty{2011.7}{kJ/kg}$, so $w_\mathrm{t} = 3375.13 - 2011.7 = \qty{1363.4}{kJ/kg}$. The pump needs $0.00100533 \times 9995 = \qty{10.05}{kJ/kg}$, so $h_2 = \qty{147.80}{kJ/kg}$ and $q_\mathrm{in} = 3375.13 - 147.80 = \qty{3227.3}{kJ/kg}$. (c) $\eta = (1363.4 - 10.05)/3227.3 = 0.419$. The colder condenser gains 1.7 points, since it gives out the heat at $\qty{306}{K}$ instead of $\qty{319}{K}$.
:::

::: answer exr:pwp-600
(a) $x_4 = 0.834$, $h_4 = \qty{2187.0}{kJ/kg}$. (b) 0.417. (c) $\qty{547.4}{K}$.
:::

::: solution exr:pwp-600
(a) $x_4 = (6.9045 - 0.6492)/(8.1488 - 0.6492) = 6.2553/7.4996 = 0.8341$, and $h_4 = 191.81 + 0.8341 \times 2392.05 = \qty{2187.0}{kJ/kg}$. (b) $w_\mathrm{t} = 3625.76 - 2187.0 = \qty{1438.8}{kJ/kg}$ and $q_\mathrm{in} = 3625.76 - 201.90 = \qty{3423.9}{kJ/kg}$. With the pump of @ex:pwp-rankine, $\eta = (1438.8 - 10.09)/3423.9 = 0.417$. (c) $\bar T_\mathrm{h} = \qty{3423.9}{kJ/kg}/\qty{6.2553}{kJ/(kg K)} = \qty{547.4}{K}$, up from $\qty{533.3}{K}$. The steam at the exit is also drier, 0.834 against 0.793.
:::

::: answer exr:pwp-reheat
(a) About $\qty{261}{°C}$. (b) $x_6 = 0.905$, $h_6 = \qty{2355.7}{kJ/kg}$. (c) $w_\mathrm{t} = \qty{1556.9}{kJ/kg}$, $q_\mathrm{in} = \qty{3710.7}{kJ/kg}$, $\eta = 0.417$. (d) Far drier steam at the exit and more work from each kilogram; only a little more efficiency.
:::

::: solution exr:pwp-reheat
(a) State 4 lies on the line of $\qty{2}{MPa}$ a little above the right edge of the dome, which is at $\qty{212}{°C}$ at this pressure, near $\qty{261}{°C}$. (b) $x_6 = (7.4337 - 0.6492)/7.4996 = 0.9046$, and $h_6 = 191.81 + 0.9046 \times 2392.05 = \qty{2355.7}{kJ/kg}$. (c) The first turbine gives $3375.13 - 2930.74 = \qty{444.4}{kJ/kg}$ and the second $3468.24 - 2355.7 = \qty{1112.5}{kJ/kg}$, $\qty{1556.9}{kJ/kg}$ in all. The heat in is $(3375.13 - 201.90) + (3468.24 - 2930.74) = \qty{3710.7}{kJ/kg}$. Then $\eta = (1556.9 - 10.09)/3710.7 = 0.417$. (d) The share of vapour at the exit rises from 0.793 to 0.905, and each kilogram gives 21 percent more work. The efficiency gains only 1.5 points. The reheat adds $\qty{537.5}{kJ/kg}$, only 14 percent of the heat, so the mean temperature of the heat input rises only from $\qty{533.3}{K}$ to $\qty{546.9}{K}$.
:::

::: answer exr:pwp-netl-chain
(a) 0.463. (b) 0.386. (c) 0.396.
:::

::: solution exr:pwp-netl-chain
(a) One kilowatt-hour is $\qty{3600}{kJ}$, so $\eta = 3600/7770 = 0.463$. (b) $0.881 \times 0.463 \times 650/687 = 0.386$. (c) The net output would be $\qty{687}{MW} - \qty{20}{MW} = \qty{667}{MW}$, and $0.881 \times 0.463 \times 667/687 = 0.396$. The own use costs a point of efficiency.
:::

::: answer exr:pwp-vietnam-coal
(a) 0.327. (b) 82 percent, a saving of 18 percent. (c) The two sources count in different ways, and a fleet has many kinds of unit.
:::

::: solution exr:pwp-vietnam-coal
(a) $\qty{129.8}{TW h} = 129.8 \times \qty{3600}{TJ} = \qty{467280}{TJ}$, and $467280/1430323 = 0.327$. (b) $0.327/0.40 = 0.817$, so the same electricity would need 82 percent of the coal. (c) The heat of the balance leaves out the latent heat of the water in the smoke, which makes the ratio look larger. The electricity includes the plants' own use, which also makes it look larger. And the fleet mixes old and new units, run at full and part load.
:::

::: answer exr:pwp-ratio-10
(a) $T_2 = \qty{556.3}{K}$, $T_4 = \qty{851.5}{K}$. (b) 0.482. (c) 0.338.
:::

::: solution exr:pwp-ratio-10
(a) $r_p^{0.2857} = 10^{0.2857} = 1.9307$, so $T_2 = \qty{288.15}{K} \times 1.9307 = \qty{556.3}{K}$ and $T_4 = \qty{1644}{K}/1.9307 = \qty{851.5}{K}$. (b) $\eta = 1 - 1/1.9307 = 0.482$. (c) $w_\mathrm{c}/w_\mathrm{t} = T_2/T_3 = 556.3/1644 = 0.338$. The lower ratio costs efficiency, but the compressor takes less of the work than at $r_p = 20$, where it took 0.41.
:::

::: answer exr:pwp-cool-gas
(a) 0.453. (b) 0.392. (c) The compressor takes 0.41 of the ideal work of the turbine at $\qty{1644}{K}$, but 0.57 at $\qty{1200}{K}$.
:::

::: solution exr:pwp-cool-gas
The ideal compressor gives $T_2 = \qty{678.2}{K}$, so it needs $c_p \times \qty{390.0}{K}$. The real one needs $c_p \times \qty{433.4}{K}$ and leaves the air at $\qty{721.5}{K}$. (a) The ideal turbine falls by $1644.15 - 1644.15/2.3535 = \qty{945.6}{K}$, the real one by $\qty{851.0}{K}$. The heat in is $c_p \times (1644.15 - 721.5) = c_p \times \qty{922.6}{K}$. So $\eta = (851.0 - 433.4)/922.6 = 0.453$. (b) The ideal turbine falls by $1200 - 1200/2.3535 = \qty{690.1}{K}$, the real one by $\qty{621.1}{K}$. The heat in is $c_p \times \qty{478.5}{K}$, so $\eta = (621.1 - 433.4)/478.5 = 0.392$. (c) The ideal efficiency is 0.575 in both cases. The losses of the machines are shares of their works. At $\qty{1200}{K}$ the back work is $678.2/1200 = 0.57$ of the work of the turbine, against 0.41 at $\qty{1644}{K}$. The net work is a small difference of two large works, so the same losses eat a larger share of it.
:::

::: answer exr:pwp-best-ratio
(d) At $\qty{1200}{K}$: $r_p = 12.1$, $\eta = 0.510$, $w = 1.08\,c_p T_1$. At $\qty{1644}{K}$: $r_p = 21.1$, $\eta = 0.581$, $w = 1.93\,c_p T_1$.
:::

::: hint exr:pwp-best-ratio
For (a), write $T_2 = kT_1$ and $T_4 = T_3/k$, so $w/c_p = T_3 - T_3/k - kT_1 + T_1$. Set the derivative with respect to $k$ to zero. For (b), use $k = r_p^{(\gamma-1)/\gamma}$ from @der:pwp-brayton and solve for $r_p$. For (c), put $k = \sqrt{T_3/T_1}$ back into $w$ and look for a perfect square. For (d), $T_3/T_1 = 4.165$ and $5.706$.
:::

::: answer exr:pwp-exhaust-boiler
(a) About $\qty{392}{MW}$. (b) About $\qty{131}{MW}$ of work, and 0.57 for the pair.
:::

::: solution exr:pwp-exhaust-boiler
(a) Each mole gives $\qty{17.34}{kJ} - \qty{2.19}{kJ} = \qty{15.15}{kJ}$, or $\qty{15.15}{kJ}/\qty{0.0280}{kg} = \qty{541}{kJ/kg}$. For $\qty{724}{kg/s}$ that is $\qty{392}{MW}$. (b) One third is $\qty{131}{MW}$. The pair makes $\qty{329}{MW} + \qty{131}{MW} = \qty{460}{MW}$ from $\qty{802}{MW}$ of fuel, so $\eta = 460/802 = 0.57$. The gas turbine by itself reaches 0.41. Section 4 follows this idea.
:::

::: answer exr:pwp-older-pair
(a) 0.579. (b) About a third, 0.326.
:::

::: solution exr:pwp-older-pair
(a) By @eq:pwp-combined, $\eta = 0.39 + 0.86 \times 0.36 \times 0.61 = 0.39 + 0.189 = 0.579$. (b) For the same electricity, the fuel falls in the ratio $0.39/0.579 = 0.674$. The pair saves $1 - 0.674 = 0.326$ of the fuel, about a third.
:::

::: answer exr:pwp-hl-pair
(a) Fuel $\qty{1379}{MW}$, exhaust $\qty{786}{MW}$. (b) $\qty{287}{MW}$ and 0.638. (c) $r\,\eta_2 = 0.365$, against 0.330 for the OGT5-4000F; $\eta_2 = 0.41$. (d) A hotter exhaust makes hotter steam.
:::

::: solution exr:pwp-hl-pair
(a) The gas turbine burns fuel at $\qty{593}{MW}/0.43 = \qty{1379}{MW}$. Its exhaust carries $\qty{1379}{MW} - \qty{593}{MW} = \qty{786}{MW}$. (b) The steam turbine gives $\qty{880}{MW} - \qty{593}{MW} = \qty{287}{MW}$, and the pair reaches $880/1379 = 0.638$, close to the 64 percent of the maker. (c) The steam turbine turns $287/786 = 0.365$ of the heat of the exhaust into work. In @ex:pwp-combined it turned $156/473 = 0.330$. With $r = 0.88$, $\eta_2 = 0.365/0.88 = 0.41$. (d) The exhaust leaves at $\qty{670}{°C}$ instead of $\qty{599}{°C}$. The steam can then be hotter, and it takes in its heat at a higher mean temperature, so by @eq:pwp-mean-temp the steam cycle is more efficient. The gas turbine itself is also better, 43 percent against 41.
:::

::: answer exr:pwp-boiler-pressure
(a) 0.587 at $\qty{2}{MPa}$ and 0.600 at $\qty{10}{MPa}$. (b) 0.81 and 0.75. (c) Its steam takes in heat at a lower mean temperature.
:::

::: solution exr:pwp-boiler-pressure
(a) At $\qty{2}{MPa}$ the pair gives $\qty{329}{MW} + \qty{142}{MW} = \qty{471}{MW}$, and $471/802 = 0.587$. At $\qty{10}{MPa}$ it gives $\qty{481}{MW}$, and $481/802 = 0.600$. (b) $r = 384/473 = 0.81$ and $355/473 = 0.75$. (c) At $\qty{2}{MPa}$ the water boils at $\qty{212}{°C}$, and most of its heat goes in near that temperature. Its cycle turns only 0.371 of that heat into work, against 0.429 at $\qty{10}{MPa}$ (@eq:pwp-mean-temp). The extra heat of 8 percent does not make up for an efficiency lower by 14 percent. Real plants boil at three pressures to get both gains.
:::

::: answer exr:pwp-brayton-means
(a) $\bar T_\mathrm{c} = (T_4 - T_1)/\ln(T_4/T_1)$. (b) $\bar T_\mathrm{c}/\bar T_\mathrm{h} = T_1/T_2$. (c) $\bar T_\mathrm{h} = \qty{1091}{K}$, $\bar T_\mathrm{c} = \qty{463}{K}$, $\eta = 0.575$. (d) The pair gives out its heat at $\qty{306}{K}$ instead of a mean of $\qty{463}{K}$.
:::

::: solution exr:pwp-brayton-means
(a) At constant pressure each kilogram takes in $\mathrm{d}q = c_p\,\mathrm{d}T$, and its entropy grows by $\mathrm{d}s = c_p\,\mathrm{d}T/T$. So $q_\mathrm{in} = c_p(T_3 - T_2)$ and $\Delta s = c_p \ln(T_3/T_2)$. The mean temperature is $\bar T_\mathrm{h} = q_\mathrm{in}/\Delta s = (T_3 - T_2)/\ln(T_3/T_2)$. In the same way, the heat given out from 4 to 1 has $\bar T_\mathrm{c} = (T_4 - T_1)/\ln(T_4/T_1)$. (b) Both adiabatic steps change the temperature by the same factor $r_p^{(\gamma-1)/\gamma}$, so $T_3/T_2 = T_4/T_1$, and the two logarithms are equal. Then $\bar T_\mathrm{c}/\bar T_\mathrm{h} = (T_4 - T_1)/(T_3 - T_2)$. With $T_4 = T_3 T_1/T_2$ the top is $T_1(T_3 - T_2)/T_2$, so $\bar T_\mathrm{c}/\bar T_\mathrm{h} = T_1/T_2 = r_p^{(1-\gamma)/\gamma}$, and $1 - \bar T_\mathrm{c}/\bar T_\mathrm{h}$ is @eq:pwp-brayton. (c) $T_2 = \qty{288.15}{K} \times 20^{0.2857} = \qty{678.2}{K}$ and $T_4 = \qty{1644}{K}/2.354 = \qty{698.5}{K}$. Then $\bar T_\mathrm{h} = 965.8/\ln 2.424 = \qty{1091}{K}$ and $\bar T_\mathrm{c} = 410.4/\ln 2.424 = \qty{463}{K}$, so $\eta = 1 - 463/1091 = 0.575$. (d) The gas turbine gives out its heat at a mean of $\qty{463}{K}$, far above the air. A steam cycle on the exhaust takes that heat and gives it out at $\qty{306}{K}$. An ideal pair that kept $\bar T_\mathrm{h}$ would reach $1 - 306/1091 = 0.72$ (Section 4).
:::

::: answer exr:pwp-heat-rates
(a) $\qty{10900}{kJ/(kW h)}$, $\qty{7200}{kJ/(kW h)}$ and $\qty{5610}{kJ/(kW h)}$. (b) $\qty{39.3}{PJ}$ and $\qty{25.9}{PJ}$; the better plant saves $\qty{13.4}{PJ}$ a year.
:::

::: solution exr:pwp-heat-rates
(a) By @eq:pwp-heat-rate, $3600/0.33 = 10900$, $3600/0.50 = 7200$ and $3600/0.6418 = 5610$, all in kJ/(kW h). (b) The plant makes $\qty{600}{MW} \times \qty{6000}{h} = \qty{3.6e9}{kW h}$ a year. At 0.33 that costs $\qty{3.6e9}{kW h} \times \qty{10909}{kJ/(kW h)} = \qty{3.93e13}{kJ} = \qty{39.3}{PJ}$ of fuel, and at 0.50 it costs $\qty{25.9}{PJ}$. The better plant saves $\qty{13.4}{PJ}$, a third of the fuel.
:::

::: answer exr:pwp-river-summer
(a) $\qty{2.0}{K}$. (b) About $\qty{0.76}{GW}$. (c) For example a cooling tower, or a second outlet that sends warm water further downstream.
:::

::: solution exr:pwp-river-summer
(a) The river carries $\qty{1.5e5}{kg/s}$, so by @eq:pwp-cooling-flow it warms by $\qty{1.24e9}{W}/(\qty{4180}{J/(kg K)} \times \qty{1.5e5}{kg/s}) = \qty{1.98}{K}$. (b) For $\qty{1.5}{K}$ the condenser may send at most $\qty{4180}{J/(kg K)} \times \qty{1.5e5}{kg/s} \times \qty{1.5}{K} = \qty{0.94}{GW}$. That is $0.94/1.24 = 0.76$ of its heat at full output, so the plant may send out about $\qty{0.76}{GW}$. (c) The plant can send part of its heat to a cooling tower, which gives it to the air. It can also sell heat to a town or a factory, if one is near. A better plant gives less heat for each unit of electricity, but that cannot be done in one summer.
:::

::: answer exr:pwp-tower-water
(a) $\qty{100}{kg/s}$. (b) $\qty{0.74}{kg}$ for each kilowatt hour, against about $\qty{1.8}{kg}$ for the coal plant.
:::

::: solution exr:pwp-tower-water
(a) $\qty{2.43e8}{W}/\qty{2.43e6}{J/kg} = \qty{100}{kg/s}$. (b) In one hour the tower loses $\qty{3.6e5}{kg}$ and the plant sends out $\qty{4.85e5}{kW h}$, so it loses $\qty{0.74}{kg/(kW h)}$. The coal plant of Section 5 loses $\qty{512}{kg/s}$ for $\qty{1.0}{GW}$, or $\qty{1.8}{kg/(kW h)}$. The combined cycle loses about 40 percent as much, since it is more efficient and only its steam cycle has a condenser.
:::

::: answer exr:pwp-chp-town
(a) $\qty{165}{MW}$ of electricity, $\qty{335}{MW}$ of heat, $\qty{568}{MW}$ of fuel. (b) $\qty{839}{MW}$; it saves 0.32. (c) $\qty{461}{MW}$, less than either.
:::

::: solution exr:pwp-chp-town
(a) The electricity is $0.330 \times \qty{500}{MW} = \qty{165}{MW}$ and the heat $0.670 \times \qty{500}{MW} = \qty{335}{MW}$. The fuel is $\qty{500}{MW}/0.88 = \qty{568}{MW}$. (b) The condensing plant needs $\qty{165}{MW}/0.402 = \qty{410}{MW}$ of heat in its steam, or $\qty{466}{MW}$ of fuel. The boiler in the town needs $\qty{335}{MW}/0.90 = \qty{372}{MW}$. Together that is $\qty{839}{MW}$, and the plant of combined heat and power saves $1 - 568/839 = 0.32$ of it. (c) The heat pump needs $\qty{335}{MW}/3 = \qty{112}{MW}$ of electricity. The combined cycle makes $\qty{165}{MW} + \qty{112}{MW} = \qty{277}{MW}$ from $\qty{277}{MW}/0.60 = \qty{461}{MW}$ of fuel. That beats the plant of combined heat and power, because the combined cycle takes in its heat far hotter and the heat pump takes most of the heat from outside. It needs a heat pump that keeps a COP of 3 in winter.
:::

::: answer exr:pwp-two-units
(a) 0.363. (b) 0.379. (c) $\qty{3552}{GJ}$. (d) The sum of the fuel is $2H_0 + b(P_1 + P_2)$.
:::

::: solution exr:pwp-two-units
(a) Both units burn $2 \times \qty{148}{GJ} + \qty{9.07}{GJ/(MW h)} \times \qty{350}{MW} = \qty{3470}{GJ}$ in each hour, so $\eta = 3.6 \times 350/3470 = 0.363$. Each unit runs at 44 percent of its full load, inside the range of the fit. (b) One unit burns $\qty{148}{GJ} + \qty{3174}{GJ} = \qty{3322}{GJ}$, so $\eta = 1260/3322 = 0.379$. (c) Each hour saves $H_0 = \qty{148}{GJ}$, and a day $24 \times \qty{148}{GJ} = \qty{3552}{GJ}$. A unit that stands still cools down, and a start costs fuel too, so the saving is smaller if the unit must start again soon. (d) Two running units burn $(H_0 + bP_1) + (H_0 + bP_2) = 2H_0 + b(P_1 + P_2)$, which depends only on the total load. Only stopping a unit saves its $H_0$. Real fuel lines bend a little, and operators share the load by the slope of each line.
:::

::: answer exr:pwp-hot-air
(a) $\qty{258.2}{MW}$ and 0.466 at $\qty{5}{°C}$; $\qty{250.0}{MW}$ and 0.460 at $\qty{46}{°C}$. (b) 13 percent. (c) See the solution.
:::

::: solution exr:pwp-hot-air
(a) At $\qty{5}{°C}$, $P = 259.2 - 1.0 = \qty{258.2}{MW}$ and $\eta = 0.4672 - 0.0008 = 0.466$. At $\qty{46}{°C}$, $P = 259.2 - 9.2 = \qty{250.0}{MW}$ and $\eta = 0.4672 - 0.0074 = 0.460$. (b) At fixed pressure the density goes as $1/T$, so the mass falls in the ratio $278.15/319.15 = 0.872$, by 13 percent. (c) A bare gas turbine loses more than its mass of air, since each kilogram also gives less net work. So the unit cannot be at the limit of its machine on cool days. Its output may be held at a cap, set by the generator, the steam turbine or the operator, and the cap is near $\qty{259}{MW}$. Many gas turbines in hot places also cool the air at their inlet by spraying water into it, which brings back part of the mass. Last, the fit keeps only the hours at $\qty{250}{MW}$ or more, so it drops the hot hours in which the unit could not reach that. For these reasons the fit may show far less loss than the bare machine has.
:::

::: answer exr:pwp-lab-heat-rate
(a) $\qty{9450}{kJ/(kW h)}$ for the coal unit and $\qty{7710}{kJ/(kW h)}$ for the combined cycle. (b) 8960 and 7310 British thermal units for each kilowatt hour. (c) $\qty{6920}{kJ/(kW h)}$.
:::

::: solution exr:pwp-lab-heat-rate
(a) $3600/0.381 = 9450$ and $3600/0.467 = 7710$, in kJ/(kW h). (b) $3412/0.381 = 8960$ and $3412/0.467 = 7310$. (c) $3600/0.52 = 6920$. The same plant thus has two heat rates, $\qty{7710}{kJ/(kW h)}$ and $\qty{6920}{kJ/(kW h)}$, by the heating value. Both are gross.
:::

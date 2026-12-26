---
title: Solutions
---

## Check yourself

::: answer chk:wth-ready
1. The mass is the pressure divided by $g$: $\qty{101000}{Pa}/\qty{9.81}{m/s^2} = \qty{1.03e4}{kg}$, about ten tonnes on each square metre.
2. By @eq:gas-partial, $p_\mathrm{v} = 0.03 \times \qty{1000}{hPa} = \qty{30}{hPa}$.
3. Near $\qty{4}{kPa}$. The data give $\qty{4.25}{kPa}$.
4. $e^x = 3$, so $x = \ln 3 = 1.10$.
:::

::: answer chk:wth-pressure
1. At $\qty{30}{°C}$ the scale height is $H = \qty{8874}{m}$. By @eq:wth-sea-level, $p = \qty{1008.0}{hPa} \times e^{-30/8874} = \qty{1004.6}{hPa}$. The reading falls by about $\qty{0.11}{hPa}$ for each metre.
2. Not from these two readings. The daily tide lowers the pressure by 3 to $\qty{5}{hPa}$ from 10:00 to 16:00, depending on the month (@fig:wth-tide). A fall of $\qty{4}{hPa}$ is about what the tide gives. Compare the reading at 16:00 with the reading at 16:00 the day before.
3. Stations stand at different heights. A station $\qty{100}{m}$ higher reads about $\qty{11}{hPa}$ less on the same day, more than the gap between a high and a low. The sea-level pressure takes the height out, so the map shows only the weather.
:::

::: answer chk:wth-humidity
1. By @eq:wth-rh, $\varphi = 15.8/31.7 = 0.498$, so $50\,\%$.
2. No. The dew point stayed near $\qty{24}{°C}$ to $\qty{26}{°C}$ all day, so the vapour pressure hardly changed. The air warmed from $\qty{26}{°C}$ to $\qty{35}{°C}$, and the saturation pressure nearly doubled. The same vapour was a smaller fraction of it.
3. In July the dew point in Hanoi is near $\qty{25}{°C}$, far above the $\qty{8}{°C}$ of the can. The air next to the can cools below its dew point, and water forms. In the cold surge the dew point of $\qty{4}{°C}$ is below the temperature of the can, so the air next to it does not reach saturation.
:::

::: answer chk:wth-lapse
1. By @eq:wth-dry-lapse, $T = 33 - 9.76 \times 1.5 = \qty{18.4}{°C}$.
2. By @eq:wth-cloud-base, $z_\mathrm{b} = \qty{125}{m/K} \times \qty{8}{K} = \qty{1000}{m}$.
3. The walls of the bottle hold its volume fixed. The air inside cannot expand, so it does no work and keeps its temperature. The pressure difference across the walls grows instead. A parcel has no walls: it expands until its pressure matches the air around it, and the work of that expansion cools it.
:::

## Problems

::: answer exr:wth-dalat
(a) $\qty{8520}{m}$. (b) $\qty{1014}{hPa}$. (c) $16\,\%$.
:::

::: solution exr:wth-dalat
(a) At $T = \qty{291.15}{K}$,
$$ H = \frac{RT}{Mg} = \frac{\const{R} \times \qty{291.15}{K}}{\qty{0.02896}{kg/mol} \times \qty{9.807}{m/s^2}} = \qty{8520}{m} . $$

(b) By @eq:wth-sea-level, $p_0 = \qty{850}{hPa} \times e^{1500/8520} = \qty{850}{hPa} \times 1.1925 = \qty{1014}{hPa}$. That is a normal reading for a calm day.

(c) The column above Đà Lạt presses with $\qty{850}{hPa}$ out of $\qty{1014}{hPa}$. So $1 - 850/1014 = 0.16$ of the air, $16\,\%$, lies below the town.
:::

::: answer exr:wth-air-mass
(a) $\qty{10330}{kg}$ and $\qty{10040}{kg}$. (b) $2.8\,\%$. (c) $\qty{1.7e5}{N}$; the air inside the house presses back with the same pressure.
:::

::: solution exr:wth-air-mass
(a) The mass above each square metre is $p/g$:
$$ \frac{\qty{101300}{Pa}}{\qty{9.807}{m/s^2}} = \qty{10330}{kg} , \qquad \frac{\qty{98500}{Pa}}{\qty{9.807}{m/s^2}} = \qty{10040}{kg} . $$

(b) The difference is $\qty{290}{kg}$, which is $290/10330 = 2.8\,\%$ of the column.

(c) The pressure falls by $\qty{2800}{Pa}$, so the force on the roof falls by $\qty{2800}{Pa} \times \qty{60}{m^2} = \qty{1.7e5}{N}$, the weight of about 17 tonnes. The roof does not lift, because air leaks in and out of a house through doors, windows and gaps. The pressure inside falls with the pressure outside, and the push from below falls by the same amount. Only a fast change, such as a gust, makes a large difference across the roof.
:::

::: answer exr:wth-tide-rule
(a) $\qty{2.8}{hPa}$. (b) $\qty{1.3}{hPa}$. (c) $\qty{3.6}{hPa}$; the second fall.
:::

::: solution exr:wth-tide-rule
(a) The tide changes from $+1.23$ to $-\qty{1.52}{hPa}$, a fall of $\qty{2.75}{hPa}$, close to the $\qty{3}{hPa}$ of the rule.

(b) The weather gave $4 - 2.75 = \qty{1.3}{hPa}$ of the fall.

(c) The tide now changes only from $-1.52$ to $-\qty{1.94}{hPa}$, a fall of $\qty{0.42}{hPa}$. The weather gave $4 - 0.42 = \qty{3.6}{hPa}$. Both falls look the same on the barometer, but the second one is the weather. A reader who knows the tide is warned by the second fall and not by the first.
:::

::: answer exr:wth-yagi-back
(a) $\qty{1.5}{hPa}$ per hour. (b) Tide $\qty{2.65}{hPa}$, weather $\qty{6.4}{hPa}$. (c) $\qty{65}{kg}$, about three quarters of what left.
:::

::: solution exr:wth-yagi-back
(a) The rise is $994 - 985 = \qty{9}{hPa}$ in six hours, $\qty{1.5}{hPa}$ per hour.

(b) The tide changes from $-1.86$ to $+\qty{0.79}{hPa}$, a rise of $\qty{2.65}{hPa}$. The weather gave $9 - 2.65 = \qty{6.4}{hPa}$.

(c) The mass that came back is $\Delta p/g = \qty{635}{Pa}/\qty{9.807}{m/s^2} = \qty{65}{kg}$ on each square metre. The storm took $\qty{84}{kg}$ in nine hours and gave $\qty{65}{kg}$ back in six. The pressure rose faster than it fell, as the storm moved away to the west and weakened over land.
:::

::: answer exr:wth-twenty
(a) $\qty{23.3}{hPa}$ and $\qty{11.7}{hPa}$. (b) $\qty{9.3}{°C}$. (c) On the can.
:::

::: solution exr:wth-twenty
(a) By @eq:wth-magnus,
$$ p_\mathrm{s}(20) = \qty{6.1094}{hPa} \times \exp\left(\frac{17.625 \times 20}{263.04}\right) = \qty{6.1094}{hPa} \times e^{1.3401} = \qty{23.3}{hPa} . $$
Half of it is $p_\mathrm{v} = \qty{11.7}{hPa}$.

(b) By @eq:wth-dew-point, $u = \ln 0.5 + 1.3401 = 0.6469$, and
$$ T_\mathrm{d} = \frac{243.04 \times 0.6469}{17.625 - 0.6469} = \qty{9.3}{°C} . $$

(c) The can at $\qty{5}{°C}$ is below the dew point, so water forms on it. The glass at $\qty{15}{°C}$ is above the dew point and stays dry.
:::

::: answer exr:wth-afternoon
(a) $53\,\%$. (b) $70\,\%$. (c) They agree with the low of $53\,\%$ at 14:00 and the rise in the evening.
:::

::: solution exr:wth-afternoon
(a) By @eq:wth-rh, with the vapour pressure equal to the saturation pressure at the dew point,
$$ \varphi = \frac{p_\mathrm{s}(24)}{p_\mathrm{s}(35)} = \frac{\qty{29.8}{hPa}}{\qty{56.2}{hPa}} = 0.53 . $$

(b) The vapour pressure stays at $\qty{29.8}{hPa}$, and $p_\mathrm{s}(30) = \qty{42.4}{hPa}$. So $\varphi = 29.8/42.4 = 0.70$.

(c) @fig:wth-day shows $53\,\%$ at 14:00. The reports gave $\qty{30}{°C}$ from 19:30, with the dew point 24 to $\qty{25}{°C}$ and a relative humidity of 70 to $75\,\%$.
:::

::: hint exr:wth-magnus-cc
For (a), only the second term of $\ln p_\mathrm{s}$ depends on $t$; use the rule for a quotient. For (b), put $T = 273.15 + t$ in kelvin into the slope of Clausius and Clapeyron, with $M_\mathrm{w} = \qty{0.018015}{kg/mol}$. For (c), compare $(243.04/283.04)^2$ with $(273.15/313.15)^2$.
:::

::: answer exr:wth-magnus-cc
(b) Magnus 0.07252, 0.06191 and $\qty{0.05347}{K^{-1}}$; Clausius and Clapeyron 0.07263, 0.06185 and $\qty{0.05316}{K^{-1}}$. (c) The Magnus slope falls by the factor 0.737 from 0 to $\qty{40}{°C}$, close to the 0.732 that a falling $L_\mathrm{v}$ gives.
:::

::: solution exr:wth-magnus-cc
(a) The logarithm is $\ln p_\mathrm{s} = \ln(\qty{6.1094}{hPa}) + 17.625\,t/(243.04 + t)$. By the rule for a quotient,
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,\frac{17.625\,t}{243.04 + t} = 17.625\,\frac{(243.04 + t) - t}{(243.04 + t)^2} = \frac{17.625 \times 243.04}{(243.04 + t)^2} . $$
A step of one degree Celsius is a step of one kelvin, so this is also the slope against $T$.

(b) At $\qty{20}{°C}$ the Magnus slope is $4283.6/263.04^2 = \qty{0.06191}{K^{-1}}$. Clausius and Clapeyron give
$$ \frac{L_\mathrm{v}M_\mathrm{w}}{RT^2} = \frac{\qty{2.453e6}{J/kg} \times \qty{0.018015}{kg/mol}}{\const{R} \times (\qty{293.15}{K})^2} = \qty{0.06185}{K^{-1}} . $$
At $\qty{0}{°C}$ the two give 0.07252 and $\qty{0.07263}{K^{-1}}$, and at $\qty{40}{°C}$ they give 0.05347 and $\qty{0.05316}{K^{-1}}$. They agree to better than one percent.

(c) From 0 to $\qty{40}{°C}$, $1/T^2$ falls by the factor $(273.15/313.15)^2 = 0.761$. The Magnus slope falls by $(243.04/283.04)^2 = 0.737$, faster, since $243.04 + t$ grows by a larger fraction than $273.15 + t$. The latent heat also falls, by $2.406/2.501 = 0.962$, so the true slope falls by $0.761 \times 0.962 = 0.732$. The Magnus form, with its smaller constant, copies the fall of $L_\mathrm{v}$ without naming it.
:::

::: answer exr:wth-nom
(a) 30 January. (b) $\qty{20.3}{hPa}$ and $\qty{14.0}{hPa}$; $31\,\%$. (c) No.
:::

::: solution exr:wth-nom
(a) The mean dew point first rose above $\qty{12}{°C}$ on 30 January, with $\qty{13.0}{°C}$. Air that touched the walls then cooled below its dew point.

(b) The vapour pressure is $p_\mathrm{s}(17.8) = \qty{20.3}{hPa}$. At the wall the air can hold only $p_\mathrm{s}(12) = \qty{14.0}{hPa}$. It gives up $1 - 14.0/20.3 = 0.31$ of its vapour, nearly a third, as water on the wall.

(c) No. The air outside had a dew point far above the temperature of the walls, and an open window brings more of it in. Keep the windows shut until the walls warm up. An air conditioner in its drying mode takes water out of the air. A heater warms the walls above the dew point.
:::

::: answer exr:wth-ac-water
(a) $\qty{21.2}{g}$. (b) $47\,\%$. (c) $\qty{1.7}{L}$.
:::

::: solution exr:wth-ac-water
(a) The vapour pressure is $0.70 \times p_\mathrm{s}(30) = 0.70 \times \qty{42.37}{hPa} = \qty{29.7}{hPa}$. Then
$$ \rho_\mathrm{v} = \frac{p_\mathrm{v}M_\mathrm{w}}{RT} = \frac{\qty{2966}{Pa} \times \qty{0.018015}{kg/mol}}{\const{R} \times \qty{303.15}{K}} = \qty{0.0212}{kg/m^3} . $$

(b) At the coil the vapour pressure falls to $p_\mathrm{s}(12) = \qty{14.0}{hPa}$. The fraction of the vapour that stays is $14.0/29.7 = 0.47$.

(c) Each cubic metre of room air loses $0.53 \times \qty{21.2}{g} = \qty{11.2}{g}$. For $\qty{150}{m^3}$ that is $\qty{1.7}{kg}$ of water each hour, $\qty{1.7}{L}$.
:::

::: answer exr:wth-heat
(a) About $\qty{44}{°C}$. (b) About $\qty{39}{°C}$ and $\qty{40}{°C}$; the cooler, damper one. (c) The air near the skin is already damp.
:::

::: solution exr:wth-heat
(a) The curve for $80\,\%$ passes near $\qty{44}{°C}$ at $\qty{32}{°C}$.

(b) The first afternoon lies on the curve for $40\,\%$, at about $\qty{39}{°C}$. The second lies between the curves for 60 and $80\,\%$, which give about 37 and $\qty{44}{°C}$, so its index is about $\qty{40}{°C}$. The formula gives 39.1 and $\qty{40.4}{°C}$. The afternoon that is four degrees cooler is a little harder on the body, because the sweat evaporates more slowly.

(c) A fan replaces the air next to the skin with room air. On a dry day that air takes up sweat fast. On a damp day the vapour pressure of the room air is close to that at the skin. Then even fresh air takes up little sweat.
:::

::: answer exr:wth-two-bases
(a) $\qty{1000}{m}$ and $\qty{125}{m}$. (b) Low grey cloud or mist. (c) The first.
:::

::: solution exr:wth-two-bases
(a) By @eq:wth-cloud-base, $\qty{125}{m/K} \times \qty{8}{K} = \qty{1000}{m}$ and $\qty{125}{m/K} \times \qty{1}{K} = \qty{125}{m}$.

(b) On the second day the air is almost saturated at the ground. Clouds sit a little above the rooftops, or mist lies on the fields.

(c) The first day lets the pilot climb to $\qty{1000}{m}$ before the cloud. On the second day there is little room below the cloud, and the damp air near saturation makes weak rising bubbles.
:::

::: answer exr:wth-parcel-rise
(a) $\qty{29.1}{°C}$ and $\qty{23.1}{°C}$. (b) $\qty{1.27}{km}$. (c) $\qty{21.6}{°C}$. (d) Within $\qty{20}{m}$.
:::

::: solution exr:wth-parcel-rise
(a) $T = 34 - 9.76 \times 0.5 = \qty{29.1}{°C}$ and $T_\mathrm{d} = 24 - 1.9 \times 0.5 = \qty{23.1}{°C}$.

(b) The gap of $\qty{10}{K}$ closes at $9.76 - 1.9 = \qty{7.86}{K/km}$, so they meet at $10/7.86 = \qty{1.27}{km}$.

(c) $T = 34 - 9.76 \times 1.27 = \qty{21.6}{°C}$. The dew point there is $24 - 1.9 \times 1.27 = \qty{21.6}{°C}$, which checks.

(d) The airport reported $\qty{1250}{m}$, about $\qty{20}{m}$ lower. The difference is smaller than the rounding of the reports.
:::

::: answer exr:wth-cp
(a) $\qty{1005}{J/(kg.K)}$. (b) $\qty{18.8}{K/km}$. (c) Heavier atoms carry more weight per mole to lift; atoms that cannot spin store less heat.
:::

::: solution exr:wth-cp
(a) From $\gamma = c_p/c_V$, $c_V = c_p/\gamma$. Then $c_p - c_p/\gamma = R/M$, so $c_p(\gamma - 1)/\gamma = R/M$ and
$$ c_p = \frac{\gamma}{\gamma - 1}\,\frac{R}{M} = 3.5 \times \frac{\const{R}}{\qty{0.02896}{kg/mol}} = \qty{1005}{J/(kg.K)} . $$

(b) For argon $\gamma/(\gamma - 1) = 2.5$, so $c_p = 2.5 \times \const{R}/\qty{0.03995}{kg/mol} = \qty{520.3}{J/(kg.K)}$. By @eq:wth-dry-lapse, $\Gamma_\mathrm{d} = \qty{9.807}{m/s^2}/\qty{520.3}{J/(kg.K)} = \qty{18.8}{K/km}$.

(c) The energy to lift a mole by one metre is $Mg$, so a heavier mole costs more. Each mole of gas stores heat in the motion of its particles. A molecule of air also spins about two axes. So at constant pressure a mole of air takes up $7R/2$ for each kelvin, and a mole of argon $5R/2$. Argon pays more energy for each metre and has less heat to pay it with, so its temperature falls faster.
:::

::: hint exr:wth-mountain
Follow the air in three steps: dry up to the cloud base, by @eq:wth-cloud-base; moist at $\qty{5}{K/km}$ up to the crest; dry all the way down. For (d), find the dew point at the coast, then use $\varphi = p_\mathrm{s}(T_\mathrm{d})/p_\mathrm{s}(T)$ with @eq:wth-magnus.
:::

::: answer exr:wth-mountain
(a) $\qty{700}{m}$, $\qty{22.1}{°C}$. (b) $\qty{17.1}{°C}$. (c) $\qty{33.7}{°C}$. (d) $45\,\%$ at the coast, against $79\,\%$ at the foot.
:::

::: solution exr:wth-mountain
(a) The gap is $27 - 23 = \qty{4}{K}$, so the cloud base is $\qty{125}{m/K} \times \qty{4}{K} = \qty{500}{m}$ above the foot, at $\qty{700}{m}$. The air has cooled at the dry rate to $27 - 9.76 \times 0.5 = \qty{22.1}{°C}$.

(b) From $\qty{700}{m}$ to $\qty{1700}{m}$ it cools at $\qty{5}{K/km}$, to $22.1 - 5 \times 1.0 = \qty{17.1}{°C}$.

(c) It comes down $\qty{1700}{m}$ at the dry rate and warms to $17.1 + 9.76 \times 1.7 = \qty{33.7}{°C}$.

(d) The dew point at the coast is $17.1 + 1.8 \times 1.7 = \qty{20.2}{°C}$. Then $\varphi = p_\mathrm{s}(20.2)/p_\mathrm{s}(33.7) = 23.6/52.3 = 0.45$. At the foot it was $p_\mathrm{s}(23)/p_\mathrm{s}(27) = 0.79$. The air left part of its water as rain on the slope that faces the wind. The latent heat of that water stayed in the air, so the air reaches the coast hotter and drier than it left the foot.
:::

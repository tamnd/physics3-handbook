---
title: Combined cycles
---

The gas turbine of Section 3 throws away its exhaust at $\qty{599}{°C}$, as hot as the steam of a coal plant. A combined-cycle plant sends that exhaust through a boiler, the heat recovery steam generator. There it raises steam for a Rankine cycle like the one of Section 2. The steam cycle burns no fuel of its own. Its work comes from heat that the gas turbine would have thrown away.

::: figure fig:pwp-combined {fig=b2-04-combined width=1 interactive=pwp-combined}
A combined-cycle plant with one OGT5-4000F, with the flows in megawatts. The gas turbine burns fuel at $\qty{802}{MW}$ and gives $\qty{329}{MW}$ of work. Its exhaust passes through the heat recovery steam generator, which cools it to about $\qty{90}{°C}$, an assumed value, and takes in about $\qty{399}{MW}$. The steam turbine gives $\qty{156}{MW}$ and sends the rest to the condenser. The outputs are those of the maker [@omterra2026ogt5]. The other flows are found in the text. In the moving figure the reader sets the efficiency of the gas turbine, the share of the heat of the exhaust that the boiler takes and the efficiency of the steam cycle.
:::

## The efficiency of the pair

T1 found the efficiency of two engines in a row (T1, @eq:eng-combined). The first engine turns the share $\eta_1$ of the heat $Q_\mathrm{h}$ into work. The rest, $(1 - \eta_1)Q_\mathrm{h}$, leaves in its exhaust. In a real plant the boiler cannot take all of it, since the exhaust must leave the stack warmer than the air. Let the boiler take the share $r$ of the heat of the exhaust, and let the steam cycle turn the share $\eta_2$ of what it takes into work. Then the pair has the efficiency
$$ \eta = \eta_1 + r\,\eta_2\,(1 - \eta_1) . $$ {#eq:pwp-combined}
With $r = 1$ this is the equation of T1.

::: definition def:pwp-combined-cycle (Combined cycle)
A **combined cycle** is a gas turbine whose exhaust raises steam for a steam cycle. The heat recovery steam generator takes the share $r$ of the heat of the exhaust, and the efficiency of the pair is $\eta = \eta_1 + r\,\eta_2\,(1 - \eta_1)$, with $\eta_1$ the efficiency of the gas turbine and $\eta_2$ that of the steam cycle.
:::

::: example ex:pwp-combined (A plant with one gas turbine)
The maker of the OGT5-4000F sells it as a combined-cycle plant with one gas turbine and one steam turbine. The plant gives $\qty{485}{MW}$ [@omterra2026ogt5]. Find the efficiency of the pair, and the efficiency of its steam cycle. Take the exhaust as nitrogen, and let it leave the stack at $\qty{90}{°C}$.

*Plan.* The gas turbine by itself gives $\qty{329}{MW}$ at 41 percent. The steam turbine gives the rest of the $\qty{485}{MW}$ with no more fuel. The heat that the boiler takes in follows from the enthalpy of nitrogen.

*Solve.* The gas turbine burns fuel at $\qty{329}{MW}/0.41 = \qty{802}{MW}$, and $\qty{473}{MW}$ is not turned into work. The steam turbine gives $\qty{485}{MW} - \qty{329}{MW} = \qty{156}{MW}$. So the pair has
$$ \eta = \frac{\qty{485}{MW}}{\qty{802}{MW}} = 0.604 . $$
Cooling nitrogen from $\qty{599}{°C}$ to $\qty{90}{°C}$ gives out $\qty{551}{kJ/kg}$ by the JANAF tables [@chase1998]. For $\qty{724}{kg/s}$ that is $\qty{399}{MW}$. So $r = 399/473 = 0.84$, and the steam cycle turns $\eta_2 = 156/399 = 0.39$ of its heat into work. As a check, @eq:pwp-combined gives $0.41 + 0.84 \times 0.39 \times 0.59 = 0.60$.

*Check.* The maker gives 61.0 percent for the plant [@omterra2026ogt5], close to our 0.604. The steam cycle reaches about the 0.40 of the simple cycle of @ex:pwp-rankine. The pair is far better than either part. A gas turbine of 41 percent and a steam plant of 39 percent make 60 percent together.
:::

The steam turbine adds almost half of the work of the gas turbine, and it burns nothing. That is why a combined cycle makes each unit of electricity with about two thirds of the fuel of a gas turbine by itself.

## Why the stack stays warm

The boiler of a coal plant can cool its flue gas to the temperature of the air it takes in, in principle. The heat recovery steam generator cannot, and the reason is the boiling of water.

Follow the gas and the water through the boiler in opposite directions. The exhaust enters at $\qty{599}{°C}$ and cools as it gives up heat. The water enters cold from the condenser and is warmed as a liquid. It then boils at one temperature, and last the steam is superheated. Heat flows only from hot to cold, so at each point of the boiler the gas must be hotter than the water. The tightest place is where the water starts to boil. There the gas must still be a little hotter than the boiling water. Designers call the difference the pinch, and keep it near $\qty{10}{K}$.

::: figure fig:pwp-pinch {fig=b2-04-pinch width=0.85}
The temperature of the exhaust and of the water in a heat recovery steam generator with one pressure, against the heat that the water has taken in. The exhaust of the OGT5-4000F enters at $\qty{599}{°C}$ on the right and cools to the left. The water enters at $\qty{33}{°C}$, boils at $\qty{311}{°C}$ at $\qty{10}{MPa}$ and leaves at $\qty{565}{°C}$. At the pinch the gas is $\qty{10}{K}$ hotter than the boiling water. The gas leaves at $\qty{149}{°C}$. The steam tables are those of Section 2 [@lemmon2026], and the gas is taken as nitrogen [@chase1998].
:::

Take one pressure of $\qty{10}{MPa}$ and steam at $\qty{565}{°C}$. The water boils at $\qty{311}{°C}$, so the gas leaves the boiling tubes at $\qty{321}{°C}$. From $\qty{599}{°C}$ down to $\qty{321}{°C}$ the gas gives up $\qty{223}{MW}$. That heat boils and superheats the steam, which takes $\qty{3539}{kJ/kg} - \qty{1408}{kJ/kg} = \qty{2131}{kJ/kg}$ from the tables. So $\qty{104.5}{kg/s}$ of steam is made. Warming that water as a liquid from $\qty{33}{°C}$ to the boiling point takes another $\qty{132}{MW}$, which cools the gas only to $\qty{149}{°C}$. The rest goes up the stack.

A lower pressure boils the water at a lower temperature. At $\qty{2}{MPa}$ the water boils at $\qty{212}{°C}$, and the gas leaves at $\qty{110}{°C}$. The boiler takes more heat, but the steam is worse. Its heat comes in at a lower mean temperature, and by @eq:pwp-mean-temp its cycle is less efficient. With ideal machines, the steam cycle at $\qty{10}{MPa}$ turns 0.43 of its heat into work and the one at $\qty{2}{MPa}$ only 0.37. The higher pressure wins, but only by 7 percent: $\qty{152}{MW}$ of work against $\qty{142}{MW}$.

| Boiler pressure (MPa) | 2 | 4 | 8 | 10 |
| --- | --- | --- | --- | --- |
| Boiling point (°C) | 212 | 250 | 295 | 311 |
| Gas out of the stack (°C) | 110 | 127 | 145 | 149 |
| Heat taken in (MW) | 384 | 371 | 358 | 355 |
| Efficiency of the steam cycle | 0.371 | 0.397 | 0.422 | 0.429 |
| Work of the steam (MW) | 142 | 148 | 151 | 152 |

: A heat recovery steam generator with one pressure on the exhaust of the OGT5-4000F, $\qty{724}{kg/s}$ at $\qty{599}{°C}$ [@omterra2026ogt5]. The steam leaves at $\qty{565}{°C}$, the pinch is $\qty{10}{K}$ and the condenser is at $\qty{5}{kPa}$. The machines are ideal, and the gas is taken as nitrogen [@chase1998]. Steam from the tables of Section 2 [@lemmon2026]. {#tbl:pwp-pressures}

Real plants take both gains. They boil water at three pressures, each in its own part of the boiler. The high pressure makes good steam from the hottest gas. The low pressure takes the heat that is left near the stack. The plant of @ex:pwp-combined has three pressures and reheat [@omterra2026ogt5]. That keeps the water close to the gas all along the boiler. Section 1 showed that heat which flows across a large difference of temperature loses work, so this matters.

## The limit of the pair

The pair takes in heat in the burner of the gas turbine and gives it out in the condenser of the steam cycle. Its Carnot limit is set by those two temperatures. For gas at $\qty{1644}{K}$ and a condenser at $\qty{306}{K}$, at $\qty{5}{kPa}$, it is
$$ \eta_\mathrm{C} = 1 - \frac{\qty{306}{K}}{\qty{1644}{K}} = 0.814 . $$
That is far above the 0.638 of the coal plant of Section 1. The gas turbine can run so hot because its blades are cooled and the hot gas meets them only for a moment. The steel tubes of a boiler hold steam at high pressure for decades.

Section 2 gave a better yardstick. An ideal cycle reaches $1 - T_\mathrm{c}/\bar T_\mathrm{h}$, with $\bar T_\mathrm{h}$ the mean temperature at which it takes in heat (@eq:pwp-mean-temp). The burner warms the air from $\qty{678}{K}$ to $\qty{1644}{K}$ at constant pressure. For a gas with constant $c_p$, the mean temperature of that heat is
$$ \bar T_\mathrm{h} = \frac{T_3 - T_2}{\ln(T_3/T_2)} = \frac{\qty{1644}{K} - \qty{678}{K}}{\ln(1644/678)} = \qty{1091}{K} . $$
An ideal pair that takes in all its heat there and gives out all its heat at $\qty{306}{K}$ reaches $1 - 306/1091 = 0.72$. The real plant reaches 0.60. The machines lose some work, the stack takes some heat, and the steam takes in its heat from the exhaust across differences of temperature.

The endoreversible efficiency of Section 1 gives $1 - \sqrt{306/1644} = 0.569$ for the same temperatures. The plant beats it. That model is a fair guess for a single engine at full power, not a bound (@def:pwp-endoreversible). A combined cycle is not built for the largest power at one temperature. It is built to waste little heat at each step.

## The record and the plants of Vietnam

The highest efficiency of a combined cycle on record that we found, as of 2026, is that of Keadby 2, in the north of England. It has one OGT5-9000HL gas turbine, which squeezes its air to 24 times the pressure of the air outside and sends out its exhaust at $\qty{670}{°C}$ [@omterra2026hl]. The plant gave $\qty{849.45}{MW}$ at 64.18 percent, a record verified in May 2024 [@omterra2024keadby]. The maker does not say whether the output is gross or net. Makers of gas turbines quote their efficiency against the lower heating value of the gas, so the figure is likely on that basis. The plant burns gas at $\qty{849.45}{MW}/0.6418 = \qty{1324}{MW}$. A gas turbine that runs hotter gives more of the heat as work in the first engine, and leaves a hotter exhaust for better steam.

The gas plants of Vietnam stand near the coast in the south, where the pipes from the gas fields at sea come ashore. The largest group is at Phú Mỹ, south-east of the centre of Ho Chi Minh City. Phú Mỹ has been part of the city since July 2025, when the city took in the province of Bà Rịa-Vũng Tàu. In 2023 the power plants of Vietnam burnt $\qty{190374}{TJ}$ of natural gas [@unsd2025balances, p. 349] and made $\qty{26.36}{TW h}$ of electricity from gas [@owid2026energy]. That is $\qty{94896}{TJ}$, so
$$ \frac{\qty{94896}{TJ}}{\qty{190374}{TJ}} = 0.50 . $$
This is a rough figure, against the lower heating value, and it is far below the record. Most of the plants are older, many run below full load, and the air of the south is hot. Section 6 measures two of these effects, the load and the heat of the air, in the data of real plants.

::: check chk:pwp-combined
1. A gas turbine of 38 percent feeds a steam cycle of 35 percent, and the boiler takes all its exhaust. Find the efficiency of the pair.
2. Repeat for a boiler that takes 85 percent of the heat of the exhaust.
3. Why can the gas not leave the heat recovery steam generator at the temperature of the air?
4. Find the Carnot limit of a pair with gas at $\qty{1800}{K}$ and a condenser at $\qty{300}{K}$.
:::

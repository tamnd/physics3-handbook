---
title: Estimates and comparisons
---

The data of a country are means over millions of people. A single use of energy can be estimated from a few round numbers, and the estimate can then be set beside the mean. This section makes four such estimates and compares each with the data. It ends with the largest flow of all, the sunlight on the country.

## Four estimates

Each estimate below rests on model values: round numbers that are typical, not measured. The aim is the right size, to within a factor of two.

::: example ex:enu-estimates (A day, a shower, a flight and a summer)
Estimate the energy of each use, with these model values.

- A motorbike takes a student $\qty{10}{km}$ a day, to school and back. It burns $\qty{2.0}{L}$ of petrol per $\qty{100}{km}$, and a litre of petrol holds $\qty{32}{MJ}$.
- A shower uses $\qty{40}{L}$ of water, warmed from $\qty{25}{°C}$ to $\qty{40}{°C}$ by an electric heater of $90\,\%$.
- An airliner of 200 seats flies from Hanoi to Ho Chi Minh City, $\qty{1160}{km}$ along a great circle. It burns $\qty{3600}{kg}$ of jet fuel, which holds $\qty{43}{MJ/kg}$.
- An air conditioner draws $\qty{1.0}{kW}$ for $\qty{8}{h}$ a night, for 120 nights of summer.

*Estimate.* The motorbike burns a fifth of a litre a day, near $\qty{6}{MJ}$, a little under $\qty{2}{kW h}$. The shower warms $\qty{40}{kg}$ of water by $\qty{15}{K}$, near $\qty{2.5}{MJ}$, under $\qty{1}{kW h}$. A night of the air conditioner is $\qty{8}{kW h}$. The flight burns near $\qty{150}{GJ}$, shared by 200 people.

*Solution.* The motorbike burns $\qty{0.20}{L}$ a day, so
$$ E = \qty{0.20}{L} \times \qty{32}{MJ/L} = \qty{6.4}{MJ} = \qty{1.78}{kW h} , $$
or $\qty{0.178}{kW h}$ for each kilometre. The water of the shower takes $mc\Delta T = \qty{40}{kg} \times \qty{4.19}{kJ/(kg.K)} \times \qty{15}{K} = \qty{2514}{kJ}$, or $\qty{0.698}{kW h}$ (T1, @eq:cal-specific). The heater draws $\qty{0.698}{kW h}/0.90 = \qty{0.776}{kW h}$. The flight burns $3600 \times \qty{43}{MJ} = \qty{154.8}{GJ} = \qty{43000}{kW h}$. That is $\qty{215}{kW h}$ for each passenger, and $\qty{0.185}{kW h}$ for each passenger and kilometre. The air conditioner uses $\qty{8.0}{kW h}$ a night and $\qty{960}{kW h}$ in a summer.

*Check.* By the kilometre, the flight costs $0.185/0.178 = 1.04$ times as much energy as the motorbike, and it is twenty times as fast. One night of the air conditioner is near the electricity of the mean person of Vietnam in a day, $\qty{3051}{kW h}/365 = \qty{8.36}{kW h}$ in 2025 [@owid2026energy].
:::

## Estimates against the data

An estimate is worth more when it can be checked. The balance of @sec:enu-flows gives the means. In 2023 Vietnam had 100.35 million people [@owid2026energy]. Road transport used $\qty{153.0}{TW h}$, or $\qty{4.18}{kW h}$ a day for each person, and domestic flights $\qty{14.33}{TW h}$, or $\qty{0.391}{kW h}$ a day. The homes used $\qty{85.7}{TW h}$ of electricity, or $\qty{2.34}{kW h}$ a day for each person [@unsd2025balances].

::: figure fig:enu-estimates {fig=b2-01-estimates width=0.95}
The estimates of @ex:enu-estimates as energy for each person and day, against the means of Vietnam in 2023 from the energy balance [@unsd2025balances]. The flight is one return trip a year, and the air conditioner is shared by a home of four over the year. The estimates rest on model values.
:::

@fig:enu-estimates sets each estimate beside its mean. The motorbike to school is $1.78/4.18 = 0.43$ of the road transport of a person. That fits, since the mean also holds lorries, buses and cars. One return flight a year is $2 \times 215/365 = \qty{1.18}{kW h}$ a day, three times the mean of domestic flights. Most people of Vietnam do not fly every year, so the mean is lower. A daily shower, $\qty{0.776}{kW h}$, is a third of the electricity of a person at home. The air conditioner, shared by four, is $960/(4 \times 365) = \qty{0.658}{kW h}$ a day, a little over a quarter.

An estimate is good enough when a factor of two would not change the decision it serves. Our estimates settle whether to look first at the air conditioner or at the phone charger. They do not settle whether the motorbike or the flight takes less energy for a kilometre, since the two differ by only 4 percent. To size the wires of a home they are too rough as well, and the power of each appliance must be read from its label. Trust the estimate whose inputs you can check, and check it against a mean whenever one exists.

## The sunlight on Vietnam

A level square metre in Hanoi receives about $\qty{1330}{kW h}$ of sunlight a year. In Buon Ma Thuot, in the Central Highlands, it receives $\qty{1850}{kW h}$ [@gsa2026]. Take $\qty{1600}{kW h/m^2}$ a year as a model value for the whole country. Its area is $\qty{331338.3}{km^2}$, or $\qty{3.31338e11}{m^2}$ [@nso2025yearbook]. The sunlight on it in a year is
$$ E_\text{sun} = \qty{1600}{kW h/m^2} \times \qty{3.31338e11}{m^2} = \qty{5.30e5}{TW h} . $$
That is $5.30 \times 10^{5}/1305.3 = 406$ times the primary energy of the country in 2025, about 400 times.

::: figure fig:enu-sunlight {fig=b2-01-sunlight width=0.7}
Two squares to scale. The large one has the area of Vietnam, $\qty{331338}{km^2}$. Take the model value of $\qty{1600}{kW h/m^2}$ a year. Then the small one, $\qty{816}{km^2}$, receives as much sunlight in a year as the primary energy of Vietnam in 2025 [@gsa2026; @nso2025yearbook]. Their sides differ by a factor of 20.
:::

@fig:enu-sunlight draws the area that receives the primary energy of 2025, $331\,338/406 = \qty{816}{km^2}$, a square of side $\qty{28.6}{km}$. Panels that turn $20\,\%$ of the sunlight into electricity would need five times that area, $1.2\,\%$ of the country. Chapter 6 shows what limits that $20\,\%$, and Chapter 13 sets the sunlight in a plan for the country.

::: check chk:enu-estimates
1. A car burns $\qty{7.0}{L}$ of petrol per $\qty{100}{km}$ and carries one person. Find the energy for each kilometre, and compare it with the motorbike of @ex:enu-estimates.
2. Explain why the estimate of one return flight a year per person is larger than the mean of the domestic flights of Vietnam.
3. The sunlight on Vietnam in a year is about 400 times its primary energy. Explain why the country still burns coal.
:::

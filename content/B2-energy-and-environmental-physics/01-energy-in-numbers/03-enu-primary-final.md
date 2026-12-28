---
title: Primary, final and useful energy
---

Energy can be counted at three places: where it leaves nature, where it reaches the user, and where it does the job. The numbers at the three places differ by large factors, because each conversion on the way loses a part. This section names the three places and follows coal to a kettle of hot water. Then it meets a problem of counting that changes the share of each source.

## Three places to count

A lump of coal holds chemical energy. A power station burns it and sends out electricity. The grid carries the electricity to a home, and a kettle turns it into the internal energy of hot water. Each step has an efficiency, the useful energy out over the energy in (S15, @eq:pwr-efficiency).

::: definition def:enu-primary (Primary, final and useful energy)
The **primary energy** of a source is its energy as it is taken from nature, before any conversion. Examples are the chemical energy of coal, oil, gas and wood, and the energy counted for hydro, wind, solar and nuclear power. The **final energy** is the energy that reaches the user: electricity at the socket, petrol at the pump, gas at the stove. The **useful energy** is the part of the final energy that does the job: the heat in the water, the motion of the car, the light of the lamp.
:::

The energy per person of @sec:enu-one-person is primary energy. It includes all the coal that a power station burns, though most of that energy leaves as heat before any user sees it. Final energy leaves out those losses, and useful energy leaves out the losses of the user's own machines. The efficiencies multiply along the chain (S15, @eq:pwr-chain).

::: example ex:enu-chain (From coal to hot water)
An older coal power station turns $\eta_1 = 0.38$ of the chemical energy of the coal into electricity. The grid loses 6 percent of it as heat in the lines and transformers, so $\eta_2 = 0.94$. The kettle puts $\eta_3 = 0.87$ of its electricity into the water. These are model values; the best coal stations reach about $42\,\%$ (S15, @tbl:pwr-efficiencies). Follow 100 units of coal energy to the water, and find the coal for $\qty{1}{kW h}$ of hot water.

*Estimate.* About 0.4 of the coal becomes electricity, and most of that reaches the water. So about 0.3 of the coal energy ends in the water, and each unit of hot water needs about three units of coal.

*Solution.* Step by step, 100 units of coal give $100 \times 0.38 = 38.0$ units of electricity, of which $38.0 \times 0.94 = 35.7$ reach the socket and $35.7 \times 0.87 = 31.1$ end in the water. The losses are $62.0$ at the power station, $2.3$ in the grid and $4.6$ at the kettle. By @eq:pwr-chain,
$$ \eta = \eta_1 \eta_2 \eta_3 = 0.38 \times 0.94 \times 0.87 = 0.311 . $$
For $\qty{1}{kW h}$ of hot water the coal must hold $\qty{1}{kW h}/0.311 = \qty{3.22}{kW h}$.

*Check.* The parts add up: $31.1 + 62.0 + 2.3 + 4.6 = 100.0$. For the kettle of S15 (@ex:pwr-kettle), $\qty{0.10}{kW h} \times 0.87 = \qty{0.087}{kW h} = \qty{313}{kJ}$. With $c = \qty{4.19}{kJ/(kg.K)}$ that warms $\qty{1.0}{kg}$ of water by $\qty{74.7}{K}$ (T1, @eq:cal-specific), from $\qty{25}{°C}$ to near boiling. In primary energy the same kettle of water costs $\qty{0.10}{kW h}/0.94/0.38 = \qty{0.28}{kW h}$ of coal.
:::

@fig:enu-chain draws the chain to scale. The band of coal is wide, and most of it turns away at the power station. The primary energy sits at the left, the final energy before the kettle and the useful energy at the right.

::: figure fig:enu-chain {fig=b2-01-chain width=1}
The chain of @ex:enu-chain, to scale, for 100 units of the chemical energy of coal. The power station of $38\,\%$ loses 62.0, the grid 2.3 and the kettle 4.6, and 31.1 ends in the water. The efficiencies are model values.
:::

When a report gives the energy of a country, read which of the three it counts. The data of this chapter count primary energy, the largest of the three.

## Counting electricity without fuel

A coal station has a fuel, and its primary energy is the coal. A wind farm, a dam or a solar farm sends out electricity with no fuel to weigh. Statistics need a primary energy for them all the same, and there are two ways to give one.

::: definition def:enu-methods (Two ways to count electricity from sources without fuel)
The **substitution method** counts the electricity $E_\text{el}$ of a source without fuel as the fuel that a thermal power station of efficiency $\eta_\text{s}$ would burn to make it,
$$ E_\text{p} = \frac{E_\text{el}}{\eta_\text{s}} . $$ {#eq:enu-substitution}
The **physical energy content method** counts the electricity itself, $E_\text{p} = E_\text{el}$, for hydro, wind and solar power. For nuclear power and geothermal heat it counts the heat of the source.
:::

The Statistical Review of World Energy used the substitution method for many years, with a factor $\eta_\text{s}$ that grows slowly year by year. The International Energy Agency uses the physical energy content method, and the Review moved to it with its edition of 2025 [@ei2025]. Our World in Data followed in 2026 [@owid2026method]. Its last count by substitution, for 2024, has $\eta_\text{s} = 0.410$. A reactor makes heat first, and its steam turbines turn about a third of the heat into electricity. In the world data of 2024 the heat was $\qty{8531}{TW h}$ for $\qty{2777}{TW h}$ of electricity, a ratio of 3.07, or an efficiency of $32.6\,\%$.

@fig:enu-methods shows what $\qty{1}{TW h}$ of electricity counts for in each method. For coal both methods count the coal, $1/0.38 = 2.63$ TW h. For wind the substitution method counts $1/0.410 = 2.44$ TW h and the other method $\qty{1.00}{TW h}$. For nuclear power the order turns round: 2.44 against 3.07.

::: figure fig:enu-methods {fig=b2-01-methods width=0.85 interactive=enu-methods}
The primary energy counted for $\qty{1}{TW h}$ of electricity by the substitution method, with $\eta_\text{s} = 0.410$, and by the physical energy content method. The coal station is the model of @ex:enu-chain. The nuclear ratio is that of the world in 2024 [@owid2026energy]. In the moving figure a slider sets $\eta_\text{s}$. Below $\eta_\text{s} = 1/3.07 = 0.326$ the substitution method counts nuclear power above the heat of its reactors.
:::

Neither method is wrong. The substitution method asks how much fuel a source saves, which suits a country where the other choice is a coal station. The physical energy content method counts the energy that flows. It suits a grid run on wind and sunlight, where no fuel would be burned in any case. The two give different shares for each source, and the difference is large for a country with much hydro power.

::: example ex:enu-shares-vn (The share of hydro power in Vietnam)
In 2024 the dams of Vietnam generated $\qty{88.72}{TW h}$ of electricity. The primary energy of the country was $\qty{1258.6}{TW h}$ by the physical energy content method, and $\qty{1476.3}{TW h}$ by the substitution method with $\eta_\text{s} = 0.410$ [@owid2026energy]. Find the share of hydro power in each count.

*Estimate.* By the electricity, 89 out of near 1260 is about 7 percent. Counted as fuel, hydro is near 2.4 times larger, and so is its share, near 15 percent.

*Solution.* By the physical energy content method,
$$ s_\text{phys} = \frac{88.72}{1258.6} = 0.070 = 7.0\,\% . $$
By the substitution method, @eq:enu-substitution counts $\qty{88.72}{TW h}/0.410 = \qty{216.4}{TW h}$ of primary energy, and
$$ s_\text{sub} = \frac{216.4}{1476.3} = 0.147 = 14.7\,\% . $$

*Check.* The substitution count is larger for hydro, and its total is larger too, by $\qty{216.4}{TW h} - \qty{88.72}{TW h} = \qty{127.7}{TW h}$ from hydro. The share grows by a factor of $14.7/7.0 = 2.1$, less than $1/0.410 = 2.44$, because the total grows as well.
:::

@fig:enu-shares sets the two counts side by side for each source. Coal is near half by both methods. The shares of hydro and wind are about twice as large by substitution as by physical energy content, and that of solar 1.6 times.

::: figure fig:enu-shares {fig=b2-01-shares width=0.9}
The share of each source in the primary energy of Vietnam in 2024 [@owid2026energy]. One bar uses the last count of Our World in Data by the substitution method, with $\qty{1476.3}{TW h}$ in all. The other uses its new count by the physical energy content method, with $\qty{1258.6}{TW h}$ in all. The two counts also differ in some data; oil, for one, is $\qty{389.0}{TW h}$ in the first and $\qty{366.4}{TW h}$ in the second.
:::

So a share of hydro in Vietnam of 7 percent and one of 15 percent can both be right. Before you compare two reports, find which method each one uses. This book uses the physical energy content method, the one of the Review since 2025, unless it says otherwise.

::: check chk:enu-primary-final
1. Say whether each is primary, final or useful energy: coal at a mine; electricity at a socket; petrol in the tank of a car; the heat in a pan of water on a gas stove.
2. A gas power station of $55\,\%$ sends its electricity through a grid that loses 6 percent. Find the final energy for 100 units of gas.
3. A solar farm generates $\qty{10}{TW h}$ in a year. Give its primary energy by both methods, with $\eta_\text{s} = 0.410$.
4. Explain why the share of nuclear power is larger by physical energy content than by substitution, while that of hydro is smaller.
:::

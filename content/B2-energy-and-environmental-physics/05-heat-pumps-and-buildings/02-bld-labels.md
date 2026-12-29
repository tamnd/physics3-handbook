---
title: Seasonal performance and labels
---

The coefficient of @sec:bld-cop was measured at one point, with the street at $\qty{35}{°C}$ and the machine at full power. A real summer has few such hours. Most of the time the street is cooler, the room needs less cooling than the machine can give, and the machine runs at part load. A label that is fair to the buyer must average over the whole season. This section shows how the standards do it, and what the stars on a Vietnamese label mean.

## Capacity, load and part load

::: figure fig:bld-capacity {fig=b2-05-capacity width=0.85}
The full capacity and the electrical power of the machine of @tbl:bld-daikin against the outdoor temperature, for a room at $\qty{27}{°C}$. The straight line is the load of the standard season of ISO 16358-1: zero at $\qty{20}{°C}$, rising to the full capacity at $\qty{35}{°C}$. Below $\qty{35}{°C}$ the machine can give more than the room needs.
:::

@fig:bld-capacity sets the full capacity of the machine against the outdoor temperature. As the street warms, the capacity falls and the power rises. The room needs the opposite: more cooling on a hotter day, since more heat comes in through the walls, the windows and the roof. The standard ISO 16358-1 models that need by a straight line [@iso2013cspf, cl. 6.3]. The load is zero at $\qty{20}{°C}$ and equals the full capacity at $\qty{35}{°C}$:
$$ L(t) = \phi_{35}\, \frac{t - 20}{35 - 20} , $$ {#eq:bld-load}
where $\phi_{35}$ is the full capacity at $\qty{35}{°C}$ and $t$ is the outdoor temperature in degrees Celsius. At $\qty{25}{°C}$ the room needs $\qty{1.17}{kW}$, only 0.30 of the $\qty{3.85}{kW}$ that the machine could give.

An old machine with a compressor of one speed meets a small load by switching on and off. Each start costs energy. The coils must cool down again, the pressures must build up, and the fans run all the while. The standard counts that loss with a part load factor,
$$ \mathrm{PLF} = 1 - C_\mathrm{D}\,(1 - X) , $$ {#eq:bld-plf}
where $X$ is the load over the full capacity and $C_\mathrm{D}$ is a loss factor, 0.25 when it is not measured [@iso2013cspf]. The coefficient at part load is the one at full load times the factor. At $\qty{25}{°C}$, $X = 0.30$ and $\mathrm{PLF} = 0.83$, so the coefficient falls from 4.70 to 3.88.

A machine with an inverter changes the speed of its compressor instead. At half speed it moves half the heat through the same coils, so the gaps at the coils shrink to about half. In the ladder of @fig:bld-ladder, gaps of $\qty{17}{K}$ indoors and $\qty{10}{K}$ outdoors become $\qty{8.5}{K}$ and $\qty{5}{K}$. The lift falls from $\qty{35}{K}$ to $\qty{21.5}{K}$, and the limit of the coils rises from 8.1 to 13.6. At part load an inverter gains where an old machine loses. There is one cost: the coil indoors is now at $\qty{18.5}{°C}$, above the dew point of the room, and it no longer dries the air.

## The seasonal performance factor

::: definition def:bld-spf (Seasonal performance factor)
The **seasonal performance factor** of a heat pump or air conditioner is the heat that it moves in a season divided by the electrical energy that it uses in the same season. For cooling it is called the cooling seasonal performance factor, CSPF.
:::

T1 met the same factor for heat pumps that heat houses, measured with meters over a year (T1, @sec:frg-real). A label cannot wait a year. The standard computes the factor from tests instead. It splits the season into bins of one degree, from $\qty{21}{°C}$ to $\qty{35}{°C}$, and gives the hours $n_j$ of each bin. In bin $j$ the room needs the load $L_j$ of @eq:bld-load, and the machine meets it with the coefficient $K_j$, which includes the factor of @eq:bld-plf. The heat in the bin is $n_j L_j$ and the electrical energy is $n_j L_j / K_j$. So
$$ \mathrm{CSPF} = \frac{\sum_j n_j L_j}{\sum_j n_j L_j / K_j} . $$ {#eq:bld-cspf}
This is a weighted harmonic mean of the coefficients, with the heat of each bin as its weight. A bin with a low coefficient pulls the mean down more than a bin with a high one pushes it up.

::: figure fig:bld-bins {fig=b2-05-bins width=0.85}
The hours of the season in bins of one degree. The bars are the standard season of ISO 16358-1, 1817 hours in all [@iso2013cspf, tbl. 3]. The dots are the hours of 2024 at Nội Bài airport, Hanoi, 6494 hours from $\qty{21}{°C}$ to $\qty{35}{°C}$ [@smith2011]. Hanoi also had 103 hours above $\qty{35}{°C}$.
:::

@fig:bld-bins compares the standard season with a real year in Hanoi. The standard has 1817 hours, with its peak at $\qty{26}{°C}$. Hanoi in 2024 had more than three times as many hours in the same range, and they sit warmer, with a mean of $\qty{27.3}{°C}$ against $\qty{26.1}{°C}$. A machine in Hanoi works much longer than in the standard season. The factor is a ratio, though, and it changes much less.

::: example ex:bld-cspf (The seasonal factor of a machine)
Treat the machine of @tbl:bld-daikin as if it had a compressor of one speed. Find its CSPF over the standard season, with the coefficients at full load from the table and $C_\mathrm{D} = 0.25$.

*Estimate.* The coefficient at full load runs from about 4.0 at $\qty{21}{°C}$ down to 3.67 at $\qty{35}{°C}$. The heat is largest near $\qty{27}{°C}$, where the coefficient is about 3.8 before the loss of cycling.

*Solution.* In each bin, read the capacity and the power from the table, joining its rows by straight lines. At $\qty{27}{°C}$ the capacity is $\qty{3.78}{kW}$ and the power $\qty{0.848}{kW}$. The load is $3.52 \times 7/15 = \qty{1.64}{kW}$, so $X = 0.43$ and $\mathrm{PLF} = 0.86$. The machine then uses $\qty{1.64}{kW}/(4.46 \times 0.86) = \qty{0.43}{kW}$. The sums over all fifteen bins give a heat of $\qty{2581}{kW.h}$ and an electrical energy of $\qty{675}{kW.h}$, so
$$ \mathrm{CSPF} = \frac{\qty{2581}{kW.h}}{\qty{675}{kW.h}} = 3.82 . $$
Without the loss of cycling the same sums give 4.40. With the hours of Hanoi in 2024 in place of the standard ones, the factor is 3.79.

*Check.* TCVN 7830 lets a maker of a machine of one speed skip the bins and multiply the coefficient at $\qty{35}{°C}$ by 1.062 [@tcvn2021ac]. That gives $3.67 \times 1.062 = 3.90$, close to 3.82. The factor 1.062 is what the bins give with the default slopes of the standard, in which the capacity grows a little faster on cooler days than it does for this machine.
:::

The machine is in fact an inverter, and its maker quotes a seasonal factor of 21.0 British thermal units per watt hour under the American test, which is 6.15 [@daikin2024, p. 4]. That test uses other bins and other rooms, so 6.15 cannot be set against 3.82 directly. It shows how much an inverter gains at part load.

## Labels and stars

Since 1 July 2013 every air conditioner sold in Vietnam must carry an energy label [@nguyen2026, p. 21]. Its number is the CSPF of TCVN 7830, computed with the standard season, and the level of the machine is shown as one to five stars. @tbl:bld-tcvn gives the levels of the 2021 edition, which took effect on 1 January 2025 [@tcvn2021ac; @nguyen2026, p. 24]. Level 1 is the minimum: a machine below it may not be sold.

| Type and full capacity | 1 star | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| One unit, any size | 2.80 | 3.00 | 3.20 | 3.40 | 3.60 |
| Split, below $\qty{4.5}{kW}$ | 3.10 | 3.40 | 3.60 | 4.80 | 5.20 |
| Split, $\qty{4.5}{kW}$ to $\qty{7}{kW}$ | 3.00 | 3.20 | 3.40 | 4.60 | 5.00 |
| Split, $\qty{7}{kW}$ to $\qty{12}{kW}$ | 2.80 | 3.00 | 3.20 | 4.40 | 4.80 |

: The lowest CSPF for each number of stars on the Vietnamese label, from TCVN 7830:2021 [@tcvn2021ac, tbl. 1]. The standard covers machines up to $\qty{12}{kW}$. {#tbl:bld-tcvn}

::: figure fig:bld-stars {fig=b2-05-stars width=0.85}
Two scales of seasonal cooling factors. The upper bar shows the stars of TCVN 7830:2021 for a split machine below $\qty{4.5}{kW}$ [@tcvn2021ac]. The lower bar shows the classes of the European label, from G to A+++ [@eu2011ac]. The marks are the CSPF of 3.82 of @ex:bld-cspf and the 3.67 of the test at $\qty{35}{°C}$. The two scales use different seasons, so they compare only roughly.
:::

The jump from three stars to four is large. Under the 2015 edition a split machine needed 4.20 for five stars, and the 2021 edition raised that to 5.20, a quarter more [@nguyen2026, p. 24]. By the rule of 1.062, a machine of one speed would need a coefficient of 4.52 at $\qty{35}{°C}$ to reach four stars, and few do. The machine of @ex:bld-cspf, run at one speed, gets three stars. The levels push buyers to inverters, which already made 70 percent of the 2.3 million machines sold in 2022 [@nguyen2026, p. 9].

The European Union uses a similar label with letters [@eu2011ac]. Its seasonal factor SEER uses European bins and a design temperature of $\qty{35}{°C}$, and a machine needs at least 8.50 for A+++, 6.10 for A++ and 5.60 for A+. It also gives the heat pump a winter factor, SCOP, with a design temperature of $\qty{-10}{°C}$ for the average climate. The bins and the rules differ from those of TCVN, so a European A++ and a Vietnamese five stars are close but not the same.

::: example ex:bld-season (The value of two stars)
The air conditioner of a bedroom runs for 1200 hours in a year and moves $\qty{2.0}{kW}$ of heat on average, $\qty{2400}{kW.h}$ in all. Compare the electrical energy of a machine with a CSPF of 3.10, which just reaches one star, and one with 5.00, at four stars.

*Estimate.* The better machine has a factor about 1.6 times larger, so it uses about 0.6 times as much.

*Solution.* The electrical energy is the heat over the factor:
$$ E_{3.10} = \frac{\qty{2400}{kW.h}}{3.10} = \qty{774}{kW.h} , \qquad E_{5.00} = \frac{\qty{2400}{kW.h}}{5.00} = \qty{480}{kW.h} . $$
The better machine saves $\qty{294}{kW.h}$ a year. At a round price of 3000 đồng for each kilowatt hour, that is about 0.9 million đồng a year.

*Check.* $480/774 = 0.62$, close to the estimate of 0.6.
:::

The saving grows with the hours. A machine in Hanoi that runs as many hours as the dots of @fig:bld-bins moves several times the heat of the standard season, and saves several times as much.

::: check chk:bld-labels
1. With the load of @eq:bld-load, find the load at $\qty{30}{°C}$ for a machine with $\phi_{35} = \qty{3.52}{kW}$.
2. A machine of one speed meets a load of 0.40 of its capacity. Find the part load factor.
3. Two bins carry the same heat. In one the coefficient is 3, in the other 6. Find the factor of the two together.
4. A split machine of $\qty{3.5}{kW}$ has a CSPF of 4.5. How many stars does it get under TCVN 7830:2021?
:::

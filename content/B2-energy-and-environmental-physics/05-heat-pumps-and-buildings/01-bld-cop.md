---
title: Moving heat uphill
---

An air conditioner is a heat pump that faces the other way. It takes heat from a cool room and gives it to a hot street, which is the wrong way for heat to flow by itself. This section puts the temperatures of a room and a street into the limits of T1. Then it asks which temperatures the machine works between, and how close real machines come.

## Two coefficients

T1 measured a machine of this kind with two numbers (T1, @eq:frg-cop). The coefficient $K_\mathrm{fr} = Q_\mathrm{c}/W_\mathrm{in}$ counts the heat taken from the cold side for each joule of work. The coefficient $K_\mathrm{hp} = Q_\mathrm{h}/W_\mathrm{in}$ counts the heat given to the warm side. Energy is conserved, so $Q_\mathrm{h} = Q_\mathrm{c} + W_\mathrm{in}$ and $K_\mathrm{hp} = K_\mathrm{fr} + 1$ (T1, @eq:frg-plus-one).

For an air conditioner the cold side is the room, and $K_\mathrm{fr}$ is the number that matters. Makers call it the energy efficiency ratio, EER, when it is measured at one test point. The machine of @fig:bld-opening has
$$ K_\mathrm{fr} = \frac{\qty{3.52}{kW}}{\qty{0.96}{kW}} = 3.67 . $$
An American table gives the same ratio as 12.5 British thermal units per watt hour [@daikin2024, p. 4], and $12.5/3.412 = 3.66$. The street gets $\qty{4.48}{kW}$, so $K_\mathrm{hp} = 4.67$. Many machines can also run backwards in winter and heat the room. Then the room is the warm side, and $K_\mathrm{hp}$ is the number that matters.

The heat to the street is real heat. A wall of a block of flats with ten such units at full power gives $\qty{45}{kW}$ to the air of the street, more than the units take from the flats.

## The Carnot limit

::: example ex:bld-carnot (The limits for a room and for a house)
(a) A room is kept at $\qty{27}{°C}$ while the street is at $\qty{35}{°C}$. Find the most heat that any machine could take from the room for each joule of work. (b) In a cold country, a heat pump warms the water of a floor to $\qty{35}{°C}$ with heat from air at $\qty{0}{°C}$. Find the most heat that it could give for each joule.

*Estimate.* The lift is $\qty{8}{K}$ in (a) and $\qty{35}{K}$ in (b). Both limits are near $\qty{300}{K}$ divided by the lift, about 40 and about 9.

*Solution.* (a) The limit of a fridge is $K_\mathrm{fr} \le T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c})$ (T1, @eq:sdl-fridge-limit). With $T_\mathrm{c} = \qty{300.15}{K}$ and $T_\mathrm{h} = \qty{308.15}{K}$,
$$ K_\mathrm{fr} \le \frac{\qty{300.15}{K}}{\qty{8}{K}} = 37.5 . $$
(b) By T1, @eq:frg-hp-limit, with $T_\mathrm{h} = \qty{308.15}{K}$ and $T_\mathrm{c} = \qty{273.15}{K}$,
$$ K_\mathrm{hp} \le \frac{\qty{308.15}{K}}{\qty{35}{K}} = 8.80 . $$

*Check.* The machine of @fig:bld-opening reaches 3.67, a tenth of the limit of (a). Both limits fall as the lift grows, and the small lift of a room and a street makes the limit of (a) huge.
:::

A tenth of the limit looks poor. But the room and the street are not the temperatures at which the machine works.

## The lift that the machine sees

Heat flows only from hot to cold. To take heat from the room, the refrigerant in the indoor coil must be colder than the air of the room. To give heat to the street, the refrigerant in the outdoor coil must be hotter than the street. The coil indoors has a second job. Air at $\qty{27}{°C}$ with a wet-bulb temperature of $\qty{19}{°C}$, the test air of the standards, has a dew point near $\qty{14.6}{°C}$. A coil below the dew point condenses water out of the air, and the room becomes drier as well as cooler.

::: figure fig:bld-ladder {fig=b2-05-ladder width=0.78}
The ladder of temperatures of an air conditioner on a day at $\qty{35}{°C}$. The room is at $\qty{27}{°C}$, and the dew point of its air is $\qty{14.6}{°C}$. The coil indoors is taken at $\qty{10}{°C}$ and the coil outdoors at $\qty{45}{°C}$, typical values that are not from the maker. The room and the street are $\qty{8}{K}$ apart, but the refrigerant must lift its heat by $\qty{35}{K}$.
:::

@fig:bld-ladder draws the ladder, with typical temperatures of the coils. The coil indoors is at about $\qty{10}{°C}$ and the coil outdoors at about $\qty{45}{°C}$, so the refrigerant lifts its heat by $\qty{35}{K}$, not by $\qty{8}{K}$. The limit for the coils is
$$ K_\mathrm{fr} \le \frac{\qty{283.15}{K}}{\qty{35}{K}} = 8.09 . $$
The real machine reaches 3.67, which is 0.45 of this limit. T1 found the same rule for heat pumps that heat houses: real machines reach about half of the limit of their coils (T1, @sec:frg-carnot-limits).

The gaps at the two coils are the same loss as in the engine of Chapter 4 that must give power (@def:pwp-endoreversible). A larger coil passes the same heat across a smaller gap and raises the limit. But it costs more copper and aluminium, and it takes more room on the wall.

## A real machine

The maker of the machine of @fig:bld-opening gives its full capacity and its power at many outdoor temperatures. @tbl:bld-daikin keeps the rows for a room at $\qty{27}{°C}$. The total capacity is split into a sensible part, which cools the air, and the rest, which condenses water out of it.

| Outdoor | Total capacity | Sensible part | Power | $K_\mathrm{fr}$ |
| --- | --- | --- | --- | --- |
| $\qty{20}{°C}$ | $\qty{4.01}{kW}$ | $\qty{3.00}{kW}$ | $\qty{0.74}{kW}$ | 5.42 |
| $\qty{25}{°C}$ | $\qty{3.85}{kW}$ | $\qty{2.93}{kW}$ | $\qty{0.82}{kW}$ | 4.70 |
| $\qty{30}{°C}$ | $\qty{3.68}{kW}$ | $\qty{2.86}{kW}$ | $\qty{0.89}{kW}$ | 4.13 |
| $\qty{32}{°C}$ | $\qty{3.61}{kW}$ | $\qty{2.84}{kW}$ | $\qty{0.91}{kW}$ | 3.97 |
| $\qty{35}{°C}$ | $\qty{3.52}{kW}$ | $\qty{2.80}{kW}$ | $\qty{0.96}{kW}$ | 3.67 |
| $\qty{40}{°C}$ | $\qty{3.36}{kW}$ | $\qty{2.73}{kW}$ | $\qty{1.04}{kW}$ | 3.23 |
| $\qty{46}{°C}$ | $\qty{1.72}{kW}$ | $\qty{1.65}{kW}$ | $\qty{0.59}{kW}$ | 2.92 |

: The full capacity and the power of a split air conditioner of $\qty{3.52}{kW}$ against the outdoor temperature, for a room at $\qty{27}{°C}$ with a wet-bulb temperature of $\qty{19}{°C}$ [@daikin2024, p. 19]. The row at $\qty{35}{°C}$ is the rated point. The last column is the total capacity over the power. {#tbl:bld-daikin}

::: figure fig:bld-cop {fig=b2-05-cop width=0.85 interactive=bld-cop}
The coefficient $K_\mathrm{fr}$ against the outdoor temperature, for a room at $\qty{27}{°C}$. The upper curve is the Carnot limit of the room and the street. The middle curve is the limit of the coils, with the coil indoors at $\qty{10}{°C}$ and the coil outdoors $\qty{10}{K}$ above the street. The dots are the machine of @tbl:bld-daikin. Above $\qty{40}{°C}$ the machine protects itself and runs at half its capacity. In the moving figure you set the temperatures of the room and the street and the gaps at the coils.
:::

@fig:bld-cop sets the rows of the table against the two limits. Every curve falls as the street grows hotter, since the lift grows. From $\qty{20}{°C}$ to $\qty{40}{°C}$ the machine falls from 5.42 to 3.23. The limit of the coils falls from 14.2 to 7.1 over the same range, and the machine stays between 0.38 and 0.46 of it. Its capacity falls too, from 4.01 to $\qty{3.36}{kW}$, just when the room needs most. Above $\qty{40}{°C}$ the machine cuts its own output to protect the compressor.

Where does the rest of the limit go? Part of the work is lost in the compressor, in its motor, in friction and in gas that leaks back past the piston. Part is lost in the throttle, which makes entropy (T1, @sec:frg-vapour-compression). And part drives the two fans, $\qty{29}{W}$ indoors and $\qty{46}{W}$ outdoors [@daikin2024, p. 4]. The fans use 8 percent of the $\qty{0.96}{kW}$ and move no heat uphill at all.

The drying is not small. At the rated point the sensible part is $\qty{2.80}{kW}$ of the $\qty{3.52}{kW}$. The other $\qty{0.72}{kW}$, a fifth of the heat that the machine moves, comes from water vapour that condenses on the coil and drips out through a pipe. In the damp summer of Hanoi, that drier air is part of what makes a cooled room comfortable.

::: check chk:bld-cop
1. A machine takes $\qty{0.89}{kW}$ and moves $\qty{3.68}{kW}$ out of a room. Find $K_\mathrm{fr}$, $K_\mathrm{hp}$ and the heat to the street.
2. Find the Carnot limit of cooling for a room at $\qty{25}{°C}$ and a street at $\qty{35}{°C}$.
3. Why must the coil indoors be colder than the dew point of the room?
4. Why does the capacity of a machine fall on the hottest days?
:::

---
title: The Carnot limits
---

How much heat can a heat pump give for each joule, at best? Chapter 7 answered the question for a fridge. The best fridge is a reversible engine run backward, and @eq:sdl-fridge-limit gives its coefficient: $K_\mathrm{fr} \le T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c})$. For the same machine, @eq:frg-plus-one adds one. So the limit of a heat pump is
$$ K_\mathrm{hp} \le \frac{T_\mathrm{c}}{T_\mathrm{h} - T_\mathrm{c}} + 1 = \frac{T_\mathrm{h}}{T_\mathrm{h} - T_\mathrm{c}} , $$ {#eq:frg-hp-limit}
with the equal sign only for a reversible machine. Both limits are Carnot coefficients, and both have the difference $T_\mathrm{h} - T_\mathrm{c}$ below the line. The engineers call that difference the lift.

::: example ex:frg-winter-limit (The Carnot limit of a heat pump in winter)
A house is kept at \qty{21}{°C} while the air outside is at \qty{-5}{°C}. Find the most heat that any heat pump can give the house for each joule of work. Find also the most heat that it can take from the air.

*Solve.* In kelvins, $T_\mathrm{h} = \qty{294.15}{K}$ and $T_\mathrm{c} = \qty{268.15}{K}$, so the lift is \qty{26}{K}. By @eq:frg-hp-limit,
$$ K_\mathrm{hp} \le \frac{294.15}{26} = 11.3 . $$
Of each \qty{11.3}{J} that reach the house, \qty{1}{J} is the work and \qty{10.3}{J} come from the air.

*Check.* An electric heater gives \qty{1}{J} for each joule. The limit is eleven times better, even with the air below freezing.
:::

@fig:frg-carnot-cop draws both limits against the lift, with the warm side held at \qty{21}{°C}. A small lift makes the limits huge, and a large one brings them down fast. At a lift of \qty{10}{K} a reversible heat pump would give \qty{29}{J} for each joule, and at \qty{60}{K} only \qty{4.9}{J}. The limit of a heat pump never falls to 1, however cold the air, since $T_\mathrm{h}$ is always more than $T_\mathrm{h} - T_\mathrm{c}$ while $T_\mathrm{c} > 0$.

::: figure fig:frg-carnot-cop {fig=t1-09-carnot-cop width=0.8 interactive=frg-carnot-cop}
The Carnot limits of @eq:sdl-fridge-limit and @eq:frg-hp-limit against the lift $T_\mathrm{h} - T_\mathrm{c}$, with $T_\mathrm{h} = \qty{294.15}{K}$. The two curves differ by 1 everywhere. The dots mark the house of @ex:frg-winter-limit, with a lift of \qty{26}{K}: 11.3 for the heat pump and 10.3 for the fridge.
:::

::: simulation sim:frg-cycle (The Carnot cycle run backward) {sim=cycle}
The program `sims/T1/cycle` of Chapter 6 (@sim:eng-cycle) also runs the Carnot cycle of an ideal gas backward. It holds the warm side at \qty{293}{K} and moves the cold side from \qty{250}{K} up to \qty{290}{K}. For each one it adds up the work and the heats of the four steps and divides. With the cold side at \qty{250}{K} the gas takes in 5.81 joules of heat for each joule of work and gives out 6.81. At \qty{280}{K} the numbers are 21.5 and 22.5, and at \qty{290}{K} they are 96.7 and 97.7. The two always differ by 1, and they agree with @eq:sdl-fridge-limit and @eq:frg-hp-limit. The program writes them to the file `carnot.csv`.
:::

## The lift that a machine sees

A real heat pump faces a larger lift than the house and the air. Heat flows only from warmer to colder, so the fluid must be colder than the outside air to take heat from it. It must also be warmer than the water that it heats. In a typical air source heat pump the cold coils run about \qty{6}{K} below the air. The hot side runs about \qty{5}{K} above the water that flows out to the floors or the radiators of the house. @fig:frg-lifts shows the ladder of temperatures on a day at \qty{-5}{°C}.

::: figure fig:frg-lifts {fig=t1-09-lifts width=1}
The temperatures of a heat pump on a day at \qty{-5}{°C}, with the house at \qty{21}{°C}. The cold coils run at \qty{-11}{°C}. (a) With underfloor heating, the water flows out at \qty{35}{°C} and the hot side runs at \qty{40}{°C}, a lift of \qty{51}{K}. (b) With small radiators, the water must flow out at \qty{55}{°C}, and the hot side runs at \qty{60}{°C}, a lift of \qty{71}{K}.
:::

For the underfloor heating, the limit of @eq:frg-hp-limit is $313.15/51 = 6.14$. For the radiators, it is $333.15/71 = 4.69$. The friction of the compressor and the flow through its valves lose more, and real machines reach about half of their limit. So the same heat pump gives about 3 joules for each joule with the floor and about 2.3 with the radiators. That is why the people who fit heat pumps ask for large radiators or warm floors, and for well insulated houses. A cooler flow is the cheapest way to cut the lift.

A warmer source helps in the same way. The ground a metre or two down stays near \qty{10}{°C} through the winter, while the air may fall to \qty{-5}{°C}. A ground source heat pump has a smaller lift, and @sec:frg-real shows that it does better in the data.

::: check chk:frg-carnot-limits
1. Find the Carnot limit of a heat pump that warms a house at \qty{20}{°C} from the air at \qty{0}{°C}, and at \qty{-20}{°C}.
2. A freezer at \qty{-20}{°C} stands in a kitchen at \qty{20}{°C}. Find its Carnot limit $K_\mathrm{fr}$.
3. Why must the cold coils of a heat pump be colder than the outside air?
4. Show that the Carnot limit of a heat pump is more than 1 for every $T_\mathrm{c} > 0$.
:::

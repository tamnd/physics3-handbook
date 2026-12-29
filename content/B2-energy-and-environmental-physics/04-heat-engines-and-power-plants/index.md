---
title: Heat engines and power plants
---

::: figure fig:pwp-opening {fig=b2-04-opening width=1}
Where the heat of the coal goes in a coal plant of $\qty{650}{MW}$ with steam at $\qty{16.5}{MPa}$ and $\qty{566}{°C}$. The flows come from the design study of the US National Energy Technology Laboratory [@netl2019, p. 383]. The widths are in units of the heat of the coal. The 100 units are its full heat, with the heat that the water vapour in the smoke would give up if it condensed. Section 1 calls this the higher heating value. Of each 100 units, 39 reach the grid, 48 go to the cooling water and 13 go up the stack. Another 3 leave from hot surfaces, motors and ash. The thin band on the left is the warmth of the air and water that enter.
:::

A coal power plant burns its fuel in a furnace, where the flame is well over $\qty{1000}{°C}$. Tubes in the walls of the furnace carry water at a high pressure. The water boils, and the steam leaves the boiler at about $\qty{566}{°C}$. It spins a turbine, which turns a generator. Then it condenses in tubes cooled by water from a river, the sea or a cooling tower.

@fig:pwp-opening follows the heat of the coal through a plant of this kind. The US National Energy Technology Laboratory worked out its flows in detail, for a plant of $\qty{650}{MW}$ [@netl2019, pp. 376, 383]. Of each 100 units of heat in the coal, only 39 leave as electricity. Almost half goes into the cooling water, and 13 units go up the stack with the smoke.

The cooling water takes more heat than the grid gets. Even a perfect engine at these temperatures would have to give away about a third of the heat. Chapter 6 of T1 showed that every heat engine must give heat to a cold body (T1, @eq:eng-limit). This chapter asks how close real plants come to that limit, and what stops them.

We start with the limit itself, for the temperatures of a real plant. The flame, the steel of the tubes and the cooling water each set a temperature. Then we follow water and steam round the Rankine cycle of a steam plant, with numbers from steam tables. Last, we turn to the gas turbine, which burns gas in compressed air and runs on the hot gas. Its exhaust is still hot enough to boil water. Section 4 puts that heat to use in a combined cycle. Section 5 follows the heat that every plant gives to its cooling water, and Section 6 reads the efficiency of two real plants hour by hour from public data.

## Goals

After this chapter you can:

- apply the Carnot limit of T1 to the temperatures of a real plant, and say how far below it the plant runs and why;
- find the limit set by the flame gas as it cools, and tell it from the limit set by the metal of the boiler;
- compare real plants with the efficiency of an engine that is reversible inside;
- follow the Rankine cycle on a temperature-entropy diagram, read its enthalpies from steam tables, and compute its efficiency;
- find the mean temperature at which a cycle takes in heat, and use it to explain the gap to the Carnot limit;
- say what superheat, reheat and supercritical steam gain;
- derive the efficiency of the ideal Brayton cycle from its pressure ratio, and say why the gas turbine runs hot;
- combine a gas turbine and a steam cycle, and compute the efficiency of the pair (T1, @eq:eng-combined);
- use the heat rate, the cooling water and the heat to a river, and say what combined heat and power gains;
- find the efficiency of real plants hour by hour from public data, and explain how it changes with the load and the weather.

## Are you ready?

This chapter uses the heat engines of T1, Chapter 6, the vapour-compression cycle of T1, Chapter 9, and the entropy of T1, Chapter 8. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:pwp-ready
1. Find the Carnot efficiency of an engine between $\qty{500}{K}$ and $\qty{300}{K}$. (T1, @eq:eng-carnot)
2. Water flows steadily through a heater with no moving parts. It enters with $h = \qty{100}{kJ/kg}$ and leaves with $h = \qty{400}{kJ/kg}$. Find the heat that each kilogram takes in. (T1, @eq:frg-steady-flow)
3. Wet steam at $\qty{10}{kPa}$ has $s = \qty{6.00}{kJ/(kg K)}$. There $s_\mathrm{l} = \qty{0.649}{kJ/(kg K)}$ and $s_\mathrm{v} = \qty{8.149}{kJ/(kg K)}$. Find the share of the mass that is vapour. (T1, @eq:frg-mix)
4. An ideal gas with $\gamma = 1.4$ at $\qty{300}{K}$ is squeezed with no heat flow to one tenth of its volume. Find its new temperature. (T1, @eq:cal-adiabat-temp)
:::

## Predict

A plant makes steam at $\qty{565}{°C}$ and cools it with a river at $\qty{30}{°C}$. Before you read on, guess the largest share of the heat of the steam that any engine between these two temperatures could turn into work. Is it near 30 percent, 50 percent, 65 percent or 90 percent? Write down your guess and a reason. Section 1 answers it, and then asks why no real plant gets there.

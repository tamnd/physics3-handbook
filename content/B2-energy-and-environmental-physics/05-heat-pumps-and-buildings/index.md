---
title: Heat pumps and buildings
---

::: figure fig:bld-opening {fig=b2-05-opening width=1}
The flows of energy of a split air conditioner of $\qty{3.5}{kW}$ at its rated point, a room at $\qty{27}{°C}$ and a street at $\qty{35}{°C}$. The numbers come from the table of the maker [@daikin2024, p. 19]. The indoor unit takes $\qty{3.52}{kW}$ of heat from the air of the room. The outdoor unit takes $\qty{0.96}{kW}$ of electricity and gives $\qty{4.48}{kW}$ of heat to the street. Two pipes between the units carry the refrigerant. Not to scale.
:::

On 24 June 2026 the heat lay over the north of Vietnam all day and all night. At 22:15 the northern grid carried $\qty{30209}{MW}$, a record [@thao2026]. Offices and most factories had stopped by then, and people were at home, many of them asleep in cooled bedrooms. Vietnam has some 23 to 25 million room air conditioners, which use 6 to 10 percent of the electricity of the country over a year. In several countries of Southeast Asia, cooling already takes 20 to 30 percent of the peak demand [@nguyen2026, pp. 9, 12].

@fig:bld-opening shows what one of these machines does at its rated point. It takes $\qty{0.96}{kW}$ of electricity and moves $\qty{3.52}{kW}$ of heat out of the room. That is more than three and a half times the energy it uses. Yet no energy is made. The machine moves heat from a cool room to a hot street, and the street gets the heat of the room and the electricity together, $\qty{4.48}{kW}$. Chapter 9 of T1 showed how a heat pump does this and set the limit on it (T1, @eq:frg-hp-limit). This chapter applies that physics to the air conditioner of a home, and then to the walls around it.

We start with the limit for a room and a street, and with the larger gap that the coils of a real machine must bridge. Section 2 follows a machine through a season of changing weather and load, and reads the energy label that sums up the season in one number. Section 3 finds the heat that comes in through walls, windows and roofs, the heat that the machine must then pump out. Section 4 adds up the heat of a whole house over a year, and Section 5 asks which change saves most. Section 6 measures the heat that leaks into a cool box.

## Goals

After this chapter you can:

- use the coefficients of performance of T1 for cooling and heating, and compare real machines with the Carnot limit of the air and with the limit of their coils;
- read the capacity and the power of an air conditioner from the table of its maker, and say why both change with the outdoor temperature;
- compute a seasonal performance factor as a weighted mean over the hours of a season, and read the CSPF of TCVN 7830:2021 and the SEER and SCOP of a European label;
- find the electricity of a season from the label;
- compute the U-value of a wall, a window and a roof from its layers, with the surface resistances of the standard;
- find the sol-air temperature of a roof in the sun, and say what a white roof saves.

## Are you ready?

This chapter uses the fridges and heat pumps of T1, Chapter 9, the Carnot limits of T1, Chapter 7, and the conduction of heat of T1, Chapter 5. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:bld-ready
1. A fridge takes $\qty{100}{W}$ of electricity and removes $\qty{150}{W}$ of heat from its inside. Find $K_\mathrm{fr}$. (T1, @eq:frg-cop)
2. The same machine runs as a heat pump. Find $K_\mathrm{hp}$. (T1, @eq:frg-plus-one)
3. Find the Carnot limit of a fridge between $\qty{270}{K}$ and $\qty{300}{K}$. (T1, @eq:sdl-fridge-limit)
4. Two layers of $\qty{0.10}{K/W}$ and $\qty{0.30}{K/W}$ lie in series, with $\qty{8}{K}$ across both. Find the heat flow rate. (T1, @eq:htr-series)
:::

## Predict

A room is kept at $\qty{27}{°C}$ and the street outside is at $\qty{35}{°C}$. Before you read on, guess the most heat that any air conditioner could move out of the room for each joule of electricity. Is it near 4, 10, 40 or 400? Write down your guess and a reason. Section 1 answers it, and then asks why real machines move only 3 to 6 joules.

---
title: Engines
---

::: figure fig:eng-opening {fig=t1-06-opening width=1}
Where the energy of the fuel goes in four engines. The coloured part of each bar is the work that the engine gives out, and the grey part is the heat that it gives to the air or to a river. Smeaton measured fifteen engines of the type of Newcomen in 1767, and the engines of Watt did about five times better [@thurston1878]. The two power stations are the mean of the coal stations and of the gas stations of the combined cycle in the United States in 2025 [@eia2025].
:::

In 1767 the engineer John Smeaton went round fifteen steam engines that pumped water out of the coal mines near Newcastle. For each bushel of coal that they burned, they lifted on average 5.6 million pounds of water by one foot [@thurston1878]. That is less than one per cent of the energy of the coal. The engines of James Watt, a generation later, did about five times better. A gas power station of today turns nearly half the energy of its fuel into electric energy (@fig:eng-opening).

A car does worse than such a station. It burns petrol, and less than a third of the energy of the fuel moves the car. The rest leaves as heat, through the radiator and the exhaust pipe. Two hundred and fifty years of engineering have raised the share from one per cent to about one half, and no further. Why can no engine use all the energy of its fuel?

This chapter answers with the physics of the engine itself. An engine takes heat from a hot body, turns part of it into work and gives the rest to a cold body. It does this again and again, in a cycle. The first section sets up this picture and defines the efficiency. Then we follow a gas round the cycles of three real engines: the petrol engine, the diesel engine and the Stirling engine, which can run on a cup of hot water. The cycle of Carnot sets the limit for every engine between two temperatures. Real power stations come next, measured against that limit. A lab with a toy Stirling engine ends the chapter.

The chapter uses the first law, the work $W = -\int p\,\mathrm{d}V$ and the isotherm of Chapter 3. It also uses the heat capacity $C_V$, the ratio $\gamma$ and the adiabat of Chapter 4.

## Goals

After this chapter you can:

- describe a heat engine as a cycle between two heat reservoirs, and use its efficiency $\eta = W_\mathrm{out}/Q_\mathrm{h}$;
- compute the work and the efficiency of the Otto, the Diesel and the Stirling cycles of an ideal gas;
- derive the efficiency of the Carnot cycle, $1 - T_\mathrm{c}/T_\mathrm{h}$, and use it as the limit for every engine between two temperatures;
- compare real power stations with the Carnot limit and with the efficiency at the largest power, from the data of the EIA;
- measure the speed of a toy Stirling engine against the difference of temperature that drives it.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:hwk-first-law and @sec:hwk-pv-work again, or @sec:cal-cp-cv.

::: check chk:eng-ready
1. A gas takes in \qty{300}{J} of heat and does \qty{120}{J} of work on a piston. Find the change of its internal energy.
2. \qty{0.10}{mol} of an ideal gas expands at a fixed \qty{400}{K} from \qty{1.0}{L} to \qty{3.0}{L}. Find the heat that it takes in.
3. Air at \qty{300}{K} is squeezed fast, with no heat out, to a fifth of its volume. Find its temperature, with $\gamma = 1.40$.
4. Find the heat capacity at a fixed volume of \qty{0.20}{mol} of air.
5. A gas goes round a closed path on the $p$-$V$ diagram, clockwise. Does it do net work on its surroundings, or do they do net work on it?
:::

## Predict

Before you read on, look at @fig:eng-predict. A toy engine sits on a cup of hot water and turns. Now set it on a bowl of ice instead. Will it stand still, turn the same way as before, or turn the other way? Write down your guess. @lab:eng-stirling gives the answer.

::: figure fig:eng-predict {fig=t1-06-predict width=0.8}
A toy Stirling engine in a room at \qty{21}{°C}. (a) On a cup of water at \qty{80}{°C} its flywheel turns. (b) The same engine on a bowl of ice at \qty{0}{°C}.
:::

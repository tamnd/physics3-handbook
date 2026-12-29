---
title: Misconceptions about power plants
---

Power plants are large, hot and far away, and the numbers that reach the news are short. Each box below names a wrong idea, says why it fails and points to the section that settles it.

::: misconception mis:pwp-better-engineer (A better engineer could reach the Carnot limit)
"Real plants miss the limit only because their builders are not good enough." The Carnot limit needs every flow of heat to cross a difference of temperature that tends to zero. Heat then flows at a rate that tends to zero, and the plant sends out no power. A plant that sells power must let its heat cross real differences, and each one loses work (@sec:pwp-carnot-limit). The largest loss is in the boiler. The flame gas cools from about $\qty{2160}{K}$, but the steam is held below about $\qty{840}{K}$ by the steel of the tubes. A joule that leaves the hottest gas for the steam at $\qty{838}{K}$ loses $\qty{0.221}{J}$ of work, and later joules from cooler gas lose less. Friction and leaks are a smaller part of the gap.
:::

::: misconception mis:pwp-waste-fault (The waste heat of a plant is a design fault)
"A good plant would turn all its heat into electricity." No engine can. T1 showed that every heat engine must give heat to a cold body (T1, @eq:eng-limit). Between steam at $\qty{838}{K}$ and a river at $\qty{303}{K}$ even a Carnot engine gives $1 - 0.638 = 0.362$ of its heat to the river (@sec:pwp-carnot-limit). The coal plant of the opening gives 48 of each 100 units to its cooling water. Most of that heat must go somewhere, at any skill of design. What design can change is the temperature at which the heat leaves. A plant of combined heat and power gives it out warm enough to use (@sec:pwp-cooling).
:::

::: misconception mis:pwp-hotter-flame (A hotter flame by itself makes a better plant)
"Burn the fuel hotter and the plant runs better." In a steam plant the flame is already far hotter than the steam. What sets the efficiency is the temperature at which the steam takes in its heat, and the steel of the boiler limits it (@sec:pwp-rankine). A hotter flame with the same steam only makes the drop from the gas to the steam larger, and that loses more work. The gas turbine gains from a hot flame because there the hot gas itself drives the turbine (@sec:pwp-brayton). Its blades are cooled, and they meet each part of the gas only for a moment.
:::

::: misconception mis:pwp-burn-twice (A combined cycle burns its fuel twice)
"The gas burns once in the gas turbine and again in the boiler." The fuel burns once, in the burner of the gas turbine. The heat recovery steam generator has no flame. It takes heat from the exhaust that the gas turbine would throw away (@sec:pwp-combined). In @ex:pwp-combined the plant burns fuel at $\qty{802}{MW}$ and the gas turbine gives $\qty{329}{MW}$. The steam turbine adds $\qty{156}{MW}$ from the same fuel. Some plants do add burners in the boiler, to make more steam at times of peak demand. That fuel is extra, and it counts against the efficiency like any other.
:::

::: misconception mis:pwp-world-waste (A plant of 40 percent wastes 60 percent of the energy of the world)
"Power plants throw away most of our energy." They throw away 60 percent of the fuel that they burn, not of all energy. Most of the fuel of the world is burnt outside power plants, in homes, factories and engines. In 2024 the plants of the world made $\qty{18276}{TW h}$ of electricity from coal, gas and oil [@owid2026energy]. At a mean efficiency of 0.40, a model value, they burnt $\qty{45700}{TW h}$ of fuel and gave out $\qty{27400}{TW h}$ as heat (@sec:pwp-cooling). That is 16 percent of the $\qty{176737}{TW h}$ of primary energy of the world, by the substitution count of Chapter 1 [@owid2026energy]. The loss is large, but it is a sixth, not three fifths.
:::

::: misconception mis:pwp-water-used-up (Cooling water is used up)
"A power plant drinks a river." A plant cooled once through takes in about $\qty{37}{t/s}$ of water for each gigawatt and sends almost all of it back, $\qty{8}{K}$ warmer (@sec:pwp-cooling). The harm is the heat, not a loss of water. A plant with a cooling tower takes in far less, but it does use up water. About $\qty{0.5}{t/s}$ for each gigawatt leaves as vapour, and the river does not get it back. Taking in water and using it up are not the same, and the records of water count them apart.
:::

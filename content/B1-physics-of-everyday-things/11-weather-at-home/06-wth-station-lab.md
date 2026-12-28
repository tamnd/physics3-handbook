---
title: "Lab: a weather station at home"
---

A weather station needs a barometer, a thermometer and a way to find the dew point. A phone has the barometer, and a kitchen has the rest. In this lab you measure the dew point with a cup of ice water, cooled until its shiny wall fogs. From the dew point and the temperature you find the height of the cloud base by @eq:wth-cloud-base. Then you check both against the report of the nearest airport. A plastic bottle makes the cloud of @sec:wth-clouds.

::: lab lab:wth-home-station (A weather station at home) {kind=home kit=kitchen}
*Goal.* Measure the dew point of the outdoor air on several days with a cup of ice water and a kitchen thermometer. Find the height of the cloud base from it, and compare both with the airport report. Make a cloud in a bottle, and see what the smoke does.

*Kit.* A thin metal cup, such as a steel mug or a clean food tin with a smooth rim, shiny on the outside. A kitchen thermometer with a probe that reads to $\qty{0.1}{°C}$ or $\qty{0.5}{°C}$. Ice and water, a spoon and a torch. A phone with a weather app, or a website that shows the reports of the nearest airport. For the bottle, a clear plastic bottle of $\qty{1.5}{L}$ with its cap, a little warm tap water, and a box of matches.

::: safety
Only an adult strikes the match. Blow it out over the sink before the smoke goes into the bottle, and never drop a burning match in. Do not heat the bottle and never use a pump on it: a pumped bottle can burst. Wipe up spilled water and ice at once, since a wet floor is slippery.
:::

@fig:wth-lab-glass shows the cup.

::: figure fig:wth-lab-glass {fig=b1-11-lab-glass width=0.8}
The dew-point cup. Water in a thin metal cup is cooled with small pieces of ice and stirred, with the probe of a thermometer in the water. A torch shines on the outside of the cup. When the cup reaches the dew point of the air, a thin grey film of water forms on its wall.
:::

*Method.*

1. Work outdoors in the shade, or on a balcony, at about the same hour each day. Air indoors may be drier or wetter than outside, above all in a room with air conditioning.
2. Fill the cup two thirds with tap water. Put in the probe and wait until the reading is steady.
3. Add one small piece of ice and stir. Watch the wall of the cup in the light of the torch. Add more ice, a piece at a time, and keep stirring.
4. When a dull film first spreads over the shiny wall, read the thermometer. This is $T_1$.
5. Take out the ice that is left, and let the water warm while you stir. When the film goes, read the thermometer again. This is $T_2$. Your dew point is the mean of $T_1$ and $T_2$.
6. Read the air temperature $T$ with the same probe, held in the shade and dry, for a minute.
7. Write down the temperature, the dew point and the cloud base in the latest report of the nearest airport. Note the amount of cloud. The rule works best for cumulus with flat bases, reported as few or scattered.
8. Repeat on as many days as you can.
9. For the bottle, put a little warm water in it, cap it and shake. Squeeze hard, hold for five seconds and let go. Look for a mist. Then let an adult blow out a match and hold it in the open neck so that a little smoke goes in. Cap, squeeze, hold and let go again.

*Analysis.* For each day compare your dew point with that of the airport. From your $T$ and your dew point, the cloud base is
$$ z_\mathrm{b} = \qty{125}{m/K} \times (T - T_\mathrm{d}) $$
by @eq:wth-cloud-base. An error of $\qty{1}{K}$ in $T - T_\mathrm{d}$ moves $z_\mathrm{b}$ by $\qty{125}{m}$. Compare it with the reported base.

*Sample readings.* The values of $T$, $T_\mathrm{d}$ and the cloud base below are real airport reports, from Noi Bai at 13:00 on seven days of October 2024, all with few or scattered cloud and no rain [@smith2011]. The readings of the cup are simulated, not measured. They take the dew point of the airport, a cup that reads half a degree low, and a random error of half a degree. For $T$ we use the airport value.

| Day | $T$ (°C) | $T_\mathrm{d}$ (°C) | Cup, simulated (°C) | Base from the cup (m) | Base reported (m) |
| --- | --- | --- | --- | --- | --- |
| 12 Oct | 32 | 21 | 20.5 | 1438 | 1372 |
| 13 Oct | 32 | 21 | 20.0 | 1500 | 1372 |
| 14 Oct | 32 | 23 | 22.5 | 1188 | 1189 |
| 15 Oct | 32 | 23 | 23.0 | 1125 | 1036 |
| 16 Oct | 31 | 22 | 21.0 | 1250 | 1067 |
| 17 Oct | 32 | 23 | 22.5 | 1188 | 1463 |
| 18 Oct | 31 | 24 | 23.5 | 938 | 1006 |

On average the cup reads $\qty{0.6}{K}$ below the airport dew point. The base from the cup is $\qty{17}{m}$ above the reported base on average, and the two differ by $\qty{143}{m}$ as a root mean square. @fig:wth-lab-dew plots both comparisons.

::: figure fig:wth-lab-dew {fig=b1-11-lab-dew width=1}
The cup against the airport, for seven days of October 2024 at Noi Bai. (a)~The dew point from the cup against the dew point in the airport report. (b)~The cloud base from @eq:wth-cloud-base with the cup reading against the reported base. The dashed lines mark where the two would be equal. The cup readings are simulated, not measured; the airport values are real reports [@smith2011].
:::

*Model and limits.* The simulated readings show the size of the errors, not the truth of the method. A real cup reads low for a plain reason: water forms on the outside of its wall, and the wall is a little warmer than the water inside. A thin metal cup and steady stirring make the gap small. The airport reports $T$ and $T_\mathrm{d}$ to the nearest degree and the base in steps of $\qty{100}{ft}$, about $\qty{30}{m}$, so its values have errors too. Your home may be tens of kilometres from the airport. The rule of the cloud base assumes that the air is well mixed from the ground to the cloud, which holds best on sunny afternoons. On 17 October the reported base was $\qty{338}{m}$ above the rule applied to the airport values. A single cumulus can be higher or lower than its neighbours.

*Questions.* Did the bottle make a mist without the smoke, and how did the smoke change it? On a day of nồm, the dew point is within a degree of the air temperature. What base does the rule give, and can you see the top of a tall building in your town?
:::

The answers come from @sec:wth-clouds. Clean air in the bottle has few condensation nuclei, so without smoke the mist is faint or does not form. With smoke, millions of specks are there to start drops, and a grey cloud fills the bottle at once. On a day of nồm with $T - T_\mathrm{d} = \qty{1}{K}$, the rule gives a base near $\qty{125}{m}$. The tops of towers taller than that are then hidden in the cloud.

A further step is a station that logs by itself. A small board with a sensor for pressure, temperature and humidity, powered from a USB charger, can record a reading every ten minutes for a week. Its pressure shows the daily tide of @fig:wth-tide, and its dew point can be checked against the cup.

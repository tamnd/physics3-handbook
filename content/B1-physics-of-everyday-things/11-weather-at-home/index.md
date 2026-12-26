---
title: Weather at home
---

::: figure fig:wth-opening {fig=b1-11-opening width=1}
(a) A sketch of the sky over Hanoi at 13:00 on 5 July 2024: small cumulus clouds with flat bases, all at one height. The airport of Noi Bai reported a few clouds with their base at $\qty{1250}{m}$. (b) The temperature $T$ and the dew point $T_\mathrm{d}$ of the half-hourly airport reports of that day [@smith2011]. At 13:00 the air at the ground was at $\qty{34}{°C}$ with the dew point $\qty{24}{°C}$.
:::

Look up on a hot afternoon in the rainy season. Small white clouds drift over the town, and each one is cut off flat at the bottom. The flat bases all sit at the same height, as if they rested on a glass floor. At 13:00 on 5 July 2024 the airport of Hanoi reported those clouds with their base at $\qty{1250}{m}$. The same report gave the air at the ground: $\qty{34}{°C}$, with the dew point $\qty{24}{°C}$. Multiply the difference, 10 degrees, by 125, and you get $\qty{1250}{m}$ again. @fig:wth-opening shows the day.

So the question of this chapter is: how high is the base of the clouds over your house today? Two numbers from a weather app answer it. Air near the ground carries water vapour, and its pressure is a part of the pressure of the air. Warm air that rises comes to lower pressure, spreads out and cools. At some height it has cooled to the temperature at which its vapour must turn to drops. There a cloud begins.

We start with the pressure of the air: what a barometer reads, why it swings twice a day, and how it falls before a typhoon. Then we measure the water in the air by the relative humidity and the dew point. We see why damp heat feels hotter than dry heat. Next we follow a parcel of air as it rises and find how fast it cools. A year of reports tests the rule of 125. @sec:wth-clouds builds clouds, fog and rain from these pieces, and @sec:wth-storms follows a cold front and a typhoon over Hanoi. In the lab of @sec:wth-station-lab you measure the dew point with a cup of ice water.

## Goals

After this chapter you can:

- read the pressure of a weather report, turn the pressure at a station into the pressure at sea level, and read a map;
- tell the daily tide of the pressure from the fall before a storm, in real data;
- find the vapour pressure, the relative humidity and the dew point of air from its temperature, with the Magnus formula;
- explain dew, mist and damp walls by the dew point, and read the heat index;
- derive the rate at which rising dry air cools, and find the base of a cumulus cloud from the temperature and the dew point;
- test the rule of the cloud base on a year of airport reports and on soundings by weather balloon;
- explain why drops need specks to form on, make a cloud in a bottle, and explain fog and thunderstorms;
- read the record of a cold front and of a typhoon, and estimate the depth of the cold air and the warmth of the core;
- measure the dew point at home with a cup of ice water, and predict the cloud base of the day.

## Are you ready?

This chapter uses the pressure of a column of fluid, partial pressures, the saturation vapour pressure of water and the logarithm. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:wth-ready
1. The air presses on the ground with $\qty{101}{kPa}$. What mass of air stands on each square metre of ground? (@ex:bol-air-mass)
2. In air at $\qty{1000}{hPa}$, 3 molecules in 100 are water. What is the partial pressure of the water vapour? (@eq:gas-partial)
3. Read @fig:bol-vapour-pressure. Is the saturation vapour pressure of water at $\qty{30}{°C}$ nearer $\qty{1}{kPa}$, $\qty{4}{kPa}$ or $\qty{40}{kPa}$? (@sec:bol-boiling-point)
4. Solve $6 = 2\,e^{x}$ for $x$. (Math 3.0, S18 Exponentials and Logarithms)
:::

## Predict

Take a dry glass, fill it with water from the tap, and drop in ice cubes one at a time. Stir, and watch the outside of the glass. Before you read on, write down your guesses. At what temperature of the water does the glass first fog with fine drops: near $\qty{0}{°C}$, or some way above it? Does the answer change between a damp summer day and a dry winter day? Make a second guess: on a sunny day, are the cloud bases higher at 9:00 or at 14:00? @sec:wth-humidity answers the first question, and @sec:wth-lapse-rate the second.

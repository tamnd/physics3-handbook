---
title: The Earth's energy balance
---

::: figure fig:ebl-opening {fig=b2-02-opening width=1}
The Earth's mean flows of sunlight and infrared in $\mathrm{W/m^2}$ from CERES, over the whole globe and the years 2001 to 2022 [@loeb2018; @kato2018]. The width of each band is in proportion to its flux. At the top of the air $\qty{340.5}{W/m^2}$ of sunlight comes in, $\qty{99.0}{W/m^2}$ goes back to space, and $\qty{240.5}{W/m^2}$ of infrared leaves. At the ground the infrared going up, $\qty{398.8}{W/m^2}$, is larger than the sunlight that arrives.
:::

The Sun gives each square metre at the top of the air $\qty{1361}{W}$ when it stands overhead. Over the whole Earth and the whole year the mean is close to a quarter of that, $\qty{340.5}{W/m^2}$, and @fig:ebl-opening shows where it goes. Close to a third goes straight back to space. The rest warms the ground, the sea and the air. The Earth sends nearly the same power back out as infrared, $\qty{240.5}{W/m^2}$.

These numbers raise a question. If the Earth were a ball that took in its sunlight and gave it all back as infrared, how warm would it be? The answer, about $\qty{255}{K}$, is far colder than the ground we live on. The figure shows a first clue. The ground sends up more infrared than the sunlight it receives, because the air sends infrared back down to it.

This chapter builds the energy balance of a planet step by step. We start with the sunlight that reaches the Earth, how a round planet shares it, and how it changes with the latitude and the season. Then we measure the part sent back, the albedo, with the data of CERES. Then we balance the absorbed sunlight against the infrared output and find the emission temperature. The Moon, with its hot days and cold nights, tests the result against real measurements. Mercury, Venus and Mars test it again, and show what the air of a planet adds. Last we give the Earth a heat capacity, read how far it is from balance today, and measure the sunlight at the ground with a black can.

## Goals

After this chapter you can:

- find the total solar irradiance from the power of the Sun, and say how much it changes over the solar cycle and the orbit;
- explain the factor 4 between the solar irradiance and the mean insolation, and compute the daily insolation at any latitude and day;
- define the albedo, read the albedo of surfaces and of the whole Earth from CERES data, and find the sunlight that the Earth absorbs;
- write the energy balance of a planet and compute its emission temperature, $\qty{255}{K}$ for the Earth;
- find how the emission temperature changes with the solar irradiance and with the albedo;
- explain why hot days and cold nights give a mean temperature below $(\overline{T^4})^{1/4}$, and test it on the Moon;
- read from CERES data how the air and the ocean carry energy from the tropics to the poles;
- compare the emission and the surface temperatures of Mercury, Venus, the Earth and Mars, and name the $\qty{33}{K}$ that the air of the Earth adds;
- write the equation of a planet with a heat capacity, find its relaxation time, and read the present imbalance of about $\qty{1}{W/m^2}$;
- measure the direct sunlight with a black can of water, and extrapolate it to a path with no air.

## Are you ready?

This chapter uses the law of Stefan and Boltzmann from T1 and the inverse square of the flux from A1. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:ebl-ready
1. Find the power that $\qty{1}{m^2}$ of a black body at $\qty{300}{K}$ sends out. Take $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$. (T1, @eq:htr-stefan)
2. A black body sends out $\qty{1000}{W/m^2}$. Find its temperature. (T1, @eq:htr-stefan)
3. A lamp sends out $\qty{60}{W}$ of light in all directions. Find the flux at $\qty{2.0}{m}$ and at $\qty{4.0}{m}$. (A1, @eq:tel-inverse-square)
4. Find the ratio of the area of a sphere of radius $R$ to the area of its largest circle.
:::

## Predict

Suppose the Earth had no air, but took in sunlight and gave off infrared as it does now. Before you read on, write down a guess of its mean temperature: above or below $\qty{0}{°C}$, and by about how much. Then guess which takes in more sunlight in a year, the equator or the North Pole, and by what factor. @sec:ebl-balance answers the first question, and @sec:ebl-sunlight the second.

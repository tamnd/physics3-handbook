---
title: Clouds and fog
---

Take a cold can of drink out of the fridge on a summer day, and its side turns grey with water within seconds. @sec:wth-humidity explained why: the air next to the can is cooled below its dew point. A cloud is the same water, made the same way, high in the air. @sec:wth-lapse-rate showed where it starts: at the height where rising air reaches its dew point. This section looks inside the cloud. It asks what the drops form on, why they float, and how a cloud can sit on the ground as fog or climb to the top of the weather as a thunderstorm.

## Drops need a seed

A drop of water has a curved surface, and surface tension squeezes it. @sec:srf-pressure-in-drops found the extra pressure inside a drop, @eq:srf-laplace. That pressure pushes water molecules out of the drop faster than out of a flat surface. A small drop evaporates in air that is saturated over flat water. It can only grow in air that is supersaturated, that is, with $p_\mathrm{v}$ above $p_\mathrm{s}$.

How much above? For water near $\qty{20}{°C}$ the extra fraction is about $\qty{1.1}{nm}$ divided by the radius of the drop [@wallace2006]. A drop of radius $\qty{0.01}{µm}$, about a hundred thousand molecules, would need air at $111\,\%$ relative humidity. A drop of radius $\qty{0.1}{µm}$ needs $101\,\%$, and a drop of $\qty{1}{µm}$ needs $100.1\,\%$. Rising air seldom gets more than about one percent above saturation, so drops cannot start from nothing.

They start on specks that the air always carries: grains of sea salt, smoke, dust and the sulphates of burning fuel. A grain of salt takes up water and dissolves, so its drop starts large and grows at once. These [condensation nuclei]{.idx} are about $\qty{0.1}{µm}$ across. Each cubic centimetre of air holds a few hundred of them over the sea, and a few thousand over a city [@wallace2006]. @fig:wth-drops compares the sizes.

::: figure fig:wth-drops {fig=b1-11-drops width=0.9}
The sizes in a cloud, as radii, not to scale with each other. A condensation nucleus of $\qty{0.1}{µm}$, a cloud drop of $\qty{10}{µm}$, a drizzle drop of $\qty{0.1}{mm}$ and a raindrop of $\qty{1}{mm}$. Each step is a factor of 10 or more in the radius. The fall speed of each in still air is written under it, from the Stokes law for the two small ones and from the measurements of @gunn1949 for the two large ones.
:::

## Why a cloud floats

A cloud drop has a radius of about $\qty{10}{µm}$. @ex:srf-fog-drop found its fall speed in still air from the Stokes law: $\qty{1.2}{cm/s}$. At that speed it takes a day to fall a kilometre. The air in a growing cumulus rises at a metre or more each second, so it carries its drops up with it. That is why a cloud floats.

How much water floats in it? Measurements in small cumulus find about half a gram of liquid water in each cubic metre [@wallace2006].

::: example ex:wth-cloud-water (The water in a small cloud)
A small cumulus fills a cube $\qty{1}{km}$ on each side and holds $\qty{0.5}{g}$ of liquid water in each cubic metre. Its drops have the radius $\qty{10}{µm}$. How much water does the cloud hold, and how many drops are in each cubic centimetre?

*Estimate.* A billion cubic metres at half a gram each is half a billion grams, a few hundred tonnes.

*Solution.* The mass of water is
$$ m = \qty{0.5e-3}{kg/m^3} \times (\qty{1000}{m})^3 = \qty{5e5}{kg} , $$
or $\qty{500}{t}$. One drop has the mass $(4/3)\pi r^3 \rho_\mathrm{w} = (4/3)\pi \times (\qty{1.0e-5}{m})^3 \times \qty{997}{kg/m^3} = \qty{4.2e-12}{kg}$. So each cubic metre holds $\num{0.5e-3}/\num{4.2e-12} = \num{1.2e8}$ drops, which is 120 in each cubic centimetre.

*Check.* Saturated air at $\qty{20}{°C}$ holds $\qty{17}{g}$ of vapour in each cubic metre, by @eq:gas-density with $p_\mathrm{s} = \qty{23.3}{hPa}$ and the molar mass of water. The cloud holds about 35 times more water as vapour than as drops. The drops are the small part that we see.
:::

Rain needs drops that fall faster than the air rises. A raindrop of radius $\qty{1}{mm}$ falls at $\qty{6.5}{m/s}$ [@gunn1949], and it holds as much water as $(1000/10)^3 = 10^6$ cloud drops. Drops grow that big by colliding and joining as they fall at different speeds, which takes tens of minutes.

## A cloud in a bottle

You can make a cloud in a kitchen. Put a little warm water in a clear plastic bottle, shake it so that the air inside is saturated, and add a wisp of smoke from a match blown out. Close the cap. Squeeze the bottle hard and hold it for a few seconds, then let go at once. A grey mist fills the bottle, and it clears when you squeeze again. @fig:wth-bottle shows the three steps.

::: figure fig:wth-bottle {fig=b1-11-bottle width=1 interactive=wth-bottle-cloud}
The cloud in a bottle in three steps. (a)~Warm water, a little smoke and saturated air at room pressure. (b)~Squeezed and held: the pressure is higher, and the air is back at room temperature. (c)~Released: the air expands fast, cools below its dew point, and a mist forms on the smoke.
:::

The squeeze raises the pressure, and the air warms a little. Held for a few seconds, it gives that heat to the bottle and is back at room temperature. Let go, and the air expands too fast to take heat from anywhere. It cools along the adiabat of @sec:wth-lapse-rate, $T \propto p^{2/7}$, the same law as a rising parcel.

::: example ex:wth-bottle (The cloud in a bottle)
The air in a squeezed bottle is at $\qty{106.3}{kPa}$ and $\qty{25.0}{°C}$, saturated over the water. Released, it expands fast to $\qty{101.3}{kPa}$. How cold does it get, and does a cloud form?

*Estimate.* The pressure falls by about $5\,\%$, so the absolute temperature falls by about $(2/7) \times 5\,\% = 1.4\,\%$, near $\qty{4}{K}$.

*Solution.* With $T \propto p^{2/7}$,
$$ T_2 = \qty{298.15}{K} \times \left(\frac{101.3}{106.3}\right)^{2/7} = \qty{294.07}{K} = \qty{20.9}{°C} . $$
Before the release the vapour pressure is $p_\mathrm{s}(\qty{25.0}{°C}) = \qty{31.62}{hPa}$ by @eq:wth-magnus. The vapour expands with the rest of the air, so its partial pressure falls by the same factor, to $\qty{31.62}{hPa} \times 101.3/106.3 = \qty{30.13}{hPa}$. By @eq:wth-dew-point its dew point is $\qty{24.2}{°C}$. The air is at $\qty{20.9}{°C}$, more than $\qty{3}{K}$ below its dew point, so vapour condenses on the smoke.

*Check.* A parcel that rises $\qty{440}{m}$ loses about $\qty{5}{kPa}$ by @eq:bol-hydrostatic. At the dry rate it cools by $\qty{9.76}{K/km} \times \qty{0.44}{km} = \qty{4.3}{K}$, close to the $\qty{4.1}{K}$ of the bottle.
:::

Without the smoke the mist is faint or missing, since clean air in a clean bottle has few nuclei. The bottle shows in a few seconds what a rising parcel does in a few minutes. In both, expansion cools the air, and the vapour condenses on the specks it carries.

## Fog in the night

Fog is a cloud with its base on the ground. By @eq:wth-cloud-base the base is at zero height when $T = T_\mathrm{d}$ at the ground. On a clear, calm night the ground loses heat by radiation to the sky. The air next to it cools, and the coldest air lies at the bottom, since it is the densest. If it cools to its dew point, fog forms in the lowest few tens of metres. This is [radiation fog]{.idx}. A wind would mix the cool air with warmer air above and stop it.

In hills the cold air drains downhill at night, like water, and collects in the valleys. There it cools further, and the valleys fill with fog while the hilltops stay clear, as in @fig:wth-fog. After sunrise the ground warms, $T$ rises above $T_\mathrm{d}$, and the fog lifts into a low cloud and goes.

::: figure fig:wth-fog {fig=b1-11-fog width=1}
Valley fog at night, drawn. The ground radiates heat to the clear sky. Cold air slides down the slopes and pools in the valley, where it cools to its dew point and fog forms. The hilltops stand above the fog in clear air. Not to scale.
:::

The airport reports fog with the code FG when one cannot see $\qty{1}{km}$, and mist, BR, when one can see from $\qty{1}{km}$ to $\qty{5}{km}$. Both are drops in the air near the ground. Mist has fewer of them.

## Fog from the sea

Why does the fog of Hanoi come in late winter and spring? From February to April the wind often blows from the south-east, off the Gulf of Tonkin. It brings air with a dew point near $\qty{20}{°C}$ over ground and water that are still cool from the winter. The air is cooled from below, and its temperature falls to its dew point. Fog of this kind, made by moving air, is [advection fog]{.idx}. Over the sea it is sea fog, and on the coast it can last all day.

In 2024 Noi Bai reported fog 43 times, on seven days from 31 January to 7 April [@smith2011]. Every fog report came between 1:30 and 11:00, when the night had cooled the ground. In every one the wind was $\qty{2.6}{m/s}$ or less, and $T - T_\mathrm{d}$ was 0 or 1 degree. In 25 of the 43 reports drizzle fell from the fog, a sign of damp air from the sea rather than of a clear night. Mist was far more common: it was in $41\,\%$ of the reports of March and in $2\,\%$ of those of July.

The same damp air brings the low cloud, the mist and the drizzle of nồm. From 16 to 18 March 2024 the gap $T - T_\mathrm{d}$ at Noi Bai was 2 degrees or less in 138 of the 143 reports. Three reports in four had mist, and the median cloud base was $\qty{213}{m}$. The spell ended on 19 March with the front of @sec:wth-storms.

## The tallest clouds

A small cumulus stops a kilometre or two above its base. A thunderstorm cloud, a cumulonimbus, climbs to the top of the weather. The difference lies in the heat of condensation. Below the cloud base a parcel cools at the dry rate. Above it, the vapour condenses and gives up its latent heat (@sec:cal-latent-heat). That heat cuts the cooling of warm, saturated air to about $\qty{4}{K/km}$ to $\qty{5}{K/km}$ [@wallace2006].

The air around the cloud cools with height by about $\qty{6}{K/km}$ on average (@fig:wth-sounding). So once the cloud air has risen a little above its base, it is warmer than the air around it. Warmer air at the same pressure is lighter, so it keeps rising. It rises until it meets the tropopause, where the air around stops cooling with height. Over Hanoi on 15 July 2024 that was at $\qty{17.8}{km}$ (@sec:wth-lapse-rate). There the cloud spreads into a flat anvil.

Noi Bai reported thunder in 269 reports on 74 days of 2024, all from April to October. June had the most, with 18 days. @fig:wth-thunder shows when the storms came. The sun heats the ground all day, the cumulus grow through the afternoon, and $45\,\%$ of the thunder reports came between 17:00 and 23:00.

::: figure fig:wth-thunder {fig=b1-11-thunder width=1}
Thunder at Noi Bai in 2024, from the reports with the code TS [@smith2011]. (a)~The number of days with thunder in each month. (b)~The number of reports with thunder in each hour of the day, local time. The storms come from April to October, most often in the evening.
:::

::: check chk:wth-clouds
1. Why does a small drop of pure water evaporate in air of $100\,\%$ relative humidity?
2. The air in a cloud rises at $\qty{0.5}{m/s}$. Do its drops of radius $\qty{10}{µm}$ go up or down? What about a drizzle drop of radius $\qty{0.1}{mm}$, which falls at $\qty{0.72}{m/s}$?
3. Why does a strong wind stop radiation fog from forming?
:::

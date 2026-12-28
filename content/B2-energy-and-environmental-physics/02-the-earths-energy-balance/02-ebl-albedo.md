---
title: Albedo
---

Seen from space, the Earth is blue, white and brown. The white of clouds and ice sends much of the sunlight straight back. The dark blue of the sea takes in nearly all of it. The share that a planet sends back decides how much sunlight it keeps, and so how warm it can be. This section measures that share for each kind of surface and for the whole Earth.

## The share sent back

A surface that sunlight falls on takes in part of it and sends the rest back, by reflection and by scattering in all directions. Both count. A sheet of fresh snow and a mirror both send most of the light back, though the snow scatters it everywhere.

::: definition def:ebl-albedo (Albedo)
The **albedo** $\alpha$ of a surface or a planet is the power of sunlight it sends back over the power that falls on it:
$$ \alpha = \frac{F_\text{back}}{F_\text{in}} . $$ {#eq:ebl-albedo}
It counts all the wavelengths of sunlight and all the directions. It runs from 0 for a surface that takes in everything to 1 for one that sends everything back.
:::

The share taken in is $1 - \alpha$. Most of the energy of sunlight is at wavelengths from $\qty{0.3}{µm}$ to $\qty{3}{µm}$, the visible light and the near infrared. The albedo belongs to these wavelengths. It is not the emissivity of T1 (@eq:htr-stefan), which belongs to the far infrared that a body near room temperature sends out. White paint has a high albedo and an emissivity near 1: it sends sunlight back and gives off heat well.

## The albedo of surfaces

@fig:ebl-surfaces gives the albedo of the ground in nine regions, from the CERES data for 2001 to 2022 [@kato2018]. Each value is the sunlight sent up from the surface, divided by the sunlight that reaches it, both averaged over the region and the years. The ice sheets of Greenland and Antarctica send back about 0.8. The sea ice near the North Pole, with its pools of melt water in summer, sends back 0.68. The Sahara sends back 0.36. The forests of the Amazon and the land of Vietnam send back 0.12 to 0.13. The open ocean takes in almost everything: its albedo is 0.05.

::: figure fig:ebl-surfaces {fig=b2-02-surfaces width=0.9}
The albedo of the surface in nine regions, the mean of 2001 to 2022, from the surface fluxes of CERES [@kato2018]. Each bar is the sunlight sent up from the ground over the sunlight that reaches it. Ice sheets and sea ice in light grey, land in dark grey, ocean in a third colour.
:::

These values come from models of the air that CERES runs with the measured clouds, water vapour and dust. They agree with the light measured at the top of the air. A single surface varies more. Fresh snow sends back up to 0.9, and old wet snow 0.5. Calm water with the Sun low on the horizon reflects far more than 0.05.

Clouds are the brightest part of the picture. Over the ocean west of Peru a deck of low clouds covers the sea for most of the year. The sea under it has the albedo 0.06. Seen from above, the region has the albedo 0.28, because the clouds send back the difference before the light reaches the water.

## The albedo of the Earth

CERES measures, month by month and for each degree of latitude and longitude, the sunlight that leaves the top of the air. Averaged over 2001 to 2022, the Earth receives $\qty{340.5}{W/m^2}$ and sends back $\qty{99.0}{W/m^2}$ [@loeb2018]. So the albedo of the Earth, its planetary albedo, is
$$ \alpha = \frac{\qty{99.0}{W/m^2}}{\qty{340.5}{W/m^2}} = 0.291 . $$
The Earth takes in $\qty{340.5}{W/m^2} - \qty{99.0}{W/m^2} = \qty{241.5}{W/m^2}$. The same data give the sunlight that reaches the ground, $\qty{187.3}{W/m^2}$, and the part of it sent back up from the ground, $\qty{23.4}{W/m^2}$ [@kato2018]. The ground by itself has the albedo 0.125, and it sends up less than a quarter of the $\qty{99.0}{W/m^2}$ that leaves. Most of the light that goes back is sent back in the air, by clouds above all.

::: example ex:ebl-absorbed (The power that the Earth keeps)
Find the power of the sunlight that the whole Earth takes in. Compare it with the primary power of the world in 2025, $\qty{19}{TW}$ (@sec:enu-one-person).

*Estimate.* About 240 W on each of $\qty{5e14}{m^2}$ is $\qty{1.2e17}{W}$, some six thousand times the use of energy of the world.

*Solution.* The surface of the Earth is $4\pi R^2 = 4\pi \times (\qty{6.371e6}{m})^2 = \qty{5.101e14}{m^2}$. It takes in
$$ \qty{241.5}{W/m^2} \times \qty{5.101e14}{m^2} = \qty{1.232e17}{W} . $$
That is $\qty{1.232e17}{W}/\qty{1.9e13}{W} = 6500$ times the primary power of the world.

*Check.* The same result is $(1 - \alpha)$ times the power on the disc, $0.709 \times \qty{1.735e17}{W} = \qty{1.230e17}{W}$. The small gap comes from the rounded $S_0$.
:::

@fig:ebl-albedo-lat shows the albedo of each band of latitude. Near the equator it is about 0.22. A bump to 0.27 lies a little north of it, where the clouds of the tropical rain belt gather. Towards the poles it rises past 0.6 over the ice. Yet the poles count little in the albedo of the Earth. They get little sunlight, and they cover little area. The mean of the local albedos over the area of the Earth is 0.313. The albedo of the Earth, the sunlight sent back over the sunlight received, is 0.291, because it weights each place by its sunlight.

The lower curve of @fig:ebl-albedo-lat is the albedo of the same bands under clear skies, from the same record [@loeb2018]. Without clouds the belt within $\qty{10}{°}$ of the equator would send back only about 0.12. Over the whole Earth the clear-sky albedo is 0.157, so clouds send back $\qty{99.0}{W/m^2} - \qty{53.3}{W/m^2} = \qty{45.7}{W/m^2}$ more sunlight than a cloudless Earth would.

::: figure fig:ebl-albedo-lat {fig=b2-02-albedo-lat width=0.9}
The albedo at the top of the air in each band of latitude, the mean of 2001 to 2022 from CERES [@loeb2018]. The horizontal axis is spaced as the sine of the latitude, so equal widths hold equal areas of the Earth. Thick line: all skies. Thin line: clear skies. The dashed line is the albedo of the whole Earth, 0.291.
:::

The two halves of the Earth look different. The north has most of the land and the deserts, the south most of the ocean. Yet their albedos are equal to three decimal places: 0.291 in both. The clouds over the southern oceans make up for the bright land of the north. Nobody yet knows whether this is chance or a rule of the climate.

The albedo also changes from year to year. It was 0.293 in 2001 and 0.288 in 2022 [@loeb2018]. A fall of 0.005 lets $340.5 \times 0.005 = \qty{1.7}{W/m^2}$ more sunlight in. @sec:ebl-balance shows what such a change does to the temperature of the Earth.

::: check chk:ebl-albedo
1. A roof takes in $\qty{180}{W/m^2}$ of $\qty{900}{W/m^2}$ of sunlight. Find its albedo.
2. Over the Sahara $\qty{266}{W/m^2}$ of sunlight reaches the ground and $\qty{96}{W/m^2}$ goes back up. Find the albedo of the surface.
3. Arrange from the lowest to the highest albedo: the Sahara, the open ocean, the ice sheet of Greenland, a forest.
4. Find the sunlight that the Earth would take in if its albedo were 0.30 instead of 0.291.
:::

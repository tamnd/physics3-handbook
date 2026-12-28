---
title: Notes
---

## History

::: note {for=history}
**A dimmer Sun on paper.** For years the models of the climate used a total solar irradiance of $\qty{1365.4}{W/m^2}$, from the radiometers of the 1990s. In 2011 Greg Kopp and Judith Lean showed that the TIM radiometer on the SORCE satellite gave $\qty{1360.8}{W/m^2}$ at the solar minimum of 2008 [@kopp2011]. Tests in the laboratory traced much of the gap to scattered light inside the older radiometers. The Sun had not changed. In 2015 the IAU fixed a nominal value of $\qty{1361}{W/m^2}$, the value of this chapter [@prsa2016].

**A thermometer in orbit about the Moon.** The Diviner radiometer has flown on the Lunar Reconnaissance Orbiter since 2009. It measures the infrared of the ground in several bands and turns it into a temperature. Over years it has seen every place of the Moon at every hour of the lunar day [@williams2017moon]. @fig:ebl-moon uses the band near the equator.
:::

## Sources and further reading

- **The physics of the balance.** Pierrehumbert treats the energy balance of the Earth and the other planets, the emission temperature and the insolation by latitude and season [@pierrehumbert2010]. It needs more mathematics than this chapter.
- **The Sun.** Kopp keeps the composite record of the total solar irradiance on a web page, with notes on each radiometer [@kopp2025tsi]. The paper of Kopp and Lean explains why the value fell [@kopp2011].
- **The CERES record.** Loeb and his colleagues describe how CERES turns the light measured by its radiometers into monthly fluxes at the top of the air [@loeb2018]. Kato and his colleagues describe the fluxes at the surface [@kato2018]. The data set data/B2/ceres-ebaf of this book holds the means by latitude and by year that the figures use.
- **The Moon.** Williams and his colleagues map the temperature of the whole Moon from Diviner [@williams2017moon]. The data set data/B2/diviner-equator keeps the curve of the equator.
- **The heat from inside.** Davies and Davies collect the measured flow of heat out of the ground over the whole Earth [@davies2010].
- **The planets.** The NASA fact sheets give the orbit, the sunlight, the albedo, the air and the temperature of each planet on one page [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars].
- **Where the heat goes.** Von Schuckmann and her colleagues add up the heat stored by the ocean, the land, the ice and the air from 1960 to 2020, with the errors of each [@vonschuckmann2023]. The paper and its data are open.

## Model limits

- **One temperature for a planet.** @eq:ebl-te gives one number for the whole Earth. The real Earth has a temperature at each place and hour, and @eq:ebl-means shows that the mean of these is not $T_\mathrm{e}$.
- **A black body.** The emission temperature treats the Earth as a black body. The infrared that leaves comes from the ground, the air and the clouds at many heights. Its spectrum is not that of one black body. Chapter 3 follows where it comes from.
- **The albedo as a constant.** The albedo changes with clouds, ice and the angle of the Sun. A planet that warms melts ice and changes its clouds, so $\alpha$ is not fixed when $T$ changes.
- **The surface values.** The albedo of surfaces in @fig:ebl-surfaces comes from models of the air run with measured clouds, vapour and dust. It is not a direct measurement of the ground [@kato2018].
- **The balance of the record.** The radiometers of CERES are not accurate enough to measure a gap of $\qty{1}{W/m^2}$ by themselves. The record shifts its fluxes within their errors until the gap matches the heat that the ocean stored from July 2005 to June 2015 [@ceres2026dqs]. The size of the gap thus comes from the ocean; its changes from year to year come from the radiometers.
- **The Moon.** The model with no heat capacity sets the night at absolute zero. The real ground stores heat by day, so the model fails for the mean of $T$.
- **One layer of ocean.** @eq:ebl-relax treats the climate as one mixed layer over the whole Earth. The land stores far less heat, and the deep ocean far more, over centuries. A model with two layers, the mixed layer and the deep ocean, gives a fast warming over years and a slow one over centuries.
- **A black body again.** The slope $\lambda_\mathrm{c} = 4\sigma T_\mathrm{e}^3$ is that of a black body. Water vapour, ice and clouds change with the temperature, and the real slope is smaller. Chapter 3 finds it.
- **The lab.** The can loses some heat even in its first minutes, and the absorptance of its paint is a model value. The Langley plot assumes that the air is the same at every hour of the run. The sample record is simulated with these assumptions, so it cannot test them; only real runs can.
- **The insolation.** @eq:ebl-daily holds the declination and the distance fixed for a day, and it is the flux at the top of the air. The air and the clouds take a large part of it before it reaches the ground.

## Uses today

- **Satellites.** The engineers of a satellite balance the sunlight it takes in against the infrared it sends out. The albedo and the emissivity of its paint keep it at a safe temperature.
- **Cool roofs.** A white roof sends back most of the sunlight, and the room under it stays cooler. Cities in hot climates paint roofs white for this reason.
- **Climate models.** Every model of the climate must give the albedo, the absorbed sunlight and the outgoing infrared of the CERES record. Its makers compare the model with the record band by band.
- **The heat of the ocean.** Floats that dive and rise in every ocean measure how much heat the sea stores each year. Their sum is the best measure of the imbalance of the Earth, and CERES ties its record to it.
- **Planets of other stars.** Astronomers rank planets of other stars by their equilibrium temperature, from the power of the star, the distance and an assumed albedo (A1).

## Talk about it

1. A friend says that the Earth is warm because it is near the Sun. Use the albedo and @eq:ebl-te to explain what else decides its temperature.
2. Discuss why the Earth is nearest to the Sun in January, yet January is the coldest month in Hanoi.
3. Ice melts and the albedo of a region falls. Discuss how this could make the region warmer still, and what could stop it.
4. Discuss why the mean temperature of the Moon is far below its emission temperature, while the Earth is above its own.
5. Venus is nearer the Sun than the Earth, yet its emission temperature is lower. Discuss what this says about the words "near the Sun, so hot".
6. The Earth gains about $\qty{1}{W/m^2}$, yet the air warms by only a few hundredths of a kelvin a year. Discuss where the rest of the energy goes, and why the ocean slows the warming of the air.

Show a friend: on a sunny day lay a white sheet of paper and a black one side by side in the sun. After ten minutes feel both with the back of the hand, and explain the difference with the albedo.

## Where it goes

Chapter 3 explains why the surface of the Earth, near $\qty{288}{K}$ [@williams2024earth], is warmer than its emission temperature of $\qty{255}{K}$. The air takes in the infrared of the ground and sends part of it back. Chapter 6 turns the insolation into the sunlight on a solar panel, through the air and on a tilted surface. B6 follows how the air and the ocean carry the surplus of the tropics towards the poles.

---
title: Notes
---

## History

::: note {for=history}
**Magnus and the pressure of steam.** In 1844 Gustav Magnus in Berlin measured the pressure of water vapour over a wide range of temperatures. He fitted his readings with an exponential of a ratio, the shape of @eq:wth-magnus [@magnus1844]. Many fits of the same shape followed. In 1996 Alduchov and Eskridge compared them against modern data and chose the three numbers that this chapter uses [@alduchov1996].

**Espy and the base of the cloud.** In the 1830s the American James Pollard Espy argued that rising air cools as it expands. A cloud forms, he said, where the air reaches its dew point. His rule put the base about a hundred yards up for each degree Fahrenheit between the temperature and the dew point [@romps2017]. That is about $\qty{165}{m}$ for each kelvin. The rule used today, $\qty{125}{m/K}$, comes from the two lapse rates of @sec:wth-lapse-rate [@lawrence2005]. In 2017 Romps found an exact formula for the height at which rising air becomes saturated [@romps2017].

**Steadman and the heat index.** In 1979 Robert Steadman built a model of a clothed person walking in the shade. It gives the temperature of dry air that would feel the same as damp air [@steadman1979]. In 1990 Lans Rothfusz fitted his tables with a formula in the temperature and the relative humidity [@rothfusz1990]. The US National Weather Service still uses it.

**Buys Ballot and the wind.** In 1857 the Dutch meteorologist Christophorus Buys Ballot stated the rule that bears his name. With the wind at your back in the northern half of the Earth, the low pressure is on your left [@wallace2006]. Weather offices used it to tell from the wind by itself where a storm lay, long before radar and satellites.
:::

## Sources and further reading

- **A first text.** Wallace and Hobbs, *Atmospheric Science*, is the standard first course [@wallace2006]. Its chapter on thermodynamics treats the lapse rates, the humidity and soundings with more care than this chapter.
- **The data.** The data set `hanoi-weather` holds every report of the airport of Noi Bai in 2024 [@smith2011] and four soundings over Hanoi [@durre2018]. Plot a month of your choice, and find the tide, the fronts and the damp days in it.
- **Rules of thumb.** Lawrence gives the rules between the relative humidity and the dew point, with their history [@lawrence2005].
- **The tide.** Dai and Wang map the daily tide of the pressure over the whole Earth from weather reports [@dai1999].
- **Drops.** Gunn and Kinzer measured how fast drops of water fall in still air, from drizzle to the largest raindrops [@gunn1949]. Their table is still the standard one.
- **Typhoons.** The annual report of the World Meteorological Organization on the climate of Asia describes Yagi and the other storms of 2024 [@wmo2025asia].
- **The standard atmosphere.** The US Standard Atmosphere gives the temperature and the pressure of a mean atmosphere up to $\qty{1000}{km}$ [@ussa1976].

## Model limits

- **Sea-level pressure.** @eq:wth-sea-level imagines a column of air below the station at the temperature of the station. For a station high in the mountains that column does not exist, and the choice of its temperature can change the result by several hectopascals.
- **The Magnus formula.** @eq:wth-magnus holds within $0.26\,\%$ from 0 to $\qty{50}{°C}$, over liquid water. Over ice, and below about $\qty{-40}{°C}$, other numbers are needed.
- **Flat water.** Saturation is defined over a flat surface of water. A tiny drop needs a little more vapour to grow, by the fraction $\qty{1.1}{nm}/r$ of @sec:wth-clouds. That rule holds for pure water and for drops well above $\qty{0.01}{µm}$. A drop that has dissolved a grain of salt needs less.
- **A parcel that does not mix.** The dry lapse rate assumes that the parcel takes no heat from the air around it and does not mix. Real bubbles mix at their edges with the air around them, which takes away some of their warmth and their water.
- **The rule of the cloud base.** @eq:wth-cloud-base holds for clouds made by bubbles that rise from the ground. It does not give the base of fog, of low cloud that comes in from the sea, or of the cloud of a front. The reports round the temperatures to whole degrees, which makes the rule uncertain by about $\qty{90}{m}$.
- **The depth of a front.** @ex:wth-front-depth treats the cold air as one layer with one temperature, on a calm day with the mean tide of the month. Real fronts slope, and the tide of one day differs from its mean by a hectopascal or so. The depth is good to about a factor of two.
- **The warm core.** @ex:wth-warm-core assumes that the pressure inside and outside the typhoon is equal at $\qty{15}{km}$ and that the warm core fills the whole column. The answer gives the size of the warming, not its shape.
- **The heat index.** The index assumes shade, a light wind and a person of mean size. The formula of the National Weather Service is fitted for heat indices above about $\qty{27}{°C}$.

## Uses today

- **Aircraft.** Every airport reports the cloud base, and pilots use it to decide whether they can land by sight. Glider pilots forecast the base of the day from the rule of this chapter.
- **Altimeters.** An altimeter in an aircraft is a barometer. Pilots set it to the local sea-level pressure, so that it reads the height above the sea.
- **Phones.** Most phones hold a small barometer. Apps use it to count the floors you climb.
- **Air conditioners and dehumidifiers.** Both cool air on a coil below its dew point and drain off the water, as in @exr:wth-ac-water.
- **Paint and concrete.** Painters check that a surface is a few kelvins above the dew point. Otherwise a film of water forms under the paint and it peels.
- **Fog at airports.** Airports report fog and mist by how far one can see. Below set limits, aircraft must land with instruments, or wait.
- **Forecasts.** Hundreds of weather balloons rise each day at the same two hours. Their soundings start the computer models that make the forecasts on your phone.

## Talk about it

- Why does the dew point say more about how damp the air feels than the relative humidity?
- A barometer at home falls by $\qty{3}{hPa}$ between 9:00 and 15:00. Should you worry?
- On a cold morning your breath makes a little cloud, and on a warm afternoon it does not. Explain with the dew point.
- Why do clouds over a hot city often have higher bases than clouds over the sea nearby?
- A glider pilot says the air is too damp for a good flight. What does she mean?
- Why does the steam from a kettle vanish a few centimetres above the spout, while a cloud lasts for hours?
- Why do typhoons weaken soon after they come ashore?

## Where it goes

The air presses down with its weight, and the pressure falls with height. Its daily tide follows the Sun, and its larger changes follow highs, lows and storms. Water vapour is a part of that pressure, and the dew point measures how much there is. A rising parcel expands and cools at $\qty{9.76}{K/km}$, while its dew point falls at about $\qty{1.9}{K/km}$. Where they meet, the cloud begins. Above the base the vapour condenses on specks of salt and smoke, and its latent heat slows the cooling. That heat builds the tall clouds, the evening storms and the typhoons. Fronts lift warm air over cold, and the cloud forms at the same dew point. Volume B6 treats the atmosphere in full, with the moist lapse rate, the winds and the climate, and T1 the latent heat of @sec:cal-latent-heat. Chapter 12 turns from the sky to safety at home and on the road.

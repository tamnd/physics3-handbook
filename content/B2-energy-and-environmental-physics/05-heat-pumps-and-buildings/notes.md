---
title: Notes
---

## History

::: note {for=history}
**A machine to heat or cool a house.** In 1852 William Thomson, later Lord Kelvin, read a paper on heating or cooling buildings with currents of air [@thomson1852]. From the reversible engine he showed that a machine driven by an engine could pump heat into a house from the colder air outside, and give more heat than the fuel of the engine would give in a fire. He also saw that the same machine, run the other way, would cool. Both jobs of this chapter start there.

**A label for every machine.** Vietnam made energy labels compulsory for air conditioners from 1 July 2013, and from 2016 a machine below the lowest level could not be sold [@nguyen2026, pp. 21, 23]. The labels first used the EER of one test, and since the 2012 edition of TCVN 7830 they use the seasonal CSPF. The 2021 edition, in force from 1 January 2025, raised the bar for five stars on a common split machine from 4.2 to 5.2 [@nguyen2026, p. 24].
:::

## Sources and further reading

- **The physics.** T1, Chapter 9, builds the fridge and the heat pump, their coefficients and the vapour-compression cycle; Chapter 7 gives the Carnot limits and Chapter 5 the resistances of walls. MacKay counts the heat of a house and what a heat pump saves in a short, clear chapter [@mackay2009, Chapter 21].
- **Energy and buildings.** Andrews and Jelley treat heat pumps and the energy demand of buildings in an undergraduate text [@andrews2017, Chapters 5 and 11].
- **The machine.** The engineering data of the maker give the capacity, the sensible part and the power at every pair of indoor and outdoor temperatures [@daikin2024]. Such tables exist for most machines and are worth reading before buying one.
- **The seasonal factor.** ISO 16358-1 defines the CSPF, the standard season and the part load factor [@iso2013cspf]. TCVN 7830:2021 sets the stars, and TCVN 10273-1:2013 is the Vietnamese edition of the ISO method [@tcvn2021ac]. The European rules for labels, with SEER, SCOP and their classes, are in Regulation 626/2011 [@eu2011ac].
- **The market.** A report of 2026 for the Green Cooling Initiative surveys the air conditioners of Vietnam, their labels and their use of electricity [@nguyen2026].
- **Walls.** ISO 6946 gives the method of @eq:bld-u and the surface resistances [@iso1996]. QCVN 09:2017/BXD gives the conductivities, the absorptances and the limits for the shells of large Vietnamese buildings [@bxd2017].
- **Weather.** The hours of Nội Bài in @fig:bld-bins come from the Integrated Surface Database, through the data set data/B1/hanoi-weather [@smith2011].

## Model limits

- **The coils.** The temperatures of $\qty{10}{°C}$ and $\qty{45}{°C}$ in @fig:bld-ladder and the gaps of @fig:bld-cop are typical values, not data of the maker. The share of 0.45 of the limit of the coils depends on them.
- **One speed.** @ex:bld-cspf treats an inverter as a machine of one speed, with the full-load rows of its table. Its real CSPF under TCVN 7830 would come from tests at part load and would be higher.
- **The load.** The straight load line of ISO 16358-1 is a convention. A real room has a load that depends on the sun, the people and the hour as well as on the outdoor temperature, so the factor for the hours of Hanoi only shows how the bins move the result.
- **Steady flow.** The U-values assume a steady flow through flat, uniform layers. Mortar joints, the frames of windows and the concrete of beams and columns let more heat through, and the mass of a wall delays and smooths the flow over a day.
- **The sun.** The intensity of $\qty{900}{W/m^2}$, the $\varepsilon \Delta R$ of $\qty{60}{W/m^2}$ and $h_\mathrm{o} = \qty{25}{W/(m^2 K)}$ are round values. Wind raises $h_\mathrm{o}$ and lowers the sol-air temperature. Roofs grow dirty and absorb more with age.
- **The table of the code.** For each masonry wall in Appendix 6 of QCVN 09, the listed resistance is about $\qty{0.145}{m^2 K/W}$ larger than the sum of its own layers by its own formula; for solid brick of $\qty{220}{mm}$ it lists 0.62 where the sum gives 0.47. For the panel with foam the two agree. We have not found the reason, and this chapter uses the sums.

## Uses today

- **Labels.** Every air conditioner on sale in Vietnam carries the CSPF and the stars of @tbl:bld-tcvn, and its maker publishes a table like @tbl:bld-daikin.
- **Codes.** Designers of offices, hotels, schools and blocks of flats of more than $\qty{2500}{m^2}$ must show that their walls, roofs and windows meet QCVN 09 [@bxd2017].
- **The grid.** The operator of the grid asks households to set their machines at $\qty{26}{°C}$ or above on the hottest days, since a smaller lift saves power at the peak [@thao2026].

---
title: Notes
---

## History

::: note {for=history}
**Pascal and the mountain.** Does the air have weight, and does it press less on a mountain? Pascal planned a test in 1647 and asked his brother-in-law Périer to carry it out. On 19 September 1648 Périer filled tubes with mercury at the foot of the Puy de Dôme and again on its top. The mercury stood lower on the top than at the foot, by several centimetres. Pascal printed the account the same year. The column of mercury was held up by the weight of the air above it, the idea of @sec:bol-pressure [@pascal1648].

**Clapeyron, Clausius and the vapour.** Clapeyron drew the cycle of Carnot as a closed curve of pressure against volume in 1834. He took a small cycle between water and its vapour and found how the pressure of the vapour changes with the temperature [@clapeyron1834]. He still treated heat as a fluid that is not used up. In 1850 Clausius put the same cycle on the equivalence of heat and work. His result had the latent heat and the absolute temperature, as in @eq:bol-cc-slope [@clausius1850].

**Papin and the digester.** In 1679 Papin showed a closed pot with a tightly fitting lid that held the steam in. Two years later he described its use for cookery, for softening bones and for chemistry [@papin1681]. Bones came out soft enough to eat, and meat cooked in a fraction of the usual time. Later forms of the digester let steam out through a valve before the pot could burst, as the weight of @fig:bol-cooker does.

**Blagden and the salt.** Blagden froze water with salts and other substances dissolved in it in 1788. He found that the fall of the freezing point grows in proportion to the amount dissolved, as @eq:bol-freezing says for a weak solution [@blagden1788].
:::

## Sources and further reading

- **The standard atmosphere.** The U.S. Standard Atmosphere of 1976 gives the temperature, the pressure and the density of the mean air up to $\qty{1000}{km}$. It also gives the formulas behind its tables [@ussa1976].
- **The properties of water.** The NIST WebBook gives the saturation vapour pressure, the enthalpies and the density of water and steam [@lemmon2026]. Its values come from the formulation of Wagner and Pruss, which also gives a short equation for the vapour pressure [@wagner2002].
- **The air on Everest.** West and his team describe how they measured the pressure on the top of Everest in 1981. They also explain why it is higher than the standard says [@west1983].
- **Salt water.** Bodnar fits the measured freezing points of salt water up to the eutectic point with a short equation [@bodnar1993]. @tbl:bol-brine and @fig:bol-freezing use this fit.
- **Ice.** The CRC Handbook gives the density of ice and many other properties of water and ice [@haynes2016].
- **A barometer in a phone.** The app phyphox reads the barometer of a phone and saves its readings [@staacks2018]. The data sheet of the BMP280 gives the range and the accuracy of one such chip [@bosch2021bmp280].

## Model limits

- **One temperature.** @eq:bol-isothermal holds the air at one temperature. The real air cools as you climb, and the model gives too high a pressure, 4.0 kPa too high on Everest.
- **The mean air.** The standard atmosphere is a mean over the year at the middle latitudes. On one day at one place the pressure differs by a few kilopascals, and the boiling point by up to about one kelvin.
- **A constant latent heat.** @eq:bol-cc takes $L_\mathrm{v}$ as a constant. Within $\qty{20}{K}$ of the start the error is small, but at $\qty{20}{°C}$ the line from $\qty{100}{°C}$ is 21 percent too high.
- **An ideal vapour.** @eq:bol-cc-slope treats the vapour as an ideal gas. Near $\qty{100}{°C}$ the real vapour is 1.6 percent denser, and the slope comes out about 2 percent too small.
- **A flat surface of pure water.** The saturation vapour pressure of @def:bol-saturation belongs to a flat surface of pure water. A small bubble needs a higher pressure, and salt or sugar in the water lowers $p_\mathrm{s}$.
- **A steady valve.** @eq:bol-cooker takes the weight as resting on the vent until it lifts. A real weight rocks, and the pressure swings a few kilopascals around the mean. Electric cookers hold a lower gauge pressure with a spring and a sensor.
- **The rate of cooking.** The doubling of a rate for each $\qty{10}{K}$ in @sec:bol-pressure-cooker is a model, not a measurement. Real foods soften by several changes at once, each with its own energy.
- **A weak solution.** @eq:bol-freezing holds for few dissolved particles. Above a few percent of salt the ions pull on each other and bind water, and the model misses by up to $\qty{0.8}{K}$ (@tbl:bol-brine).
- **Evaporation in a picture.** @fig:bol-evaporation shows the balance at the surface, not its rate. How fast a puddle dries depends also on the wind and on the vapour already in the air.

## Uses today

- **Altimeters.** Watches, phones and aircraft find their height from the pressure with @eq:bol-standard. A pilot sets the pressure at the airport before landing, so the weather does not shift the reading.
- **Cooking at a height.** Recipes for high places add time or water, because the water boils cooler. A pressure cooker raises the pressure, and with it the boiling point (@sec:bol-pressure-cooker).
- **Weather forecasts.** Stations report the pressure reduced to sea level with the same models, so maps compare places at different heights.
- **Autoclaves.** Hospitals and laboratories kill germs with steam at about $\qty{121}{°C}$ in a closed vessel, a pressure cooker made of thick steel.
- **Salt on roads and ice cream.** Salt melts ice on roads and pavements by lowering the freezing point, down to the eutectic point. The same mix of ice and salt freezes ice cream made by hand.
- **Evaporative cooling.** Clay jars, wet towels and cooling towers lose heat as water evaporates from them, by the latent heat of @sec:bol-phase-changes.

## Talk about it

- A recipe says "boil for 10 minutes". Is that the same instruction in Hanoi and in Đà Lạt? What would you add to it?
- Why do your ears pop in a lift or on a mountain road, but not when you sit at home for a day?
- A friend says that water at $\qty{90}{°C}$ cannot boil. Use @eq:bol-boiling to answer.
- A cooker on Fansipan boils at $\qty{114.9}{°C}$, hotter than any open pot at sea level. Should a climbing team carry one? What else would you weigh?
- Is a wet shirt on a line in Hanoi in July likely to dry faster or slower than in Đà Lạt in December? Which effects pull in each direction?

## Where it goes

The pressure of the air comes from the weight of the air above. Near the ground it falls by about 11 percent in each kilometre. Water boils where its saturation vapour pressure reaches the pressure of the air, so the boiling point falls by about $\qty{3.3}{K}$ for each kilometre up. The same balance of a liquid and its vapour sets the dew on grass and the clouds. It also sets the humidity that limits sweating in B1 Chapter 4. A pressure cooker raises the pressure and so the boiling point. Salt lowers the freezing point by taking places at the surface of the ice. The same counting of dissolved particles drives osmosis, the flow of water through the walls of living cells.

---
title: Notes
---

## History

::: note {for=history}
**Units for the heat of a person.** In 1941 Gagge, Burton and Bazett proposed a set of units for the heat exchange of a person with the surroundings [@gagge1941]. Their met is $\qty{50}{kcal}$ per hour and square metre of skin, about the power of a person who sits at rest in comfort. Their clo is the insulation of @sec:bdy-keeping-warm. The MET of today's Compendium is per kilogram of body mass, not per square metre of skin [@herrmann2024], so the two units are not the same.

**The rule of 3/4.** Before 1932 many physiologists expected the basal rate of an animal to follow the area of its surface. Kleiber put the data of 13 groups of animals, from a ring dove to a steer, in one table [@kleiber1932]. The rate for each unit of $m^{3/4}$ varied less from group to group than the rate for each square metre of surface. This is the rule of @eq:bdy-kleiber.

**Oxygen as a meter of power.** In 1949 Weir showed that the energy set free in the body follows from the volumes of oxygen used and of carbon dioxide given off [@weir1949]. His formula has a small term for protein. His formula lets a mask on the face measure the metabolic power, as in @sec:bdy-heart-and-breath.
:::

## Sources and further reading

- **Food energy.** The rules of the European Union for food labels give the energy factors and the reference intake of a day [@eu2011]. The food tables of the US Department of Agriculture give the energy and the nutrients of each food, with factors for each kind of food [@usda2019sr].
- **The metabolic rate.** Mifflin and his colleagues give the formula of the basal rate and the range of the people they measured [@mifflin1990]. The paper of the 2024 Adult Compendium explains the MET and how the values were measured [@herrmann2024], and its website lists the values of all activities [@pacompendium2024]. Kleiber's paper of 1932 is short and gives all its data in one table [@kleiber1932].
- **Efficiency and walking.** Ettema and Lorås review the efficiency of cycling and the ways to define it [@ettema2009]. Kram, Domingo and Ferris describe the simulator of low gravity and the speeds of the change from a walk to a run [@kram1997].
- **The heat of the body.** De Dear and his colleagues measured the heat transfer coefficients of each part of a manikin in still air and in wind [@dedear1997]. Steketee measured the emissivity of skin [@steketee1973]. The glossary of the Thermal Commission of the IUPS defines the clo and the met in SI units [@iups2001]. The NIST Chemistry WebBook gives the latent heat and the vapour pressure of water at any temperature [@lemmon2026]. The Canadian and the US weather services give the wind chill formula [@eccc2023windchill; @nws2001windchill].
- **The heart and the breath.** The free text of anatomy and physiology of OpenStax gives the heart rate, the stroke volume and the blood pressure of a resting adult [@betts2022]. Weir's paper gives the energy of each litre of oxygen for each kind of food [@weir1949].

## Model limits

- **The energy factors.** @eq:bdy-food-energy uses mean factors for each group of nutrients. For one food the result can differ by some percent from the food tables, as for the banana. @eq:bdy-climb gives the largest height, because it leaves out the power used at rest during the climb.
- **The basal rate.** @eq:bdy-mifflin is a fit to healthy adults of 19 to 78 years, with $R^2 = 0.71$. For one person it is right to some percent, and for children or the sick it can be far off.
- **The MET values.** @eq:bdy-met uses means over adults of 19 to 59 years in a steady activity. For one person the power can differ by some tens of percent.
- **The rule of 3/4.** @eq:bdy-kleiber holds for mammals and birds at rest over the range of masses of the data, with a spread of about 8 percent.
- **The efficiency.** A value of @eq:bdy-efficiency means little unless it says whether it is gross or net. The table of cycling is for a model rider, from mean MET values.
- **The pendulum walk.** @eq:bdy-walk-limit needs the mass at the hip, a stiff leg and a leg that can only push. The change to a run comes at a nearly fixed Froude number from 1.0 to 0.4 times the gravity of the Earth, but not far below it.
- **The heat balance.** The four kinds of weather use one skin temperature, a naked person and walls at the temperature of the air. The coefficient $h_\mathrm{c}$ was measured indoors, in winds up to $\qty{5.0}{m/s}$. @eq:bdy-radiation-linear needs a small difference between the skin and the walls. @eq:bdy-sweat holds only for sweat that evaporates, and the air must have a vapour pressure below that of saturation at the skin. @eq:bdy-clothes needs dry clothes over the whole skin, a steady state and no wind through the fabric.
- **The wind chill.** @eq:bdy-wind-chill holds for air at or below $\qty{0}{°C}$ and winds of at least $\qty{5}{km/h}$, and it describes bare skin of the face.
- **The heart.** @eq:bdy-heart-power leaves out the kinetic energy of the blood and takes the pressure of the blood that comes back to the heart as zero. The loop of pressure and volume is a model.
- **The oxygen.** @eq:bdy-oxygen-power with $\qty{20.3}{kJ/L}$ uses $\mathrm{RQ} = 0.82$ and leaves out the term for protein. From fat to carbohydrate the energy of a litre changes by 7 percent.
- **The lab.** @eq:bdy-step-net takes a straight line of the heart rate through two points, and the stepping is used beyond the upper point. The sample record is simulated, and its values are not measurements of a real person.

## Uses today

- **Food labels and diets.** Food labels in many countries print the energy from the factors of @sec:bdy-food-energy. Dietitians start from a formula of the basal rate and from MET values to find the energy that a person needs in a day.
- **Watches and phones.** Sports watches and phone apps estimate the energy of a workout from the heart rate, the speed and the body mass. They use a calibration of the kind of @lab:bdy-step-test, so their numbers hold to some tens of percent.
- **Measuring the power of the body.** Hospitals and sports laboratories measure the oxygen and the carbon dioxide in the breath with a mask or a hood. They find the metabolic power by the formula of Weir.
- **Clothes and buildings.** Makers of outdoor clothes test them on heated manikins and give their insulation in clo. Engineers who design the heating and the cooling of buildings use the met and the clo to set the comfort of the people inside.
- **Weather warnings.** Weather services publish the wind chill in winter and warnings of humid heat in summer, when sweat cannot cool the body.

## Talk about it

1. A friend says that a person who wants to lose mass should exercise and not care about food. Use the numbers of @ex:bdy-run-met and @sec:bdy-food-energy to discuss this.
2. Why does a large animal, such as an elephant, need less food for each kilogram of its mass than a mouse? Is the rule of 3/4 a law of physics or a fit to data?
3. A fan does not cool the air of a room. Why does a person in front of it feel cooler? When does a fan stop helping, by @fig:bdy-heat-balance?
4. A sports watch shows "500 kcal" after a run. What did the watch measure, and what did it compute? How much would you trust the number?

Show a friend: put one hand in a bowl of water at the temperature of the room and keep the other dry, then wave both in the air. Ask your friend which hand will feel colder, and why, before you explain with @eq:bdy-sweat.

## Where it goes

The body as an engine comes back in the rest of this volume. Chapter 5 finds the power to ride a bicycle against the rolling resistance and the drag; with the efficiency of @sec:bdy-efficiency it gives the food power of a ride. Chapter 6 uses the flow of heat through a surface with a heat transfer coefficient, as in @eq:bdy-convection, to find how fast food cooks. Chapter 7 explains the latent heat and the saturation vapour pressure of water, the two numbers that set how sweat cools. Chapter 11 defines the relative humidity and the dew point, and its heat index says how humid heat feels, as in case (d) of @fig:bdy-heat-balance. Volume F1 returns to the rule of 3/4 and to the scaling of animals with their size.

---
title: "Lab: the kettle and the coins"
---

Can a kitchen measure the specific heat capacity of water to a few per cent? An electric kettle turns electric energy into heat in the water, and a cheap plug-in meter counts that energy. With a scale and the probe of @lab:tem-jar-zero, this is enough. The same kit then measures the specific heat capacity of a handful of coins, by the method of mixtures of @sec:cal-calorimetry (@fig:cal-lab-setup).

::: figure fig:cal-lab-setup {fig=t1-04-lab-setup width=1}
The kit of part 1 of @lab:cal-kettle, not to scale. The kettle is plugged into a plug-in energy meter, which counts the energy that it draws. A DS18B20 probe on a cable to an Arduino reaches through the open lid into the water. A kitchen scale weighs the water.
:::

::: lab lab:cal-kettle (The kettle and the coins) {kind=home kit=maker}
*Goal.* Heat five masses of water in a kettle, and read the energy and the rise of temperature of each. Fit a straight line, and find the specific heat capacity of water and the heat capacity of the kettle. Then drop hot coins into cold water in a vacuum flask, and find the specific heat capacity of the coins.

*Kit.* You need an electric kettle that you can switch off by hand, and a plug-in energy meter that reads to \qty{0.001}{kW.h}. Add a kitchen scale that reads to \qty{1}{g}, and the DS18B20 probe and the Arduino of @lab:tem-jar-zero. For part 2 you need a vacuum flask with a stopper, a small pan, a tea strainer, kitchen tongs and \qty{0.100}{kg} of silver-coloured coins. Twenty US coins of five cents weigh \qty{0.100}{kg}. They are cupronickel, three parts copper to one part nickel by mass. Coins of other countries may be other alloys.

*Steps, part 1.*

1. Plug the meter into the wall and the kettle base into the meter. Weigh the empty kettle on the scale.
2. Fill the kettle with \qty{0.50}{kg} of cold tap water. Weigh it again to check the mass.
3. Put the kettle on its base, open the lid and hang the probe in the water. Stir with the probe and write down the reading $\theta_1$. Set the energy count of the meter to zero.
4. Switch the kettle on. Switch it off by hand when the probe reads about \qty{57}{°C}. Stir, and wait for the reading to stop rising. Write down the highest reading $\theta_2$ and the energy $E$ from the meter.
5. Empty the kettle and rinse it with cold water, until it is back near the temperature of the tap. Repeat steps 2 to 5 with \qty{0.75}{kg}, \qty{1.00}{kg}, \qty{1.25}{kg} and \qty{1.50}{kg} of water.

*Steps, part 2.*

6. Find the heat capacity of the flask. Pour \qty{0.100}{kg} of water at room temperature into it and read it. Add \qty{0.100}{kg} of water at about \qty{60}{°C}, and read the hot water right before you pour it in. Close the flask, swirl it and write down the highest reading.
7. Empty the flask and let it come back to the room. Pour in \qty{0.150}{kg} of water at room temperature, and push the probe through the stopper.
8. Put the coins in the strainer and hang it in a pan of boiling water for five minutes. The coins are then at \qty{100}{°C}.
9. Start the readings, one every \qty{15}{s}. At \qty{60}{s}, lift the strainer, shake off the drops and tip the coins into the flask. Close it, swirl it and read on for five minutes in all.

Each run stops near \qty{57}{°C}, well short of the boil, for two reasons. Near the boil, water starts to evaporate fast. Each gram of steam takes \qty{2.3}{kJ} away without any rise of temperature, as @sec:cal-latent-heat showed. The element is also hotter than the water when you switch off. It goes on giving heat for a while, so the reading climbs a little more before it settles.

::: safety
Boiling water and steam scald. Keep the kettle on a firm, dry surface, with its cable out of the way. Never touch the element, and never run the kettle empty. Keep the cable of the probe out of the steam and the water, since only the steel tube is sealed. Handle the strainer and the hot coins with tongs, never with fingers. Keep children away from the pan and the kettle.
:::
:::

## The analysis of part 1

*The model.* The kettle gives the heat $E$ to the water, and to itself, since its body and its element warm too. Let $C_\mathrm{k}$ be the heat capacity of the kettle, and $\Delta T = \theta_2 - \theta_1$ the rise. With no loss,
$$ E = c\,m\,\Delta T + C_\mathrm{k}\,\Delta T . $$ {#eq:cal-kettle}
Plot $E$ against $m\,\Delta T$. If each run has nearly the same rise, the points fall on a straight line. Its slope is $c$, and its intercept is $C_\mathrm{k}\,\Delta T$.

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from a kettle of \qty{2.2}{kW} with a heat capacity of \qty{620}{J/K}. It loses \qty{2.5}{W} to the room for each kelvin above \qty{20}{°C}. Each temperature is rounded to the step of the probe, \qty{0.0625}{K} [@maxim2019ds18b20]. Each energy is rounded to the step of the meter, \qty{0.001}{kW.h} or \qty{3.6}{kJ}.

| $m$ (kg) | $\theta_1$ (°C) | $\theta_2$ (°C) | $\Delta T$ (K) | $m\,\Delta T$ (kg K) | $E$ (kWh) | $E$ (kJ) |
| --- | --- | --- | --- | --- | --- | --- |
| 0.50 | 14.8125 | 59.3125 | 44.500 | 22.25 | 0.034 | 122.4 |
| 0.75 | 15.1875 | 59.1250 | 43.938 | 32.95 | 0.047 | 169.2 |
| 1.00 | 15.0625 | 59.7500 | 44.688 | 44.69 | 0.061 | 219.6 |
| 1.25 | 14.5000 | 60.0000 | 45.500 | 56.88 | 0.075 | 270.0 |
| 1.50 | 14.4375 | 59.8750 | 45.438 | 68.16 | 0.089 | 320.4 |

*The fit.* A least-squares line through the five points (@fig:cal-lab-fit) has the slope \qty{4.29(3)}{kJ/(kg.K)} and the intercept \qty{27.3(13)}{kJ}. The residuals stay within \qty{1.4}{kJ}, less than half a step of the meter. The mean rise is \qty{44.8}{K}, so the kettle has $C_\mathrm{k} = 27.3/44.8 = \qty{0.61(3)}{kJ/K}$. A kettle of about a kilogram of plastic and steel has a few hundred joules per kelvin, so this is reasonable.

::: figure fig:cal-lab-fit {fig=t1-04-lab-fit width=0.9 interactive=cal-kettle}
Simulated readings of part 1 of @lab:cal-kettle. Above: the energy $E$ from the meter against $m\,\Delta T$, with error bars of half a step of the meter. The solid line is the least-squares fit, with a slope of \qty{4.29}{kJ/(kg.K)}. The dashed line is $E = c\,m\,\Delta T$ for the water by itself. Below: the residuals from the fit.
:::

*Where the extra \qty{2.5}{\%} comes from.* The slope lies \qty{2.5}{\%} above \qty{4.186}{kJ/(kg.K)}. The kettle loses heat to the room while it heats, and a larger load heats for longer. The loss thus grows with $m$, and it tilts the line upward. You can measure it. After the last run, read the full kettle for two more minutes. In the simulation it cools by \qty{0.87}{K/min} at \qty{60}{°C}, which with its heat capacity of \qty{6.9}{kJ/K} is about \qty{100}{W}.

The loss grows with the excess over the room. In a run the water starts \qty{5}{K} below the room and ends \qty{40}{K} above it, so the mean excess is about \qty{17}{K}. The loss then averages $\qty{100}{W} \times 17/40 = \qty{43}{W}$. The largest load heats for $\qty{320}{kJ}/\qty{2.2}{kW} = \qty{146}{s}$, so it loses about \qty{6}{kJ}. Take such a loss off each $E$ and fit again. The slope falls to \qty{4.21}{kJ/(kg.K)}, within \qty{0.6}{\%} of the value in the tables.

*The errors.* The meter reads each energy to half a step, \qty{1.8}{kJ}, which is \qty{1.5}{\%} of the smallest $E$. The probe may be off by up to \qty{0.5}{K} [@maxim2019ds18b20], but the same offset sits in $\theta_1$ and $\theta_2$, so it cancels from $\Delta T$. The scale reads \qty{0.50}{kg} to \qty{0.2}{\%}. The fit gives the slope to \qty{0.6}{\%}. A cheap meter may also be off by a percent or two in all its readings. That error scales every $E$ alike, so it does not show in the scatter.

## The analysis of part 2

*Simulated readings.* The readings of part 2 are simulated readings, not a measurement. They come from coins of \qty{400}{J/(kg.K)}, a flask of \qty{30}{J/K} and a slow loss to a room at \qty{20}{°C}. Each reading is rounded to the step of the probe.

*The flask.* The heat capacity $C$ of the flask comes from the mixture of step 6. Cold water at \qty{20.0000}{°C} and hot water at \qty{60.0000}{°C} mix to \qty{39.3125}{°C}. The hot water gives out heat, and the cold water and the flask take it in:
$$ C = \frac{m_2 c\,(\theta_2 - \theta_\mathrm{m})}{\theta_\mathrm{m} - \theta_1} - m_1 c = \frac{418.6 \times 20.6875}{19.3125} - 418.6 = \qty{29.8}{J/K} . $$
One step of the probe changes this by \qty{2.8}{J/K}, so $C = \qty{30(3)}{J/K}$.

*The coins.* @fig:cal-lab-coins shows the simulated readings of steps 7 to 9. The water stays at \qty{20.0000}{°C} until the coins go in. Within a minute it climbs to its highest reading, \qty{24.4375}{°C}. Then it falls slowly in a straight line, as the flask leaks heat to the room.

::: figure fig:cal-lab-coins {fig=t1-04-lab-coins width=1}
Part 2 of @lab:cal-kettle. (a) Coins at \qty{100}{°C} are tipped into \qty{0.150}{kg} of water in a vacuum flask, which a probe reads through the stopper. (b) Simulated readings, one every \qty{15}{s}; the coins go in at \qty{60}{s}. The solid line is the fit to the readings from \qty{120}{s} on. The dashed line carries it back to the moment of the drop, where it gives $\theta_\mathrm{f}$.
:::

The highest reading is too low. While the coins warmed the water, the flask was already losing heat. Use the cooling correction of @sec:cal-calorimetry. Fit a straight line to the readings from \qty{120}{s} on. It falls by \qty{0.125}{K/min}. Carried back to the drop at \qty{60}{s}, it gives $\theta_\mathrm{f} = \qty{24.58(1)}{°C}$. That is the temperature that the mixture would have reached with no loss.

The coins give out heat as they cool from \qty{100}{°C} to $\theta_\mathrm{f}$. The water and the flask take it in as they warm from \qty{20.00}{°C} to $\theta_\mathrm{f}$. With $m_\mathrm{x}$ and $c_\mathrm{x}$ for the mass and the specific heat capacity of the coins,
$$ c_\mathrm{x} = \frac{(m_\mathrm{w} c + C)(\theta_\mathrm{f} - 20.00)}{m_\mathrm{x}(100 - \theta_\mathrm{f})} = \frac{657.9 \times 4.58}{0.100 \times 75.42} = \qty{399}{J/(kg.K)} . $$
The highest reading by itself would give \qty{386}{J/(kg.K)}, \qty{3}{\%} too low.

*The errors.* The rise of \qty{4.58}{K} is known to about \qty{0.7}{\%}, and $C$ adds \qty{0.5}{\%}. The scale gives the coins to \qty{1}{\%}. The coins also cool a little in the air on their way into the flask. A loss of \qty{1}{K} would change $100 - \theta_\mathrm{f}$ by \qty{1.3}{\%}. In quadrature these give \qty{1.9}{\%}, so $c_\mathrm{x} = \qty{399(8)}{J/(kg.K)}$. A mix of three parts copper and one part nickel has $0.75 \times 385 + 0.25 \times 443 = \qty{400}{J/(kg.K)}$ [@chase1998].

*What the lab shows.* A kettle and a cheap meter find $c$ of water to \qty{2.5}{\%}, and to \qty{0.6}{\%} after a correction for the loss. The intercept shows that the kettle itself takes heat, about \qty{0.6}{kJ/K}. In the flask, the method of mixtures finds the specific heat capacity of the coins to \qty{2}{\%}.

::: check chk:cal-kettle-lab
1. Why does the line of $E$ against $m\,\Delta T$ not pass through the origin?
2. How many kilojoules is one step of a meter that reads to \qty{0.001}{kW.h}? What share is it of the \qty{122}{kJ} of the first run?
3. A student lets the kettle switch itself off at the boil in each run. How would this change $E$ and the slope?
4. Leave out the heat capacity of the flask, and find $c_\mathrm{x}$ from the same readings.
5. The coins carry \qty{1}{g} of boiling water into the flask. Does $c_\mathrm{x}$ come out too high or too low, and by about how much?
:::

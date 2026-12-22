---
title: The gas thermometer
---

The scales of @sec:tem-thermometers disagree because each depends on the way one substance responds to warming. Platinum, chromel and mercury each have their own. A gas at low pressure is different: in the limit, every gas gives the same reading. This section shows how the gas thermometer works and how that limit gives a scale that belongs to no substance.

## The constant-volume gas thermometer

A **constant-volume gas thermometer** is a bulb of gas held at a fixed volume, with a gauge that reads the pressure of the gas (@fig:tem-gas-thermometer). Its thermometric property is that pressure. In the classic form the bulb is joined by a thin tube to a column of mercury. Before each reading the observer raises or lowers a reservoir of mercury until the mercury in the column touches a mark. The gas then fills the same volume as before, and its pressure is the pressure of the air plus that of the mercury above the mark. A modern instrument replaces the mercury with an electronic pressure gauge and a small, rigid volume. Chapter 2 shows that the pressure of a gas is the force of its molecules on the walls; this chapter uses the pressure as a reading.

::: figure fig:tem-gas-thermometer {fig=t1-01-gas-thermometer width=0.8}
A constant-volume gas thermometer. The bulb holds a fixed amount of gas in the bath. A thin tube joins it to a column of mercury. Before each reading the reservoir moves up or down until the mercury touches the mark, so that the gas has the same volume. The pressure of the gas is the pressure of the air plus the pressure of the column of height $h$.
:::

A gas thermometer needs only one fixed point, not two, because its scale starts from a ratio of pressures. The fixed point is the triple point of water: the one state in which ice, liquid water and water vapour are in equilibrium together, at a pressure of \qty{611.657}{Pa}. A sealed glass cell of pure water reaches it, and it can be made again to a tenth of a millikelvin. Fill the bulb with gas, put it in a triple-point cell, and read the pressure $p_\mathrm{tp}$. In a bath, read the pressure $p$. The reading of the gas thermometer is
$$ T^* = T_\mathrm{tp} \frac{p}{p_\mathrm{tp}} , \qquad T_\mathrm{tp} = \qty{273.16}{K} , $$
where the number $T_\mathrm{tp}$ is a choice, made so that one step of the scale is the step of the Celsius scale. The unit is the kelvin; @sec:tem-absolute-zero gives its history.

## Every gas, every filling

Now do the test that @sec:tem-thermometers did for platinum and the thermocouple. Fill the bulb with nitrogen to the pressure $p_\mathrm{tp} = \qty{100}{kPa}$ at the triple point and put it in a stirred bath of oil held at a steady temperature near \qty{100}{°C}. Then do the same with other gases, and with less gas in the bulb, so that $p_\mathrm{tp}$ is 50 or \qty{25}{kPa}. The table gives the readings $T^*$. They are computed from the measured second virial coefficients of the gases, which Chapter 13 explains [@dymond1980]; a careful gas thermometer gives the same numbers.

| Gas | $p_\mathrm{tp} = \qty{100}{kPa}$ | $p_\mathrm{tp} = \qty{50}{kPa}$ | $p_\mathrm{tp} = \qty{25}{kPa}$ |
| --- | --- | --- | --- |
| helium | \qty{373.142}{K} | \qty{373.146}{K} | \qty{373.148}{K} |
| hydrogen | \qty{373.175}{K} | \qty{373.162}{K} | \qty{373.156}{K} |
| nitrogen | \qty{373.424}{K} | \qty{373.287}{K} | \qty{373.219}{K} |
| oxygen | \qty{373.451}{K} | \qty{373.300}{K} | \qty{373.225}{K} |
| carbon dioxide | \qty{374.415}{K} | \qty{373.783}{K} | \qty{373.466}{K} |

The readings depend on the gas, as the readings of the other thermometers depend on the substance. But two things are new. The differences are small: nitrogen and helium differ by \qty{0.28}{K} at \qty{100}{kPa}, while platinum and the thermocouple differed by a kelvin. And the differences shrink as the filling falls. Halve the filling, and each reading moves about halfway to a common value. @fig:tem-gas-limit plots the readings against the filling: each gas lies on a straight line, and all the lines meet at zero filling, at \qty{373.15}{K}.

::: figure fig:tem-gas-limit {fig=t1-01-gas-limit width=0.8 interactive=tem-gas-limit}
The reading $T^*$ of a constant-volume gas thermometer in a bath of oil near \qty{100}{°C}, against the pressure $p_\mathrm{tp}$ of the filling at the triple point, for five gases. The lines meet at zero filling at \qty{373.15}{K}, the ideal-gas temperature of the bath. The readings are computed from the second virial coefficients of the gases.
:::

The reason is in the molecules. In a gas at low pressure the molecules are far apart, and they spend almost all their time in flight between collisions. What each kind of molecule does when it meets another, which is where helium and carbon dioxide differ, counts less and less as the gas thins out. In the limit the pressure depends only on the number of molecules and on the temperature, as Chapter 2 shows, and not on what the molecules are.

::: example ex:tem-gas-limit (The temperature of a bath from two fillings)
A constant-volume gas thermometer of nitrogen reads the pressure $p_{\mathrm{tp},1} = \qty{100.000}{kPa}$ at the triple point and $p_1 = \qty{136.7054}{kPa}$ in a bath. Filled with half as much gas, it reads $p_{\mathrm{tp},2} = \qty{50.000}{kPa}$ at the triple point and $p_2 = \qty{68.3276}{kPa}$ in the same bath. With $T_\mathrm{tp} = \qty{273.16}{K}$, find the temperature of the bath on the ideal-gas scale.

*Each filling.* The readings are
$$ T_1 = T_\mathrm{tp} \frac{p_1}{p_{\mathrm{tp},1}} = \qty{373.424}{K} , \qquad T_2 = T_\mathrm{tp} \frac{p_2}{p_{\mathrm{tp},2}} = \qty{373.287}{K} . $$
*The limit.* The reading falls along a straight line as the filling falls. The second filling is half of the first, so the line falls from $T_1$ to $T_2$ over half the way to zero, and the value at zero is lower by the same step again:
$$ T = 2 T_2 - T_1 = \qty{373.150}{K} . $$
*Check.* The nitrogen readings of the table are those of a bath at \qty{373.15}{K} on the ideal-gas scale, and the limit gives that temperature back. The thermometer at a filling of \qty{100}{kPa} was \qty{0.27}{K} too high. A second filling of a lower pressure is the way that national laboratories correct a gas thermometer.
:::

## The ideal-gas temperature scale

The limit of the gas thermometer gives a scale that does not depend on the gas, nor on the filling, nor on the size of the bulb.

::: definition def:tem-ideal-gas-scale (The ideal-gas temperature scale)
The **ideal-gas temperature scale** gives a body the temperature
$$ T = T_\mathrm{tp} \lim_{p_\mathrm{tp} \to 0} \frac{p}{p_\mathrm{tp}} , $$ {#eq:tem-ideal-gas-scale}
where $p$ is the pressure of a gas at fixed volume in equilibrium with the body, $p_\mathrm{tp}$ is its pressure at the triple point of water, and $T_\mathrm{tp} = \qty{273.16}{K}$. The limit is the same for every gas.
:::

The ideal-gas scale works where a gas thermometer works: down to about \qty{1}{K}, where even helium condenses, and up to about \qty{1400}{K}, where the bulb softens. Chapter 7 finds a scale that needs no gas at all, from the efficiency of an ideal engine, and shows that it agrees with the ideal-gas scale wherever both exist. That is the thermodynamic temperature $T$ of the rest of this book.

The ideal-gas scale has one more property, which the next section uses. At fixed volume and low pressure, the pressure of the gas is proportional to $T$. So the pressure falls to zero at $T = 0$, and no gas can be colder than that, because its pressure cannot be negative.

::: check chk:tem-gas-thermometer
1. A gas thermometer reads \qty{80.0}{kPa} at the triple point and \qty{109.4}{kPa} in a bath. Find its reading $T^*$.
2. Why does a gas thermometer need only one fixed point, while a platinum sensor needs two?
3. In the table, which gas behaves most nearly as the limit at a filling of \qty{100}{kPa}? Which least?
4. Why does the mercury of a constant-volume gas thermometer have to touch the same mark before each reading?
:::

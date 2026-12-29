---
title: Heat rate, cooling and the river
---

A power plant sells electricity and buys fuel. Its trade writes the efficiency the other way up, as the fuel that each unit of electricity costs. This section turns to that measure, and then to the larger part of the heat, which leaves through the condenser. That heat warms a river or the sea, or it boils water in a cooling tower. Some plants sell it as heat instead.

## The heat rate

The heat rate of a plant is the heat of the fuel it burns for each kilowatt hour that it sends out. A kilowatt hour is $\qty{3600}{kJ}$. So a plant of efficiency $\eta$ has the heat rate
$$ \mathrm{HR} = \frac{\qty{3600}{kJ/(kW h)}}{\eta} . $$ {#eq:pwp-heat-rate}

::: definition def:pwp-heat-rate (Heat rate)
The **heat rate** HR of a power plant is the heat of the fuel that it burns for each unit of electricity that it sends out, $\mathrm{HR} = \qty{3600}{kJ/(kW h)}/\eta$. A lower heat rate is a better plant.
:::

A heat rate of $\qty{9000}{kJ/(kW h)}$ means $\eta = 3600/9000 = 0.40$. The OGT5-4000F by itself has $\qty{8780}{kJ/(kW h)}$, and the combined-cycle plant built on it has $\qty{5900}{kJ/(kW h)}$ [@omterra2026ogt5]. These are 0.410 and 0.610. In the United States the heat rate is given in British thermal units, and T1 used it in that form (T1, @sec:eng-real). One kilowatt hour is 3412 British thermal units, so a heat rate of 10000 British thermal units for each kilowatt hour means 0.341.

::: figure fig:pwp-heat-rate {fig=b2-04-heat-rate width=0.85}
The heat rate and the efficiency on one scale, by @eq:pwp-heat-rate. The heat rate falls steeply as the efficiency rises. The marks are the design coal plant of Section 1 (38.6 percent, against the higher heating value [@netl2019]), the OGT5-4000F by itself and in a combined cycle [@omterra2026ogt5], and Keadby 2 [@omterra2024keadby].
:::

The heat rate makes a sum of money easy. The fuel of one hour is the output times the heat rate. A plant of $\qty{1}{GW}$ at $\qty{9000}{kJ/(kW h)}$ burns $\qty{9.0}{TJ}$ of fuel each hour. Cut the heat rate by 1 percent and it burns $\qty{90}{GJ}$ less. That is why the operators of Section 6 watch it hour by hour.

Two warnings go with every heat rate. The first is the heating value. Makers of gas turbines quote the lower heating value, and the coal plant of Section 1 was given against the higher one. The second is gross against net. A gross heat rate counts all that the generators make. A net one counts what is left after the plant runs its own pumps, fans and mills. In the design coal plant that own use is 37 of the $\qty{687}{MW}$ that the generators make [@netl2019]. Compare two plants only when both use the same heating value and both are gross or both are net.

## The cooling water

Of each 100 units of heat in the coal of Section 1, 48 go to the cooling water (@fig:pwp-opening). Take a coal plant that sends out $\qty{1.0}{GW}$ at 38.6 percent. It burns fuel at $\qty{1.0}{GW}/0.386 = \qty{2.59}{GW}$, and the condenser takes $0.48 \times \qty{2.59}{GW} = \qty{1.24}{GW}$. The heat leaves the plant in the cooling water, and the water warms by $\Delta T$. With $c = \qty{4.18}{kJ/(kg K)}$ the flow of water must be
$$ \dot m = \frac{\dot Q}{c\,\Delta T} . $$ {#eq:pwp-cooling-flow}

::: example ex:pwp-cooling (The cooling water of a coal plant)
The coal plant above sends $\qty{1.24}{GW}$ to its condenser. A plant that takes its water from a river and sends it back, once through, may warm it by about $\qty{8}{K}$. Find the flow of water. Then find how much a river of $\qty{500}{m^3/s}$ warms when all of it is mixed.

*Plan.* @eq:pwp-cooling-flow gives the flow. The same equation, read the other way, gives the warming of the river.

*Solve.* The flow is
$$ \dot m = \frac{\qty{1.24e9}{W}}{\qty{4180}{J/(kg K)} \times \qty{8}{K}} = \qty{3.72e4}{kg/s} , $$
about 37 tonnes of water each second. A cubic metre of water has a mass of $\qty{1000}{kg}$, so the river carries $\qty{5.0e5}{kg/s}$. When the warm water mixes into it, the river warms by
$$ \Delta T = \frac{\qty{1.24e9}{W}}{\qty{4180}{J/(kg K)} \times \qty{5.0e5}{kg/s}} = \qty{0.59}{K} . $$

*Check.* The plant takes in 7 percent of the river and warms that share by $\qty{8}{K}$, and $0.074 \times \qty{8}{K} = \qty{0.59}{K}$. The fish near the outlet meet the full $\qty{8}{K}$, not the mean.
:::

The rules of most countries limit the warming of a river and the temperature of the water sent back. In a hot summer the river is already warm, and a plant may have to cut its output to stay within them.

A combined cycle needs far less cooling water for each unit of electricity. In @ex:pwp-combined only the steam cycle has a condenser. It takes $\qty{399}{MW} - \qty{156}{MW} = \qty{243}{MW}$ for a plant of $\qty{485}{MW}$. That is $\qty{0.50}{GW}$ for each gigawatt sent out, against $\qty{1.24}{GW}$ for the coal plant. The rest of its waste heat leaves up the stack.

## Cooling towers

A plant far from a large river or the sea cools its water in a tower. The warm water runs down over a fill in the tower and meets air that rises through it. Some of the water evaporates. Each kilogram that evaporates near $\qty{30}{°C}$ takes $\qty{2430}{kJ}$ with it, the latent heat of T1. The rest of the water is cooled and goes back to the condenser.

If all of the $\qty{1.24}{GW}$ left by evaporation, the tower would lose
$$ \frac{\qty{1.24e9}{W}}{\qty{2.43e6}{J/kg}} = \qty{512}{kg/s} $$
of water, about $\qty{1.8}{kg}$ for each kilowatt hour. In practice a part of the heat also warms the air, so the loss is a little less. That water goes into the air as vapour. The white plume over a tower is that vapour condensing again into small drops, like the breath on a cold day. It is not smoke.

::: figure fig:pwp-cooling {fig=b2-04-cooling width=1}
Two ways to get rid of the heat of a condenser of $\qty{1.24}{GW}$. Left: once through, with $\qty{37}{t/s}$ of river water warmed by $\qty{8}{K}$. Right: a cooling tower, where about $\qty{0.5}{t/s}$ of water evaporates and carries off the heat. The water that the tower loses must be made up from a river or a well.
:::

A tower takes far less water than a plant that is cooled once through, about $\qty{0.5}{t/s}$ against $\qty{37}{t/s}$. But the plant that is cooled once through sends almost all of its water back, and the tower does not. A tower also works with the wet-bulb temperature of the air, not the temperature of a river. That is the temperature to which water cools when it evaporates into the air. In dry air it lies far below the temperature of the air, and in humid air close to it. On a hot, humid day the water comes back warmer, the condenser runs hotter, and by @eq:pwp-mean-temp the plant loses efficiency.

## Combined heat and power

The heat of the condenser leaves at about $\qty{30}{°C}$ to $\qty{45}{°C}$. That is too cold to heat a house in winter or to run a factory. A plant can give out its heat at a higher temperature instead. Its turbine then stops at a higher pressure, and the steam condenses in a heat exchanger that warms the water of a town or the steam of a factory. That is combined heat and power.

::: definition def:pwp-chp (Combined heat and power)
A plant of **combined heat and power** sends out electricity and useful heat from one fuel. Its turbine gives out its steam at a temperature high enough for the heat to be used.
:::

Take the simple cycle of @ex:pwp-rankine, with steam at $\qty{10}{MPa}$ and $\qty{500}{°C}$. With the condenser at $\qty{10}{kPa}$ and $\qty{46}{°C}$, the ideal cycle turns 0.402 of its heat into work and gives out 0.598 as heat at $\qty{46}{°C}$. Let the turbine stop at $\qty{0.1}{MPa}$ instead. The steam condenses at $\qty{99.6}{°C}$, and the tables give 0.330 as work and 0.670 as heat. The plant loses 0.072 of its heat as work and gains heat at $\qty{100}{°C}$ that a town can use.

What counts as useful? Add the work and the heat, and every ideal cycle reaches 1.00, which says nothing. A better count gives each joule of heat the work that a Carnot engine could still get from it, down to the air at $\qty{288}{K}$. At $\qty{373}{K}$ that is $1 - 288/373 = 0.227$ of a joule. At $\qty{319}{K}$ it is only 0.097. By this count the first cycle gives $0.402 + 0.598 \times 0.097 = 0.46$, and the plant of combined heat and power gives $0.330 + 0.670 \times 0.227 = 0.48$. The heat at $\qty{100}{°C}$ is worth more than the work it costs, but not by much. Combined heat and power pays when someone near the plant needs the heat all year, and a cold climate or a factory needs it.

There is another way to get heat from fuel. Burn it in a combined cycle at 60 percent, and drive a heat pump of COP 3 with the electricity. That gives 1.8 units of heat for each unit of fuel (T1, @def:frg-cop). A boiler gives at most 1. Chapter 5 takes up the heat pump.

::: check chk:pwp-cooling
1. A plant has a heat rate of $\qty{7200}{kJ/(kW h)}$. Find its efficiency.
2. A condenser sends $\qty{600}{MW}$ to cooling water that warms by $\qty{10}{K}$. Find the flow of water.
3. Which plant needs more cooling water for each kilowatt hour, a coal plant at 38 percent or a combined cycle at 60 percent? Why?
4. Why does a plant of combined heat and power make less electricity from each unit of fuel than the same plant with a cold condenser?
:::

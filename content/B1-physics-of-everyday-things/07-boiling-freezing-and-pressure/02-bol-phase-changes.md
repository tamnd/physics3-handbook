---
title: Melting, boiling, evaporation
---

A kettle brings a litre of water to the boil in under three minutes. Left on, it would need almost twenty minutes more to boil the water away. A puddle on the street dries in an afternoon at $\qty{30}{°C}$, with no boiling at all. All three take energy, and the amounts are large. In this section we follow that energy, with the latent heat of T1 and the data of water.

## The heating curve of a kettle

Put a pan of water on a stove with a thermometer in it. The reading climbs for a few minutes and then stops at the boiling point. The flame still burns, but the temperature no longer rises. T1 follows the heat that goes into the water in this flat part (@sec:cal-latent-heat). It changes the water into steam without warming it. To boil away the mass $m$ takes the heat $Q = mL_\mathrm{v}$ (@eq:cal-latent), with the latent heat of vaporisation $L_\mathrm{v} = \qty{2256}{kJ/kg}$ at $\qty{100}{°C}$. To melt ice takes $L_\mathrm{f} = \qty{334}{kJ/kg}$ at $\qty{0}{°C}$.

::: example ex:bol-boil-away (Boiling a litre away)
A kettle of $\qty{2.0}{kW}$ holds $\qty{1.00}{kg}$ of water at $\qty{20}{°C}$. How much energy brings the water to the boil, and how much boils it all away? How long does each part take, if all the power goes into the water?

*Estimate.* Warming takes about $4 \times 80 = \qty{320}{kJ}$, and boiling about $\qty{2300}{kJ}$, seven times as much.

*Solution.* With $c = \qty{4184}{J/(kg K)}$ and @eq:cok-heat, the water needs $Q_1 = mc\,\Delta T = \qty{1.00}{kg} \times \qty{4184}{J/(kg K)} \times \qty{80}{K} = \qty{335}{kJ}$ to reach $\qty{100}{°C}$. By @eq:cal-latent, it needs $Q_2 = mL_\mathrm{v} = \qty{1.00}{kg} \times \qty{2256}{kJ/kg} = \qty{2256}{kJ}$ to boil away. At $\qty{2000}{J}$ each second, the first part takes $\qty{167}{s}$ and the second $\qty{1128}{s}$. The whole takes $\qty{1295}{s}$, or $\qty{21.6}{min}$.

*Check.* The boiling takes $2256/335 = 6.7$ times as long as the warming. A real kettle loses heat to the room and warms its own body, so both times are a little longer. It also switches itself off at the boil, so it never boils away.
:::

@fig:bol-heating-curve draws the result. The temperature climbs along a straight line for $\qty{167}{s}$. Then it stays at the boiling point until the last drop has gone. A larger flame does not make boiling water hotter. It makes steam faster, and the water boils away sooner. This answers the first question of the Predict box.

::: figure fig:bol-heating-curve {fig=b1-07-heating-curve width=0.8}
The temperature of $\qty{1.00}{kg}$ of water from $\qty{20}{°C}$ in a kettle of $\qty{2.0}{kW}$, if all the power goes into the water, against the time (@ex:bol-boil-away). The water warms for $\qty{167}{s}$, then boils at $\qty{100}{°C}$ for $\qty{1128}{s}$. The dashed line shows where the temperature would go if the water kept warming at the same rate.
:::

## The latent heat from the data

Where does $\qty{2256}{kJ/kg}$ come from, and is it the same at every temperature? The heat taken in at a fixed pressure is the change of the enthalpy (T1, @eq:cal-enthalpy). So the latent heat is the enthalpy of a kilogram of vapour minus that of a kilogram of liquid, $L_\mathrm{v} = h_\mathrm{v} - h_\mathrm{l}$. The data set `water-properties` gives both along the saturation curve, from $\qty{0.01}{°C}$ to $\qty{150}{°C}$ [@lemmon2026]. At $\qty{99.726}{°C}$ the vapour has $h_\mathrm{v} = \qty{2675.1}{kJ/kg}$ and the liquid $h_\mathrm{l} = \qty{418.01}{kJ/kg}$. Their difference is $\qty{2257.1}{kJ/kg}$, and at $\qty{100}{°C}$ the curve passes $\qty{2256}{kJ/kg}$.

@fig:bol-latent shows $L_\mathrm{v}$ against the temperature. It falls in a nearly straight line, from $\qty{2501}{kJ/kg}$ at $\qty{0.01}{°C}$ to $\qty{2115}{kJ/kg}$ at $\qty{149.6}{°C}$. Over the range of a kitchen, from $\qty{70}{°C}$ to $\qty{120}{°C}$, it stays within 4 percent of its value at $\qty{100}{°C}$. In hot water the molecules already move faster, so each needs less extra energy to leave. @sec:bol-boiling-point takes $L_\mathrm{v}$ as a constant, and this graph shows the cost of that step.

::: figure fig:bol-latent {fig=b1-07-latent width=0.8}
The latent heat of vaporisation of water, $L_\mathrm{v} = h_\mathrm{v} - h_\mathrm{l}$, against the temperature along the saturation curve, from the data set `water-properties` [@lemmon2026]. The dashed line is the constant value $\qty{2256}{kJ/kg}$ at $\qty{100}{°C}$. The shaded band, from $\qty{70}{°C}$ to $\qty{120}{°C}$, is the range of boiling points in this chapter.
:::

## Evaporation below the boiling point

A puddle dries without boiling, and wet clothes dry on a line in the shade. So water turns into vapour well below $\qty{100}{°C}$. To see how, look at the molecules near the surface (@fig:bol-evaporation a). They move in all directions, with a wide spread of energies. A molecule in the liquid is held by its neighbours. To leave, it needs the energy $L_\mathrm{v}M/N_\mathrm{A}$, with $M = \qty{0.018015}{kg/mol}$ for water. At $\qty{25}{°C}$, where $L_\mathrm{v} = \qty{2442}{kJ/kg}$, this is $\qty{7.30e-20}{J}$, or $\qty{0.456}{eV}$. The thermal energy $k_\mathrm{B}T$ is only $\qty{0.0257}{eV}$, about one eighteenth of it.

So only the few fastest molecules at the surface can break free, and they carry off more than their share of energy. That is *evaporation*: the escape of molecules from the surface of a liquid at any temperature. The molecules left behind are slower on average, so the liquid cools. Sweat cools the skin in this way (T1, @sec:cal-latent-heat). In a wind the escaped molecules are carried away, and new ones leave all the time. The puddle shrinks until it is gone.

::: figure fig:bol-evaporation {fig=b1-07-evaporation width=0.9}
Molecules at the surface of water, not to scale. (a) In open air a few fast molecules leave the surface, and the wind carries them away. (b) In a closed jar the vapour builds up until as many molecules hit the surface and stay each second as leave it. The pressure of the vapour then depends only on the temperature.
:::

Now close the water in a jar (@fig:bol-evaporation b). The molecules that leave stay in the space above the water. Some of them hit the surface again and are caught. The more vapour there is, the more molecules return each second. After a while as many return as leave, and the amount of vapour stops growing. The pressure of the vapour then depends on the temperature and on nothing else, whatever the size of the jar. @sec:bol-boiling-point gives it a name and finds how it grows with the temperature.

## The kettle and the energy meter

A plug-in energy meter between the wall and the kettle counts the electric energy that the kettle draws. T1 uses one to measure the heat capacity of water (@lab:cal-kettle). The same meter can show the latent heat. Weigh the kettle, let it boil with the lid open for a few minutes, and weigh it again. The energy drawn while it boils, over the mass that left, is close to $L_\mathrm{v}$. It is a little more, since the kettle also loses heat to the room. @exr:bol-meter works through one such reading.

::: check chk:bol-phase-changes
1. A pan of water boils on the stove at $\qty{100}{°C}$, and the burner gives it $\qty{1.5}{kW}$. How much water boils away in $\qty{10}{min}$?
2. A wet shirt on a line feels cold in the wind, even on a warm day. Why?
3. By @fig:bol-latent, does a kilogram of water take more energy to evaporate from the skin at $\qty{34}{°C}$ or to boil away at $\qty{100}{°C}$? By how much, in percent?
:::

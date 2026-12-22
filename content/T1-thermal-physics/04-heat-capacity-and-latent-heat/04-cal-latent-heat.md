---
title: Latent heat
---

Put a pan of water on the stove with a thermometer in it. The reading climbs for a few minutes, and then it stops at \qty{100}{°C}. The flame still burns, and the water still takes in heat. Where does that heat go? This section follows the heat that melts a solid or boils a liquid without warming it.

## The heating curve

Take \qty{1.0}{kg} of ice from a freezer at \qty{-20}{°C} and put it on a heater of \qty{2.0}{kW}. Suppose that all the heat goes into the ice, and later into the water and the steam, at the pressure of the air. @fig:cal-heating-curve shows the temperature against the time. Such a graph is called a **heating curve**.

::: figure fig:cal-heating-curve {fig=t1-04-heating-curve width=0.9 interactive=cal-heating-curve}
The heating curve of \qty{1.0}{kg} of ice from \qty{-20}{°C} on a heater of \qty{2.0}{kW}, with no heat lost. The temperature rises while the ice warms and while the water warms. It stays flat while the ice melts at \qty{0}{°C} and while the water boils at \qty{100}{°C}. The two flat parts take the heats $mL_\mathrm{f}$ and $mL_\mathrm{v}$.
:::

The curve has four parts. Each one follows from the heat that it needs and the \qty{2.0}{kJ} that the heater gives each second.

1. The ice warms from \qty{-20}{°C} to \qty{0}{°C}. By @eq:cal-specific this takes $1.0 \times 2100 \times 20 = \qty{42}{kJ}$, so it lasts \qty{21}{s}.
2. The ice melts. The temperature stays at \qty{0}{°C} until the last crystal has gone. This takes \qty{334}{kJ}, so the melting ends at \qty{188}{s}.
3. The water warms from \qty{0}{°C} to \qty{100}{°C}. This takes $1.0 \times 4186 \times 100 = \qty{419}{kJ}$, and the water reaches the boil at \qty{397}{s}.
4. The water boils. The temperature stays at \qty{100}{°C} for \qty{1128}{s}, almost 19 minutes. The last drop turns to steam at \qty{1525}{s}.

During each flat part the heater keeps giving \qty{2.0}{kW}, and the body keeps taking it in. Yet the temperature does not move. The heat changes the state of the body instead, from solid to liquid or from liquid to gas. Such a heat was named latent, which means hidden, since a thermometer does not show it.

## Latent heat

Melting \qty{2}{kg} of ice takes twice the heat of melting \qty{1}{kg}. So the heat for each kilogram is a property of the material and of the change.

::: definition def:cal-latent-heat (Latent heat)
The **latent heat** $L$ of a change of phase is the heat that changes \qty{1}{kg} of a material from one phase to the other. The change takes place at a fixed temperature and pressure. A mass $m$ that changes phase takes in the heat
$$ Q = mL . $$ {#eq:cal-latent}
The **latent heat of fusion** $L_\mathrm{f}$ belongs to melting, and the **latent heat of vaporisation** $L_\mathrm{v}$ to boiling. Both are measured in \unit{J/kg}. The reverse change, freezing or condensing, gives out the same heat.
:::

For water at the pressure of the air, $L_\mathrm{f} = \qty{334}{kJ/kg}$ at \qty{0}{°C}. The NIST tables give $L_\mathrm{v} = 2675.6 - 419.2 = \qty{2256}{kJ/kg}$ at \qty{100}{°C}, the difference of the enthalpies of steam and of water [@lemmon2026]. The latent heat depends on the temperature of the change. Water that evaporates at \qty{34}{°C} takes about \qty{2420}{kJ/kg} [@lemmon2026].

Compare these with the heat for warming. Melting a kilogram of ice takes as much heat as warming the water by $334/4.186 = \qty{80}{K}$. Boiling it away takes as much as warming it by \qty{539}{K}. This is why the last part of @fig:cal-heating-curve is so long.

The heat at a fixed pressure is the change of the enthalpy $H = U + pV$ (@sec:cal-cp-cv). So $L$ is the enthalpy of the change for each kilogram. Part of it goes into the internal energy, and part into the work $W'$ that the body does as it swells against the air.

## Ice at 0 °C is not water at 0 °C

A glass of ice at \qty{0}{°C} and a glass of water at \qty{0}{°C} read the same on a thermometer. Each kilogram of the water, though, holds \qty{334}{kJ} more internal energy than the ice. The thermometer cannot see this difference, yet it decides how much each one cools a drink.

Put \qty{50}{g} of ice at \qty{0}{°C} into \qty{0.25}{kg} of a drink at \qty{25}{°C}, and take $c$ of water for the drink. The drink gives heat until all is at one temperature $\theta$. The ice first melts, and then its water warms from \qty{0}{°C} to $\theta$:
$$ 0.25 \times 4186 \times (25 - \theta) = 0.050 \times 334\,000 + 0.050 \times 4186 \times \theta . $$
This gives $\theta = \qty{7.5}{°C}$. With \qty{50}{g} of water at \qty{0}{°C} in its place, the melting term drops out and $\theta = \qty{20.8}{°C}$. The same mass at the same temperature cools the drink four times as much, because it must melt first.

## Why boiling takes more

Boiling water takes 6.75 times the heat of melting ice. What makes the two changes so different? In melting, the molecules stay in contact with their neighbours. They lose the order of the crystal and start to slide past each other. The volume hardly changes: ice of \qty{917}{kg/m^3} becomes water of \qty{1000}{kg/m^3}.

In boiling, each molecule must leave all its neighbours behind, and that takes far more energy. The volume also grows. At \qty{100}{°C} a kilogram of steam fills \qty{1.67}{m^3} [@lemmon2026], 1600 times the volume of the water. The steam pushes back the air above it, and does the work
$$ W' = p\,\Delta V = \qty{101.3}{kPa} \times \qty{1.67}{m^3} = \qty{169}{kJ} $$
for each kilogram, about \qty{170}{kJ}. That is \qty{7.5}{\%} of $L_\mathrm{v}$. The other \qty{2087}{kJ} goes into pulling the molecules apart. For melting the same work is tiny, $p\,\Delta V = \qty{-9}{J}$ for each kilogram, since water takes less room than ice.

For one mole the internal energy of boiling is $2087 \times 0.018 = \qty{37.6}{kJ}$. That is twelve times $RT = \qty{3.1}{kJ/mol}$ at \qty{100}{°C}. Each molecule needs many times its usual share of thermal energy to break free.

::: example ex:cal-pond (Freezing a pond)
A pond of \qty{1000}{m^2} freezes over in a cold spell, with ice \qty{10}{cm} thick, as in @fig:cal-opening. Find the heat that the water gives out as it freezes, and the time that a kettle of \qty{2}{kW} would take to give out the same heat.

*Solve.* The ice has the volume $\qty{1000}{m^2} \times \qty{0.10}{m} = \qty{100}{m^3}$, and the mass $m = 917 \times 100 = \qty{91700}{kg}$. By @eq:cal-latent,
$$ Q = mL_\mathrm{f} = \qty{91700}{kg} \times \qty{334}{kJ/kg} = \qty{3.06e10}{J} = \qty{30.6}{GJ} . $$
The kettle gives \qty{2000}{J} each second, so it needs $\qty{3.06e10}{J}/\qty{2000}{W} = \qty{1.53e7}{s}$. That is 177 days, almost half a year.

*Check.* One centimetre of ice over one square metre gives $917 \times 0.01 \times 334 = \qty{3.06}{MJ}$, as in the opening of the chapter. The pond has $1000 \times 10 = 10\,000$ such pieces, and $10\,000 \times \qty{3.06}{MJ} = \qty{30.6}{GJ}$.
:::

All that heat must leave upward, through the ice that has already formed. Ice lets heat through slowly, so each new centimetre comes slower than the last. Chapter 5 works out this rate.

## Cooling by sweat

When the air is as warm as the skin, the body cannot lose heat to it by contact. It can still lose heat by evaporation, since each kilogram of sweat that evaporates takes the latent heat with it. Suppose a worker in the sun must shed \qty{800}{W}. At \qty{34}{°C}, the temperature of the skin, sweat takes \qty{2420}{kJ/kg} to evaporate [@lemmon2026]. The body then needs
$$ \frac{\qty{800}{W}}{\qty{2.42e6}{J/kg}} = \qty{3.3e-4}{kg/s} = \qty{1.2}{kg/h} $$
of sweat. That is why such work needs more than a litre of water each hour. Only the sweat that evaporates cools the body. In humid air much of it drips off unused, and the body overheats sooner.

::: check chk:cal-latent-heat
1. How much heat melts \qty{0.50}{kg} of ice at \qty{0}{°C}?
2. A kettle of \qty{2.0}{kW} fails to switch off and boils for \qty{3.0}{min} more. How much water boils away?
3. A cook turns up the gas under a pan of boiling water. What happens to the temperature of the water, and what changes?
4. Find the final temperature when \qty{20}{g} of ice at \qty{0}{°C} melts in \qty{0.30}{kg} of tea at \qty{80}{°C}. Take $c$ of water for the tea.
5. Why is $L_\mathrm{v}$ of water so much larger than $L_\mathrm{f}$? Give two reasons.
:::

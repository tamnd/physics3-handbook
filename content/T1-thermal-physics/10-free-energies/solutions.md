---
title: Solutions
---

## Check yourself

::: answer chk:fre-ready
1. $Q = RT\ln 2 = 8.314 \times 298 \times 0.693 = \qty{1.72}{kJ}$. $\Delta U = 0$, and $\Delta S = R\ln 2 = \qty{5.76}{J/K}$.
2. $T_0\,S_\mathrm{made} = 300 \times 2.0 = \qty{600}{J}$.
3. $p\,\Delta V = 100 \times 0.50 = \qty{50}{J}$.
4. $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$ and $H = U + pV$.
5. $\partial f/\partial x = 2xy$ and $\partial f/\partial y = x^2$.
:::

::: answer chk:fre-available-work
1. $W_\mathrm{max} = nRT\ln 3 = 2 \times 8.314 \times 300 \times 1.0986 = \qty{5.48}{kJ}$. The room pays all of it, since the energy of the gas does not change.
2. $T_0\,\Delta S - \Delta U = -300 + 500 = \qty{200}{J}$.
3. The air takes $100 \times 1.0 = \qty{100}{J}$, so \qty{100}{J} are useful.
4. Zero. It has the temperature and the pressure of the room and lies as low as it can. However large its energy is, none of it can become work.
5. The water gives its heat to a colder body, and that body gains more entropy than the water loses. The law speaks of all bodies together.
:::

::: answer chk:fre-helmholtz
1. $\Delta S = 600/300 = \qty{2.0}{J/K}$ and $\Delta F = 0 - 300 \times 2.0 = \qty{-600}{J}$.
2. It is possible, since \qty{25}{J} is less than \qty{40}{J}. It is not reversible: \qty{15}{J} of work is lost.
3. $p = -\partial F/\partial V = CT/V$. With $C = nR$ this is the ideal gas.
4. It goes to the room as heat. The block bounces, the gas and the piston rub, and the bouncing dies away. The entropy of the block, the gas and the room together grows.
5. It falls. At a fixed volume the slope of $F$ against $T$ is $-S$, and the entropy of the gas is positive.
:::

::: answer chk:fre-gibbs
1. $\Delta G = -50 - 298 \times (-0.100) = \qty{-20.2}{kJ}$, so it runs by itself. $\Delta G$ changes its sign at $50/0.100 = \qty{500}{K}$. Above that it does not run.
2. (a) $F$, since the temperature and the volume are fixed. (b) $G$, since the temperature and the pressure are fixed. (c) $U$, since no heat flows.
3. $H$ stands between $S$ and $p$. Both diagonals run along the arrows, so $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$.
4. The volume of the water, by @eq:fre-dg: \qty{1.0}{L} for a kilogram, or \qty{100}{J} for each bar.
5. The steam. Above \qty{100}{°C} water boils away by itself, and what happens by itself lowers $G$.
:::

## Exercises

::: answer exr:fre-bath
(a) \qty{12.6}{MJ}. (b) \qty{0.41}{MJ}. (c) About \qty{3}{\%}.
:::

::: solution exr:fre-bath
(a) $150 \times 4186 \times 20 = \qty{12.6}{MJ}$, which is \qty{3.5}{kW.h} on the meter.

(b) One kilogram has \qty{2.73}{kJ}, so the bath has $150 \times 2.73 = \qty{410}{kJ}$.

(c) $0.410/12.6 = 0.033$, so about \qty{3}{\%}. The heater turned \qty{12.6}{MJ} of work into heat at \qty{40}{°C}, and \qty{97}{\%} of the work was lost, though not one joule of energy was.
:::

::: answer exr:fre-which-work
(a) Yes. (b) No. (c) Yes. (d) Yes, a little. (e) Yes.
:::

::: solution exr:fre-which-work
(a) Yes. The ice is colder than the room, so an engine can run between the room and the ice.

(b) No. It has the temperature and the pressure of the room.

(c) Yes. The air of the room can push a piston into the empty space.

(d) Yes, a little. The rubber squeezes the air, so its pressure is above that of the room. Let it out through a small turbine.

(e) Yes. Let it down on a string that turns a wheel. Its temperature plays no part here. The energy of its height is work that waits.
:::

::: answer exr:fre-scuba
(a) \qty{1.03}{MJ}, or \qty{1.3}{km}. (b) About 94. (c) More than half is gone: \qty{434}{kJ} are left.
:::

::: solution exr:fre-scuba
(a) A guess of a few tens of metres is common. By @ex:fre-three-boxes, with $pV = \qty{240}{kJ}$,
$$ W_\mathrm{av} = 240 \times 5.298 - 199 \times 1.2 = 1271.6 - 238.8 = \qty{1033}{kJ} . $$
The weight of the diver is $80 \times 9.81 = \qty{785}{N}$, so the height is $1033/0.785 = \qty{1.3}{km}$.

(b) $1033/11 = 94$ cells.

(c) At \qty{100}{bar} $pV = \qty{120}{kJ}$, and $W_\mathrm{av} = 120 \times 4.605 - 118.8 = \qty{434}{kJ}$. That is \qty{42}{\%} of the first value. Half of the molecules are gone, and each one that is left has more room than before, so it can give less.
:::

::: hint exr:fre-lukewarm
(a) Use $\ln(1 + u) \approx u - u^2/2$ for a small $u$. (d) Divide the result of (a) by $C\,\Delta T$.
:::

::: answer exr:fre-lukewarm
(b) \qty{2.86}{kJ}, \qty{5}{\%} too large. (d) $\Delta T/(2T_0)$, half of the efficiency of the Carnot engine for a small $\Delta T$.
:::

::: solution exr:fre-lukewarm
(a) With $u = \Delta T/T_0$ the bracket is $\Delta T - T_0(u - u^2/2) = \Delta T - \Delta T + (\Delta T)^2/(2T_0)$. Multiply by $C$.

(b) $4186 \times 20^2/(2 \times 293.15) = \qty{2.86}{kJ}$. The exact value is \qty{2.73}{kJ}, so the formula is \qty{5}{\%} too large here.

(c) $\Delta T$ appears as a square, so its sign does not matter. For a cold body the room is the hot side of the engine.

(d) The share is $\Delta T/(2T_0) = 0.034$ for the water at \qty{40}{°C}. A Carnot engine that takes heat at a fixed $T$ has the efficiency $\Delta T/T$, which is 0.064. The water cools while the engine runs. The efficiency falls from this value to zero on the way, and the mean is about one half.
:::

::: answer exr:fre-two-moles
(a) $\Delta U = 0$, $\Delta S = \qty{18.3}{J/K}$, $\Delta F = \qty{-5.48}{kJ}$. (b) \qty{5.48}{kJ}. (c) \qty{4.9}{J/K}.
:::

::: solution exr:fre-two-moles
(a) $\Delta U = 0$ at a fixed temperature. $\Delta S = 2 \times 8.314 \times \ln 3 = \qty{18.27}{J/K}$, so $\Delta F = -300 \times 18.27 = \qty{-5.48}{kJ}$.

(b) At most $-\Delta F = \qty{5.48}{kJ}$.

(c) The work lost is $5.48 - 4.0 = \qty{1.48}{kJ}$, so $S_\mathrm{made} = 1480/300 = \qty{4.9}{J/K}$.
:::

::: answer exr:fre-wall
(b) $x = 1/3$, where the pressures are the same. (c) \qty{421}{J}.
:::

::: solution exr:fre-wall
(a) The energy of an ideal gas at a fixed $T$ is fixed. The entropies are $R\ln x$ and $2R\ln(1 - x)$, plus terms that do not contain $x$. So $F = -T(S_1 + S_2)$ has the form given.

(b) $\mathrm{d}F/\mathrm{d}x = -RT\left[1/x - 2/(1 - x)\right]$ is zero when $1 - x = 2x$, so $x = 1/3$. One mole then has a third of the volume and two moles have two thirds. Both have the same volume for each mole, and so the same pressure.

(c) In the middle the bracket is $3\ln\tfrac12 = -2.0794$. At $x = 1/3$ it is $\ln\tfrac13 + 2\ln\tfrac23 = -1.0986 - 0.8109 = -1.9095$. So $F$ falls by $8.314 \times 298.15 \times 0.1699 = \qty{421}{J}$. A rod on the wall could have taken this out as work. The wall that slides and bangs loses all of it to the room.
:::

::: answer exr:fre-light
(a) $S = \tfrac43 aT^3V$ and $p = \tfrac13 aT^4$. (b) $U = aT^4V$. (d) $U$ doubles and $p$ stays the same.
:::

::: solution exr:fre-light
(a) $S = -\partial F/\partial T = \tfrac43 aT^3V$, and $p = -\partial F/\partial V = \tfrac13 aT^4$.

(b) $U = F + TS = -\tfrac13 aT^4V + \tfrac43 aT^4V = aT^4V$.

(c) $U/(3V) = \tfrac13 aT^4 = p$.

(d) The new volume fills with light from the walls, so $U$ doubles, and the pressure depends only on $T$. An ideal gas keeps its $U$, and its pressure falls to one half. The light can do so because the walls make as much new light as there is room for. The molecules of a gas have a fixed number.
:::

::: answer exr:fre-potential
(a) $H$. (b) $G$. (c) $U$. (d) $F$.
:::

::: solution exr:fre-potential
(a) $H$. The gas burns at the pressure of the air and does no useful work, so the heat that it gives is $-\Delta H$.

(b) $G$. The cell works at the temperature of the room and the pressure of the air, and its useful work is electrical.

(c) $U$. No heat flows, so all the work comes from the energy of the gas.

(d) $F$. The temperature is that of the bath. The volume is fixed, so no work goes to the air, and all of $-\Delta F$ could be had.
:::

::: answer exr:fre-diamond
(a) \qty{+2.9}{kJ}: graphite is stable. (c) \qty{1.5}{GPa}. (d) About \qty{50}{km}.
:::

::: solution exr:fre-diamond
(a) $\Delta S = 2.38 - 5.74 = \qty{-3.36}{J/K}$, so $\Delta G = 1.9 + 298.15 \times 0.00336 = \qty{2.9}{kJ}$. It is positive, so graphite is stable at \qty{1}{bar}, and a diamond could lower its $G$ by turning into graphite.

(b) The sign of $\Delta G$ says which way the change goes, and not how fast. The atoms of a diamond are bound firmly. At room temperature nothing happens, even in a time as long as the age of the Earth.

(c) At a fixed temperature $\mathrm{d}(\Delta G) = \Delta V\,\mathrm{d}p$, with $\Delta V = 3.417 - 5.298 = \qty{-1.881}{cm^3}$. So $\Delta G$ is zero when the pressure has grown by
$$ \Delta p = \frac{\qty{2902}{J}}{\qty{1.881e-6}{m^3}} = \qty{1.54}{GPa} , $$
about fifteen thousand times the pressure of the air. Diamond packs the atoms closer, so pressure favours it.

(d) $1.54/0.03 = \qty{51}{km}$. In hot rock the term $-T\,\Delta S$ is larger, so diamonds need more pressure. They come from more than \qty{150}{km} down.
:::

::: hint exr:fre-vapour
(b) At a fixed temperature $\mathrm{d}G = V\,\mathrm{d}p$, and $V = RT/p$. (c) Lower the pressure of the vapour until its $G$ has fallen by the $\Delta G$ of (a).
:::

::: answer exr:fre-vapour
(a) \qty{+8.55}{kJ}; no. (c) \qty{3.2}{kPa}. (d) \qty{370}{K}, or \qty{97}{°C}.
:::

::: solution exr:fre-vapour
(a) $\Delta G = 44.00 - 298.15 \times 0.1189 = \qty{8.55}{kJ}$. It is positive, so vapour at \qty{1}{bar} would turn into water.

(b) $G_2 - G_1 = \int_{p_1}^{p_2} V\,\mathrm{d}p = \int_{p_1}^{p_2} (RT/p)\,\mathrm{d}p = RT\ln(p_2/p_1)$.

(c) The Gibbs energy of the vapour must fall by \qty{8.55}{kJ}. So $\ln(p/p_1) = -8550/(8.314 \times 298.15) = -3.449$, and $p = 0.0318 \times 100 = \qty{3.2}{kPa}$. This is the pressure of the vapour over water at \qty{25}{°C}. The air of a room holds less, so the washing dries.

(d) $T = 44.00/0.1189 = \qty{370}{K} = \qty{97}{°C}$. Water boils at \qty{99.6}{°C} at \qty{1}{bar}. The difference is small, although $\Delta H$ and $\Delta S$ do change a little on the way.
:::

::: answer exr:fre-spring-transform
(a) The force of the pull. (b) $g = -m^2/(2k)$.
:::

::: solution exr:fre-spring-transform
(a) $m = \mathrm{d}f/\mathrm{d}x = kx$ is the force with which you pull.

(b) $x = m/k$, so $g = f - mx = m^2/(2k) - m^2/k = -m^2/(2k)$.

(c) $\mathrm{d}g/\mathrm{d}m = -m/k = -x$.

(d) The weight pulls with the force $m$ and hangs lower by $x$, so its energy is $-mx$. Together with the spring this is $f - mx = g$. The enthalpy has the same form: there the load presses, so the sign of its energy is plus.

(e) $x' = -m/k$, and $g - mx' = -m^2/(2k) + m^2/k = m^2/(2k)$. With $m = kx$ this is $\tfrac12 kx^2$, the energy that we started from.
:::

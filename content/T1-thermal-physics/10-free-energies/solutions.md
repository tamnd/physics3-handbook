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

::: answer chk:fre-cells
1. The charge is $2.0 \times 3600 = \qty{7200}{C}$, so the work is $7200 \times 1.2 = \qty{8.6}{kJ}$.
2. In a row it passes both cells, so two reactions push it, one after the other. Side by side it passes only one of the cells. The voltage counts the reactions on the way of one electron.
3. Everything that is counted doubles: $\Delta G = \qty{-474.2}{kJ}$ and $z = 4$. The voltage stays at \qty{1.23}{V}.
4. The slope of $\mathcal{E}$ is negative, so $\Delta S < 0$, and $T\,\Delta S$ is negative too. The cell gives heat to the room.
5. Zero. The reaction has come to rest, $G$ is at its lowest, and the voltage is zero.
:::

::: answer chk:fre-cell-lab
1. In a wire with a current a part of the voltage is lost. The two extra wires carry almost no current, so they hand over the voltage of the resistor itself. Along the leads of the holder you would measure the loss in them too.
2. The program takes each voltage as $5.00/4.75 = 1.053$ times the true one. The work goes with the square, so it comes out \qty{11}{\%} too large.
3. $1.426^2/10.1 \times 3600 = \qty{725}{J}$, or about \qty{0.72}{kJ}.
4. One cell gives \qty{11.2}{kJ}, that is \qty{0.0031}{kW.h}. So it takes about 320 cells, and they cost about 160 euros. That is about five hundred times the price from the wall.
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

::: answer exr:fre-cup
(a) About 8. (b) About 5. (c) About \qty{0.5}{MJ/kg}, a sixtieth of the value of butter.
:::

::: solution exr:fre-cup
(a) The water takes in $0.25 \times 4186 \times 80 = \qty{84}{kJ}$. That is $84/11 = 7.6$, so 8 cells, if no heat gets lost. In practice you need more, because the cup and the air get warm too.

(b) $15 \times 3600 = \qty{54}{kJ}$, or $54/11 = 4.9$, so about 5 cells.

(c) $11/0.023 = \qty{480}{kJ/kg}$, or about \qty{0.5}{MJ/kg}. Butter has sixty times as much. One reason is that butter takes its oxygen from the air, while the cell has to carry it along in the black powder.
:::

::: answer exr:fre-daniell
(a) \qty{-212.2}{kJ/mol}, \qty{1.10}{V}. (b) \qty{6.1}{kJ}. (c) It rises by \qty{1.1}{mV}.
:::

::: solution exr:fre-daniell
(a) $T\,\Delta S = 298.15 \times (-20.3) = \qty{-6.1}{kJ/mol}$, so $\Delta G = -218.3 + 6.1 = \qty{-212.2}{kJ/mol}$. The voltage is $212\,200/(2 \times 96\,485) = \qty{1.10}{V}$.

(b) The heat $-T\,\Delta S = \qty{6.1}{kJ}$ goes to the room for each mole of zinc. The other \qty{212.2}{kJ} go through the wire.

(c) The slope is $\Delta S/(zF_\mathrm{c}) = -20.3/192\,970 = \qty{-1.05e-4}{V/K}$. For a change of \qty{-10}{K} the voltage rises by \qty{1.1}{mV}, a thousandth of its value.
:::

::: answer exr:fre-recharge
(a) \qty{11.2}{kJ} in, \qty{8.3}{kJ} out. (b) \qty{2.9}{kJ} became heat.
:::

::: solution exr:fre-recharge
(a) In: $2.2 \times 3600 \times 1.42 = \qty{11.2}{kJ}$. Out: $1.9 \times 3600 \times 1.22 = \qty{8.3}{kJ}$. About three quarters come back.

(b) The missing \qty{2.9}{kJ} warmed the cell, most of it while it was charged. Some of the charge did not turn the reaction round but split water, which later formed again and gave off its heat.

(c) At the voltage at rest nothing moves in either direction. To push a current backwards, the charger must also pay for the work lost inside the cell.

(d) As many electrons leave the cell at one end as enter it at the other. The charger does work on them, and this work turns the substances back into what they were.
:::

::: answer exr:fre-button
(a) \qty{-320.4}{kJ/mol}, \qty{1.66}{V}. (b) \qty{0.79}{g}. (c) \qty{0.19}{g}; heavier. (d) About \qty{75}{\%}.
:::

::: solution exr:fre-button
(a) Oxygen is an element, so its enthalpy counts as zero, and $\Delta H = \qty{-350.5}{kJ/mol}$. The entropy changes by $43.2 - 41.63 - 205.15/2 = \qty{-101.0}{J/(mol.K)}$. So $\Delta G = -350.5 + 298.15 \times 0.1010 = \qty{-320.4}{kJ/mol}$, and $\mathcal{E} = 320\,400/(2 \times 96\,485) = \qty{1.66}{V}$.

(b) The charge is $0.650 \times 3600 = \qty{2340}{C}$. This belongs to $2340/(2 \times 96\,485) = \qty{0.01213}{mol}$ of zinc, or $0.01213 \times 65.38 = \qty{0.79}{g}$.

(c) Each mole of zinc needs half a mole of oxygen, \qty{16.0}{g}. So the cell breathes in $0.01213 \times 16.0 = \qty{0.19}{g}$ and gets heavier by as much. This is one battery that you can check for charge with a good scale.

(d) $1.25/1.66 = 0.75$.

(e) An alkaline cell is filled for the most part with black powder, which only carries the oxygen. The button cell gets its oxygen from outside and has nearly all of its room for zinc.
:::

::: answer exr:fre-weston
(a) \qty{1.01807}{V}, \qty{-50.1}{\micro V/K}. (b) \qty{-196.5}{kJ/mol}, \qty{-9.67}{J/(mol.K)}, \qty{-199.3}{kJ/mol}. (c) Five parts in ten million.
:::

::: solution exr:fre-weston
(a) At \qty{25}{°C} the step is \qty{5}{K}. The second term is $40.6 \times 5 = \qty{203}{\micro V}$ and the third is $0.95 \times 25 = \qty{24}{\micro V}$, so $\mathcal{E} = 1.01830 - 0.00023 = \qty{1.01807}{V}$. The slope is $-40.6 - 2 \times 0.95 \times 5 = \qty{-50.1}{\micro V/K}$.

(b) $\Delta G = -2 \times 96\,485 \times 1.01807 = \qty{-196.46}{kJ/mol}$. By @eq:fre-cell-slope $\Delta S = 2 \times 96\,485 \times (-50.1 \times 10^{-6}) = \qty{-9.67}{J/(mol.K)}$. Then $T\,\Delta S = \qty{-2.88}{kJ/mol}$, and $\Delta H = \Delta G + T\,\Delta S = -196.46 - 2.88 = \qty{-199.3}{kJ/mol}$.

(c) The voltage changes by $50.1 \times 0.01 = \qty{0.50}{\micro V}$ out of about \qty{1}{V}, which is five parts in ten million. This is why the baths were kept so steady.

(d) The voltage gives $\Delta G$, and its slope gives $\Delta S$. Together they give $\Delta H$. A voltmeter and a thermometer did the work of a calorimeter.
:::

::: answer exr:fre-inner
(b) 0.97 and \qty{0.21}{W}; 0.77 and \qty{1.3}{W}; 0.50 and \qty{1.9}{W}.
:::

::: solution exr:fre-inner
(a) The current is $I = \mathcal{E}/(R + r)$. For a charge $q$ the reaction gives $q\mathcal{E}$, and the load gets $qIR = q\mathcal{E}\,R/(R + r)$. The share is $R/(R + r)$.

(b) For \qty{10}{Ω} the share is $10/10.3 = 0.97$, the current is \qty{0.146}{A}, and the power is $0.146^2 \times 10 = \qty{0.21}{W}$. For \qty{1.0}{Ω} they are 0.77, \qty{1.15}{A} and \qty{1.3}{W}. For \qty{0.30}{Ω} they are 0.50, \qty{2.5}{A} and \qty{1.9}{W}.

(c) Half of the work would heat the cell itself. The torch would be bright for less than an hour, and too hot to hold. Good use of a cell needs a load with a much larger resistance than the cell.

(d) $R$ goes to zero, and so does the share. All of $-\Delta G$ becomes heat inside the cell, as in the closed pot.
:::

::: hint exr:fre-engine-limit
(b) Compare $T_0/T_\mathrm{h}$ with $T_0\,\Delta S/\Delta H$. (d) Ask at which temperatures the burnt gas gives off its heat while it cools, and when the steam turns into water.
:::

::: answer exr:fre-engine-limit
(b) From $T_\mathrm{h} = \Delta H/\Delta S$ on, \qty{1750}{K} for hydrogen. (c) Zero.
:::

::: solution exr:fre-engine-limit
(a) Divide $\Delta G = \Delta H - T_0\,\Delta S$ by $\Delta H$.

(b) The engine has the limit $1 - T_0/T_\mathrm{h}$. It is higher if $T_0/T_\mathrm{h} < T_0\,\Delta S/\Delta H$, that is, if $T_\mathrm{h} > \Delta H/\Delta S$. For hydrogen this is $285\,800/163.3 = \qty{1750}{K}$.

(c) At $T_\mathrm{h} = \Delta H/\Delta S$ the Gibbs energy $\Delta H - T_\mathrm{h}\,\Delta S$ is zero. With fixed $\Delta H$ and $\Delta S$ the reaction would have no drive left there, and above it water would fall apart. So no flame of this reaction could keep a body hotter than that.

(d) The flame is hotter than \qty{1750}{K}, since real water in a flame is steam, and for steam $\Delta S$ is much smaller. But then the heat does not all come out at \qty{2400}{K}. The burnt gas cools on its way through the engine, and most of its heat comes at lower temperatures. The last \qty{15}{\%} comes only when the steam turns into water, below \qty{100}{°C}. Count every part at its own temperature, and the sum stays below $-\Delta G$. No road from the same start to the same end can give more.
:::

::: hint exr:fre-pressure
(b) A mole of hydrogen at $p$ has $RT\ln(p/\qty{1}{bar})$ more Gibbs energy than at \qty{1}{bar}. So the reaction has more to give. (d) One mole of water takes half a mole of oxygen. (e) What is the reaction now, and how does the energy of an ideal gas change with the pressure?
:::

::: answer exr:fre-pressure
(a) It hardly changes. (c) \qty{59}{mV}. (d) \qty{10}{mV}. (e) Yes, \qty{59}{mV}; from the heat of the room.
:::

::: solution exr:fre-pressure
(a) It grows by \qty{5}{\%}. The logarithm turns a factor of a hundred into a small step.

(b) The start of the reaction has $RT\ln(p/\qty{1}{bar})$ more Gibbs energy for each mole, so $-\Delta G$ is larger by this amount. Divide by $zF_\mathrm{c} = 2F_\mathrm{c}$.

(c) $RT/(2F_\mathrm{c}) = 8.314 \times 298.15/192\,970 = \qty{12.85}{mV}$, and $\ln 100 = 4.605$. The product is \qty{59}{mV}, on top of \qty{1.23}{V}.

(d) The Gibbs energy of half a mole of oxygen at \qty{0.21}{bar} differs by $\tfrac12RT\ln 0.21$. This is negative, so the voltage falls by $\tfrac12 \times 12.85 \times 1.561 = \qty{10}{mV}$.

(e) Hydrogen goes from \qty{100}{bar} to \qty{1}{bar}, and $\Delta G = -RT\ln 100$. It leaves its electrons on one side and picks them up on the other, so the voltage is \qty{59}{mV}. The energy of an ideal gas does not depend on its pressure. All the work therefore comes from the room as heat, as in @ex:fre-gas-work. The cell is a cylinder with a piston, made of a film and two plates.
:::

---
title: Solutions
---

## Check yourself

::: answer chk:phs-ready
1. $Q = mL_\mathrm{v} = 0.20 \times 2256 = \qty{451}{kJ}$.
2. By @eq:ent-melting, $\Delta S = 451200/373.15 = \qty{1209}{J/K}$.
3. $G = H - TS$, and $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$.
4. If $\Delta G < 0$ the process can run by itself. If $\Delta G > 0$ the reverse runs. If $\Delta G = 0$ the two states are in balance.
5. At a fixed temperature $\mathrm{d}G = V\,\mathrm{d}p = RT\,\mathrm{d}p/p$. Adding up from $p_1$ to $p_2$ gives $RT\ln(p_2/p_1)$.
:::

::: answer chk:phs-phases
1. At \qty{50}{°C} the vapour pressure is \qty{12.35}{kPa}, so at \qty{1}{kPa} the vapour is stable. At \qty{-10}{°C} and \qty{10}{kPa} the point lies above the line of sublimation and left of the line of melting, so ice is stable.
2. The line between liquid and vapour starts at the triple point. Below \qty{611.657}{Pa} the map has only ice and vapour, and ice turns into vapour as it warms.
3. The triple point of carbon dioxide lies at \qty{0.518}{MPa}, above the pressure of the air, so at \qty{101.325}{kPa} the solid goes straight to gas. The triple point of water lies at \qty{611.657}{Pa}, below the pressure of the air, so ice melts.
4. The liquid expands as it warms, and the vapour above it grows denser. In a cylinder filled above the critical density of \qty{467.6}{kg/m^3}, the liquid fills the whole cylinder before \qty{31}{°C}. In any case, above \qty{30.98}{°C} no surface is left, and one fluid fills the cylinder at a pressure that the line no longer sets.
:::

::: answer chk:phs-equilibrium
1. Both are ice at the same temperature and pressure, so they have the same $\mu$, and nothing goes from one to the other.
2. The slope of $\mu$ against $T$ is $-S_\mathrm{m}$, and a mole of vapour has much more entropy than a mole of liquid.
3. Four phases in balance need three equalities of $\mu$, three equations in the two unknowns $T$ and $p$. In general they have no common solution.
4. At 100 percent. The vapour then has the pressure $p_\mathrm{s}$, so $RT\ln(p/p_\mathrm{s}) = 0$ and the two potentials are equal.
:::

::: answer chk:phs-clapeyron
1. Melting takes in heat, so $L > 0$, while the volume shrinks, so $\Delta v < 0$. The slope $L/(T\,\Delta v)$ is negative.
2. $\mathrm{d}p/\mathrm{d}T = 2453500/(293.15 \times 57.76) = \qty{144.9}{Pa/K}$.
3. Near the critical point the vapour is nearly as dense as the liquid. Its volume is far from $RT/(Mp)$, and the volume of the liquid is no longer small next to it.
4. The boiling point falls by $3000/3619.4 = \qty{0.83}{K}$, to about \qty{99.2}{°C}.
:::

## Exercises

::: answer exr:phs-read-water
(a) Vapour, vapour and liquid. (b) At \qty{103.2}{Pa}; it does not melt. (c) Above $T_\mathrm{c}$ the liquid and the vapour cannot be told apart.
:::

::: solution exr:phs-read-water
(a) At \qty{0}{°C} the ice and the vapour balance near \qty{611}{Pa}, so at \qty{100}{Pa} the vapour is stable. At \qty{25}{°C} the vapour pressure is \qty{3.17}{kPa}. Below it, at \qty{1}{kPa}, the vapour is stable, and above it, at \qty{10}{kPa}, the liquid.

(b) The point moves straight down on the map at \qty{-20}{°C}. It meets the line of sublimation at \qty{103.2}{Pa}, and below that pressure the ice turns into vapour. The line of melting lies at \qty{0}{°C} and above, far to the right, so the ice never melts on the way.

(c) The line between liquid and vapour ends at the critical point. Above $T_\mathrm{c}$ there is no line to cross: squeezing makes the fluid denser and denser, but no surface ever forms between two phases.
:::

::: answer exr:phs-freeze-dry
(a) Below \qty{38.0}{Pa}. (b) Above the triple point the ice would melt before it boiled. (c) The ice leaves from where it sits, so the cells keep their shape.
:::

::: solution exr:phs-freeze-dry
(a) The ice gives way to vapour only where the vapour has the lower $\mu$, below the line of sublimation. At \qty{-30}{°C} that means below \qty{38.0}{Pa}. In practice the chamber is kept well below it, and a cold coil catches the vapour.

(b) Below the triple point pressure, \qty{611.657}{Pa}, the map has no liquid at all, and warming takes the ice straight to vapour. Above it, a warming ice would first meet the line of melting.

(c) The water leaves the frozen food as vapour from the place where each crystal sits. No liquid flows through the food, so its cells do not collapse and the substances that give the taste are not carried away or heated.
:::

::: answer exr:phs-co2-cylinder
(a) \qty{0.699}{L}. (b) The liquid would need \qty{1.0005}{L}. (c) One fluid, above the critical point; the limit keeps its pressure within what the cylinder is built for.
:::

::: solution exr:phs-co2-cylinder
(a) With $V_\mathrm{l}$ the volume of the liquid, $774.98\,V_\mathrm{l} + 193.03\,(\qty{1.00e-3}{m^3} - V_\mathrm{l}) = \qty{0.600}{kg}$. So $V_\mathrm{l} = (0.600 - 0.19303)/581.95 = \qty{6.993e-4}{m^3}$, or \qty{0.699}{L}.

(b) At \qty{303}{K} the same balance gives $V_\mathrm{l} = (0.600 - 0.339)/260.86 = \qty{1.0005e-3}{m^3}$, more than the cylinder. The mean density, \qty{600}{kg/m^3}, exceeds that of the liquid on the line, \qty{599.86}{kg/m^3}. So the warming liquid has pushed the vapour out of existence and fills the cylinder.

(c) Above \qty{304.13}{K} there is no line, and the cylinder holds one fluid at the mean density. Its pressure no longer follows from the temperature; it depends on the temperature and the density, and it rises by $(\partial p/\partial T)_V$ for each kelvin, as for the water of @ex:mxr-vessel. The more is packed into each litre, the higher that pressure climbs in a hot car. A limit near \qty{0.7}{kg} for each litre keeps it below the pressure for which the cylinder is tested.
:::

::: answer exr:phs-steam-g
(a) \qty{-250.41}{kJ/kg} and \qty{-250.45}{kJ/kg}. (b) \qty{1939.73}{kJ/kg} and \qty{1939.77}{kJ/kg}.
:::

::: solution exr:phs-steam-g
(a) For the liquid, $852.27 - 473.15 \times 2.3305 = \qty{-250.41}{kJ/kg}$. For the vapour, $2792.0 - 473.15 \times 6.4302 = \qty{-250.45}{kJ/kg}$. They agree within the rounding of the table, as @eq:phs-equal-g requires.

(b) $h_\mathrm{v} - h_\mathrm{l} = 2792.0 - 852.27 = \qty{1939.73}{kJ/kg}$, and $T(s_\mathrm{v} - s_\mathrm{l}) = 473.15 \times 4.0997 = \qty{1939.77}{kJ/kg}$. Equal values of $h - Ts$ mean that $\Delta h = T\,\Delta s$: the latent heat is $T$ times the jump of the entropy.
:::

::: answer exr:phs-phase-rule
(a) $\mu_\mathrm{Ih} = \mu_\mathrm{III} = \mu_\mathrm{l}$, two equations in $T$ and $p$. (b) $F = 2$. (c) At a fixed pressure one variable is left free, the concentration, and the temperature follows it.
:::

::: solution exr:phs-phase-rule
(a) Balance needs $\mu_\mathrm{Ih}(T, p) = \mu_\mathrm{III}(T, p)$ and $\mu_\mathrm{III}(T, p) = \mu_\mathrm{l}(T, p)$. Each is a line on the map, and two lines meet at a point. Neither the temperature nor the pressure can change without one phase disappearing.

(b) $C = 2$ for water and salt, and $P = 2$ for the ice and the brine. So $F = 2 - 2 + 2 = 2$: the temperature, the pressure and the concentration of the brine are tied by one relation and two of them are free.

(c) The pressure of the air fixes one of the two, and the concentration is left free. Each concentration has its own freezing point, as B1 found with @eq:bol-freezing, from \qty{0}{°C} for fresh water down to the eutectic near \qty{-21}{°C}. With pure water $C = 1$, so $F = 1$, and at a fixed pressure nothing is free.
:::

::: answer exr:phs-dew
(a) \qty{-553}{J/mol}. (b) \qty{+950}{J/mol}. (c) Dew.
:::

::: solution exr:phs-dew
(a) By @eq:phs-mu-gas, $\mu_\mathrm{v} - \mu_\mathrm{l} = RT\ln 0.8 = 8.314 \times 298.15 \times (-0.22314) = \qty{-553}{J/mol}$. The puddle dries, more slowly than at 50 percent.

(b) The vapour of the room has the pressure $0.8 \times 3169.9 = \qty{2535.9}{Pa}$. At the glass it is cooled to \qty{288.15}{K}, where the liquid balances vapour at \qty{1705.8}{Pa}. So $\mu_\mathrm{v} - \mu_\mathrm{l} = 8.314 \times 288.15 \times \ln(2535.9/1705.8) = \qty{950}{J/mol}$.

(c) The vapour has the higher $\mu$, so it condenses as drops of dew on the glass. Any surface colder than the temperature where $p_\mathrm{s} = \qty{2535.9}{Pa}$, about \qty{21.3}{°C}, gets wet. That temperature is the dew point of the room.
:::

::: answer exr:phs-cooker
(a) \qty{197.5}{kPa}. (b) \qty{-0.59}{\%}. (c) By about \qty{96}{kPa}, close to one atmosphere.
:::

::: solution exr:phs-cooker
(a) With $M/R = \qty{2.16674e-3}{kg.K/J}$, the exponent of @eq:bol-cc is $-2256400 \times 2.16674 \times 10^{-3} \times (1/393.15 - 1/373.124) = 0.66745$. So $p = 101.325 \times e^{0.66745} = \qty{197.5}{kPa}$.

(b) $(197.5 - 198.67)/198.67 = \qty{-0.59}{\%}$. Near the start, the latent heat that falls and the steam that is not ideal pull in opposite ways, and their errors nearly cancel.

(c) $197.5 - 101.3 = \qty{96}{kPa}$. The weight on the valve of a cooker is sized to hold about one atmosphere above the air, as in @sec:bol-pressure-cooker.
:::

::: answer exr:phs-mountain-estimate
(a) About \qty{95.3}{°C}. (b) Too high, by about \qty{0.4}{K}.
:::

::: solution exr:phs-mountain-estimate
(a) The pressure is lower by $101.325 - 84.56 = \qty{16.77}{kPa}$. At \qty{3.62}{kPa} for each kelvin, that is $16.77/3.62 = \qty{4.63}{K}$, so the boiling point is about $99.97 - 4.63 = \qty{95.34}{°C}$.

(b) The estimate is about \qty{0.4}{K} too high. The curve of the vapour pressure grows flatter as the temperature falls, so each kilopascal below \qty{100}{°C} costs more than $1/3.62$ of a kelvin.
:::

::: answer exr:phs-sublimation-slope
(a) \qty{2834.3}{kJ/kg}. (b) \qty{50.3}{Pa/K} and \qty{44.4}{Pa/K}. (c) The curve of sublimation, by a factor 1.133.
:::

::: solution exr:phs-sublimation-slope
(a) At the triple point a kilogram of ice can become vapour in one step, or melt and then boil. The two roads start and end in the same states, and the enthalpy is a function of state, so the heats are equal: $L_\mathrm{s} = 333.43 + 2500.9 = \qty{2834.3}{kJ/kg}$.

(b) In the ideal form, $\mathrm{d}p/\mathrm{d}T = LMp/(RT^2)$. With $p = \qty{611.657}{Pa}$ and $T = \qty{273.16}{K}$, the factor $Mp/(RT^2)$ is $0.018015 \times 611.657/(8.314 \times 273.16^2) = \qty{1.7761e-5}{Pa.kg/(J.K)}$. Multiplied by the two latent heats, the slopes are \qty{50.3}{Pa/K} for sublimation and \qty{44.4}{Pa/K} for the vapour.

(c) The curve of sublimation is steeper by $2834.3/2500.9 = 1.133$. So at T the line of the vapour leaves the line of sublimation at a small angle. On the scale of powers of ten of @fig:phs-water-diagram the two look almost like one curve with a kink at T. The IAPWS equations give \qty{50.37}{Pa/K} and \qty{44.44}{Pa/K}, the same factor.
:::

::: answer exr:phs-co2-latent
(a) \qty{374}{kJ/kg}. (b) \qty{215.7}{kJ/kg}, against \qty{215.48}{kJ/kg} in the data. (c) At \qty{4}{MPa} the vapour is far from ideal.
:::

::: solution exr:phs-co2-latent
(a) $R/M = 8.314/0.0440098 = \qty{188.92}{J/(kg.K)}$, $\ln(4.4855/3.4713) = 0.25637$ and $1/273 - 1/283 = \qty{1.29437e-4}{K^{-1}}$. So $L = 188.92 \times 0.25637/(1.29437 \times 10^{-4}) = \qty{3.742e5}{J/kg}$, or \qty{374}{kJ/kg}.

(b) $\Delta v = 1/114.07 - 1/897.02 = 0.0087666 - 0.0011148 = \qty{0.0076518}{m^3/kg}$. The slope is $(4485500 - 3471300)/10 = \qty{101420}{Pa/K}$. So $L = 278 \times 0.0076518 \times 101420 = \qty{2.157e5}{J/kg}$, 0.1 percent above the data.

(c) An ideal vapour at \qty{3.9542}{MPa} and \qty{278}{K} would fill $188.92 \times 278/3954200 = \qty{0.013282}{m^3/kg}$, but the true $\Delta v$ is only 58 percent of that. The vapour at this pressure is dense, and the liquid takes an eighth of its volume. Water at \qty{85}{°C} sits at \qty{58}{kPa}, where its steam is close to ideal.
:::

::: hint exr:phs-kirchhoff
For (a), write $\mathrm{d}h = T\,\mathrm{d}s + v\,\mathrm{d}p$ and $\mathrm{d}s = (c_p/T)\,\mathrm{d}T + (\partial s/\partial p)_T\,\mathrm{d}p$, then use @eq:mxr-ds-dp for a kilogram. For (b), take the difference of (a) for the two phases, both moving along the line with $\mathrm{d}p = (\mathrm{d}p/\mathrm{d}T)\,\mathrm{d}T$. For (c), an ideal gas has $v = RT/(Mp)$, so $T(\partial v/\partial T)_p = v$.
:::

::: answer exr:phs-kirchhoff
(d) $\mathrm{d}L/\mathrm{d}T \approx 2.0800 - 4.2157 = \qty{-2.14}{kJ/(kg.K)}$, against \qty{-2.65}{kJ/(kg.K)} along the line. The bracket is not zero for real steam: it grows more than an ideal gas when warmed at a fixed pressure, and that makes up the difference.
:::

---
title: The Rankine cycle
---

The working fluid of a steam plant is water. It goes round a closed loop, millions of times over the life of the plant. In one part of the loop it is a liquid, in another a hot gas. This section follows one kilogram of water round that loop and finds the work at each step from tables of the properties of water. The result shows where the steam plant falls short of the Carnot limit, and what engineers do about it.

## Four machines in a loop

::: figure fig:pwp-rankine-loop {fig=b2-04-rankine-loop width=0.85}
The simple Rankine cycle. The pump raises water from the pressure of the condenser to that of the boiler. The boiler warms, boils and superheats it. The turbine lets the steam expand back to the pressure of the condenser and drives the generator. The condenser turns the steam back into water. The numbers 1 to 4 mark the states between the machines.
:::

@fig:pwp-rankine-loop shows the four machines. Each one works in steady flow. Water enters and leaves at the same rate, and nothing piles up inside. T1 found the first law for such a device (T1, @der:frg-steady-flow). Per kilogram of fluid,
$$ q + w = h_\mathrm{out} - h_\mathrm{in} , $$
where $q$ is the heat put in, $w$ the work done on the fluid and $h$ the specific enthalpy. The changes of kinetic and potential energy are small, and we leave them out.

Apply it to each machine in turn, with the states of @fig:pwp-rankine-loop. The pump and the turbine exchange no heat. The boiler and the condenser have no moving parts, so they do no work. Then

- the pump takes in the work $w_\mathrm{p} = h_2 - h_1$;
- the boiler takes in the heat $q_\mathrm{in} = h_3 - h_2$;
- the turbine gives out the work $w_\mathrm{t} = h_3 - h_4$;
- the condenser gives out the heat $q_\mathrm{out} = h_4 - h_1$.

::: definition def:pwp-rankine-cycle (Rankine cycle)
The **Rankine cycle** is the cycle of a steam plant. A pump raises liquid water to a high pressure. A boiler turns it into steam at that pressure. The steam expands through a turbine to a low pressure, and a condenser turns it back into liquid. Its efficiency is
$$ \eta = \frac{w_\mathrm{t} - w_\mathrm{p}}{q_\mathrm{in}} = \frac{(h_3 - h_4) - (h_2 - h_1)}{h_3 - h_2} . $$ {#eq:pwp-rankine}
:::

In the ideal cycle the pump and the turbine are reversible and lose no heat. Their entropy does not change, so $s_2 = s_1$ and $s_4 = s_3$. The boiler and the condenser work at constant pressure.

## The work of the pump

The pump handles a liquid, and that makes its work small. T1 wrote the enthalpy in terms of entropy and pressure, $\mathrm{d}h = T\,\mathrm{d}s + v\,\mathrm{d}p$ per kilogram (T1, @der:mxr-maxwell).

::: derivation der:pwp-pump (The work of an ideal pump)
In an ideal pump $\mathrm{d}s = 0$, so $\mathrm{d}h = v\,\mathrm{d}p$. Liquid water hardly changes its volume under pressure, so $v$ stays almost constant. Then
$$ w_\mathrm{p} = h_2 - h_1 = v\,(p_2 - p_1) . $$ {#eq:pwp-pump}
:::

Take water at $\qty{10}{kPa}$, where $v = \qty{0.00101}{m^3/kg}$. A pump to $\qty{10}{MPa}$ needs $\qty{0.00101}{m^3/kg} \times \qty{9990}{kPa} = \qty{10.1}{kJ/kg}$. Steam takes up far more room than its liquid, so the same rise of pressure in steam would need far more work. This is the trick of the Rankine cycle. The water is squeezed while it is a liquid, and expanded while it is a gas.

## The cycle on a temperature-entropy diagram

::: figure fig:pwp-ts {fig=b2-04-ts width=0.85 interactive=pwp-rankine}
The ideal Rankine cycle of @ex:pwp-rankine on a temperature-entropy diagram, from the steam tables [@lemmon2026]. The dome bounds the states where liquid and vapour live together; its top is the critical point. The cycle runs 1 to 2 up the pump, a step too small to see. It runs 2 to 3 along the line of $\qty{10}{MPa}$ through the boiler, 3 to 4 down the turbine and 4 to 1 across the condenser. The whole area under 2 to 3, light and dark, is the heat in. The dark area under 4 to 1 is the heat out, and the light area inside the cycle is the net work. The dashed rectangle is a Carnot cycle between the same highest and lowest temperatures. In the moving figure the reader sets the pressure of the boiler, the temperature of the steam and the temperature of the condenser.
:::

T1 drew the Carnot cycle as a rectangle on a temperature-entropy diagram (T1, @fig:ent-ts-carnot). The area under a reversible path is the heat taken in, since $q = \int T\,\mathrm{d}s$. @fig:pwp-ts draws the Rankine cycle in the same way, with the dome of water behind it.

The pump moves the state up by a tiny step at constant entropy. In the boiler the water first warms as a liquid, from state 2 up to the left edge of the dome. Then it boils at a constant temperature, across the dome to its right edge. Last, the steam warms above its boiling point. That is superheat. The turbine takes the state straight down to the pressure of the condenser. At state 4 it is inside the dome, a mix of vapour and droplets. The condenser takes it across the dome at constant temperature back to state 1.

| State | Place | $p$ | $T$ | $h$ (kJ/kg) | $s$ (kJ/(kg K)) |
| --- | --- | --- | --- | --- | --- |
| 1 | leaves the condenser, liquid | $\qty{10}{kPa}$ | $\qty{45.81}{°C}$ | 191.81 | 0.6492 |
| 2 | leaves the pump, liquid | $\qty{10}{MPa}$ | $\qty{46.14}{°C}$ | 201.90 | 0.6492 |
| 3 | leaves the boiler, steam | $\qty{10}{MPa}$ | $\qty{500}{°C}$ | 3375.13 | 6.5995 |
| 4 | leaves the turbine, wet | $\qty{10}{kPa}$ | $\qty{45.81}{°C}$ | 2089.68 | 6.5995 |
| | boiling at $\qty{10}{kPa}$, liquid and vapour | | | 191.81, 2583.86 | 0.6492, 8.1488 |
| | boiling at $\qty{10}{MPa}$, liquid and vapour | | $\qty{311.00}{°C}$ | 1408.06, 2725.49 | 3.3606, 5.6160 |

: The states of the ideal Rankine cycle between $\qty{10}{MPa}$ and $\qty{10}{kPa}$, with steam at $\qty{500}{°C}$, from the NIST tables of water [@lemmon2026]. The tables follow the formulation of IAPWS of 1995 [@wagner2002]. The enthalpy of state 2 comes from @eq:pwp-pump, and that of state 4 from @eq:pwp-mix-state below. {#tbl:pwp-states}

::: example ex:pwp-rankine (A simple steam cycle)
An ideal Rankine cycle runs between $\qty{10}{MPa}$ and $\qty{10}{kPa}$, with steam at $\qty{500}{°C}$. Find its efficiency from @tbl:pwp-states.

*Estimate.* The Carnot limit between $\qty{773}{K}$ and $\qty{319}{K}$ is about 0.59. The cycle takes in much of its heat well below $\qty{500}{°C}$, so expect much less, perhaps 0.4.

*Solution.* State 1 is liquid at its boiling point, so $h_1 = \qty{191.81}{kJ/kg}$ and $v_1 = \qty{0.00101027}{m^3/kg}$. By @eq:pwp-pump the pump needs $w_\mathrm{p} = 0.00101027 \times 9990 = \qty{10.09}{kJ/kg}$, so $h_2 = \qty{201.90}{kJ/kg}$. State 3 is read from the table, $h_3 = \qty{3375.13}{kJ/kg}$ and $s_3 = \qty{6.5995}{kJ/(kg K)}$. State 4 has the same entropy and lies inside the dome. By T1, @eq:frg-mix, the share of vapour is
$$ x_4 = \frac{s_4 - s_\mathrm{l}}{s_\mathrm{v} - s_\mathrm{l}} = \frac{6.5995 - 0.6492}{8.1488 - 0.6492} = 0.7934 , $$
and its enthalpy is
$$ h_4 = h_\mathrm{l} + x_4\,(h_\mathrm{v} - h_\mathrm{l}) = 191.81 + 0.7934 \times 2392.05 = \qty{2089.7}{kJ/kg} . $$ {#eq:pwp-mix-state}
The turbine gives $w_\mathrm{t} = 3375.13 - 2089.68 = \qty{1285.45}{kJ/kg}$, and the boiler takes in $q_\mathrm{in} = 3375.13 - 201.90 = \qty{3173.23}{kJ/kg}$. By @eq:pwp-rankine,
$$ \eta = \frac{1285.45 - 10.09}{3173.23} = 0.402 . $$

*Check.* The tables give the liquid at $\qty{10}{MPa}$ with the entropy of state 1 at $\qty{46.14}{°C}$, with $h_2 - h_1 = \qty{10.07}{kJ/kg}$. The simple formula is off by 0.2 percent. The pump takes less than 1 percent of the work of the turbine.
:::

The ideal cycle reaches 0.402, only 68 percent of the Carnot limit of 0.587 between its highest and lowest temperatures. Nothing in it is lost to friction. So why is it so far below?

## The mean temperature of the heat

The answer is in the shape of @fig:pwp-ts. A Carnot cycle takes in all its heat at its highest temperature. The Rankine cycle takes in its heat along the curve from 2 to 3. Much of that curve is far below $\qty{500}{°C}$.

Define the mean temperature of the heat input $\bar T_\mathrm{h}$ by $q_\mathrm{in} = \bar T_\mathrm{h}\,(s_3 - s_2)$. It is the height of a rectangle with the same area as the area under the curve from 2 to 3. The condenser gives out its heat at the single temperature $T_\mathrm{c}$, so $q_\mathrm{out} = T_\mathrm{c}\,(s_4 - s_1)$. In the ideal cycle $s_4 - s_1 = s_3 - s_2$. Then by T1, @eq:eng-efficiency,
$$ \eta = 1 - \frac{q_\mathrm{out}}{q_\mathrm{in}} = 1 - \frac{T_\mathrm{c}}{\bar T_\mathrm{h}} . $$ {#eq:pwp-mean-temp}
An ideal cycle acts like a Carnot engine that takes in its heat at the mean temperature.

For @ex:pwp-rankine, $\bar T_\mathrm{h} = \qty{3173.23}{kJ/kg} / \qty{5.9503}{kJ/(kg K)} = \qty{533.3}{K}$, about $\qty{260}{°C}$. With $T_\mathrm{c} = \qty{318.96}{K}$, @eq:pwp-mean-temp gives $1 - 318.96/533.3 = 0.402$, the same as before. The steam leaves the boiler at $\qty{500}{°C}$, but on average the heat goes in at $\qty{260}{°C}$.

::: figure fig:pwp-heat-split {fig=b2-04-heat-split width=0.82}
Where the heat of the boiler goes in @ex:pwp-rankine, per kilogram of water, from @tbl:pwp-states. Warming the liquid from $\qty{46}{°C}$ to $\qty{311}{°C}$ takes $\qty{1206}{kJ}$. Boiling at $\qty{311}{°C}$ takes $\qty{1317}{kJ}$. Superheating the steam from $\qty{311}{°C}$ to $\qty{500}{°C}$ takes $\qty{650}{kJ}$.
:::

@fig:pwp-heat-split shows why. Of the $\qty{3173}{kJ}$ that each kilogram takes in, 38 percent warms the liquid, much of it far below the boiling point. Another 42 percent boils the water at $\qty{311}{°C}$. Only 20 percent goes in as superheat, above $\qty{311}{°C}$. To raise the efficiency, the heat must go in hotter.

## Real machines

A real turbine is not reversible. Friction in the steam and leaks past the blades make entropy, and the turbine gives less work than the ideal $h_3 - h_4$. Suppose that it gives 85 percent of the ideal work, an assumed value. Then $w_\mathrm{t} = 0.85 \times \qty{1285.45}{kJ/kg} = \qty{1092.6}{kJ/kg}$. The lost work stays in the steam as heat, and the steam leaves drier, with $x = 0.874$. With the ideal pump the efficiency falls from 0.402 to $(1092.6 - 10.1)/3173.2 = 0.341$. A pump at 85 percent hardly changes this, to 0.341.

So the loss in the turbine costs more than six points. The rest of the gap to the Carnot limit comes from the low mean temperature of the heat input.

## Hotter steam, reheat and supercritical steam

@eq:pwp-mean-temp points the way. Anything that raises $\bar T_\mathrm{h}$, or lowers $T_\mathrm{c}$, raises the efficiency. @tbl:pwp-improve shows the main steps, for ideal cycles from the same tables.

| Cycle | $\eta$ | $x_4$ |
| --- | --- | --- |
| $\qty{10}{MPa}$, $\qty{500}{°C}$, condenser at $\qty{10}{kPa}$ (@ex:pwp-rankine) | 0.402 | 0.793 |
| The same, with the condenser at $\qty{5}{kPa}$ ($\qty{32.9}{°C}$) | 0.419 | 0.773 |
| $\qty{10}{MPa}$, $\qty{600}{°C}$ | 0.417 | 0.834 |
| $\qty{10}{MPa}$, $\qty{500}{°C}$, reheat at $\qty{2}{MPa}$ to $\qty{500}{°C}$ | 0.417 | 0.905 |
| $\qty{25}{MPa}$, $\qty{600}{°C}$ | 0.444 | 0.762 |
| $\qty{25}{MPa}$, $\qty{600}{°C}$, reheat at $\qty{4}{MPa}$ to $\qty{600}{°C}$ | 0.463 | 0.896 |

: The efficiency of ideal Rankine cycles, and the share of vapour $x_4$ at the exit of the turbine, from the NIST tables [@lemmon2026]. The condenser is at $\qty{10}{kPa}$ unless stated. {#tbl:pwp-improve}

Hotter steam adds heat at the top of the curve and raises $\bar T_\mathrm{h}$. It also leaves the exhaust drier. That matters, since drops of water in the last stages of the turbine strike the blades and wear them away.

A colder condenser lowers $T_\mathrm{c}$. The pressure of the condenser is set by the cooling water. Water at $\qty{5}{kPa}$ boils at $\qty{32.9}{°C}$, so the cooling water must be colder than that. A plant on a cool sea gains over a plant on a warm river.

Reheat sends the steam back to the boiler halfway through the turbine. It gains a little efficiency, and it leaves the steam far drier at the exit.

At a high pressure the boiling moves up. Above the critical point, at $\qty{22.064}{MPa}$ and $\qty{373.946}{°C}$, water does not boil at all [@wagner2002]. It changes from a dense liquid to a light gas with no bubbles and no flat step on the diagram. Plants that work there are called supercritical. With steam at $\qty{25}{MPa}$ and $\qty{600}{°C}$, the mean temperature of the heat rises to $\qty{573}{K}$. The higher pressure has a cost, though. The steam leaves the turbine wetter, with $x_4 = 0.762$ against 0.834 at $\qty{10}{MPa}$ and the same $\qty{600}{°C}$ (@tbl:pwp-improve). That is why such plants reheat. With reheat as well, the ideal cycle reaches 0.463, and $x_4$ rises to 0.896.

Real plants add one more step. They draw some steam from the turbine to warm the water that goes to the boiler. Then the boiler no longer warms cold water, and the coldest part of the curve from 2 to 3 drops out. These feedwater heaters raise $\bar T_\mathrm{h}$ further. The subcritical design of @tbl:pwp-plants has four at low pressure and two at high pressure [@netl2019, p. 385].

::: figure fig:pwp-improve {fig=b2-04-improve width=0.85}
The efficiency of the ideal Rankine cycle against the temperature of the steam, for a boiler at $\qty{10}{MPa}$ and $\qty{25}{MPa}$ [@lemmon2026]. The condenser is at $\qty{10}{kPa}$. The dashed curve is the Carnot limit between the steam and $\qty{45.8}{°C}$. The dots are the net efficiencies of the two designs of @tbl:pwp-plants, which use reheat and feedwater heaters and lose work in their machines.
:::

## From the cycle to the plant

A plant loses more than its cycle. The design study of @tbl:pwp-plants follows the losses of its subcritical unit, with steam at $\qty{16.5}{MPa}$ and $\qty{566}{°C}$ and reheat to $\qty{566}{°C}$ [@netl2019, pp. 369, 376]. Its boiler passes 88.1 percent of the heat of the coal to the steam. Most of the rest goes up the stack. The steam cycle turns 46.3 percent of the heat of the steam into work at the generator. Of the $\qty{687}{MW}$ made, $\qty{37}{MW}$ run the plant's own fans, pumps and mills. The net efficiency is the product,
$$ 0.881 \times 0.463 \times \frac{\qty{650}{MW}}{\qty{687}{MW}} = 0.386 , $$
the 38.6 percent of @fig:pwp-opening.

The plants of a whole country do less well than a new design. In 2023 the coal plants of Vietnam burned coal with $\qty{1430323}{TJ}$ of heat, by the energy balance of the United Nations [@unsd2025balances, p. 349]. That is $\qty{397.3}{TW h}$. They made $\qty{129.8}{TW h}$ of electricity [@owid2026energy]. The ratio is 0.327. The two sources count in different ways. The heat leaves out the water in the smoke, and the electricity includes the plants' own use. So the figure is rough, but it is far below the 0.401 of the design. A fleet has older and smaller units, and units that run at part load or cool with warm water.

::: check chk:pwp-rankine
1. In which machine of the Rankine cycle does the water take in work, and in which does it give out work?
2. Find the work of an ideal pump that raises water with $v = \qty{0.001}{m^3/kg}$ from $\qty{5}{kPa}$ to $\qty{15}{MPa}$.
3. An ideal cycle takes in heat at a mean temperature of $\qty{550}{K}$ and gives it out at $\qty{310}{K}$. Find its efficiency.
4. Why does reheat make the steam at the exit of the turbine drier?
:::

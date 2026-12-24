---
title: The vapour-compression cycle
---

The Carnot cycle takes in all of its heat at one temperature and gives out all of it at another. A gas cannot do that while it moves much heat, since its temperature changes as it takes heat in. A boiling liquid can. At a fixed pressure a liquid boils at a fixed temperature, and @sec:cal-latent-heat showed how much heat each kilogram takes while it boils. Nearly every fridge, air conditioner and heat pump uses that fact.

The fluid in most kitchen fridges in Europe is isobutane, which the trade calls R600a. At the pressure of the air it boils at \qty{-11.7}{°C}. At a lower pressure it boils colder, and at a higher pressure warmer. The NIST tables give \qty{0.058}{MPa} for boiling at \qty{-25}{°C} and \qty{0.53}{MPa} for \qty{40}{°C} [@lemmon2026]. A fridge keeps its fluid at these two pressures, in two parts of one closed loop, and moves it between them.

::: definition def:frg-vapour-compression (Vapour-compression cycle)
The **vapour-compression cycle** moves a fluid round a closed loop of four parts. In the evaporator the fluid boils at a low pressure and takes heat from the cold space. The compressor raises the vapour to a high pressure. In the condenser the vapour condenses and gives heat to the warm space. The fluid then flows back to the low pressure through a narrow tube or valve, the throttle.
:::

@fig:frg-cycle draws the loop of a fridge and its cycle on a temperature and entropy diagram, the diagram of @fig:ent-ts-carnot. The numbers 1 to 4 mark the fluid as it leaves each part. Below the curved line the fluid is a mixture of liquid and vapour. Along the left side of the curve it is all liquid, and along the right side all vapour.

::: figure fig:frg-cycle {fig=t1-09-cycle width=1 interactive=frg-cycle}
The vapour-compression cycle of an ideal isobutane fridge, from the NIST tables [@lemmon2026]. (a) The loop: the evaporator in the box at \qty{-25}{°C}, the compressor, the condenser behind the fridge at \qty{40}{°C} and the throttle. (b) The same cycle on a temperature and entropy diagram. Under the curve the fluid is a mixture of liquid and vapour. The heat taken from the box is the area under the line from 4 to 1.
:::

## Energy in a flowing fluid

The parts of the loop are not cycles of their own. Fluid flows in at one end and out at the other, steadily, and each part does the same thing to each kilogram that passes. The right energy to follow is then the enthalpy of @def:cal-enthalpy, not the internal energy. We write $h$ for the enthalpy of one kilogram, the specific enthalpy, and $s$ for its specific entropy.

::: derivation der:frg-steady-flow (The first law for a steady flow)
Follow one kilogram of fluid through a part. It enters at the pressure $p_1$ with the volume $v_1$ per kilogram, and leaves at $p_2$ and $v_2$. The fluid behind it pushes it in, and does the work $p_1 v_1$ on it. It pushes the fluid ahead of it out, and does the work $p_2 v_2$. Let $q$ be the heat and $w$ the work of a shaft or a piston on the kilogram. By the first law, its internal energy changes by
$$ u_2 - u_1 = q + w + p_1 v_1 - p_2 v_2 . $$
Move the $pv$ terms to the left and write $h = u + pv$:
$$ q + w = h_2 - h_1 . $$ {#eq:frg-steady-flow}
We neglect the kinetic energy of the flow and the changes of height, which are small in a fridge.
:::

::: lean der:frg-steady-flow
Lean checks the algebra of this derivation. From the first law with the two works $p_1 v_1$ and $p_2 v_2$ of the neighbouring fluid, it shows that $q + w = h_2 - h_1$ with $h = u + pv$. The motion and the height of the fluid are left out, as in the text.
:::

The four parts are now four short sums. In the evaporator there is no work, so the heat taken from the box is $q_\mathrm{c} = h_1 - h_4$. The compressor works fast, with little heat, so its work on each kilogram is $w = h_2 - h_1$. In the condenser the heat given to the kitchen is $q_\mathrm{h} = h_2 - h_3$. The throttle has no moving parts, and the fluid passes through it too fast to take in much heat. With $q = 0$ and $w = 0$,
$$ h_4 = h_3 . $$ {#eq:frg-throttle}
The enthalpy does not change, though the pressure falls and part of the liquid boils.

The tables give $h$ and $s$ for the saturated liquid and the saturated vapour at each temperature. For a mixture in which the fraction $x$ of the mass is vapour,
$$ h = h_\mathrm{l} + x\,(h_\mathrm{v} - h_\mathrm{l}) , \qquad s = s_\mathrm{l} + x\,(s_\mathrm{v} - s_\mathrm{l}) , $$ {#eq:frg-mix}
since each kilogram of mixture holds $x$ kilograms of vapour and $1 - x$ of liquid. @tbl:frg-states gives the four states of the ideal cycle, with the compressor reversible and adiabatic, so that $s_2 = s_1$.

| State | Leaves | $T$ (°C) | $p$ (MPa) | $x$ | $h$ (kJ/kg) | $s$ (kJ/(kg K)) |
|---|---|---|---|---|---|---|
| 1 | evaporator | $-25$ | 0.0584 | 1 | 520.99 | 2.3048 |
| 2 | compressor | 40 | 0.5312 | 0.984 | 602.70 | 2.3048 |
| 3 | condenser | 40 | 0.5312 | 0 | 296.28 | 1.3263 |
| 4 | throttle | $-25$ | 0.0584 | 0.403 | 296.28 | 1.3993 |

: The four states of an ideal isobutane fridge between \qty{-25}{°C} and \qty{40}{°C}, from the saturated liquid and vapour of the NIST tables [@lemmon2026] and @eq:frg-mix. The tables set $h = \qty{200}{kJ/kg}$ and $s = \qty{1}{kJ/(kg.K)}$ for the liquid at \qty{0}{°C}. {#tbl:frg-states}

::: example ex:frg-isobutane (The coefficient of an ideal isobutane fridge)
Use @tbl:frg-states to find the heat, the work and the coefficient of the ideal cycle. Compare it with the Carnot limit, and find the flow of isobutane that takes \qty{60}{W} from the box.

*Solve.* From the box, $q_\mathrm{c} = h_1 - h_4 = 520.99 - 296.28 = \qty{224.71}{kJ/kg}$. The compressor does $w = h_2 - h_1 = 602.70 - 520.99 = \qty{81.71}{kJ/kg}$. So
$$ K_\mathrm{fr} = \frac{224.71}{81.71} = 2.75 . $$
The Carnot limit for \qty{248.15}{K} and \qty{313.15}{K} is $248.15/65 = 3.82$, so the ideal cycle reaches \qty{72}{\%} of it. A flow of $60/224.71 = \qty{0.267}{g/s}$ takes \qty{60}{W} from the box.

*Check.* To the kitchen, $q_\mathrm{h} = h_2 - h_3 = \qty{306.42}{kJ/kg}$, and $224.71 + 81.71 = 306.42$, as @eq:frg-first-law demands. The heat from the box is also the area $T_\mathrm{c}(s_1 - s_4) = 248.15 \times 0.9055 = \qty{224.7}{kJ/kg}$ under the line from 4 to 1.
:::

## Where the cycle falls short

Why does a cycle with no friction miss the Carnot limit? Every step but one is reversible. The throttle is not. There the fluid falls from a high pressure to a low one with nothing to take the work, like the free expansion of @sec:sdl-irreversible. Its entropy rises from $s_3 = 1.3263$ to $s_4 = 1.3993$, by \qty{0.0730}{kJ/(kg.K)}. In @fig:frg-cycle (b) the step from 3 to 4 leans to the right.

That lean costs cooling. Had the fluid expanded at constant entropy, it would reach the box with $x = 0.355$ and $h = 278.17$, and take $520.99 - 278.17 = \qty{242.82}{kJ/kg}$ from it. The throttle loses $T_\mathrm{c}\,\Delta s = 248.15 \times 0.0730 = \qty{18.1}{kJ/kg}$ of cooling. A small turbine in its place would also give back \qty{18.1}{kJ/kg} of work, and the net work would fall to \qty{63.6}{kJ/kg}. The cycle would then be a Carnot cycle, with $K_\mathrm{fr} = 242.82/63.59 = 3.82$. No fridge carries such a turbine. At a flow of a quarter of a gram each second it would give about \qty{5}{W}, and it would cost more than it saves.

A real fridge also loses in ways that the ideal cycle leaves out. The vapour warms a little before the compressor, so that no drops of liquid enter it. The compressor then sends it out hotter than the condenser. Friction in the compressor and the losses of its motor turn part of the electrical energy into heat in the kitchen. The box must also be warmer than the evaporator, and the kitchen colder than the condenser, so that heat flows at all. A freezer at \qty{-18}{°C} in a kitchen at \qty{22}{°C} needs a lift of \qty{40}{K}. Yet its fluid runs between \qty{-25}{°C} and \qty{40}{°C}, a lift of \qty{65}{K}. A kitchen fridge reaches less than 2, and @lab:frg-fridge-cop finds about 1.6.

Engineers often draw the cycle on a chart of pressure against enthalpy, as in @fig:frg-ph. On that chart each part of @eq:frg-steady-flow is a length along the axis of enthalpy. The heat and the work can then be read off with a ruler. The throttle of @eq:frg-throttle is a vertical line.

::: figure fig:frg-ph {fig=t1-09-ph width=0.8}
The cycle of @tbl:frg-states on a chart of pressure against specific enthalpy, with the pressure on a log scale, from the NIST tables [@lemmon2026]. The width of the box from 4 to 1 is the heat taken from the box. The width from 1 to 2 is the work of the compressor. The throttle from 3 to 4 is a vertical line.
:::

::: check chk:frg-vapour-compression
1. Why does a boiling fluid suit a fridge better than a gas that stays a gas?
2. Isobutane leaves a condenser as a saturated liquid at \qty{30}{°C}, with $h = \qty{271.24}{kJ/kg}$, and is throttled to \qty{-10}{°C}, where $h_\mathrm{l} = \qty{177.40}{kJ/kg}$ and $h_\mathrm{v} = \qty{540.93}{kJ/kg}$. Find the vapour fraction after the throttle.
3. Explain why a throttle keeps the enthalpy of the fluid, not its internal energy.
4. Which step of the ideal cycle makes entropy, and what would remove the loss?
:::

---
title: Phases and phase diagrams
---

Water in a closed jar at \qty{20}{°C} sits under its vapour, and nothing changes from day to day. Warm the jar and some water leaves; cool it and some comes back. To say when two forms of a substance can sit together, we first need a name for the forms and a map of where each one lives.

## What a phase is

Ice, liquid water and steam are made of the same molecules. They differ in how the molecules are packed and how they move, and each fills its own part of a jar with a sharp border.

::: definition def:phs-phase (Phase)
A **phase** is a part of a system that is the same all through in its make-up and its state, with a sharp border to the rest. A pure substance can have one phase of gas, one or more of liquid and many of solid.
:::

The ice in a freezer is one solid phase of water, called ice Ih, with its molecules on a lattice of hexagons. Squeezed to a few hundred megapascals, water freezes into other solids, ice III, V, VI and VII, each with its own lattice and its own density. Ice VII stays solid at \qty{100}{°C} under \qty{2.45}{GPa}. Carbon too has two familiar solid phases, graphite and diamond. A phase is not the same as a substance: a glass of iced water holds one substance in two phases.

## The map of water

Which phase does water take at a given temperature and pressure? The answer is a map on the plane of $T$ and $p$. Each point of the plane is a state, and each region holds the states where one phase is stable. This map is the **phase diagram** of the substance. @fig:phs-water-diagram draws that of water, with a scale of pressure that covers twelve powers of ten.

::: figure fig:phs-water-diagram {fig=t1-12-water-diagram width=1 interactive=phs-diagram}
The phase diagram of water, with the pressure on a scale of powers of ten. The curve between liquid and vapour is the saturation vapour pressure from the NIST data [@lemmon2026], up to the critical point C. The curves of ice Ih with vapour and with liquid, and of the higher ices with liquid, come from the IAPWS equations [@iapws2011]. They meet the curve of the vapour at the triple point T. The dashed line marks the pressure of the air at sea level.
:::

Three lines cross the map. The line between liquid and vapour is the curve $p_\mathrm{s}(T)$ of @def:bol-saturation, which B1 drew from \qty{0}{°C} to \qty{150}{°C}. On the map it goes on to much higher pressures. At \qty{20}{°C} it passes \qty{2.34}{kPa}, at \qty{100}{°C} \qty{101.4}{kPa}, and at \qty{300}{°C} \qty{8.59}{MPa}. The line between ice and vapour lies at low pressures. At \qty{-20}{°C} ice is in balance with vapour at \qty{103.2}{Pa}, and below this pressure it turns into vapour without melting. That is how frost on a car disappears on a dry, sunny morning below freezing.

The third line, between ice and liquid, rises almost straight up. It leans a little to the left. A higher pressure makes ice melt at a lower temperature, though only a little: ice at \qty{-1}{°C} melts at \qty{13.2}{MPa}, more than a hundred atmospheres. At about \qty{209}{MPa} the line meets ice III, and the higher ices follow it to the right.

The three lines meet at one point. There, and only there, ice, liquid and vapour sit together in balance.

::: definition def:phs-triple-point (Triple point)
A **triple point** of a substance is a state in which three of its phases are in equilibrium together. A pure substance has its three phases together at only one temperature and one pressure. For ice Ih, liquid water and vapour, these are \qty{273.16}{K} and \qty{611.657}{Pa} [@wagner2002].
:::

This is the triple point on which Chapter 1 built the gas thermometer (@sec:tem-gas-thermometer). A sealed cell holds it at one temperature because the three phases leave no freedom: at any other temperature or pressure one of them would disappear. @sec:phs-equilibrium shows why. Water has more triple points at high pressures, where two ices meet the liquid, or three ices meet.

## Where the boiling line ends

Follow the line of the vapour up from the triple point. As the temperature rises, the liquid expands and grows thinner, and the vapour above it is squeezed by its own rising pressure and grows denser. At \qty{100}{°C} the liquid is 1602 times as dense as the vapour. At \qty{300}{°C} it is 15.4 times as dense, and at \qty{370}{°C} only 2.2 times (@fig:phs-densities). The two densities meet at \qty{322}{kg/m^3}, and there the line stops.

::: definition def:phs-critical-point (Critical point)
The **critical point** is the end of the line between liquid and vapour. At its temperature $T_\mathrm{c}$ and pressure $p_\mathrm{c}$ the two phases have the same density and become one. For water $T_\mathrm{c} = \qty{647.096}{K}$ and $p_\mathrm{c} = \qty{22.064}{MPa}$ [@wagner2002]. Above $T_\mathrm{c}$ no pressure can make a liquid appear with a border to a vapour.
:::

::: figure fig:phs-densities {fig=t1-12-densities width=1}
The densities of the liquid and of the vapour on the line of saturation, from the NIST data [@lemmon2026]. (a) Water, from \qty{1}{°C} to \qty{373}{°C}. (b) Carbon dioxide, from its triple point to \qty{31}{°C}. In each panel the two curves meet at the critical point, marked with a dot.
:::

So a liquid can become a gas without ever boiling. Heat water in a strong vessel, filled to the brim and closed, to \qty{400}{°C}, which takes it above $p_\mathrm{c}$. Then, still above $T_\mathrm{c}$, let it expand to a few kilopascals. It starts as a dense liquid and ends as a thin vapour, and no bubble forms on the way, since the path goes around the end of the line. Above the critical point the substance is called a supercritical fluid. Supercritical water dissolves oils, and power stations run their boilers above $p_\mathrm{c}$ to avoid boiling in the tubes. Chapter 13 shows how a model of a real gas gives a critical point.

## Carbon dioxide

The map of carbon dioxide in @fig:phs-co2-diagram has the same three lines, but its triple point lies at \qty{216.59}{K} and \qty{0.51795}{MPa}. That is 5.11 times the pressure of the air. Below this pressure carbon dioxide has no liquid at all. In the open air at \qty{101.325}{kPa}, solid carbon dioxide goes straight to gas at \qty{194.69}{K}, or \qty{-78.46}{°C}. This is dry ice, and it is dry because it never melts. Its line of melting leans to the right, unlike that of water: the solid is denser than the liquid, and squeezing helps it freeze.

::: figure fig:phs-co2-diagram {fig=t1-12-co2-diagram width=1}
The phase diagram of carbon dioxide, with the pressure on a scale of powers of ten. The curves of the solid with the vapour and with the liquid come from the equations of Span and Wagner, and the curve of the vapour from the NIST data, up to the critical point C [@span1996; @lemmon2026]. The dashed line marks the pressure of the air at sea level. It meets only the curve of the solid, at \qty{-78.5}{°C}.
:::

::: example ex:phs-dry-ice (Dry ice in a sealed tube)
A few grams of dry ice are crushed into a strong, clear plastic tube, and its end is pinched shut. The tube warms in the room. What do you see, and at what pressure? What happens when the end is opened again?

*Solve.* At first the solid sits on the line of sublimation, and its gas fills the tube. As the solid warms, the pressure follows that line up. At \qty{-70}{°C} it is \qty{0.198}{MPa}. At \qty{216.59}{K}, or \qty{-56.56}{°C}, it reaches the triple point at \qty{0.518}{MPa}. There the solid starts to melt, and a clear liquid appears at the bottom of the tube while the pressure holds. When the solid has melted, the liquid and its vapour warm along the line of the vapour, and the pressure climbs fast. Opened again, the tube drops to the pressure of the air. The liquid boils hard, cools itself and freezes back into a white snow.

*Check.* The liquid needs at least \qty{0.518}{MPa}, more than five atmospheres, which is why nobody sees liquid carbon dioxide in a glass. At room temperature the pressure would reach several megapascals, so the tube must be opened before then, behind a screen.
:::

## The answer to the soda cylinder

The cylinder of @fig:phs-predict holds carbon dioxide at \qty{20}{°C}, below the critical temperature of \qty{304.13}{K}, or \qty{30.98}{°C}. It is filled with more gas than a vapour of that density can hold, so most of it is liquid. Liquid and vapour lie on the line between them, where the pressure depends on the temperature only.

::: example ex:phs-cylinder (The gauge of a soda cylinder)
A cylinder of \qty{0.60}{L} holds \qty{0.425}{kg} of carbon dioxide at \qty{293}{K}. There the NIST data give the pressure \qty{5.709}{MPa} on the line, a liquid of \qty{774.98}{kg/m^3} and a vapour of \qty{193.03}{kg/m^3} [@lemmon2026]. How much is liquid? How much gas can be taken out before the gauge moves?

*Solve.* Let $V_\mathrm{l}$ be the volume of the liquid. The masses of the two phases add up to the filling:
$$ 774.98\,V_\mathrm{l} + 193.03\,(\qty{6.0e-4}{m^3} - V_\mathrm{l}) = \qty{0.425}{kg} . $$
So $V_\mathrm{l} = (0.425 - 0.1158)/581.95 = \qty{5.313e-4}{m^3}$, or \qty{0.531}{L} of liquid. It holds $774.98 \times 5.313 \times 10^{-4} = \qty{0.412}{kg}$, and the vapour above it \qty{0.013}{kg}. As gas leaves, liquid boils to replace it, and the pressure stays at \qty{5.709}{MPa}. The last drop of liquid has gone when the whole cylinder holds vapour of \qty{193.03}{kg/m^3}, which is $193.03 \times 6.0 \times 10^{-4} = \qty{0.116}{kg}$. That leaves 27 percent of the filling, so 73 percent is used at a fixed pressure.

*Check.* The answer to the prediction is a flat line at about \qty{5.7}{MPa} for nearly three quarters of the bottles. Then the gauge falls, with the vapour left, roughly as for a gas, and the last few bottles come out weak. A gauge is a thermometer while there is liquid, and only the weight of the cylinder tells how full it is.
:::

The same holds for a lighter of butane and for a bottle of cooking gas: their pressure tells the temperature, not the filling. A gauge that reads \qty{6.41}{MPa} in a warm room at \qty{298}{K} says nothing new about the amount.

::: check chk:phs-phases
1. By @fig:phs-water-diagram, which phase of water is stable at \qty{50}{°C} and \qty{1}{kPa}? At \qty{-10}{°C} and \qty{10}{kPa}?
2. Why can water not be liquid at any pressure below \qty{611.657}{Pa}?
3. Why does dry ice not melt on a table, while ice does?
4. A cylinder of carbon dioxide is warmed from \qty{20}{°C} to \qty{35}{°C}. What happens to its liquid?
:::

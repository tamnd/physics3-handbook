---
title: Exercises
---

## Clausius's inequality

::: exercise exr:ent-three-claims {level=1 kind=computation}
Three machines work in cycles. Machine A takes \qty{800}{J} from a body at \qty{500}{K} and gives \qty{500}{J} to one at \qty{300}{K}. Machine B takes \qty{800}{J} at \qty{500}{K} and gives \qty{450}{J} at \qty{300}{K}. Machine C takes \qty{300}{J} at \qty{300}{K} and gives \qty{300}{J} at \qty{500}{K}. (a) Find $\sum Q_i/T_i$ for each machine. (b) Which of them can exist? (c) Which one breaks the second law in the form of Clausius, with no need of a sum?
:::

::: exercise exr:ent-solar {level=2 kind=computation}
A solar plant collects heat at two temperatures. In an hour it takes \qty{60}{MJ} from mirrors at \qty{600}{K} and \qty{40}{MJ} from flat panels at \qty{400}{K}. It gives its waste heat to a lake at \qty{290}{K}. (a) Find the least heat that the lake must take, and the most work that the plant can do. (b) To save a pipe, an engineer lets the heat of the mirrors flow into the panels first, so that all \qty{100}{MJ} enters the engine at \qty{400}{K}. Find the most work now. (c) No heat was lost in (b). What was?
:::

::: exercise exr:ent-fridge-formula {level=2 kind=derivation}
A fridge takes the heat $Q_\mathrm{b}$ from a boiler at $T_\mathrm{b}$ and $Q_\mathrm{c}$ from a cold box at $T_\mathrm{c}$. It gives all of it to the air at $T_0$, and uses no work. (a) Show from @eq:ent-clausius-sum that
$$ \frac{Q_\mathrm{c}}{Q_\mathrm{b}} \le \left(1 - \frac{T_0}{T_\mathrm{b}}\right)\frac{T_\mathrm{c}}{T_0 - T_\mathrm{c}} . $$
(b) Name the machine that each of the two factors belongs to. (c) Find the limit for a boiler at \qty{400}{K}, with the box and the air of @ex:ent-gas-fridge. (d) How large could the limit get with a hotter and hotter boiler?
:::

## Entropy as a function of state

::: exercise exr:ent-up-down {level=1 kind=context}
Say for each case whether the entropy of the named body goes up, goes down or stays the same. (a) Water that freezes in the freezer. (b) A gas that is squeezed slowly in a cylinder with insulation all round. (c) Honey that you stir in a jar with insulation all round. (d) A gas that is squeezed slowly at a fixed temperature. (e) The working gas of an engine, after one full cycle with much friction.
:::

::: exercise exr:ent-third-path {level=2 kind=computation}
Take the gas of @fig:ent-two-paths from A to B by a third path (@fig:ent-exr-path). First it expands slowly with no heat from \qty{2.5}{L} to \qty{5.0}{L}. Then it warms at a fixed volume to \qty{450}{K}. Use $\gamma = 1.40$ and $C_V = \qty{2.0785}{J/K}$. (a) Find the temperature after the expansion. (b) Find the heat that the gas takes in on this path, and compare it with the two paths of the text. (c) Find $\int \delta Q/T$ along the path.
:::

::: figure fig:ent-exr-path {fig=t1-08-exr-path width=0.7}
The third path of @exr:ent-third-path. The adiabat falls from A to the point C, and the gas then warms from C to B. The two paths of @fig:ent-two-paths are drawn thin.
:::

::: exercise exr:ent-energy-of-s {level=3 kind=derivation}
Solve @eq:ent-ideal-gas for the temperature, and so write the internal energy of an ideal gas as a function of $S$ and $V$. Take $U = C_VT$, and call the energy and the volume of a first state $U_1$ and $V_1$. (a) Show that
$$ U = U_1 \left(\frac{V_1}{V}\right)^{\gamma - 1} e^{\Delta S/C_V} . $$
(b) Find $\partial U/\partial S$ at a fixed $V$, and show that it is $T$. (c) Find $-\partial U/\partial V$ at a fixed $S$, and show that it is $p$. (d) Compare with @eq:ent-fundamental. What does this function hold that $U(T, V)$ does not?
:::

## Changes of entropy

::: exercise exr:ent-coffee {level=1 kind=computation}
A cup holds \qty{0.25}{kg} of coffee at \qty{80}{°C} in a room at \qty{20}{°C}. It cools to the temperature of the room. Take $c$ of water for the coffee. (a) Find the change of the entropy of the coffee. (b) Find the change of the entropy of the room, which stays at \qty{20}{°C}. (c) How much entropy is made?
:::

::: exercise exr:ent-two-warmings {level=1 kind=computation}
\qty{0.50}{mol} of nitrogen warms from \qty{300}{K} to \qty{600}{K}. Take $C_{V} = \tfrac52 nR$ and $C_{p} = \tfrac72 nR$. (a) Find the change of the entropy if the volume is fixed, and if the pressure is fixed. (b) Why is the second larger, although the gas passes between the same two temperatures?
:::

::: exercise exr:ent-trouton {level=2 kind=data source=lemmon2026}
The table gives the boiling point at the pressure of the air and the latent heat of one mole of five liquids, from the NIST tables [@lemmon2026].

| Liquid | Boiling point (K) | Latent heat (kJ/mol) |
| --- | --- | --- |
| nitrogen | 77.36 | 5.580 |
| methane | 111.67 | 8.195 |
| hexane | 341.87 | 28.881 |
| benzene | 353.22 | 30.752 |
| water | 373.12 | 40.651 |

(a) Find the entropy that one mole of each liquid gains as it boils. (b) The latent heats differ by a factor of seven. By what factor do the entropies differ? (c) Give a reason why the first four are so close, and why water stands apart. (d) Toluene, a relative of benzene, boils at \qty{384}{K}. Estimate its latent heat for one mole.
:::

::: exercise exr:ent-real-water {level=2 kind=data source=lemmon2026}
The specific heat capacity of water changes a little with the temperature. The NIST tables give \qty{4219}{J/(kg.K)} at \qty{273.16}{K}, \qty{4184}{J/(kg.K)} at \qty{293.16}{K}, \qty{4179}{J/(kg.K)} at \qty{313.16}{K}, \qty{4185}{J/(kg.K)} at \qty{333.16}{K} and \qty{4197}{J/(kg.K)} at \qty{353.16}{K} [@lemmon2026]. (a) Find $c/T$ at each of the five temperatures. (b) Add them up with the trapezoid rule to find the entropy that \qty{1.0}{kg} of water gains from \qty{273.16}{K} to \qty{353.16}{K}. (c) Compare with @eq:ent-heating and $c = \qty{4186}{J/(kg.K)}$. (d) The tables give \qty{1075.7}{J/K} for this change. Which of the two numbers is closer, and why does the trapezoid rule give too much?
:::

::: exercise exr:ent-small-difference {level=2 kind=derivation}
Two equal masses $m$ of water at $T + d$ and $T - d$ are mixed. (a) Show from @eq:ent-mixing that the entropy made is $\Delta S = -mc\ln(1 - d^2/T^2)$. (b) Show that for a small $d$ it is close to $mc\,d^2/T^2$. (c) Test this with the numbers of @ex:ent-mixing. (d) You halve the difference of temperature. What happens to the entropy made?
:::

::: exercise exr:ent-otto-ts {level=2 kind=computation}
An ideal Otto cycle takes \qty{0.040}{mol} of air with $\gamma = 1.40$ and a compression ratio of 8. The air is at \qty{300}{K} before the squeeze and at \qty{1800}{K} after the burning. @fig:ent-exr-otto shows the cycle on the $T$-$S$ diagram. (a) Find the two other temperatures. (b) Find the width of the cycle on the $S$ axis, once from the heating and once from the cooling. (c) Find the heat in, the heat out and the efficiency. (d) Use the picture to say why the efficiency is less than the Carnot value between \qty{1800}{K} and \qty{300}{K}.
:::

::: figure fig:ent-exr-otto {fig=t1-08-exr-otto width=0.7}
The Otto cycle of @exr:ent-otto-ts on the $T$-$S$ diagram. The two adiabats are upright. The heating and the cooling at a fixed volume are curves, and the dashed rectangle is the Carnot cycle between the same two extreme temperatures.
:::

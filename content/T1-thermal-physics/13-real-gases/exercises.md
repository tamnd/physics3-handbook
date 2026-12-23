---
title: Exercises
---

## How far from ideal

::: exercise exr:rgs-z-bottle {level=1 kind=computation}
A bottle of \qty{50}{L} is filled to \qty{200}{bar} at \qty{300}{K}. (a) Find the mass of gas in it if it is methane, with $Z = 0.828$. (b) Find it for helium, with $Z = 1.093$. (c) For which of the two would a dealer who trusts the ideal-gas law give away too much?
:::

::: exercise exr:rgs-boyle-data {level=2 kind=data}
Nitrogen has $B = -35.7$, $-4.6$ and \qty{9.1}{cm^3/mol} at 200, 300 and \qty{400}{K} [@lemmon2026]. (a) Find its Boyle temperature with a straight line between two of the points. (b) Choose $a$ and $b$ so that @eq:rgs-b-vdw fits the first and the last value. (c) Which $B$ do they give at \qty{300}{K} and at \qty{600}{K}? The measured value at \qty{600}{K} is \qty{21.1}{cm^3/mol}.
:::

::: exercise exr:rgs-argon-size {level=2 kind=estimation}
Argon has $b = \qty{32.2}{cm^3/mol}$. (a) Find the radius of an argon atom from @eq:rgs-b. (b) Liquid argon at its boiling point has \qty{34.9}{mol} in each litre. Estimate the distance between the centres of neighbours, and compare it with the diameter from (a). (c) Compare the volume of one mole of the liquid with $b$. Why is this a surprise, and where does @der:rgs-pair stop being right?
:::

## The van der Waals equation

::: exercise exr:rgs-methane-bottle {level=1 kind=computation}
A bottle holds 10 moles of methane for every litre at \qty{300}{K}. (a) Find the ideal pressure. (b) Find the two terms of the van der Waals equation with the constants in the table of @sec:rgs-van-der-waals, and the pressure. (c) The measured pressure is \qty{208}{bar}. How large is the error of each law?
:::

::: exercise exr:rgs-size-or-pull {level=1 kind=context}
Say for each fact whether the size of the molecules or their attraction is at work, or both. (a) At \qty{100}{bar} and room temperature hydrogen has $Z = 1.06$. (b) A cigarette lighter holds liquid butane at room temperature. (c) Water can hardly be squeezed. (d) A gas streams into an empty bottle without taking in heat, and it gets cooler. (e) Nitrogen at \qty{326}{K} and \qty{20}{bar} follows the ideal-gas law.
:::

::: exercise exr:rgs-isothermal-work {level=3 kind=derivation}
One mole of a van der Waals gas expands slowly from $V_1$ to $V_2$ at a fixed temperature $T$. (a) Find the work that it gives. (b) Find the change of its energy, the heat that it takes in and the change of its entropy. (c) Put in numbers for carbon dioxide at \qty{310}{K}, from \qty{0.100}{L} to \qty{1.00}{L}, and compare the work and the heat with those of an ideal gas.
:::

::: exercise exr:rgs-latent {level=2 kind=estimation}
In a van der Waals liquid each mole has the energy $-a/V_\mathrm{l}$ from the attraction. (a) Estimate the latent heat of evaporation of argon at \qty{87.3}{K} for each mole, with $V_\mathrm{l} = \qty{28.6}{cm^3/mol}$. Do not forget the work that pushes the air away. (b) The measured value is \qty{6.4}{kJ/mol}. Is the estimate good? (c) Do the same for water, with $V_\mathrm{l} = \qty{18.8}{cm^3/mol}$ at \qty{373}{K}. The measured value is \qty{40.7}{kJ/mol}. What does the comparison say about the pull between water molecules?
:::

::: exercise exr:rgs-stretch {level=3 kind=derivation}
A liquid can be stretched if its isotherm dips below $p = 0$ (@fig:rgs-exr-stretch). (a) Write the condition $p = 0$ for the van der Waals equation as a quadratic equation for $V_\mathrm{m}$. (b) Show that it has solutions only if $T \le a/(4Rb)$. (c) Express this limit as a share of $T_\mathrm{c}$, and find it for water. (d) Why does this not work for a gas?
:::

::: figure fig:rgs-exr-stretch {fig=t1-13-exr-stretch width=0.85}
Three reduced isotherms of the van der Waals equation, for @exr:rgs-stretch. The lowest dips below zero. There the liquid is under tension.
:::

## The critical point

::: exercise exr:rgs-propane {level=1 kind=computation}
Propane has $T_\mathrm{c} = \qty{369.9}{K}$ and $p_\mathrm{c} = \qty{4.25}{MPa}$. (a) Find its van der Waals constants. (b) Compare them with those of methane. Which grew more? (c) Why does propane come to a kitchen as a liquid in a thin bottle, and methane through a pipe as a gas?
:::

::: exercise exr:rgs-krypton {level=2 kind=data}
@fig:rgs-exr-krypton shows the pressure at which liquid and gaseous argon are in equilibrium, in reduced units. Krypton has $T_\mathrm{c} = \qty{209.5}{K}$ and $p_\mathrm{c} = \qty{5.525}{MPa}$. (a) Predict the vapour pressure of krypton at \qty{180}{K}. (b) Predict it at \qty{150}{K}. (c) The measured values are 2.24 and \qty{0.655}{MPa}. Would you trust the same curve for ammonia?
:::

::: figure fig:rgs-exr-krypton {fig=t1-13-exr-krypton width=0.85}
The vapour pressure of argon in reduced units [@lemmon2026], for @exr:rgs-krypton. The vertical axis is logarithmic.
:::

::: exercise exr:rgs-sealed {level=2 kind=context}
Three sealed tubes of carbon dioxide stand in a bath at \qty{20}{°C}, where the liquid has \qty{773}{kg/m^3} and the vapour \qty{194}{kg/m^3}. The critical density is \qty{468}{kg/m^3}. (a) One tube is filled to the critical density. Which share of its volume is liquid? (b) The second tube holds less and the third holds more. All three are warmed slowly. Where does the surface go in each? (c) Which of them shows the surface fading away?
:::

::: exercise exr:rgs-flat {level=3 kind=derivation}
Near the critical point put $V_\mathrm{r} = 1 + v$ with a small $v$. (a) Show from @eq:rgs-reduced that on the critical isotherm $p_\mathrm{r} - 1 \approx -\tfrac32v^3$. (b) How much must the pressure of carbon dioxide rise to squeeze it by \qty{10}{\%} from the critical point? What would an ideal gas need? (c) A tube of carbon dioxide at its critical point is \qty{10}{cm} high. Its own weight makes the pressure at the bottom higher. By about how much do the densities at the top and at the bottom differ?
:::

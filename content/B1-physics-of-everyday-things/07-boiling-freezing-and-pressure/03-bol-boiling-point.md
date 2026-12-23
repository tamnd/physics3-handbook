---
title: The boiling point
---

Chapter 6 took the boiling point on Fansipan from a table, $\qty{89.5}{°C}$, and found that an egg there needs 43 percent longer (@ex:cok-fansipan). It did not say why the water boils cooler, but the last two sections hold the pieces. The air presses less on a mountain, and the vapour of water has a pressure that grows with the temperature. Put the two side by side, and the boiling point follows.

## The saturation vapour pressure

The vapour in the closed jar of @fig:bol-evaporation b stops growing when as many molecules return to the water as leave it. Its pressure then has a value that depends only on the temperature.

::: definition def:bol-saturation (Saturation vapour pressure)
The **saturation vapour pressure** $p_\mathrm{s}(T)$ of a liquid is the pressure of its vapour in balance with the liquid at the temperature $T$. In this balance as many molecules enter the liquid each second as leave it. For water it is a property of water and of $T$, for a flat surface of pure water.
:::

The data set `water-properties` gives $p_\mathrm{s}$ for water from $\qty{0.01}{°C}$ to $\qty{150}{°C}$ [@lemmon2026]. It is $\qty{0.612}{kPa}$ at $\qty{0.01}{°C}$ and $\qty{2.34}{kPa}$ at $\qty{20}{°C}$. At $\qty{60}{°C}$ it is $\qty{19.9}{kPa}$, at $\qty{100}{°C}$ $\qty{101.4}{kPa}$, and at $\qty{120}{°C}$ $\qty{198.7}{kPa}$. @fig:bol-vapour-pressure draws the curve. It rises slowly at first and then steeply, and near room temperature it doubles about every $\qty{12}{K}$.

::: figure fig:bol-vapour-pressure {fig=b1-07-vapour-pressure width=0.85}
The saturation vapour pressure of water against the temperature, from the data set `water-properties` [@lemmon2026]. The dotted lines mark the pressure of the standard atmosphere in Hanoi, Đà Lạt, on Fansipan and on Everest [@ussa1976]. Each meets the curve at the boiling point of that place: $\qty{99.9}{°C}$, $\qty{95.0}{°C}$, $\qty{89.5}{°C}$ and $\qty{70.2}{°C}$.
:::

Why so steep? A molecule needs about 18 times $k_\mathrm{B}T$ to leave the water (@sec:bol-phase-changes). Only a small fraction has so much energy, and that fraction grows fast as the temperature rises. In a gas the fraction of molecules with an energy above $\varepsilon$ goes roughly as $e^{-\varepsilon/(k_\mathrm{B}T)}$. With $\varepsilon/k_\mathrm{B} = L_\mathrm{v}M/R$, the step from $\qty{25}{°C}$ to $\qty{35}{°C}$ multiplies it by
$$ \exp\left[\frac{L_\mathrm{v}M}{R}\left(\frac{1}{\qty{298.15}{K}} - \frac{1}{\qty{308.15}{K}}\right)\right] = e^{0.573} = 1.77 , $$
with $L_\mathrm{v} = \qty{2430}{kJ/kg}$ at $\qty{30}{°C}$. The data give $5.629/3.170 = 1.78$.

## When bubbles form

What happens in a pot heated from below? Near the hot bottom a small bubble of vapour forms. The vapour in it has the saturation pressure of the water around it, $p_\mathrm{s}(T)$. From outside, the water presses on the bubble (@fig:bol-bubble). Its push is the pressure of the air over the pot plus the weight of the water above the bubble. The bubble can grow only if the vapour pushes at least as hard as the water. If not, it collapses, and the pot sings but does not boil.

::: figure fig:bol-bubble {fig=b1-07-bubble width=0.75}
A bubble of vapour on the bottom of a pot, at the depth $d$ under the surface, not to scale. The vapour inside pushes out with $p_\mathrm{s}(T)$. The water pushes in with the pressure $p$ of the air plus $\rho g d$. The bubble grows when $p_\mathrm{s}(T) \geq p + \rho g d$.
:::

::: definition def:bol-boiling-point (Boiling point)
The **boiling point** $T_\mathrm{b}$ of a liquid under the pressure $p$ is the temperature at which its saturation vapour pressure equals $p$:
$$ p_\mathrm{s}(T_\mathrm{b}) = p . $$ {#eq:bol-boiling}
At $T_\mathrm{b}$ bubbles of vapour can grow inside the liquid, and the liquid boils.
:::

Below $T_\mathrm{b}$ water still evaporates from its surface, but bubbles of vapour cannot grow inside it. Two small terms add to $p$ at the bottom of a pot. The water above adds $\rho g d$, which is $\qty{0.94}{kPa}$ for a depth of $\qty{10}{cm}$. This raises the boiling point at the bottom by $\qty{0.26}{K}$. A small bubble also has the pressure $2\gamma/r$ of its surface, with $\gamma = \qty{0.0589}{N/m}$ for water at $\qty{100}{°C}$ [@lemmon2026]. For a bubble of radius $\qty{0.1}{mm}$ this adds $\qty{1.2}{kPa}$ and $\qty{0.3}{K}$.

For a bubble of radius $\qty{1}{µm}$, the surface adds $\qty{118}{kPa}$, and the water would have to reach $\qty{123}{°C}$. So bubbles do not start from nothing. They grow from small pockets of air caught in scratches on the bottom of the pot, which are already large. A smooth, clean cup of water in a microwave oven has few such pockets. It can pass $\qty{100}{°C}$ without boiling and then boil all at once when you move it.

## The Clausius-Clapeyron equation

The data give $p_\mathrm{s}$ in a table, but a table does not say why the curve bends as it does. Clausius and Clapeyron found how $p_\mathrm{s}$ changes with $T$ from the laws of thermodynamics. The derivation belongs to T1, so here we state the result and then test it. Take the vapour as an ideal gas, with a liquid volume small next to that of the vapour. Then the slope of the curve is
$$ \frac{\mathrm{d}p_\mathrm{s}}{\mathrm{d}T} = \frac{L_\mathrm{v}M\,p_\mathrm{s}}{RT^2} . $$ {#eq:bol-cc-slope}
If $L_\mathrm{v}$ is also constant between two temperatures $T_1$ and $T_2$, the equation can be integrated:
$$ \ln\frac{p_2}{p_1} = -\frac{L_\mathrm{v}M}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) . $$ {#eq:bol-cc}
This is the *Clausius-Clapeyron equation*. It has three conditions: an ideal vapour, a liquid volume that can be left out, and a constant $L_\mathrm{v}$. Set $p_2 = p$ and $T_2 = T_\mathrm{b}$, and @eq:bol-boiling gives the boiling point under any pressure $p$:
$$ \frac{1}{T_\mathrm{b}} = \frac{1}{T_1} - \frac{R}{L_\mathrm{v}M}\ln\frac{p}{p_1} . $$ {#eq:bol-cc-boiling}

How well do the conditions hold near $\qty{100}{°C}$? At $\qty{99.726}{°C}$ the vapour has the density $\qty{0.5927}{kg/m^3}$, 1.6 percent more than an ideal gas at the same $p$ and $T$. The liquid is 1617 times denser than the vapour, so its volume is 0.06 percent of that of the vapour. $L_\mathrm{v}$ changes by a few percent over the kitchen range (@fig:bol-latent). With $L_\mathrm{v} = \qty{2256}{kJ/kg}$, @eq:bol-cc-slope gives $\qty{3.56}{kPa/K}$ at $\qty{100}{°C}$, and the data give $\qty{3.62}{kPa/K}$.

@eq:bol-cc says that $\ln p_\mathrm{s}$ falls on a straight line against $1/T$, with the slope $-L_\mathrm{v}M/R$. @fig:bol-clausius tests this on the data. From $\qty{80}{°C}$ to $\qty{120}{°C}$ the line drawn from $\qty{100}{°C}$ stays within 2 percent of the data. Far from its start it drifts away: at $\qty{20}{°C}$ it gives $\qty{2.84}{kPa}$, 21 percent too high, because $L_\mathrm{v}$ is larger there.

::: figure fig:bol-clausius {fig=b1-07-clausius width=0.85}
The test of the Clausius-Clapeyron equation. The natural logarithm of the saturation vapour pressure of water, in kilopascals, against $1/T$, from the data set `water-properties` (dots, every tenth row) [@lemmon2026]. The line is @eq:bol-cc from the boiling point at $\qty{101.325}{kPa}$ with $L_\mathrm{v} = \qty{2256}{kJ/kg}$. The data bend away from it at low temperatures, where $L_\mathrm{v}$ is larger.
:::

## Boiling on a mountain

Now the question of the chapter can be answered. On Fansipan the air presses with about $\qty{69}{kPa}$ (@ex:bol-fansipan-pressure). Water there boils when $p_\mathrm{s}$ has reached this value, and that happens below $\qty{100}{°C}$.

::: example ex:bol-fansipan-boiling (The boiling point on Fansipan)
Find the boiling point of water on the top of Fansipan, where the standard atmosphere gives $p = \qty{68.86}{kPa}$. Use @eq:bol-cc-boiling from the boiling point $\qty{99.97}{°C}$ at $p_1 = \qty{101.325}{kPa}$, with $L_\mathrm{v} = \qty{2256}{kJ/kg}$. Then use the data.

*Estimate.* Near $\qty{100}{°C}$ the curve rises by $\qty{3.6}{kPa}$ for each kelvin. A drop of $\qty{32}{kPa}$ is then about $\qty{9}{K}$, but the curve is flatter lower down, so the drop is a little more.

*Clausius-Clapeyron.* With $T_1 = \qty{373.12}{K}$ and $M = \qty{0.018015}{kg/mol}$, $R/(L_\mathrm{v}M) = \qty{2.0458e-4}{K^{-1}}$ and $\ln(68.86/101.325) = -0.3863$. By @eq:bol-cc-boiling,
$$ \frac{1}{T_\mathrm{b}} = \qty{2.68010e-3}{K^{-1}} + \qty{2.0458e-4}{K^{-1}} \times 0.3863 = \qty{2.75913e-3}{K^{-1}} , $$
so $T_\mathrm{b} = \qty{362.43}{K} = \qty{89.28}{°C}$.

*Data.* The data set has $\qty{67.898}{kPa}$ at $\qty{89.131}{°C}$ and $\qty{69.530}{kPa}$ at $\qty{89.755}{°C}$. Between two rows $\ln p_\mathrm{s}$ is close to a straight line in $T$. The pressure $\qty{68.86}{kPa}$ lies at the fraction $\ln(68.86/67.898)/\ln(69.530/67.898) = 0.590$ of the step, so $T_\mathrm{b} = 89.131 + 0.590 \times 0.624 = \qty{89.50}{°C}$.

*Check.* The equation is $\qty{0.22}{K}$ below the data. At $\qty{90}{°C}$ the true $L_\mathrm{v}$ is larger than the value at $\qty{100}{°C}$, which @eq:bol-cc leaves out. The boiling point of Chapter 6, $\qty{89.5}{°C}$, is this value of the data.
:::

@tbl:bol-places gives the boiling point at the four places of the chapter. @fig:bol-boiling-height draws it against the height. Near sea level the boiling point falls by about $\qty{1}{K}$ for each $\qty{300}{m}$. The air loses $\qty{12.0}{Pa}$ in each metre, and $p_\mathrm{s}$ loses $\qty{3.62}{kPa}$ for each kelvin. So the boiling point falls by $12.0/3620 = \qty{3.3e-3}{K}$ for each metre, $\qty{3.3}{K}$ per kilometre.

| Place | Height (m) | Pressure (kPa) | $T_\mathrm{b}$, data (°C) | $T_\mathrm{b}$, @eq:bol-cc-boiling (°C) |
| --- | --- | --- | --- | --- |
| Hanoi | 10 | 101.20 | 99.94 | 99.93 |
| Đà Lạt | 1500 | 84.56 | 94.98 | 94.89 |
| Fansipan | 3143 | 68.86 | 89.50 | 89.28 |
| Everest | 8849 | 31.50 | 70.22 | 69.42 |

: The boiling point of water at four places, at the pressure of the standard atmosphere [@ussa1976]. It comes from the data set `water-properties` [@lemmon2026] and from @eq:bol-cc-boiling with $L_\mathrm{v} = \qty{2256}{kJ/kg}$. {#tbl:bol-places}

::: figure fig:bol-boiling-height {fig=b1-07-boiling-height width=0.85}
The boiling point of water against the height, at the pressure of the standard atmosphere [@ussa1976]. The solid curve uses the data set `water-properties` [@lemmon2026], and the dashed curve @eq:bol-cc-boiling with $L_\mathrm{v} = \qty{2256}{kJ/kg}$. The dots mark the places of @tbl:bol-places. The open circle is the boiling point at the pressure measured on Everest in 1981, $\qty{33.7}{kPa}$ [@west1983].
:::

The weather moves the boiling point too. A fall of the pressure by $\qty{3}{kPa}$, as before a storm, lowers it by $\qty{0.84}{K}$. On Everest the pressure measured in 1981 was higher than the standard, and water there boils at $\qty{71.8}{°C}$. An egg cannot become hard-boiled there in an open pot, since the yolk sets near $\qty{85}{°C}$ (@sec:cok-egg).

::: check chk:bol-boiling-point
1. By @fig:bol-vapour-pressure, at what pressure does water boil at $\qty{80}{°C}$?
2. A pot of water at $\qty{98}{°C}$ in Hanoi shows small bubbles on its bottom that shrink as they rise. Why do they not reach the surface?
3. By the rule of $\qty{3.3}{K}$ per kilometre, what is the boiling point in a town at $\qty{600}{m}$?
:::

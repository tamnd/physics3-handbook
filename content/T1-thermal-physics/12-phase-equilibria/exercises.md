---
title: Exercises
---

## Phases and their map

::: exercise exr:phs-read-water {level=1 kind=data}
Use @fig:phs-water-diagram and the values of @sec:phs-phases. (a) Which phase of water is stable at \qty{0}{°C} and \qty{100}{Pa}, at \qty{25}{°C} and \qty{1}{kPa}, and at \qty{25}{°C} and \qty{10}{kPa}? (b) A block of ice at \qty{-20}{°C} sits in a chamber whose pressure is lowered slowly from \qty{1}{kPa}. At what pressure does it start to turn into vapour, and does it melt first? (c) Why does a liquid exist at no pressure at all above \qty{647.096}{K}?
:::

::: exercise exr:phs-freeze-dry {level=2 kind=context}
Instant coffee and food for space flights are dried frozen. The food is frozen to \qty{-30}{°C} and the pressure in its chamber is lowered, so that the ice turns into vapour without melting. At \qty{-30}{°C} ice is in balance with vapour at \qty{38.0}{Pa} [@iapws2011]. (a) Below what pressure must the chamber be kept? (b) Why must this pressure lie below the triple point of water? (c) Why does the food keep its shape and its taste better than food dried warm?
:::

::: exercise exr:phs-co2-cylinder {level=2 kind=computation}
A cylinder of \qty{1.00}{L} is filled with \qty{0.600}{kg} of carbon dioxide. Use the NIST values on the line: at \qty{293}{K}, a liquid of \qty{774.98}{kg/m^3} and a vapour of \qty{193.03}{kg/m^3}; at \qty{303}{K}, a liquid of \qty{599.86}{kg/m^3} and a vapour of \qty{339.00}{kg/m^3} [@lemmon2026]. (a) Find the volume of the liquid at \qty{293}{K}. (b) The cylinder is left in a car that warms to \qty{303}{K}. Show that the liquid then fills the whole cylinder. (c) What does the cylinder hold above \qty{304.13}{K}, and what then sets its pressure? Why do the rules allow only about \qty{0.7}{kg} of carbon dioxide in each litre of a cylinder?
:::

## The condition of equilibrium

::: exercise exr:phs-steam-g {level=1 kind=data}
At \qty{473.15}{K} the NIST data give $h_\mathrm{l} = \qty{852.27}{kJ/kg}$, $s_\mathrm{l} = \qty{2.3305}{kJ/(kg.K)}$, $h_\mathrm{v} = \qty{2792.0}{kJ/kg}$ and $s_\mathrm{v} = \qty{6.4302}{kJ/(kg.K)}$ [@lemmon2026]. (a) Find the Gibbs energy of a kilogram of each phase, and compare them. (b) Find $h_\mathrm{v} - h_\mathrm{l}$ and $T(s_\mathrm{v} - s_\mathrm{l})$, and say why they agree.
:::

::: exercise exr:phs-phase-rule {level=2 kind=derivation}
(a) Write the conditions for ice Ih, ice III and liquid water to be in balance together, and show that they fix both the temperature and the pressure. The IAPWS equations put this point at \qty{251.165}{K} and \qty{208.566}{MPa} [@iapws2011]. (b) Salt water and ice are two phases of two substances. How many variables are free, by $F = C - P + 2$? (c) Use (b) to explain why a mix of ice and salt water at the pressure of the air can sit at any temperature from \qty{0}{°C} down to about \qty{-21}{°C}, while ice and pure water sit at one.
:::

::: exercise exr:phs-dew {level=2 kind=computation}
A room at \qty{25}{°C} has a relative humidity of 80 percent, and $p_\mathrm{s} = \qty{3169.9}{Pa}$ there. (a) Find $\mu_\mathrm{v} - \mu_\mathrm{l}$ for a puddle in this room. (b) A glass of iced water has its outer surface at \qty{15}{°C}, where $p_\mathrm{s} = \qty{1705.8}{Pa}$ [@lemmon2026]. Find $\mu_\mathrm{v} - \mu_\mathrm{l}$ at that surface, with the vapour of the room. (c) What forms on the glass, and why?
:::

## The slope of a line

::: exercise exr:phs-cooker {level=1 kind=computation}
A pressure cooker holds its water at \qty{120}{°C}. (a) Use @eq:bol-cc from the normal boiling point, $T_1 = \qty{373.124}{K}$ and $p_1 = \qty{101.325}{kPa}$, with $L_\mathrm{v} = \qty{2256.4}{kJ/kg}$, to find the pressure inside. (b) The data give \qty{198.67}{kPa} [@lemmon2026]. Find the error of (a) in percent. (c) How much does the pressure inside exceed the air outside?
:::

::: exercise exr:phs-mountain-estimate {level=1 kind=estimation}
Near \qty{100}{°C} the curve of the vapour pressure of water rises by \qty{3.62}{kPa} for each kelvin. (a) Estimate the boiling point in Đà Lạt, where the pressure is \qty{84.56}{kPa}. (b) The data give \qty{94.98}{°C}. Is your estimate too high or too low, and why?
:::

::: exercise exr:phs-sublimation-slope {level=2 kind=computation}
At the triple point of water the latent heat of melting is close to \qty{333.43}{kJ/kg}, its value at the pressure of the air [@feistel2006], and that of boiling is \qty{2500.9}{kJ/kg} [@wagner2002]. (a) Show that the latent heat of sublimation there is the sum of the two. (b) Treat the vapour as ideal and leave out the volume of the solid and the liquid. Find the slopes of the curve of sublimation and of the curve of the vapour at the triple point. (c) Which line is steeper, and by what factor? Explain the kink of @fig:phs-water-diagram at the point T.
:::

::: exercise exr:phs-co2-latent {level=2 kind=data}
The NIST data give the vapour pressure of carbon dioxide as \qty{3.4713}{MPa} at \qty{273}{K} and \qty{4.4855}{MPa} at \qty{283}{K}. At \qty{278}{K} they give a liquid of \qty{897.02}{kg/m^3}, a vapour of \qty{114.07}{kg/m^3}, and $h_\mathrm{v} - h_\mathrm{l} = \qty{215.48}{kJ/kg}$ [@lemmon2026]. The molar mass is \qty{0.0440098}{kg/mol}. (a) Find the latent heat from the two pressures with the ideal form @eq:bol-cc. (b) Find it with @eq:phs-clapeyron and the two densities. (c) Why does the ideal form fail so badly here, while it worked for water at \qty{85}{°C}?
:::

::: exercise exr:phs-kirchhoff {level=3 kind=derivation}
The latent heat of water falls as the temperature rises. (a) For one phase, show that $\mathrm{d}h = c_p\,\mathrm{d}T + [v - T(\partial v/\partial T)_p]\,\mathrm{d}p$, with @eq:mxr-ds-dp. (b) Apply (a) to the two phases along the line, and show that
$$ \frac{\mathrm{d}L}{\mathrm{d}T} = \Delta c_p + \left[\Delta v - T\,\Delta\left(\frac{\partial v}{\partial T}\right)_p\right]\frac{\mathrm{d}p}{\mathrm{d}T} . $$
(c) For an ideal vapour and a liquid of small volume, show that the bracket is nearly zero, so that $\mathrm{d}L/\mathrm{d}T \approx c_{p,\mathrm{v}} - c_{p,\mathrm{l}}$. (d) At \qty{373.15}{K}, $c_{p,\mathrm{v}} = \qty{2.0800}{kJ/(kg.K)}$ and $c_{p,\mathrm{l}} = \qty{4.2157}{kJ/(kg.K)}$ [@lemmon2026]. Compare (c) with the slope $\lambda = \qty{-2.65}{kJ/(kg.K)}$ of @sec:phs-clapeyron, and say where the difference comes from.
:::

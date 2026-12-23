---
title: Summary
---

- The pressure of the air. The air presses on the ground with the weight of the air above, which has the mass $\qty{10332}{kg}$ over each square metre at sea level. In a fluid at rest the pressure falls with the height as $\mathrm{d}p/\mathrm{d}z = -\rho g$ (@eq:bol-hydrostatic). For air at one temperature this gives $p = p_0 e^{-z/H}$ (@eq:bol-isothermal), with the scale height $H = RT/(Mg)$ (@eq:bol-scale-height), $\qty{8435}{m}$ at $\qty{288.15}{K}$. The U.S. Standard Atmosphere of 1976 lets the air cool by $\qty{6.5}{K}$ per kilometre and gives $p = p_0(1 - Lz/T_0)^{gM/(RL)}$ below $\qty{11}{km}$ (@eq:bol-standard). On Fansipan it gives $\qty{68.86}{kPa}$, and the isothermal model is 1.4 percent higher. Near the ground the pressure falls by $\qty{12.0}{Pa}$ per metre, which the barometer of a phone can resolve.
- Melting, boiling, evaporation. Boiling away the mass $m$ takes the heat $mL_\mathrm{v}$, with $L_\mathrm{v} = \qty{2256}{kJ/kg}$ at $\qty{100}{°C}$, and melting ice takes $L_\mathrm{f} = \qty{334}{kJ/kg}$. A litre of water from $\qty{20}{°C}$ needs $\qty{335}{kJ}$ to reach the boil and $\qty{2256}{kJ}$ to boil away. While it boils, its temperature stays at the boiling point, and a larger flame only makes steam faster. The latent heat is $L_\mathrm{v} = h_\mathrm{v} - h_\mathrm{l}$ and falls from $\qty{2501}{kJ/kg}$ at $\qty{0.01}{°C}$ to $\qty{2115}{kJ/kg}$ at $\qty{149.6}{°C}$. Water evaporates at any temperature, as the fastest molecules leave its surface, and it cools as they go. In a closed jar the vapour builds up until as many molecules return as leave.
- The boiling point. The saturation vapour pressure $p_\mathrm{s}(T)$ is the pressure of the vapour in balance with the liquid (@def:bol-saturation). For water it is $\qty{2.34}{kPa}$ at $\qty{20}{°C}$ and $\qty{101.4}{kPa}$ at $\qty{100}{°C}$. Water boils at the temperature $T_\mathrm{b}$ where $p_\mathrm{s}(T_\mathrm{b}) = p$ (@eq:bol-boiling), since only then can bubbles of vapour grow inside it. For an ideal vapour, a liquid volume that can be left out and a constant $L_\mathrm{v}$, the Clausius-Clapeyron equation $\ln(p_2/p_1) = -(L_\mathrm{v}M/R)(1/T_2 - 1/T_1)$ (@eq:bol-cc) holds. It gives the boiling point under any pressure (@eq:bol-cc-boiling). On Fansipan water boils at $\qty{89.50}{°C}$ by the data and $\qty{89.28}{°C}$ by the equation. Near sea level the boiling point falls by about $\qty{3.3}{K}$ per kilometre.

## Quantities

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| change of pressure with height | $\mathrm{d}p/\mathrm{d}z$ | $-\rho g$ | $\mathrm{Pa/m}$ |
| scale height | $H$ | $RT/(Mg)$ | $\mathrm{m}$ |
| pressure of air at one temperature | $p$ | $p_0 e^{-z/H}$ | $\mathrm{Pa}$ |
| pressure of the standard atmosphere below $\qty{11}{km}$ | $p$ | $p_0(1 - Lz/T_0)^{gM/(RL)}$ | $\mathrm{Pa}$ |
| heat to melt or boil the mass $m$ | $Q$ | $mL$ | $\mathrm{J}$ |
| latent heat of vaporisation | $L_\mathrm{v}$ | $h_\mathrm{v} - h_\mathrm{l}$ | $\mathrm{J/kg}$ |
| slope of the saturation curve | $\mathrm{d}p_\mathrm{s}/\mathrm{d}T$ | $L_\mathrm{v}M\,p_\mathrm{s}/(RT^2)$ | $\mathrm{Pa/K}$ |
| boiling point under the pressure $p$ | $T_\mathrm{b}$ | $\bigl(1/T_1 - (R/(L_\mathrm{v}M))\ln(p/p_1)\bigr)^{-1}$ | $\mathrm{K}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p$ | the pressure of the air | @sec:bol-pressure |
| $p_0$ | the pressure at sea level | @sec:bol-pressure |
| $A$ | the area of the base of a column | @sec:bol-pressure |
| $m$ | the mass of the air in a column, or of water | @sec:bol-pressure |
| $z$ | the height above sea level | @sec:bol-pressure |
| $\rho$, $\rho_0$ | the density, and the density at the ground | @sec:bol-pressure |
| $M$ | the molar mass | @sec:bol-pressure |
| $T$ | the absolute temperature | @sec:bol-pressure |
| $H$ | the scale height | @sec:bol-pressure |
| $T_0$ | the temperature of the standard atmosphere at sea level | @sec:bol-pressure |
| $L$ | the rate at which the standard air cools with height | @sec:bol-pressure |
| $L_\mathrm{v}$, $L_\mathrm{f}$ | the latent heat of vaporisation and of fusion | @sec:bol-phase-changes |
| $h_\mathrm{v}$, $h_\mathrm{l}$ | the enthalpy per kilogram of the vapour and of the liquid | @sec:bol-phase-changes |
| $N_\mathrm{A}$ | the Avogadro constant | @sec:bol-phase-changes |
| $k_\mathrm{B}$ | the Boltzmann constant | @sec:bol-phase-changes |
| $p_\mathrm{s}$ | the saturation vapour pressure | @sec:bol-boiling-point |
| $T_\mathrm{b}$ | the boiling point | @sec:bol-boiling-point |
| $d$ | the depth of a bubble under the surface | @sec:bol-boiling-point |
| $\gamma$ | the surface tension | @sec:bol-boiling-point |
| $r$ | the radius of a bubble | @sec:bol-boiling-point |
| $\varepsilon$ | the energy of a molecule | @sec:bol-boiling-point |
| $p_1$, $T_1$, $p_2$, $T_2$ | two points on the saturation curve | @sec:bol-boiling-point |

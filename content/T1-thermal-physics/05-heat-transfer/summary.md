---
title: Summary
---

- Conduction passes heat through a body at rest, from molecule to molecule, and in metals by the free electrons. In the steady state the heat flow rate through a slab is $\Phi = kA(T_1 - T_2)/d$, Fourier's law. The conductivity $k$ runs from \qty{0.026}{W/(m.K)} for air to \qty{401}{W/(m.K)} for copper. Foam, wool and cork insulate because they hold air in small pockets where it cannot stir.
- A layer has the thermal resistance $R = (T_1 - T_2)/\Phi$, and a slab has $R = d/(kA)$. Layers one behind another carry the same flow, so their resistances add, and each takes a share of the difference in proportion to its resistance. Ways side by side add their flows. The layers of air at a wall count too. A window of \qty{2.0}{m^2} loses \qty{231}{W} through one pane and \qty{116}{W} through two. The glass hardly matters: the air holds the heat back.
- Two thick bodies that touch take at once a contact temperature, the mean of their temperatures weighted with the effusivity $b = \sqrt{k\rho c}$. A finger at \qty{33}{°C} meets steel of \qty{20}{°C} at \qty{21.8}{°C}, and oak at \qty{29.3}{°C}. So metal feels cold although it is as warm as the wood. The hand feels the temperature of its own skin. In a time $t$ the warmth goes about $\sqrt{kt/(\rho c)}$ deep, so twice the depth takes four times as long.
- Convection carries heat with a moving fluid. In natural convection warm fluid rises because it is less dense. In forced convection a fan, a pump or the wind drives the flow. The heat transfer coefficient $h$ is defined by $\Phi = hA(T_\mathrm{s} - T_\mathrm{f})$. It lies between 2 and \qty{25}{W/(m^2 K)} for natural convection in gases, and goes up to \qty{100000}{W/(m^2 K)} for boiling. A surface has the resistance $1/(hA)$.
- A body with one temperature inside, in a fluid at $T_\mathrm{a}$, cools as $T - T_\mathrm{a} = (T_0 - T_\mathrm{a})e^{-t/\tau}$ with $\tau = C/(hA)$. That is Newton's law of cooling. A mug of tea under a lid has a time constant of about 76 minutes, and loses half of its excess in 52 minutes.
- Every body sends out thermal radiation, with the power $\varepsilon\sigma T^4$ from each square metre. In a room with walls at $T_\mathrm{w}$ its net loss is $\Phi = \varepsilon\sigma A(T_\mathrm{s}^4 - T_\mathrm{w}^4)$, with both temperatures in kelvins. Near room temperature this is close to $h_\mathrm{r}A(T_\mathrm{s} - T_\mathrm{w})$, with $h_\mathrm{r} = 4\varepsilon\sigma T_\mathrm{m}^3$ about \qty{5}{W/(m^2 K)}. Almost everything in a house has an emissivity near 0.9 in the infrared. Bright metal has 0.1 or less, reflects the rest, and fools an infrared thermometer.
- A place inside a body warms where the curve of the temperature bends upward: $\partial T/\partial t = D\,\partial^2T/\partial x^2$ with $D = k/(\rho c)$. That is the heat equation. Heat needs a time of about $d^2/D$ to go through a thickness $d$, 6 hours for \qty{10}{cm} of brick. Twice the thickness takes four times the time.
- A swing of the temperature at the surface goes into the ground as a wave that gets weaker and later. At the depth $\ell = \sqrt{2D/\omega}$ it has fallen to \qty{37}{\%}. In dry soil $\ell$ is \qty{10}{cm} for the day and \qty{1.9}{m} for the year. A cellar \qty{3}{m} deep is warmest in October.
- Two mugs of hot water, one with a lid, separate evaporation from the rest of the loss. In the simulated readings the lid gives a straight line in the logarithm of the excess, with $\tau = \qty{75.7}{min}$. Compared at the same temperature, evaporation takes \qty{41}{\%} of the loss of the open mug at \qty{67.5}{°C}, and \qty{28}{\%} at \qty{35}{°C}.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi$ | the heat flow rate, the heat that crosses per unit of time | @sec:htr-conduction |
| $q$ | the heat flux density, $\Phi/A$ | @sec:htr-conduction |
| $k$ | the thermal conductivity | @sec:htr-conduction |
| $d$ | the thickness of a slab | @sec:htr-conduction |
| $R$ | the thermal resistance | @sec:htr-conduction |
| $b$ | the thermal effusivity, $\sqrt{k\rho c}$ | @sec:htr-contact |
| $\delta$ | the depth that the warmth has reached; the thickness of a layer of still fluid | @sec:htr-contact, @sec:htr-convection |
| $T_\mathrm{c}$ | the contact temperature | @sec:htr-contact |
| $h$ | the heat transfer coefficient | @sec:htr-convection |
| $T_\mathrm{s}$, $T_\mathrm{f}$ | the temperatures of a surface and of the fluid away from it | @sec:htr-convection |
| $T_\mathrm{a}$ | the temperature of the air around a body | @sec:htr-convection |
| $\tau$ | the time constant of cooling, $C/(hA)$ | @sec:htr-convection |
| $\varepsilon$ | the emissivity of a surface | @sec:htr-radiation |
| $\sigma$ | the Stefan-Boltzmann constant | @sec:htr-radiation |
| $T_\mathrm{w}$, $T_\mathrm{m}$ | the temperature of the walls around a body; the mean of the two temperatures | @sec:htr-radiation |
| $h_\mathrm{r}$ | the radiative heat transfer coefficient, $4\varepsilon\sigma T_\mathrm{m}^3$ | @sec:htr-radiation |
| $D$ | the thermal diffusivity, $k/(\rho c)$ | @sec:htr-heat-equation |
| $\tau_d$ | the time in which an arch of temperature in a slab falls to $1/e$ | @sec:htr-heat-equation |
| $a$, $\omega$, $P$ | the swing, the angular frequency and the period of the surface temperature | @sec:htr-heat-equation |
| $\ell$ | the depth at which the swing has fallen to $1/e$ | @sec:htr-heat-equation |

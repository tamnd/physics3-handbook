---
title: Summary
---

- Heat flow. Heat flows through a pan wall from the hot face to the cold one. Across a flat wall of thickness $d$ the flux is $q = k(T_1 - T_2)/d$ (@eq:cok-flux), with the thermal conductivity $k$. Food conducts about as well as water, $\qty{0.6}{W/(m K)}$, and metals hundreds of times better. To warm a mass $m$ by $\Delta T$ takes $Q = mc\,\Delta T$ (@eq:cok-heat), and a food with the water fraction $x_\mathrm{w}$ has about $c_p = x_\mathrm{w}c_{p,\mathrm{w}} + (1 - x_\mathrm{w})c_{p,\mathrm{d}}$ (@eq:cok-mix). An egg of $\qty{60}{g}$ needs only $\qty{17.4}{kJ}$ to cook, so the time to cook is not set by the energy.
- The diffusion time. An energy balance of a thin layer gives the heat equation $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ (@eq:cok-heat-equation), with the thermal diffusivity $D = k/(\rho c_p)$ (@eq:cok-diffusivity), $\qty{1.43e-7}{m^2/s}$ for water at $\qty{20}{°C}$. Every time in a problem of size $L$ is a number times $L^2/D$ (@eq:cok-diffusion-time): twice the size takes four times as long. A slab of thickness $L$ with both faces held at $T_\mathrm{s}$ has its centre at $T_\mathrm{c}$ after $t = (L^2/\pi^2 D)\ln\bigl((4/\pi)(T_\mathrm{s} - T_0)/(T_\mathrm{s} - T_\mathrm{c})\bigr)$ (@eq:cok-slab-time), $\qty{12.7}{min}$ for a steak of $\qty{2}{cm}$. Near a face the step spreads as $\operatorname{erf}(x/2\sqrt{Dt})$ (@eq:cok-erf). For bodies of one shape $t \propto m^{2/3}$ (@eq:cok-mass-law); the USDA roasting times of turkeys give the slope $0.68 \pm 0.05$.
- Boiling an egg. The model egg is a sphere with the density of water and $D = \qty{1.5e-7}{m^2/s}$. Its centre reaches $T_\mathrm{c}$ after $t = (R^2/\pi^2 D)\ln\bigl(2(T_\mathrm{w} - T_0)/(T_\mathrm{w} - T_\mathrm{c})\bigr)$ (@eq:cok-egg-time), for times longer than $\tau = R^2/(\pi^2 D)$. An egg of $\qty{60}{g}$ is hard-boiled, centre at $\qty{85}{°C}$, after $\qty{16.9}{min}$ from the fridge and $\qty{15.7}{min}$ from the room. It is soft-boiled, edge of the yolk at $\qty{63}{°C}$, after $\qty{4.8}{min}$ and $\qty{3.8}{min}$. On Fansipan the water boils at $\qty{89.5}{°C}$, and the hard egg takes $\qty{24.2}{min}$, 43 percent longer.

## Quantities

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| heat flux through a flat wall | $q$ | $k(T_1 - T_2)/d$ | $\mathrm{W/m^2}$ |
| heat to warm a body | $Q$ | $mc\,\Delta T$ | $\mathrm{J}$ |
| specific heat capacity of a food | $c_p$ | $x_\mathrm{w}c_{p,\mathrm{w}} + (1 - x_\mathrm{w})c_{p,\mathrm{d}}$ | $\mathrm{J/(kg\,K)}$ |
| thermal diffusivity | $D$ | $k/(\rho c_p)$ | $\mathrm{m^2/s}$ |
| diffusion time | $t$ | $\sim L^2/D$ | $\mathrm{s}$ |
| time for the centre of a slab to reach $T_\mathrm{c}$ | $t$ | $\frac{L^2}{\pi^2 D}\ln\bigl(\frac{4}{\pi}\frac{T_\mathrm{s} - T_0}{T_\mathrm{s} - T_\mathrm{c}}\bigr)$ | $\mathrm{s}$ |
| depth of half of a step at a surface | $x$ | $0.954\sqrt{Dt}$ | $\mathrm{m}$ |
| time constant of a sphere | $\tau$ | $R^2/(\pi^2 D)$ | $\mathrm{s}$ |
| time for the centre of a sphere to reach $T_\mathrm{c}$ | $t$ | $\tau\ln\bigl(2(T_\mathrm{w} - T_0)/(T_\mathrm{w} - T_\mathrm{c})\bigr)$ | $\mathrm{s}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q$ | the heat flux, the power per unit area | @sec:cok-heat-flow |
| $k$ | the thermal conductivity | @sec:cok-heat-flow |
| $d$ | the thickness of a wall | @sec:cok-heat-flow |
| $T_1$, $T_2$ | the temperatures of the two faces of a wall | @sec:cok-heat-flow |
| $Q$ | the heat taken to warm a body | @sec:cok-heat-flow |
| $c$, $c_p$ | the specific heat capacity, at constant pressure | @sec:cok-heat-flow |
| $x_\mathrm{w}$ | the mass fraction of water in a food | @sec:cok-heat-flow |
| $c_{p,\mathrm{w}}$, $c_{p,\mathrm{d}}$ | the specific heat capacity of water and of the dry part of a food | @sec:cok-heat-flow |
| $\rho$ | the density | @sec:cok-diffusion |
| $D$ | the thermal diffusivity | @sec:cok-diffusion |
| $L$ | the thickness of a slab | @sec:cok-diffusion |
| $s$ | the factor of a change of scale | @sec:cok-diffusion |
| $T_0$ | the temperature of the food at the start | @sec:cok-diffusion |
| $T_\mathrm{s}$ | the temperature at which the faces are held | @sec:cok-diffusion |
| $\theta$ | the part of the step still to come, $(T - T_\mathrm{s})/(T_0 - T_\mathrm{s})$ | @sec:cok-diffusion |
| $T_\mathrm{c}$, $\theta_\mathrm{c}$ | the temperature and $\theta$ at the centre | @sec:cok-diffusion |
| $m$ | the mass of a piece of food | @sec:cok-diffusion |
| $R$ | the radius of the model egg | @sec:cok-egg |
| $r$ | the distance from the centre of the egg | @sec:cok-egg |
| $T_\mathrm{w}$ | the temperature of the water around the egg | @sec:cok-egg |
| $\tau$ | the time constant of the sphere, $R^2/(\pi^2 D)$ | @sec:cok-egg |

---
title: Summary
---

- Heat flow. Heat flows through a pan wall from the hot face to the cold one. Across a flat wall of thickness $d$ the flux is $q = k(T_1 - T_2)/d$ (@eq:cok-flux), with the thermal conductivity $k$. Food conducts about as well as water, $\qty{0.6}{W/(m K)}$, and metals hundreds of times better. To warm a mass $m$ by $\Delta T$ takes $Q = mc\,\Delta T$ (@eq:cok-heat), and a food with the water fraction $x_\mathrm{w}$ has about $c_p = x_\mathrm{w}c_{p,\mathrm{w}} + (1 - x_\mathrm{w})c_{p,\mathrm{d}}$ (@eq:cok-mix). An egg of $\qty{60}{g}$ needs only $\qty{17.4}{kJ}$ to cook, so the time to cook is not set by the energy.
- The diffusion time. An energy balance of a thin layer gives the heat equation $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ (@eq:cok-heat-equation), with the thermal diffusivity $D = k/(\rho c_p)$ (@eq:cok-diffusivity), $\qty{1.43e-7}{m^2/s}$ for water at $\qty{20}{°C}$. Every time in a problem of size $L$ is a number times $L^2/D$ (@eq:cok-diffusion-time): twice the size takes four times as long. A slab of thickness $L$ with both faces held at $T_\mathrm{s}$ has its centre at $T_\mathrm{c}$ after $t = (L^2/\pi^2 D)\ln\bigl((4/\pi)(T_\mathrm{s} - T_0)/(T_\mathrm{s} - T_\mathrm{c})\bigr)$ (@eq:cok-slab-time), $\qty{12.7}{min}$ for a steak of $\qty{2}{cm}$. Near a face the step spreads as $\operatorname{erf}(x/2\sqrt{Dt})$ (@eq:cok-erf). For bodies of one shape $t \propto m^{2/3}$ (@eq:cok-mass-law); the USDA roasting times of turkeys give the slope $0.68 \pm 0.05$.
- Boiling an egg. The model egg is a sphere with the density of water and $D = \qty{1.5e-7}{m^2/s}$. Its centre reaches $T_\mathrm{c}$ after $t = (R^2/\pi^2 D)\ln\bigl(2(T_\mathrm{w} - T_0)/(T_\mathrm{w} - T_\mathrm{c})\bigr)$ (@eq:cok-egg-time), for times longer than $\tau = R^2/(\pi^2 D)$. An egg of $\qty{60}{g}$ is hard-boiled, centre at $\qty{85}{°C}$, after $\qty{16.9}{min}$ from the fridge and $\qty{15.7}{min}$ from the room. It is soft-boiled, edge of the yolk at $\qty{63}{°C}$, after $\qty{4.8}{min}$ and $\qty{3.8}{min}$. On Fansipan the water boils at $\qty{89.5}{°C}$, and the hard egg takes $\qty{24.2}{min}$, 43 percent longer.
- The surface and the inside. A fluid brings heat to food with the flux $q = h\,(T_\mathrm{f} - T_\mathrm{s})$ (@eq:cok-surface-flux), with the heat transfer coefficient $h$: about $\qty{20}{W/(m^2 K)}$ in an oven and $\qty{1500}{W/(m^2 K)}$ in boiling water. The Biot number $\mathrm{Bi} = hR/k$ (@eq:cok-biot) compares the resistance of the inside with that of the surface. When it is large, the inside sets the pace, as for the egg in boiling water, $\mathrm{Bi} = 61$. Below about 0.1 the body warms as a whole, with $\tau = mc/(hA)$ (@eq:cok-lumped-tau). A cup of tea follows Newton's law, and milk last leaves it cooler by $\qty{2.0}{K}$, mostly because the smaller mass cools faster. Hot oil dries the surface of fried food above $\qty{100}{°C}$, and the dry layer browns into a crust.
- The microwave oven. A magnetron makes waves of $\qty{2.45}{GHz}$, with $\lambda = \qty{12.24}{cm}$ in air. The metal walls reflect them into standing waves (@eq:cok-standing), whose hot spots are near $\lambda/2$ apart, and the turntable carries the food through them. The field heats water by turning its molecules, with the power per unit volume $p = \omega\varepsilon_0\varepsilon''E^2$ (@eq:cok-dielectric). For water at $\qty{23}{°C}$, $\varepsilon'' = 9.3$, and for ice it is thousands of times smaller. The power falls to $1/e$ within $\qty{19}{mm}$ of cold water. The spacing $\ell$ of melted spots on chocolate gives the speed of the waves, $v = 2\ell f$ (@eq:cok-chocolate).
- Lab: eggs and chocolate. The width $2a$ of the runny core of eggs boiled for 4 to 6 minutes, with the model of the sphere, gives $D = \qty{1.53(5)e-7}{m^2/s}$ from simulated readings. Five bars of chocolate give $v = \qty{2.97(12)e8}{m/s}$, with the speed of light inside the range.
- Misconceptions. Food twice as wide takes four times as long, not twice. A bigger flame does not cook faster once the water boils; it only boils the water away. Air at $\qty{180}{°C}$ heats more slowly than water at $\qty{100}{°C}$, because its $h$ is small. Microwaves heat a layer from the outside in, and their photons are far too weak to break bonds or make food radioactive. A metal spoon feels colder than a wooden one at the same temperature, because it conducts 88 times better.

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
| heat flux from a fluid into a surface | $q$ | $h\,(T_\mathrm{f} - T_\mathrm{s})$ | $\mathrm{W/m^2}$ |
| Biot number | $\mathrm{Bi}$ | $hR/k$ | $1$ |
| time constant of a body that warms as a whole | $\tau$ | $mc/(hA)$ | $\mathrm{s}$ |
| power per unit volume of dielectric heating | $p$ | $\omega\varepsilon_0\varepsilon''E^2$ | $\mathrm{W/m^3}$ |
| speed of the waves from the hot spots | $v$ | $2\ell f$ | $\mathrm{m/s}$ |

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
| $T_\mathrm{s}$ | the temperature of the surface, held fixed in the models of diffusion | @sec:cok-diffusion |
| $\theta$ | the part of the step still to come, $(T - T_\mathrm{s})/(T_0 - T_\mathrm{s})$ | @sec:cok-diffusion |
| $T_\mathrm{c}$, $\theta_\mathrm{c}$ | the temperature and $\theta$ at the centre | @sec:cok-diffusion |
| $m$ | the mass of a piece of food | @sec:cok-diffusion |
| $R$ | the radius of the model egg | @sec:cok-egg |
| $r$ | the distance from the centre of the egg | @sec:cok-egg |
| $T_\mathrm{w}$ | the temperature of the water around the egg | @sec:cok-egg |
| $\tau$ | the time constant of the sphere, $R^2/(\pi^2 D)$ | @sec:cok-egg |
| $h$ | the heat transfer coefficient | @sec:cok-surface |
| $T_\mathrm{f}$ | the temperature of the fluid away from the food | @sec:cok-surface |
| $\mathrm{Bi}$ | the Biot number | @sec:cok-surface |
| $A$ | the area of the surface of a body | @sec:cok-surface |
| $\tau$ | the time constant of a body that warms as a whole, $mc/(hA)$ | @sec:cok-surface |
| $\lambda$ | the wavelength | @sec:cok-microwave |
| $f$ | the frequency of the waves | @sec:cok-microwave |
| $E$, $E_0$ | the electric field of the waves, and its amplitude | @sec:cok-microwave |
| $\omega$ | the angular frequency, $2\pi f$ | @sec:cok-microwave |
| $\varepsilon'$, $\varepsilon''$ | the real part and the loss part of the relative permittivity | @sec:cok-microwave |
| $\varepsilon_0$ | the vacuum permittivity | @sec:cok-microwave |
| $p$ | the power per unit volume | @sec:cok-microwave |
| $\ell$ | the distance between two hot spots next to each other | @sec:cok-microwave |
| $v$ | the speed of the waves | @sec:cok-microwave |
| $a$ | the radius of the runny core of an egg | @sec:cok-egg-lab |

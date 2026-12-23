---
title: Exercises
---

## Slopes and what they hold

::: exercise exr:mxr-cyclic-gas {level=1 kind=derivation}
A gas of molecules with their own volume obeys $p = nRT/(V - nb)$, where $b$ is a constant. (a) Find $(\partial p/\partial T)_V$, $(\partial p/\partial V)_T$ and $(\partial V/\partial T)_p$. (b) Check the cyclic rule @eq:mxr-cyclic with them. (c) Find $\alpha_V$ and $\kappa_T$, and show that they tend to the values of an ideal gas when $b$ tends to zero.
:::

::: exercise exr:mxr-gas-water {level=1 kind=computation}
Compare air and water at \qty{25}{°C} and \qty{1}{bar}. Treat the air as an ideal gas, and use the values for water of @sec:mxr-derivatives. (a) Find $\alpha_V$ and $\kappa_T$ of the air. (b) How many times larger are they than those of water? (c) Which of the two ratios explains why a sealed bottle of water bursts more easily than a sealed bottle of air?
:::

::: exercise exr:mxr-mercury {level=2 kind=computation}
The bulb and the tube of a thermometer are filled full with mercury and sealed, with no gap. Take $\alpha_V = \qty{1.81e-4}{K^{-1}}$ and $\kappa_T = \qty{4.0e-11}{Pa^{-1}}$ for mercury. (a) Treat the glass as rigid, and find the rise of the pressure for each kelvin. (b) The glass expands by $\alpha_V = \qty{2.6e-5}{K^{-1}}$. Find the rise again. (c) Find the pressure after a warming of \qty{10}{K}, and say why a thermometer keeps a space above its mercury.
:::

## The relations

::: exercise exr:mxr-enthalpy {level=2 kind=derivation}
(a) From $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$, derive $(\partial T/\partial p)_S = (\partial V/\partial S)_p$. (b) Write $(\partial V/\partial S)_p$ as $(\partial V/\partial T)_p/(\partial S/\partial T)_p$, and show that the relation gives @eq:mxr-dt-dp. (c) Find $(\partial T/\partial p)_S$ for one mole of an ideal gas with $C_p = \tfrac{7}{2}R$ at \qty{300}{K} and \qty{1.0}{bar}.
:::

::: exercise exr:mxr-square-read {level=1 kind=context}
Draw the square of @fig:fre-square from memory. (a) Read from it the relation that comes from $F$, and explain its sign with the rule of @sec:mxr-relations. (b) Do the same for $G$. (c) Why are these two relations the most useful on a bench?
:::

::: exercise exr:mxr-wrong-sign {level=2 kind=derivation}
A student writes $(\partial S/\partial p)_T = +(\partial V/\partial T)_p$. (a) Use the entropy of an ideal gas, $S = nC_p\ln T - nR\ln p$ plus a constant, to find $(\partial S/\partial p)_T$. (b) Find $(\partial V/\partial T)_p$, and show that the student has the wrong sign. (c) Give a reason in words: what does a gas do with heat when it is squeezed at a fixed temperature?
:::

## Water, metals and gases

::: exercise exr:mxr-cold-water {level=2 kind=data}
At \qty{2}{°C} and \qty{1}{atm} the NIST WebBook gives water a density of \qty{999.943}{kg/m^3}, $\alpha_V = \qty{-3.27e-5}{K^{-1}}$ and $c_p = \qty{4213}{J/(kg.K)}$ [@lemmon2026]. One kilogram is squeezed by \qty{100}{bar}. (a) Find the change of its entropy at a fixed temperature, and the heat that it takes in. (b) Find the change of its temperature when it is squeezed fast, at a fixed entropy. (c) Compare both signs with those of water at \qty{25}{°C} in @ex:mxr-squeeze.
:::

::: exercise exr:mxr-deep-squeeze {level=2 kind=estimation}
Water at \qty{25}{°C} sinks fast from the surface of the sea to a depth of \qty{4}{km}, where the pressure is near \qty{40}{MPa}. Treat it as pure water, use $(\partial T/\partial p)_S$ from @sec:mxr-uses, and let it keep its entropy. (a) Estimate its warming. (b) Why do oceanographers compare deep waters by a temperature corrected for this warming?
:::

::: exercise exr:mxr-aluminium {level=1 kind=computation}
Take $\alpha_L = \qty{23.1e-6}{K^{-1}}$, $\kappa_T = \qty{1.32e-11}{Pa^{-1}}$, $\rho = \qty{2700}{kg/m^3}$ and $c_p = \qty{897}{J/(kg.K)}$ for aluminium at \qty{25}{°C}. (a) Find $c_p - c_V$ by @eq:mxr-cp-cv. (b) Find it as a share of $c_p$, and compare it with copper in @ex:mxr-copper.
:::

::: exercise exr:mxr-vdw-energy {level=3 kind=derivation}
The van der Waals gas has $p = nRT/(V - nb) - an^2/V^2$. (a) Use @eq:mxr-energy to find $(\partial U/\partial V)_T$. (b) Show that $U = C_V T - an^2/V$ plus a constant, when $C_V$ does not depend on $V$. (c) One mole of carbon dioxide, with $a = \qty{0.364}{Pa.m^6/mol^2}$, expands from \qty{1.0}{L} to \qty{2.0}{L} at a fixed temperature. Find the change of its energy.
:::

::: exercise exr:mxr-hot-water {level=2 kind=data}
At \qty{80}{°C} and \qty{1}{atm} water has $\rho = \qty{971.79}{kg/m^3}$, $\alpha_V = \qty{6.414e-4}{K^{-1}}$ and $\kappa_T = \qty{4.614e-10}{Pa^{-1}}$ [@lemmon2026]. (a) Find $(\partial p/\partial T)_V$ and the internal pressure $(\partial U/\partial V)_T$. (b) Compare it with \qty{1.70e8}{Pa} at \qty{25}{°C}. (c) Find $c_p - c_V$, and compare it with the WebBook values $c_p = \qty{4196.75}{J/(kg.K)}$ and $c_V = \qty{3872.84}{J/(kg.K)}$.
:::

## Rubber

::: exercise exr:mxr-band-heat {level=2 kind=computation}
A band of natural rubber has $L_0 = \qty{9.0}{cm}$ and $A_0 = \qty{7.0}{mm^2}$, and $\mu = \qty{0.40}{MPa}$ at \qty{295}{K}. It is stretched slowly to twice its length, at a fixed temperature of \qty{295}{K}. (a) Find its tension at the end. (b) Find the work on it. (c) Its energy does not change. Find the heat that it gives to the air and the change of its entropy.
:::

::: exercise exr:mxr-steel-wire {level=3 kind=computation}
A steel wire at \qty{298}{K} has $\alpha_L = \qty{12e-6}{K^{-1}}$, $\rho = \qty{7850}{kg/m^3}$ and $c = \qty{450}{J/(kg.K)}$. Its tension at a fixed length falls as it warms, by $(\partial f/\partial T)_L = -EA\alpha_L$, where $E$ is its Young modulus and $A$ its cross-section. (a) Show that a fast stretch changes its temperature by $\mathrm{d}T = -T\alpha_L\,\mathrm{d}\sigma/(\rho c)$, where $\sigma = f/A$ is the stress. (b) Find the change when the stress rises fast from zero to \qty{200}{MPa}. (c) Compare its sign and its size with the band of @ex:mxr-band-twice.
:::

::: exercise exr:mxr-chain-four {level=1 kind=computation}
A toy chain has $N = 4$ links of length $b$, each pointing to the right or the left. (a) List the number of shapes $\Omega$ for each number $n$ of links to the right, and the length $L$ that goes with each. (b) Find the change of the entropy, in units of $k_\mathrm{B}$, when the chain goes from $L = 0$ to $L = 2b$, and to $L = 4b$. (c) Compare the first answer with the approximation of @der:mxr-chain.
:::

::: exercise exr:mxr-lab-ratio {level=2 kind=data}
Use @tbl:mxr-lab-heat. (a) Find $\mu$ at \qty{52}{°C} with the natural length of \qty{9.0}{cm}. (b) The natural length grows by $2.2 \times 10^{-4}$ of itself for each kelvin. Find the natural length at \qty{52}{°C}, and $\mu$ again. (c) Compare both ratios $\mu(\qty{52}{°C})/\mu(\qty{22}{°C})$ with the ratio of the absolute temperatures.
:::

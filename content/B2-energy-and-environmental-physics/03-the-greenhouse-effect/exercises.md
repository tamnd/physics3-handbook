---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $S_0 = \qty{1361}{W/m^2}$ and $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$ unless the problem says otherwise. A value marked as a model value is a round number for a model, not a measurement.

## Two spectra

::: exercise exr:ghg-wien (Hot rock and cold air) {level=1 kind=computation}
The surface of Venus is at $\qty{737}{K}$, and the air near the top of the lower atmosphere of the Earth at $\qty{220}{K}$. (a) Find the peak wavelength of a black body at each temperature. (b) Does the first peak lie on the side of sunlight or of infrared of the split at $\qty{4}{µm}$?
:::

## The layer model

::: exercise exr:ghg-mars (Mars under one layer) {level=1 kind=computation}
Mars has an emission temperature of $\qty{209.8}{K}$ and a mean surface temperature of $\qty{214}{K}$ (@tbl:ebl-planets). (a) Find its surface temperature under one black layer. (b) Find the $\varepsilon$ of a grey layer that gives the measured surface temperature. (c) Mars has a thin air of almost pure carbon dioxide. Explain in one sentence why $\varepsilon$ is small.
:::

::: exercise exr:ghg-half (A layer that takes half) {level=1 kind=computation}
@fig:ghg-ex-half shows a grey layer with $\varepsilon = 0.5$, a model value, over a planet that absorbs $F = \qty{241.2}{W/m^2}$ of sunlight. (a) Find $T_\mathrm{s}$ and $T_\mathrm{a}$. (b) Find the four infrared flows marked in the figure. (c) Check that the flows into space add up to $F$.

:::

::: figure fig:ghg-ex-half {fig=b2-03-ex-half width=0.7}
A grey layer with $\varepsilon = 0.5$ over a surface. The four infrared flows A, B, C and D are to be found. A leaves the surface, B passes the layer, C goes from the layer to space and D from the layer to the surface.
:::

::: exercise exr:ghg-slope (How sensitive is the surface?) {level=2 kind=derivation}
(a) Differentiate @eq:ghg-grey and show that $\mathrm{d}T_\mathrm{s}/\mathrm{d}\varepsilon = T_\mathrm{s}/[4(2-\varepsilon)]$. (b) Evaluate it at $T_\mathrm{s} = \qty{288}{K}$ and $\varepsilon = 0.763$. (c) By how much does a rise of 0.01 in $\varepsilon$ warm the surface? Compare with @eq:ghg-grey directly.
:::

::: exercise exr:ghg-venus (A hundred layers) {level=3 kind=estimation}
Venus has $T_\mathrm{e} = \qty{226.6}{K}$ and a surface at $\qty{737}{K}$. (a) How many black layers does @eq:ghg-layers need to give this surface? (b) Each layer must absorb all infrared. The air of Venus has a surface pressure of $\qty{92}{bar}$, and 96.5 percent of its molecules are carbon dioxide [@williams2024venus]. Estimate the mass of carbon dioxide above each square metre, with $g = \qty{8.87}{m/s^2}$, and compare it with the $\qty{6.66}{kg/m^2}$ of the Earth (@ex:ghg-column). (c) Give one reason why the real air of Venus is not a stack of thin layers.
:::

::: exercise exr:ghg-sun-layer (A layer that takes sunlight) {level=3 kind=derivation}
In the real air the layer absorbs part of the sunlight. Let a black layer absorb $A = \qty{77.6}{W/m^2}$ of sunlight, and let the surface absorb the rest of $F = \qty{241.2}{W/m^2}$. (a) Write the balance of the planet and of the layer. (b) Show that $\sigma T_\mathrm{s}^4 = 2F - A$, and find $T_\mathrm{s}$. (c) Does sunlight absorbed in the air warm or cool the surface, compared with @ex:ghg-one-layer?
:::

## Absorbing gases

::: exercise exr:ghg-1959 (The column in 1959) {level=1 kind=computation}
The mean carbon dioxide at Mauna Loa was $\qty{315.98}{µmol/mol}$ in 1959 [@noaagml2026]. Follow @ex:ghg-column. (a) Find the moles and the mass of carbon dioxide above each square metre. (b) Find the thickness of the layer as a pure gas at $\qty{101325}{Pa}$ and $\qty{288}{K}$. (c) By what share had the column grown by 2024?
:::

::: exercise exr:ghg-cell (A cell of carbon dioxide) {level=2 kind=data}
A student sends infrared of one wavelength, in the wing of the band at $\qty{15}{µm}$, through a cell of carbon dioxide. The student changes the mass of gas $\Sigma$ on each square metre of the path and reads the share $P/P_0$ that gets through. @fig:ghg-ex-cell shows the readings. They are model values, not measurements.

| $\Sigma$ ($\mathrm{kg/m^2}$) | 0 | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 |
| --- | --- | --- | --- | --- | --- | --- |
| $P/P_0$ | 1.000 | 0.670 | 0.449 | 0.301 | 0.202 | 0.135 |

: The share of the beam that passes the cell against the mass of carbon dioxide on the path. Model values. {#tbl:ghg-ex-cell}

(a) Plot $\ln(P/P_0)$ against $\Sigma$ and find $\kappa$ from the slope. (b) Find the mass of gas that halves the beam. (c) Find the share of this wavelength that gets through all the carbon dioxide above a square metre, $\qty{6.66}{kg/m^2}$.

:::

::: figure fig:ghg-ex-cell {fig=b2-03-ex-cell width=0.75}
The share of a beam that gets through a cell of carbon dioxide against the mass of gas on each square metre of its path. Model values.
:::

::: exercise exr:ghg-bt (Reading the spectrum from space) {level=2 kind=data}
@fig:ghg-ex-bt shows the brightness temperature of the spectrum of @fig:ghg-cris from $\qty{650}{cm^-1}$ to $\qty{1100}{cm^-1}$. (a) Read the brightness temperature near $\qty{900}{cm^-1}$ and near $\qty{680}{cm^-1}$. (b) The standard atmosphere is at $\qty{288.15}{K}$ at the ground and cools by $\qty{6.5}{K/km}$ up to $\qty{11}{km}$ [@ussa1976]. At what height is it at $\qty{216.65}{K}$? (c) The radiance of a black body per unit of wave number is proportional to $\tilde\nu^3/(e^{hc\tilde\nu/(k_\mathrm{B}T)} - 1)$, with $hc/k_\mathrm{B} = \qty{1.4388}{cm.K}$. At $\qty{667}{cm^-1}$, how many times more would a black body at $\qty{298}{K}$ send out than one at $\qty{216}{K}$?

:::

::: figure fig:ghg-ex-bt {fig=b2-03-ex-bt width=0.9}
The brightness temperature of the infrared that leaves the Earth, from $\qty{650}{cm^-1}$ to $\qty{1100}{cm^-1}$, from the spectrum of @fig:ghg-cris [@han2012cris].
:::

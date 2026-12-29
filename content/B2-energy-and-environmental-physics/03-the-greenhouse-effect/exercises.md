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

## Forcing

::: exercise exr:ghg-dry-lapse (Dry air and still air) {level=1 kind=computation}
Take $T_\mathrm{e} = \qty{255.4}{K}$ and the emission height $z_\mathrm{e} = \qty{5.02}{km}$ of @sec:ghg-forcing. (a) Find the surface temperature by @eq:ghg-emission-height if the air cooled with height at the dry rate of $\qty{9.76}{K/km}$. (b) Find it if the air had the same temperature at every height. (c) With the dry rate, at what emission height would the surface be at $\qty{288}{K}$?
:::

::: exercise exr:ghg-doublings (Low air and high air) {level=1 kind=computation}
Use @eq:ghg-forcing-log with $C_0 = \qty{278}{µmol/mol}$. (a) Find the forcing for $C = \qty{180}{µmol/mol}$, a model value. (b) What amount of carbon dioxide gives a forcing of $\qty{1.00}{W/m^2}$? (c) The rise from 180 to $\qty{278}{µmol/mol}$ and the rise from 278 to $\qty{424.61}{µmol/mol}$ give nearly the same forcing. Find the forcing for each µmol/mol of each rise, and their ratio.
:::

::: exercise exr:ghg-keeling-future (When the trend reaches a doubling) {level=2 kind=data}
Use the fitted trend $a + b\tau + c\tau^2$ of @eq:ghg-keeling-fit with the printed values of $a$, $b$ and $c$. (a) In what year would the trend reach $2C_0 = \qty{556}{µmol/mol}$? (b) How fast would $C$ rise then? (c) How fast would the forcing grow then, by @eq:ghg-forcing-log? Compare with the $\qty{0.0321}{W/m^2}$ a year of 2025. (d) Give one reason not to trust the year of (a).
:::

::: exercise exr:ghg-square-root (Wings that fall off slowly) {level=3 kind=derivation}
Far from its centre, a single line of gas has wings that fall off as an inverse square, $\kappa = \kappa_0\gamma^2/(\tilde\nu - \tilde\nu_0)^2$, with $\gamma$ a constant width. Use the rule of @der:ghg-wings, black where $\kappa\Sigma > 1$, and take $\kappa_0\Sigma \gg 1$. (a) Show that the black part has the width $w = 2\gamma\sqrt{\kappa_0\Sigma}$. (b) By what factor does a doubling of the gas widen it? (c) Take $w = \qty{30}{cm^-1}$ today, a model value. Each $\mathrm{cm^{-1}}$ that turns black cuts the output by $\qty{0.273}{W/m^2}$. Find the forcing of the first and of the second doubling. (d) Compare with the band of @der:ghg-wings with $\ell = \qty{10}{cm^-1}$.
:::

::: exercise exr:ghg-methane (Methane against carbon dioxide) {level=2 kind=computation}
Use the root term of @eq:ghg-methane and leave out the overlap. (a) Find the forcing of a doubling of methane from $\qty{1745}{nmol/mol}$, its amount in 1998. Compare it with a doubling of carbon dioxide. (b) Differentiate both formulas. Find the forcing of one more $\mathrm{nmol/mol}$ of methane at $\qty{1745}{nmol/mol}$, and of one more $\mathrm{nmol/mol}$ of carbon dioxide at $\qty{365}{µmol/mol}$. Find their ratio. (c) Each molecule of methane counts for more, yet the forcing of methane since 1750 is smaller than that of carbon dioxide. Explain why.
:::

## Warming

::: exercise exr:ghg-clouds (The range of the clouds) {level=2 kind=computation}
The report of 2021 gives the cloud feedback as $\qty{0.42}{W/(m^2 K)}$, with a 90 percent range of $-0.10$ to 0.94 (@sec:ghg-warming). Keep the other feedbacks of @eq:ghg-feedback-sum and the ERF of $\qty{3.93}{W/m^2}$. (a) Find $\lambda_\mathrm{c}$ and the ECS at each end of the range of the clouds. (b) The range of $\lambda_\mathrm{c}$ is the same on each side of 1.16. Is the range of the ECS the same on each side of $\qty{3.39}{K}$? Explain. (c) What cloud feedback would give an ECS of $\qty{5}{K}$?
:::

::: exercise exr:ghg-ramp (A forcing that grows steadily) {level=3 kind=derivation}
Let the forcing grow in a straight line, $\Delta F = rt$, from $\Delta T = 0$ at $t = 0$. (a) Show that $\Delta T = (r/\lambda_\mathrm{c})\left[t - \tau\left(1 - e^{-t/\tau}\right)\right]$ solves @eq:ghg-response, with $\tau = c_\mathrm{a}/\lambda_\mathrm{c}$. (b) For $t \gg \tau$, show that $\Delta T$ falls behind the equilibrium warming of the forcing of the moment by $r\tau/\lambda_\mathrm{c}$. (c) Take the rate of 2025 for carbon dioxide only, $r = \qty{0.0321}{W/m^2}$ a year (@sec:ghg-forcing), with $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$ and $\tau = \qty{8.0}{yr}$. Find the rate of warming per decade at long times and the lag of (b). (d) Find the rate per decade with the deep ocean of @eq:ghg-deep-ocean, $\lambda_\mathrm{c} + \kappa_\mathrm{o} = \qty{2.00}{W/(m^2 K)}$.
:::

::: exercise exr:ghg-imbalance (The feedback from the imbalance) {level=2 kind=data}
At any time, the heat that still flows in is $N = \Delta F - \lambda_\mathrm{c}\Delta T$. Over 2010 to 2019 the forcing was $\qty{2.42}{W/m^2}$ and the warming $\qty{1.03}{K}$, both counted from 1880 to 1900 (@sec:ghg-warming). (a) Take $N = \qty{1.05}{W/m^2}$, the mean of CERES over 2001 to 2022. Find $\lambda_\mathrm{c}$ and the ECS for the ERF of $\qty{3.93}{W/m^2}$. (b) Do the same with $N = \qty{1.33}{W/m^2}$, the mean over 2012 to 2022. (c) Give two reasons why these values may differ from the $\qty{1.16}{W/(m^2 K)}$ of @eq:ghg-feedback-sum.
:::

## The sky lab

::: exercise exr:ghg-setting (The emissivity setting) {level=2 kind=data}
Redo the night of 12 December in @sec:ghg-sky-lab, with $M_\text{b}(\qty{-35.4}{°C}) = \qty{53.50}{W/m^2}$, $M_\text{b}(\qty{17}{°C}) = \qty{148.05}{W/m^2}$ and $\sigma T_\text{air}^4 = \qty{401.9}{W/m^2}$. (a) One student leaves out the last term of @eq:ghg-sky-signal and takes $L_\text{z} = 0.95\,M_\text{b}(T_\text{r})$. Find $t_\text{z}$, $t_\text{F}$ and $F_\text{down}$. (b) A second student forgets the setting and takes $L_\text{z} = M_\text{b}(T_\text{r})$. Find $F_\text{down}$. (c) Compare both errors with the $\qty{336}{W/m^2}$ of the lab and with the $\qty{4}{W/m^2}$ that a reading $\qty{3}{K}$ off gives.
:::

::: exercise exr:ghg-hemisphere (From the zenith to the whole sky) {level=3 kind=computation}
@eq:ghg-flux-share gives the share $t_\text{F}$ of the window that the whole sky lets through. (a) Show that $t_\text{F} = 1$ for $t_\text{z} = 1$. (b) Why is the integrand zero at $\mu = 0$ when $t_\text{z} < 1$? (c) For $t_\text{z} = 0.5$, evaluate the integral by Simpson's rule with four strips of width $h = 0.25$: $(h/3)[f_0 + 4f_1 + 2f_2 + 4f_3 + f_4]$. Compare with @tbl:ghg-lab-flux. (d) Find the power $n$ for which $t_\text{z}^n = t_\text{F}$ at $t_\text{z} = 0.5$, and say what it means for the slant paths.
:::

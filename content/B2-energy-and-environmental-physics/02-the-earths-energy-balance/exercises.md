---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $S_0 = \qty{1361}{W/m^2}$ and $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$ unless the problem says otherwise. A value marked as a model value is a round number for a model, not a measurement.

## Sunlight and albedo

::: exercise exr:ebl-mars (The sunlight of Mars) {level=1 kind=computation}
Mars is at a mean distance of 1.524 au from the Sun. (a) Find the flux of sunlight at the distance of Mars. (b) Find the mean insolation over the sphere of Mars. (c) Take the albedo of Mars as 0.25, and find the sunlight that it absorbs on the mean square metre.
:::

::: exercise exr:ebl-orbit (Nearest and farthest) {level=1 kind=computation}
@fig:ebl-ex-orbit shows the orbit of the Earth. The Earth is 0.983 au from the Sun in early January and 1.017 au in early July. (a) Find the flux of sunlight at the top of the air at both distances. (b) Find by how many percent the January flux is larger. (c) Find the emission temperature of the Earth, with $\alpha = 0.291$, for each flux, as if the Earth came into balance at once. (d) Explain why January is still winter in Hanoi.
:::

::: figure fig:ebl-ex-orbit {fig=b2-02-ex-orbit width=0.7}
The orbit of the Earth with the Sun at one focus, nearest in January and farthest in July. The ellipse is drawn far longer than it is; the true orbit looks like a circle at this size.
:::

::: exercise exr:ebl-roof (A white roof and a black roof) {level=2 kind=computation}
@fig:ebl-ex-roof shows two flat roofs under the same sunlight, $\qty{800}{W/m^2}$. One is painted white, with $\alpha = 0.85$, and one is black, with $\alpha = 0.10$. (a) Find the sunlight that each roof absorbs on a square metre. (b) Each roof has an area of $\qty{100}{m^2}$. Find the difference of the absorbed power of the two roofs. Find also the difference of the energy over 6 hours of such sun, in kW h. (c) A roof loses heat to the air by convection at the rate $h(T - T_\text{air})$ per square metre, with $h = \qty{25}{W/(m^2 K)}$, a model value (T1, @def:htr-coefficient). Leave out the radiation and the heat that flows into the house, and find how far above the air each roof settles.
:::

::: figure fig:ebl-ex-roof {fig=b2-02-ex-roof width=0.7}
A white roof and a black roof in the same sunlight. The arrows that go back up have widths in proportion to the sunlight that each roof sends back. A drawing; the numbers are those of the problem.
:::

::: exercise exr:ebl-years (Twenty-two years of net flux) {level=2 kind=data}
@fig:ebl-ex-years gives the net flux into the Earth at the top of the air for each year from 2001 to 2022 [@loeb2018]. It is the incoming sunlight less the outgoing sunlight and infrared. (a) Read from the figure the years of the lowest and the highest net flux, and the mean of the 22 years. (b) The surface of the Earth is $\qty{5.101e14}{m^2}$. Find the energy that the Earth gained over the 22 years, with a year of $\qty{3.156e7}{s}$. (c) Take 90 percent of this energy as stored in the ocean, of mass $\qty{1.4e21}{kg}$ and specific heat capacity $\qty{4.0}{kJ/(kg.K)}$, both model values. Find the rise of the mean temperature of the whole ocean.
:::

::: figure fig:ebl-ex-years {fig=b2-02-ex-years width=0.9}
The net flux into the Earth at the top of the air for each year from 2001 to 2022, from CERES [@loeb2018]. The dashed line is the mean of the 22 years.
:::

## Radiative equilibrium

::: exercise exr:ebl-quarter (The quarter power) {level=2 kind=derivation}
(a) From @eq:ebl-te, show that a small change of the solar irradiance gives $\Delta T_\mathrm{e}/T_\mathrm{e} = \tfrac14 \Delta S_0/S_0$. (b) Show that a small change of the albedo gives $\Delta T_\mathrm{e}/T_\mathrm{e} = -\tfrac14 \Delta\alpha/(1-\alpha)$. (c) The Sun grows brighter by 1 percent. Find the rise of the albedo of the Earth, from 0.291, that would keep $T_\mathrm{e}$ the same.
:::

::: exercise exr:ebl-halves (A planet of two halves) {level=2 kind=computation}
@fig:ebl-ex-halves shows a planet whose day half is at $\qty{300}{K}$ and whose night half is at $\qty{200}{K}$. Each half radiates as a black body. (a) Find the mean temperature of the planet. (b) Find the infrared flux of each half and the mean flux of the planet. (c) Find the temperature of a planet at one temperature that sends out the same mean flux. (d) Show that the results agree with @eq:ebl-means.
:::

::: figure fig:ebl-ex-halves {fig=b2-02-ex-halves width=0.8}
A planet with a day half at $\qty{300}{K}$ and a night half at $\qty{200}{K}$. The widths of the arrows are in proportion to the infrared flux of each half, $\sigma T^4$.
:::

::: exercise exr:ebl-snowball (A white Earth) {level=3 kind=estimation}
Suppose ice covered the whole Earth, so that its albedo rose to 0.6, a model value. (a) Estimate its emission temperature under the present Sun. (b) Estimate by what factor the Sun would have to brighten to bring $T_\mathrm{e}$ back to its present value. (c) Say why, once the Earth is white, it could stay white even if the Sun brightened a little.
:::

## Planets, heat capacity and the lab

::: exercise exr:ebl-depth (Ponds, soil and seas) {level=1 kind=computation}
Take $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$ and, for water, $\rho c = \qty{4.18e6}{J/(m^3 K)}$. (a) Find the climate heat capacity and the relaxation time of a pond $\qty{2}{m}$ deep, in days. (b) Do the same for a layer of ocean $\qty{200}{m}$ deep, in years. (c) Heat reaches about $\qty{1}{m}$ into wet soil in a season. Take $\rho c = \qty{2.5e6}{J/(m^3 K)}$ for the soil, a model value, and find its relaxation time in days. (d) Say why the land warms and cools faster than the sea through the year.
:::

::: exercise exr:ebl-step-read (Reading a step response) {level=2 kind=data}
@fig:ebl-ex-step shows how a model planet warms after its absorbed sunlight rises by a step of $\Delta F = \qty{2.0}{W/m^2}$. Its mixed layer is water, with $\rho c = \qty{4.18e6}{J/(m^3 K)}$. (a) Read the final warming $\Delta T_\infty$ and the relaxation time $\tau$ from the figure. (b) Find $\lambda_\mathrm{c}$ of the planet. (c) Find its climate heat capacity $c_\mathrm{a}$, and the depth of its mixed layer. (d) Compare $\lambda_\mathrm{c}$ with the $\qty{3.78}{W/(m^2 K)}$ of a black body at $\qty{255.4}{K}$, and say what the difference means for the warming.
:::

::: figure fig:ebl-ex-step {fig=b2-02-ex-step width=0.9}
The warming of a model planet after its absorbed sunlight rises by $\qty{2.0}{W/m^2}$ at $t = 0$. The curve follows @eq:ebl-relax.
:::

::: exercise exr:ebl-relax-proof (The solution of the warming equation) {level=2 kind=derivation}
(a) Show that $\Delta T(t) = (\Delta F/\lambda_\mathrm{c})(1 - e^{-t/\tau})$ with $\tau = c_\mathrm{a}/\lambda_\mathrm{c}$ solves $c_\mathrm{a}\,\mathrm{d}\Delta T/\mathrm{d}t = \Delta F - \lambda_\mathrm{c}\Delta T$ with $\Delta T(0) = 0$. (b) Show that the slope at $t = 0$ is $\Delta F/c_\mathrm{a}$, and so does not depend on $\lambda_\mathrm{c}$. (c) Show that half of the final warming is reached at $t = \tau \ln 2$, and find this time for the mixed layer of $\qty{70}{m}$, with $\tau = \qty{2.46}{yr}$.
:::

::: exercise exr:ebl-ice (The ice that the heat melted) {level=2 kind=context}
From 1971 to 2020 the Earth gained $\qty{381}{ZJ}$, and about 4 percent of it melted ice [@vonschuckmann2023]. (a) Find the energy that melted ice. (b) Take the latent heat of melting as $\qty{3.34e5}{J/kg}$, and find the mass of ice at $\qty{0}{°C}$ that this energy melts. (c) Find the mean mass melted in a year. (d) Suppose all of this ice had stood on land. Take the area of the ocean as $\qty{3.61e14}{m^2}$, a model value, and find how far the sea would rise.
:::

::: exercise exr:ebl-hazy (A hazy noon) {level=2 kind=data}
The lab of @sec:ebl-can-lab is repeated at noon on a hazy day, with the Sun at the same height, $\qty{78.5}{°}$. The can in the sun warms at $\qty{0.260}{K/min}$ and the can in the shade at $\qty{0.045}{K/min}$. (a) Use @eq:ebl-can with the values of the lab to find the direct sunlight. (b) Take $S_\text{top} = \qty{1361}{W/m^2}$, and find the share $k$ that one air mass lets through on this day. (c) Compare it with the $k = 0.72$ of the clear day of the sample record, and say why the can in the shade warms faster on the hazy day.
:::

::: exercise exr:ebl-deep-ocean (A deeper store) {level=3 kind=estimation}
The Earth gains about $\qty{1}{W/m^2}$. (a) Estimate the warming in ten years if all of this heat stayed in a mixed layer of $\qty{70}{m}$ over the whole Earth. (b) Estimate it again if the heat spread through the top $\qty{700}{m}$ of the ocean. (c) The surface of the Earth warmed by about $\qty{0.2}{K}$ a decade in these years, a round value. Say which estimate is closer, and what this tells you about where the heat goes.
:::

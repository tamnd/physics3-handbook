---
title: The layer model
---

Section 1 found that the air lets most sunlight through and absorbs most infrared. This section builds the simplest model with that property. It replaces the whole air by one thin sheet, and asks what temperature the ground must have for every part to be in balance.

## One black layer

Take a planet with a surface at the temperature $T_\mathrm{s}$. Above it hangs one layer of air at the temperature $T_\mathrm{a}$. The layer lets all sunlight through and absorbs all infrared, so for infrared it is a black body. Each square metre of the planet absorbs the mean flux of sunlight $F = (S_0/4)(1-\alpha)$ of @eq:ebl-balance, and all of it reaches the surface.

The layer is thin, so it has one temperature. It sends out $\sigma T_\mathrm{a}^4$ from each of its two faces, up to space and down to the ground. @fig:ghg-one-layer shows the four flows of infrared and the sunlight.

::: figure fig:ghg-one-layer {fig=b2-03-one-layer width=0.8}
The model with one layer. Sunlight $F$ passes the layer and is absorbed by the surface. The surface sends $\sigma T_\mathrm{s}^4$ up, and the layer absorbs all of it. The layer sends $\sigma T_\mathrm{a}^4$ up to space and the same down to the surface. The values are those of the Earth, in $\mathrm{W/m^2}$.
:::

In a steady state the energy that enters each part leaves it again. We write the balance for the planet as a whole, and for the layer.

- The planet. Only the layer sends infrared to space, so $\sigma T_\mathrm{a}^4 = F$.
- The layer. It absorbs $\sigma T_\mathrm{s}^4$ and sends out $2\sigma T_\mathrm{a}^4$, so $\sigma T_\mathrm{s}^4 = 2\sigma T_\mathrm{a}^4$.

The first balance says that the layer has the emission temperature, $T_\mathrm{a} = T_\mathrm{e}$. The second then gives
$$ T_\mathrm{s} = 2^{1/4}\,T_\mathrm{e} . $$ {#eq:ghg-one-layer}
The balance of the surface follows from the other two. It takes in $F$ from the Sun and $\sigma T_\mathrm{a}^4 = F$ from the layer, and sends out $\sigma T_\mathrm{s}^4 = 2F$.

::: example ex:ghg-one-layer (The Earth under one black layer)
Find the temperature of the surface and of the layer for the Earth, with $F = \qty{241.2}{W/m^2}$ and $T_\mathrm{e} = \qty{255.4}{K}$.

*Estimate.* The fourth root of 2 is about 1.2, so the surface is near $1.2 \times \qty{255}{K} \approx \qty{306}{K}$.

*Solution.* The layer is at $T_\mathrm{a} = T_\mathrm{e} = \qty{255.4}{K}$. By @eq:ghg-one-layer,
$$ T_\mathrm{s} = 1.1892 \times \qty{255.4}{K} = \qty{303.7}{K} . $$
The surface takes in $\qty{241.2}{W/m^2}$ of sunlight and $\qty{241.2}{W/m^2}$ of infrared from the layer, $\qty{482.5}{W/m^2}$ in all.

*Check.* A black body at $\qty{303.7}{K}$ sends out $\const{sigma} \times (\qty{303.7}{K})^4 = \qty{482.5}{W/m^2}$, which is $2F$.
:::

The surface is $\qty{48}{K}$ warmer than without the layer. Yet the planet still sends out the same $\qty{241.2}{W/m^2}$ to space, and its emission temperature is still $\qty{255.4}{K}$. The layer does not change the infrared that leaves. It changes where the infrared comes from: no longer from the ground, but from the colder layer above it.

The real surface of the Earth is at $\qty{288}{K}$, so one black layer warms it too much. Section 1 showed why: the air lets part of the infrared escape, in the window from $\qty{8}{µm}$ to $\qty{13}{µm}$.

::: definition def:ghg-greenhouse-effect (Greenhouse effect)
The **greenhouse effect** is the warming of the surface of a planet above its emission temperature. It comes from an atmosphere that lets sunlight through but absorbs infrared. The air sends part of the absorbed infrared back down, so the surface takes in more than the sunlight by itself. Its size is $T_\mathrm{s} - T_\mathrm{e}$, which is $\qty{33}{K}$ for the Earth.
:::

The name is old and a little wrong. A glass greenhouse stays warm in large part because its glass stops the warm air inside from rising away. The air of a planet has no lid, and its effect works through radiation.

## A grey layer

A better model lets the layer absorb only a share $\varepsilon$ of the infrared of the ground. It lets the rest, $1-\varepsilon$, through to space. By Kirchhoff's law (Q1, @law:bbr-kirchhoff), a layer that absorbs the share $\varepsilon$ also has the emissivity $\varepsilon$. It sends out $\varepsilon\sigma T_\mathrm{a}^4$ from each face. A layer like this, with the same $\varepsilon$ at every infrared wavelength, is called grey.

::: definition def:ghg-layer-model (Layer model)
A **layer model** of an atmosphere replaces the air by one or more thin layers. Each layer lets all sunlight through and absorbs the share $\varepsilon$ of the infrared that falls on it. Each layer has one temperature, sends out $\varepsilon\sigma T^4$ from each face, and is in energy balance.
:::

@fig:ghg-grey-flows shows the flows. We write the two balances again.

- The planet. The infrared that leaves is the part of the ground that the layer lets through, and what the layer sends up: $(1-\varepsilon)\sigma T_\mathrm{s}^4 + \varepsilon\sigma T_\mathrm{a}^4 = F$.
- The layer. It absorbs $\varepsilon\sigma T_\mathrm{s}^4$ and sends out $2\varepsilon\sigma T_\mathrm{a}^4$, so $\sigma T_\mathrm{a}^4 = \sigma T_\mathrm{s}^4/2$.

::: figure fig:ghg-grey-flows {fig=b2-03-grey-flows width=0.85}
A grey layer with the absorptivity $\varepsilon$. It absorbs the share $\varepsilon$ of the infrared of the surface and lets $1-\varepsilon$ through. It sends $\varepsilon\sigma T_\mathrm{a}^4$ up and the same down. The values are for $\varepsilon = 0.763$, the layer that gives a surface at $\qty{288}{K}$, in $\mathrm{W/m^2}$.
:::

The temperature of the layer is again $2^{-1/4}$ times that of the surface, whatever $\varepsilon$ is. Put $\sigma T_\mathrm{a}^4 = \sigma T_\mathrm{s}^4/2$ into the balance of the planet:
$$ \sigma T_\mathrm{s}^4 \left(1 - \varepsilon + \frac{\varepsilon}{2}\right) = F , \qquad \sigma T_\mathrm{s}^4 = \frac{2F}{2-\varepsilon} . $$
With $F = \sigma T_\mathrm{e}^4$, the temperature of the surface is
$$ T_\mathrm{s} = T_\mathrm{e} \left(\frac{2}{2-\varepsilon}\right)^{1/4} . $$ {#eq:ghg-grey}
For $\varepsilon = 0$ the layer does nothing and $T_\mathrm{s} = T_\mathrm{e}$. For $\varepsilon = 1$ we are back at @eq:ghg-one-layer. Between them $T_\mathrm{s}$ rises steadily with $\varepsilon$, as @fig:ghg-grey shows.

::: figure fig:ghg-grey {fig=b2-03-grey width=0.85}
The temperature of the surface under a grey layer against its absorptivity $\varepsilon$, by @eq:ghg-grey, for $T_\mathrm{e} = \qty{255.4}{K}$. The lower curve is the temperature of the layer, $2^{-1/4}$ times that of the surface. The dashed lines mark the measured mean surface temperature of the Earth, $\qty{288}{K}$, which needs $\varepsilon = 0.763$.
:::

::: example ex:ghg-grey (The layer that gives the Earth its 288 K)
The mean surface temperature of the Earth is $\qty{288}{K}$ [@williams2024earth]. Find the $\varepsilon$ of the grey layer that gives it, the temperature of the layer, and the infrared that the layer sends down. Use $T_\mathrm{e} = \qty{255.4}{K}$.

*Estimate.* $\qty{288}{K}$ lies about two thirds of the way from $\qty{255}{K}$ to $\qty{304}{K}$, so $\varepsilon$ is near 0.7.

*Solution.* Solve @eq:ghg-grey for $\varepsilon$:
$$ \varepsilon = 2 - 2\left(\frac{T_\mathrm{e}}{T_\mathrm{s}}\right)^4 = 2 - \frac{2}{(288/255.4)^4} = 2 - \frac{2}{1.6170} = 0.763 . $$
The layer is at $T_\mathrm{a} = \qty{288}{K}/1.1892 = \qty{242.2}{K}$. It sends down
$$ \varepsilon\sigma T_\mathrm{a}^4 = 0.763 \times \const{sigma} \times (\qty{242.2}{K})^4 = \qty{148.8}{W/m^2} . $$

*Check.* The surface sends out $\sigma T_\mathrm{s}^4 = \qty{390.1}{W/m^2}$. It takes in $\qty{241.2}{W/m^2}$ of sunlight and $\qty{148.8}{W/m^2}$ from the layer, which add to $\qty{390.0}{W/m^2}$, the same within rounding. To space go $0.237 \times \qty{390.1}{W/m^2} = \qty{92.4}{W/m^2}$ from the ground and $\qty{148.8}{W/m^2}$ from the layer, $\qty{241.2}{W/m^2}$ in all.
:::

The grey layer explains the $\qty{33}{K}$ of Chapter 2 (@sec:ebl-planets). An air that absorbs about three quarters of the infrared of the ground is enough. It lets one quarter through to space, and warms the ground from $\qty{255}{K}$ to $\qty{288}{K}$. Near this value the surface is sensitive to $\varepsilon$: a rise of 0.01 in $\varepsilon$ warms it by about $\qty{0.6}{K}$ (@exr:ghg-slope).

The model does less well for the infrared that comes down. It gives $\qty{148.8}{W/m^2}$, but CERES finds $\qty{346.4}{W/m^2}$ (@sec:ghg-two-spectra). Most of the downward infrared reaching the real ground comes from the lowest air, which is nearly as warm as the ground. One layer at $\qty{242}{K}$ cannot stand for it.

## Many layers

Venus has an emission temperature of $\qty{226.6}{K}$ but a surface at $\qty{737}{K}$ (@tbl:ebl-planets). Even one black layer gives only $2^{1/4} \times \qty{226.6}{K} = \qty{269.5}{K}$. To warm the surface more, stack $n$ black layers above it, as in @fig:ghg-layers.

::: derivation der:ghg-layers (The surface under n black layers)
Number the layers from the top, $k = 1, 2, \ldots, n$, and call the surface layer $n+1$. Each layer absorbs all infrared, so each one sees only its two neighbours.

Look at the gap between layer $k$ and layer $k+1$ below it. In a steady state the net flow of energy up through each gap is the same, or energy would pile up between two gaps. All sunlight reaches the surface, so this net flow is $F$, the flow that leaves the top. Layer $k+1$ sends $\sigma T_{k+1}^4$ up through the gap, and layer $k$ sends $\sigma T_k^4$ down. So
$$ \sigma T_{k+1}^4 - \sigma T_k^4 = F . $$
Above the top layer there is only space, so $\sigma T_1^4 = F$. Each step down adds $F$. By induction, $\sigma T_k^4 = kF$ for every $k$: it holds for $k = 1$, and if it holds for $k$ then $\sigma T_{k+1}^4 = kF + F = (k+1)F$. The surface is layer $n+1$, so
$$ T_\mathrm{s} = (n+1)^{1/4}\,T_\mathrm{e} . $$ {#eq:ghg-layers}
For $n = 1$ this is @eq:ghg-one-layer.
:::

::: figure fig:ghg-layers {fig=b2-03-layers width=1}
Left: two black layers over a surface, with the net flow $F$ up through each gap. Right: the temperatures of the layers and of the surface for $n = 1$ to $4$, from @eq:ghg-layers with $T_\mathrm{e} = \qty{255.4}{K}$. The top layer is always at $T_\mathrm{e}$.
:::

Two black layers give the Earth a surface at $3^{1/4} \times \qty{255.4}{K} = \qty{336.1}{K}$, and four layers $\qty{381.9}{K}$. For Venus, $(737/226.6)^4 = 111.9$, so the model needs about 111 black layers. The air of Venus has a mass of $\qty{4.8e20}{kg}$, 94 times that of the air of the Earth. Of its molecules, 96.5 percent are carbon dioxide, so even a thin slice of it absorbs infrared strongly [@williams2024venus; @williams2024earth].

## What the model leaves out

The layer model gets the size of the effect right with few numbers, but it leaves out much of the real air.

- **Convection.** Warm air rises and water evaporates and condenses in clouds. At the real surface the sunlight and the downward infrared bring $\qty{163.9}{W/m^2} + \qty{346.4}{W/m^2} = \qty{510.3}{W/m^2}$, and the upward infrared takes $\qty{398.8}{W/m^2}$. Apart from the small imbalance of Chapter 2, the other $\qty{111.5}{W/m^2}$ leaves the ground as rising warm air and vapour.
- **A smooth fall of temperature.** The real air gets colder with height. The standard atmosphere cools by $\qty{6.5}{K}$ for each kilometre up to a height of $\qty{11}{km}$ [@ussa1976]. It is not a set of thin layers each at one temperature. The rest of the chapter uses this fall.
- **Sunlight in the air.** The air absorbs $\qty{77.6}{W/m^2}$ of sunlight (@sec:ghg-two-spectra). The model sends all of it to the ground (@exr:ghg-sun-layer).
- **One value of ε.** The real air is not grey, since it is almost black at some wavelengths and almost clear at others (@sec:ghg-absorbing-gases).

::: check chk:ghg-layer
1. In the model with one black layer, what is the temperature of the layer, and why?
2. A grey layer has $\varepsilon = 0.5$. Find $T_\mathrm{s}$ for $T_\mathrm{e} = \qty{255.4}{K}$.
3. Why does the infrared that leaves the planet not change when a layer is added?
:::

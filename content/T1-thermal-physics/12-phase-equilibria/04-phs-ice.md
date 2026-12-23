---
title: Ice under pressure
---

Squeeze most solids and they melt at a higher temperature. Ice does the opposite, and its line on @fig:phs-water-diagram leans to the left. This section finds that lean from @eq:phs-clapeyron and follows the line down to \qty{-22}{°C}. Then it tests three stories that lean on it: the skater, the glacier and the wire that cuts through a block of ice.

## The slope of the melting line

Why does ice float on its own melt? In ice Ih each molecule holds four neighbours by hydrogen bonds, at the corners of a tetrahedron. The lattice of hexagons that they build is open. In the liquid the bonds keep breaking and forming again, and the molecules pack closer. At the triple point a kilogram of ice fills $1/916.709 = \qty{1.09086e-3}{m^3}$ [@feistel2006], and a kilogram of water fills $1/999.793 = \qty{1.00021e-3}{m^3}$ [@wagner2002]. Melting therefore shrinks the volume by $\Delta v = \qty{-9.0652e-5}{m^3/kg}$, or 8.3 percent.

The latent heat of melting there is close to \qty{333.43}{kJ/kg} [@feistel2006]. With these numbers @eq:phs-clapeyron gives the slope of the line at the triple point:
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{333430}{273.16 \times (-9.0652 \times 10^{-5})} = \qty{-13.465}{MPa/K} . $$ {#eq:phs-melt-slope}
Turned over, each megapascal lowers the melting point by \qty{0.0743}{K}. The IAPWS equation of the line, fitted to measurements of the melting ice, has the slope \qty{-13.466}{MPa/K} at the same point [@iapws2011].

The chemical potentials tell the same story without the algebra. By @eq:phs-dmu, a rise of the pressure lifts the $\mu$ of each phase by $V_\mathrm{m}\,\mathrm{d}p$. Ice has the larger volume, so its $\mu$ rises more, and at the old melting point the liquid now wins. A lower temperature lifts both potentials again, the liquid's more, since the liquid has the larger entropy. At about \qty{0.074}{K} below the old point for each megapascal, the two meet again.

## The line down to ice III

@fig:phs-melting draws the whole line of ice Ih from the IAPWS equation. Near the triple point the straight line of @eq:phs-melt-slope follows it well, but lower down the two part. At \qty{-5}{°C} the ice needs \qty{60.0}{MPa} to melt, and at \qty{-10}{°C} it needs \qty{110.0}{MPa}. At \qty{251.165}{K}, or \qty{-21.985}{°C}, under \qty{208.566}{MPa}, the line meets ice III. That is the lowest temperature at which liquid water is stable at any pressure.

::: figure fig:phs-melting {fig=t1-12-melting width=1}
The melting line of ice Ih from the IAPWS equation [@iapws2011], with the temperature across and the pressure up. (a) The whole line, from the triple point to the point where ice Ih, ice III and liquid meet, at \qty{-21.985}{°C} and \qty{208.566}{MPa}. The dashed line has the slope of @eq:phs-melt-slope. (b) The first \qty{15}{MPa}, with the pressure under a skate, at the bed of a glacier \qty{1}{km} thick and at \qty{-1}{°C}.
:::

The line bends because both sides of @eq:phs-clapeyron change along it. As the two phases cool, the latent heat falls, since the liquid has the larger heat capacity. The liquid is also squeezed more than the ice, so the gap $\Delta v$ grows. Both make the slope shallower: \qty{-12.75}{MPa/K} at \qty{-1}{°C}, and \qty{-7.37}{MPa/K} where ice III begins. Ice III and the other high ices are denser than the liquid, so their lines lean to the right, as on @fig:phs-water-diagram.

::: example ex:phs-melt-pressure (Squeezing ice at -1 °C)
A block of ice at \qty{-1}{°C} is squeezed in a strong steel cylinder. Estimate from @eq:phs-melt-slope the pressure at which it starts to melt, and compare it with the IAPWS line.

*Solve.* From the triple point at \qty{273.16}{K} down to \qty{272.15}{K}, the temperature falls by \qty{1.01}{K}. With the slope of @eq:phs-melt-slope the pressure must grow by
$$ \Delta p = 13.465 \times 1.01 = \qty{13.60}{MPa} . $$
The \qty{612}{Pa} of the triple point adds nothing at this precision. So the ice starts to melt near \qty{13.6}{MPa}, or 134 atmospheres. On each square centimetre that is the weight of \qty{139}{kg}.

*Check.* The IAPWS line gives \qty{13.23}{MPa} [@iapws2011]. The straight line is 2.8 percent high, because the slope has already fallen to \qty{-12.75}{MPa/K} at \qty{-1}{°C}. With rounder values B1 found $\mathrm{d}T/\mathrm{d}p = \qty{-7.41e-8}{K/Pa}$, which also gives \qty{13.6}{MPa}.
:::

## The skater

Does the blade of a skate melt the ice under it? This story is still told, and the numbers of @fig:phs-melting test it. A skater of \qty{70}{kg} stands on one blade \qty{3}{mm} wide. A blade is curved along its length, so only about \qty{3}{cm} of it touches the ice. The pressure is then $70 \times 9.81/(0.003 \times 0.03) = \qty{7.6}{MPa}$, and it lowers the melting point by \qty{0.57}{K}.

Rinks are kept near \qty{-5}{°C}, where the ice needs \qty{60}{MPa} to melt, eight times more. A hard turn on \qty{1}{cm} of the blade gives \qty{23}{MPa}, which melts ice only down to \qty{-1.8}{°C}. Below \qty{-22}{°C} no pressure at all melts ice Ih, since its line ends there. Yet ice stays slippery in a cold winter. Two other causes carry the weight [@rosenberg2005]. Friction under a moving blade warms the ice and melts a thin film. And the surface of ice holds a thin layer that behaves like a liquid well below \qty{0}{°C}.

## The glacier

Pressure does matter at the bottom of a glacier, where the ice is thick and the margins are small. Under \qty{1000}{m} of ice the pressure is $917 \times 9.81 \times 1000 = \qty{9.00}{MPa}$, which lowers the melting point by \qty{0.67}{K}. Glaciologists use \qty{0.098}{K/MPa} in place of \qty{0.0743}{K/MPa}, because the water in a glacier holds dissolved air. That gives \qty{-0.88}{°C} at the bed [@cuffey2010].

In a temperate glacier the ice is at its melting point all through, so a film of water lies at its bed. The glacier then slides over the rock as well as flowing. Where it meets a small bump, the ice on the upstream side presses harder and melts. The water flows around the bump and freezes again on the downstream side, where the pressure is lower. The heat set free by the freezing flows back through the bump to melt more ice upstream. This melting and freezing again is called regelation. It moves the ice around small bumps, where the heat has a short way to go. Around large ones the ice flows instead.

## A wire through a block of ice

The same regelation lets a wire pass through a block of ice and leave the block whole (@fig:phs-wire). A steel wire \qty{0.5}{mm} thick hangs over a block \qty{5}{cm} wide, with \qty{5}{kg} at each end. Its pull of \qty{98.1}{N} rests on $0.5 \times 50 = \qty{25}{mm^2}$, a pressure of \qty{3.9}{MPa}. Under the wire the ice melts \qty{0.29}{K} below its normal melting point.

::: figure fig:phs-wire {fig=t1-12-wire width=1}
A wire through a block of ice. (a) A thin wire hangs over a block of ice at \qty{0}{°C} on two supports, with a weight at each end. After some hours the wire has passed through, and the block is still whole. (b) A section across the wire. The ice under the wire melts, and the water flows around it and freezes again above it. The latent heat of the freezing passes down through the wire to the melting ice.
:::

The water squeezed out from under the wire flows around it to the top. There it is back at the pressure of the air, and it freezes. The freezing above gives out the latent heat that the melting below takes in. That heat must cross the wire, so a copper wire cuts faster than a nylon line of the same size. The block must also be at its melting point. Ice from a freezer at \qty{-18}{°C} is not cut, since \qty{3.9}{MPa} lowers its melting point by only \qty{0.29}{K}. The wire waits until the block has warmed.

::: check chk:phs-ice
1. Why does the line between ice Ih and water lean to the left, while that of dry ice leans to the right?
2. By how much does the melting point fall under \qty{50}{MPa}, by the straight line of @eq:phs-melt-slope? Is the true fall larger or smaller?
3. Why can pressure not explain why ice is slippery at \qty{-10}{°C}?
4. A wire is hung over a block of ice that has come straight out of the freezer. Why does it not cut the block at once?
:::

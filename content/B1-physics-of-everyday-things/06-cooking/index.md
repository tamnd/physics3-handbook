---
title: Cooking
---

::: figure fig:cok-opening {fig=b1-06-opening width=1}
Three eggs of $\qty{60}{g}$ cut in half after 3, 6 and 9 minutes in boiling water, from the fridge at $\qty{4}{°C}$. The shaded layer is the part above $\qty{63}{°C}$, and the dashed circle is the edge of the yolk. The pictures are drawn from the model of @sec:cok-egg, not photographed: each egg is a sphere, and the colour marks the temperature, not the texture. The number under each egg is the temperature at its centre.
:::

Put an egg from the fridge into boiling water and take it out after three minutes. Cut it in half, and the outside is hot while the middle is still cold. Wait six or nine minutes, and the hot layer grows inward toward the yolk (@fig:cok-opening). The water outside is at $\qty{100}{°C}$ the whole time. The time goes into carrying heat from the shell to the centre.

So the question of this chapter is a question of size. If a small egg takes five minutes to boil, how long does an egg twice as wide take? Most people guess ten minutes. The answer is closer to twenty, and the reason is the same for a steak, a roast and a turkey. Heat moves into food by conduction, one small step at a time. The time it needs grows as the square of the distance.

First we describe the flow of heat through a pan and into food with the thermal conductivity. We also find how much energy food takes to warm. Then we write the energy balance of a thin slab and get the heat equation. From it comes the diffusion time $L^2/D$ and the square law, which we test on the roasting times of turkeys. Next we treat the egg as a sphere and find the time to set its centre, at sea level and on a mountain. After that the heat must cross the surface from air, water or oil, and the Biot number tells whether the surface or the inside sets the time. The microwave oven heats the water in the food itself, in hot spots set by a standing wave. A lab with eggs and a bar of chocolate measures the diffusivity and the speed of light.

## Goals

After this chapter you can:

- describe conduction with the thermal conductivity, find the heat flux through a pan, and find the energy to warm food from its heat capacity;
- get the heat equation from the energy balance of a slab, and combine $k$, $\rho$ and $c_p$ into the thermal diffusivity;
- explain from the units and from a change of scale why the cooking time grows as the square of the size;
- compute the time to cook the centre of an egg from the first term of the series for a sphere, and state its conditions;
- use the boiling point of water at a height to find how much longer an egg takes on a mountain;
- find the heat flux from a fluid with the heat transfer coefficient, and use the Biot number to decide whether the surface or the inside sets the time;
- explain the hot spots of a microwave oven with a standing wave, and find the power that the field puts into food;
- find the diffusivity from the cooked radius of eggs and the speed of light from the melted spots on a bar of chocolate, with their uncertainties.

## Are you ready?

This chapter uses Fourier's law from F3, the exponential and the logarithm, and power as energy per time. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:cok-ready
1. A wall of thickness $\qty{0.20}{m}$ has $\qty{10}{K}$ across it and conducts with $k = \qty{0.80}{W/(m K)}$. What is the heat flux through it? (F3, @eq:grd-fourier)
2. A cup of tea cools as $T = T_\mathrm{a} + (T_0 - T_\mathrm{a})\,e^{-t/\tau}$. After how many time constants is the difference $T - T_\mathrm{a}$ one tenth of its start? (F3, @eq:fod-cooling-solution)
3. Find $\ln 8$ and $e^{-2}$.
4. A kettle of $\qty{2.0}{kW}$ runs for $\qty{90}{s}$. How much energy does it give? (@eq:bdy-mean-power)
5. A ball has a mass of $\qty{60}{g}$ and the density $\qty{1000}{kg/m^3}$. What is its radius?
:::

## Predict

@fig:cok-predict shows two eggs of the same shape in the same pot of boiling water. The second egg is twice as wide as the first.

::: figure fig:cok-predict {fig=b1-06-predict width=0.7}
Two eggs of the same shape in a pot of boiling water. The egg on the right is twice as wide as the egg on the left, so it has eight times the mass. The small egg is cooked through in 5 minutes. The drawing is not to scale.
:::

Before you read on, write down your answer. Does the large egg need 10 minutes, 20 minutes or 40 minutes to cook through in the same way? Does it help to start the large egg at room temperature instead of from the fridge? @sec:cok-diffusion answers the first question, and @sec:cok-egg answers the second.

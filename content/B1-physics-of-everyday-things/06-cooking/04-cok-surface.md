---
title: The surface and the inside
---

You can hold your hand in an oven at $\qty{180}{°C}$ for a moment, but not in a pot of water at $\qty{100}{°C}$. The air is hotter, yet it is the water that burns you. So the temperature of the oven or the pot does not settle how fast food warms. Heat must first cross the surface, from the air, the water or the oil into the food. In this section we describe that step with one coefficient. Then we compare it with the conduction inside and find which of the two sets the pace.

## The heat transfer coefficient

A fluid brings heat to a surface by convection. Warm fluid flows past, and a thin layer next to the surface conducts the heat in. The flux grows with the difference of temperature between the fluid and the surface,
$$ q = h\,(T_\mathrm{f} - T_\mathrm{s}) , $$ {#eq:cok-surface-flux}
where $T_\mathrm{f}$ is the temperature of the fluid away from the food and $T_\mathrm{s}$ that of the surface. The *heat transfer coefficient* $h$ has the unit $\unit{W/(m^2 K)}$. It is not a property of a material. It depends on the fluid, on how fast it moves, and on whether it boils or condenses. For a body cooling in room air, @eq:cok-surface-flux is Newton's law of cooling of F3 (@eq:fod-cooling) for each square metre of surface.

Bergman and his colleagues give typical ranges [@bergman2011]. A gas that moves by itself gives 2 to $\qty{25}{W/(m^2 K)}$, and a liquid 50 to 1000. A fan or a pump raises these to 25 to 250 for a gas and 100 to 20000 for a liquid. Boiling and condensing give 2500 to 100000. @fig:cok-h shows the values that we use in the kitchen, which are model values inside these ranges. The value for still air comes from the body of @sec:bdy-keeping-warm. There convection and radiation together gave $\qty{7.9}{W/(m^2 K)}$.

::: figure fig:cok-h {fig=b1-06-h width=0.8}
The heat transfer coefficient $h$ in the kitchen, on a logarithmic axis. The values are model values inside the typical ranges of Bergman and his colleagues [@bergman2011]. They are still air 8, the air and walls of an oven 20, a fan oven 40, frying oil 400, boiling water 1500 and condensing steam 10000, in $\unit{W/(m^2 K)}$. The values for air include the radiation.
:::

::: example ex:cok-hand (A hand in the oven and in the pot)
Skin is at about $\qty{35}{°C}$. Find the heat flux into a hand in the air of an oven at $\qty{180}{°C}$ and in boiling water, at the first moment.

*Estimate.* The oven air is $\qty{145}{K}$ above the skin, and the water only $\qty{65}{K}$. But $h$ is 75 times larger in the water, so the water should win by a factor of about 30.

*Solution.* By @eq:cok-surface-flux with the values of @fig:cok-h,
$$ q_\mathrm{oven} = \qty{20}{W/(m^2 K)} \times \qty{145}{K} = \qty{2900}{W/m^2} , \qquad q_\mathrm{water} = \qty{1500}{W/(m^2 K)} \times \qty{65}{K} = \qty{9.75e4}{W/m^2} . $$
The water gives 34 times the flux of the oven air.

*Check.* These are the fluxes at the first moment. The skin then warms, and the flux falls in both. In the water it stays large, and the skin reaches a temperature that hurts within a second.
:::

## The Biot number

Heat that reaches food from outside takes two steps, one after the other. It crosses from the fluid to the surface, and it then conducts from the surface to the centre. Each step needs a difference of temperature to pass the flux $q$. At the surface the difference is $q/h$, by @eq:cok-surface-flux. Across a layer of thickness $R$ it is about $qR/k$, by @eq:cok-flux. The ratio of the second to the first is the **Biot number**,
$$ \mathrm{Bi} = \frac{hR}{k} , $$ {#eq:cok-biot}
with $R$ the radius of a sphere or the half thickness of a slab and $k$ the conductivity of the food. It is a pure number.

When $\mathrm{Bi}$ is large, the inside resists the flow more than the surface. Soon after the start the surface is near the temperature of the fluid, and the inside lags behind. The models of @sec:cok-diffusion and @sec:cok-egg hold the surface at the fluid temperature, so they need a large $\mathrm{Bi}$. For the egg of $\qty{60}{g}$ in boiling water, with $k = \qty{0.6}{W/(m K)}$,
$$ \mathrm{Bi} = \frac{\qty{1500}{W/(m^2 K)} \times \qty{0.0243}{m}}{\qty{0.6}{W/(m K)}} = 61 , $$
and the model of @sec:cok-egg is a good one.

When $\mathrm{Bi}$ is smaller than about 0.1, the surface resists the flow more than the inside. The inside then has nearly one temperature, and the body warms or cools as a whole. The flux of @eq:cok-surface-flux through its area $A$ warms its mass $m$, so $mc\,\mathrm{d}T/\mathrm{d}t = hA\,(T_\mathrm{f} - T)$. This is the equation of F3 (@eq:fod-cooling) with the time constant
$$ \tau = \frac{mc}{hA} , $$ {#eq:cok-lumped-tau}
and for a sphere, with $m/A = \rho R/3$, $\tau = \rho c R/(3h)$. @fig:cok-biot shows the temperature at the centre and at the surface for a small and a large Biot number.

::: figure fig:cok-biot {fig=b1-06-biot width=1 interactive=cok-biot}
The temperature at the centre (solid) and at the surface (dashed) of a sphere put into a fluid, against $Dt/R^2$. The curves come from the series for a sphere with the flux of @eq:cok-surface-flux at its surface. The quantity $\theta = (T - T_\mathrm{f})/(T_0 - T_\mathrm{f})$ is the part of the step still to come. (a) $\mathrm{Bi} = 0.1$: the centre and the surface fall together, close to Newton's law (dotted). (b) $\mathrm{Bi} = 10$: the surface soon gets near the temperature of the fluid, while the centre lags. Mind the different time axes. In the moving figure, sliders set $\mathrm{Bi}$ and $Dt/R^2$, both on logarithmic scales. The profile across the sphere goes from nearly flat at small $\mathrm{Bi}$ to steep at large $\mathrm{Bi}$.
:::

::: example ex:cok-pea (A pea in the pot and on the plate)
A pea has a radius of $\qty{4}{mm}$ and is 79 percent water, so by @eq:cok-mix its $c_p$ is $\qty{3660}{J/(kg K)}$. Take $\rho = \qty{1000}{kg/m^3}$, $k = \qty{0.6}{W/(m K)}$ and $D = \qty{1.5e-7}{m^2/s}$, model values. Find how fast it heats in boiling water and how fast it cools on a plate in still air.

*Estimate.* In the water $\mathrm{Bi}$ is large, and the time is a few times $R^2/(\pi^2 D)$, some tens of seconds. In the air it is small, and the time is set by $h$.

*Solution.* In boiling water, $\mathrm{Bi} = \qty{1500}{W/(m^2 K)} \times \qty{0.004}{m}/\qty{0.6}{W/(m K)} = 10$. Take the surface as held at $\qty{100}{°C}$. Then the time constant of @sec:cok-egg is $\tau = (\qty{0.004}{m})^2/(\pi^2 \times \qty{1.5e-7}{m^2/s}) = \qty{10.8}{s}$. By @eq:cok-egg-time a pea from the fridge has its centre at $\qty{85}{°C}$ after $\qty{10.8}{s} \times 2.549 = \qty{27.5}{s}$. On a plate in still air at $\qty{20}{°C}$, $\mathrm{Bi} = \qty{8}{W/(m^2 K)} \times \qty{0.004}{m}/\qty{0.6}{W/(m K)} = 0.053$. The pea cools as a whole, with
$$ \tau = \frac{\rho c_p R}{3h} = \frac{\qty{1000}{kg/m^3} \times \qty{3660}{J/(kg K)} \times \qty{0.004}{m}}{3 \times \qty{8}{W/(m^2 K)}} = \qty{610}{s} . $$
From $\qty{100}{°C}$ to $\qty{60}{°C}$ the step to the air falls from $\qty{80}{K}$ to $\qty{40}{K}$, which takes $\tau\ln 2 = \qty{423}{s}$, or 7 minutes.

*Check.* The same pea heats in half a minute and needs 7 minutes to cool to $\qty{60}{°C}$. In the water the inside sets the time, and in the air the surface does. The short calculation in the water is too short by about a fifth. At $\mathrm{Bi} = 10$ the surface is not held at $\qty{100}{°C}$ but stays a little below it, and the full series for a sphere gives about $\qty{33}{s}$. A wet hot pea also cools by evaporation, which the model leaves out, so a real pea cools faster.
:::

## A cup of tea

A cup of tea is a liquid, and currents in it mix it as it cools. Its temperature is nearly the same everywhere, although conduction would give a Biot number near 1. So the tea follows Newton's law of cooling, @eq:fod-cooling-solution. The simulated readings of the lab of F3 give a mug of hot water a time constant of 23 to 30 minutes (@lab:fod-cooling-mug). We take $\tau = \qty{25}{min}$ as a model value. A time constant found for an open mug already holds the heat lost by evaporation.

::: example ex:cok-tea (Milk first or milk last?)
A cup holds $\qty{0.25}{kg}$ of tea at $\qty{90}{°C}$ in a room at $\qty{20}{°C}$. You will add $\qty{0.025}{kg}$ of milk from the fridge at $\qty{5}{°C}$ and drink the tea after 10 minutes. Is the tea cooler if the milk goes in at the start or at the end?

*Estimate.* A hotter cup loses heat faster. The tea without milk stays hotter, so it loses more in the ten minutes. Milk last should give the cooler tea.

*Solution.* Take the milk with the heat capacity of the tea, so a mixture has the temperature $(m_1 T_1 + m_2 T_2)/(m_1 + m_2)$. The time constant grows with the mass at the same surface, if we leave out the heat capacity of the cup. So the mixture has $\tau = \qty{25}{min} \times 0.275/0.25 = \qty{27.5}{min}$. With the milk first, the tea starts at $(0.25 \times 90 + 0.025 \times 5)/0.275 = \qty{82.27}{°C}$. In 10 minutes the step to the room falls by $e^{-10/27.5} = 0.6951$, so the tea ends at $\qty{20}{°C} + \qty{62.27}{K} \times 0.6951 = \qty{63.29}{°C}$. With the milk last, the step falls by $e^{-10/25} = 0.6703$. The tea reaches $\qty{20}{°C} + \qty{70}{K} \times 0.6703 = \qty{66.92}{°C}$, and the milk brings it to $(0.25 \times 66.92 + 0.025 \times 5)/0.275 = \qty{61.29}{°C}$.

*Check.* Milk last gives tea cooler by $\qty{2.0}{K}$. Two causes have the same sign: the hotter tea loses heat faster, and the smaller mass cools faster. The second is the larger. With $\tau = \qty{25}{min}$ for both, the milk first would end at $\qty{61.74}{°C}$, so only $\qty{0.45}{K}$ of the $\qty{2.0}{K}$ comes from the first. @fig:cok-tea shows the two ways.
:::

::: figure fig:cok-tea {fig=b1-06-tea width=0.8}
The tea of @ex:cok-tea against the time, by Newton's law of cooling in a room at $\qty{20}{°C}$. With the milk first (solid) the tea drops to $\qty{82.3}{°C}$ at once and then cools with $\tau = \qty{27.5}{min}$. With the milk last (dashed) it cools from $\qty{90}{°C}$ with $\tau = \qty{25}{min}$ and drops at 10 minutes. The two end $\qty{2.0}{K}$ apart.
:::

## Frying, boiling and the crust

A boiled potato is soft all through, and a fried one has a crust. Water cannot heat food above $\qty{100}{°C}$, so the surface of a boiled potato stays wet and pale. Oil is at $\qty{180}{°C}$, and it has a smaller $h$, about $\qty{400}{W/(m^2 K)}$ as a model value. At the start, with the food at $\qty{20}{°C}$, boiling water gives $\qty{1500}{W/(m^2 K)} \times \qty{80}{K} = \qty{1.2e5}{W/m^2}$. The oil gives $\qty{400}{W/(m^2 K)} \times \qty{160}{K} = \qty{6.4e4}{W/m^2}$, half as much. Then the surface nears $\qty{100}{°C}$, and the flux of the water dies away. The oil still gives $\qty{400}{W/(m^2 K)} \times \qty{80}{K} = \qty{3.2e4}{W/m^2}$.

That heat boils the water at the surface of the food, and the steam leaves as the bubbles you see in the oil. To boil water at $\qty{100}{°C}$ takes $L_\mathrm{v} = \qty{2.26}{MJ/kg}$ [@lemmon2026]. If the whole flux went into steam, the food would lose $\qty{3.2e4}{W/m^2}/\qty{2.26e6}{J/kg} = \qty{0.0142}{kg/(m^2 s)}$ of water. A potato holds 79 percent water, $\qty{790}{kg}$ in each cubic metre. So a dry layer would grow inward at most at $\qty{0.0142}{kg/(m^2 s)}/\qty{790}{kg/m^3} = \qty{1.8e-5}{m/s}$, about $\qty{1.1}{mm}$ a minute. Real crusts grow more slowly. Part of the flux conducts inward, and the dry crust is full of pores, so it conducts poorly (@fig:cok-crust).

::: figure fig:cok-crust {fig=b1-06-crust width=0.85}
A slice through the surface of a potato in hot oil, not to scale. From the left come the oil at $\qty{180}{°C}$ with bubbles of steam and the dry crust above $\qty{100}{°C}$. Then come the front where the water boils at $\qty{100}{°C}$ and the moist inside below $\qty{100}{°C}$. The line shows the temperature across the slice.
:::

Once a layer is dry, it no longer holds the temperature at $\qty{100}{°C}$, so it heats further and browns. A crust needs a dry surface, and a dry surface needs more heat than conduction can carry inward. Boiling water cannot do this, and hot oil, a hot pan or the grill of an oven can.

::: check chk:cok-surface
1. Find the Biot number of the egg of $\qty{60}{g}$ in a fan oven, with $h = \qty{40}{W/(m^2 K)}$ and $k = \qty{0.6}{W/(m K)}$. Which step sets the pace?
2. A pea of radius $\qty{4}{mm}$ cools on a plate with $\tau = \qty{610}{s}$. What is $\tau$ for a pea twice as wide, by @eq:cok-lumped-tau?
3. Steam at $\qty{100}{°C}$ and boiling water both cook vegetables. Why do they take about the same time?
:::

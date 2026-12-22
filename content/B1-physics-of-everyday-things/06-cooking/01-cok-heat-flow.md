---
title: Heat flow in food
---

Every way of cooking puts heat into food from outside. The hob heats the pan, the pan heats the bottom of a steak, and the steak passes the heat inward. Each step has its own rate, and the slowest step sets the cooking time. In this section we describe the flow of heat through a solid and look at how well kitchen materials conduct. Then we find how much energy food needs to warm, and see that the energy is not what makes cooking slow.

## Fourier's law in a pan wall

Heat flows from hot to cold. Through a solid it flows by **conduction**: fast atoms pass energy to their slower neighbours, and nothing moves as a whole. F3 wrote the law of this flow with the gradient. The **heat flux** $\mathbf{q}$ is the energy that crosses a unit area in unit time, and $\mathbf{q} = -\lambda\nabla T$ (@eq:grd-fourier). The number $\lambda$ is the **thermal conductivity** of the material, in $\unit{W/(m K)}$.

Take the flat bottom of a pan, of thickness $d$ (@fig:cok-pan). The hob keeps its lower face at $T_1$, and the food keeps its upper face at $T_2$. In a steady state no heat is stored in the wall, so the same flux crosses every layer. Then the temperature falls along a straight line through the wall, the gradient is $(T_1 - T_2)/d$, and the flux is
$$ q = \lambda\,\frac{T_1 - T_2}{d} . $$ {#eq:cok-flux}
This holds for a steady flow through a flat wall with a constant $\lambda$, when the wall is thin compared with its width, so that the heat runs straight across.

::: figure fig:cok-pan {fig=b1-06-pan width=0.8}
The bottom of a pan in a section, with the hob below and the food above. The lower face is at $T_1$ and the upper face at $T_2$. The flux $q$ crosses the wall of thickness $d$, and the temperature in the wall falls along a straight line, shown on the right.
:::

::: example ex:cok-pan (The heat flux through a steel pan)
A pan of stainless steel has a bottom $\qty{3.0}{mm}$ thick. Its lower face is $\qty{20}{K}$ hotter than its upper face. Find the heat flux. Stainless steel has $\lambda = \qty{14.9}{W/(m K)}$ [@bergman2011]. A hob of $\qty{2.0}{kW}$ heats the pan through a circle of diameter $\qty{20}{cm}$. What difference across the bottom carries this flux?

*Estimate.* $15 \times 20 / 0.003 = 10^5$, so about $\qty{1e5}{W/m^2}$.

*Solution.* By @eq:cok-flux,
$$ q = \qty{14.9}{W/(m K)} \times \frac{\qty{20}{K}}{\qty{0.0030}{m}} = \qty{9.9e4}{W/m^2} . $$
The circle has the area $\pi \times (\qty{0.10}{m})^2 = \qty{0.0314}{m^2}$, so the hob gives $q = \qty{2000}{W}/\qty{0.0314}{m^2} = \qty{6.37e4}{W/m^2}$. By @eq:cok-flux the difference is
$$ T_1 - T_2 = \frac{qd}{\lambda} = \frac{\qty{6.37e4}{W/m^2} \times \qty{0.0030}{m}}{\qty{14.9}{W/(m K)}} = \qty{12.8}{K} . $$

*Check.* The units give $\unit{W/m^2}$ and $\unit{K}$. A difference of $\qty{12.8}{K}$ is less than the $\qty{20}{K}$ of the first part, and the flux of the hob is less too, as it must be. Aluminium has $\lambda = \qty{237}{W/(m K)}$, so the same bottom of aluminium needs only $\qty{0.81}{K}$. That is one reason why good pans have a layer of aluminium or copper: the heat spreads sideways before it reaches the food, and the hot spots over the flame even out.
:::

So the pan wall is not what slows cooking. A metal wall of a few millimetres carries the full power of a hob with a few kelvin across it. The slow step comes later, inside the food.

## Conductors and insulators in the kitchen

The conductivity of kitchen materials spans four powers of ten (@fig:cok-conductivity). Copper and aluminium conduct best. Steel is a few times worse, and stainless steel is worse again, because its added chromium and nickel scatter the electrons that carry heat in a metal. Glass, ice and water lie near $\qty{1}{W/(m K)}$. Wood and air are insulators.

::: figure fig:cok-conductivity {fig=b1-06-conductivity width=0.85}
The thermal conductivity of ten kitchen materials, on a logarithmic axis. Values near room temperature: water at $\qty{20}{°C}$ from the NIST WebBook, ice at $\qty{0}{°C}$, the rest near $\qty{300}{K}$ [@bergman2011; @lemmon2026]. Food sits near water, and the metals are hundreds of times better.
:::

Food is mostly water, so it conducts about as well as water. Muscle has $\lambda = \qty{0.41}{W/(m K)}$ and water $\qty{0.60}{W/(m K)}$, while the fat and the protein in meat conduct less [@bergman2011]. Air conducts 23 times worse than water. That is why a crust full of small holes, like the outside of bread, slows the heat that enters it. For the same reason a wooden spoon stays cool in a hot soup while a steel spoon does not.

## The heat capacity of food

Heat that flows into food warms it. To raise a mass $m$ by $\Delta T$, without a change of phase, takes the energy
$$ Q = mc\,\Delta T , $$ {#eq:cok-heat}
where $c$ is the **specific heat capacity** of the food, in $\unit{J/(kg K)}$. For a solid or a liquid at the pressure of the air we write $c_p$ for it. Water has a large value: $\qty{4184}{J/(kg K)}$ at $\qty{20}{°C}$ [@lemmon2026]. The rest of a food, its protein, fat, sugar and starch, has much less, near $\qty{1700}{J/(kg K)}$ as a model value. A food with the mass fraction $x_\mathrm{w}$ of water then has about
$$ c_p = x_\mathrm{w}\,c_{p,\mathrm{w}} + (1 - x_\mathrm{w})\,c_{p,\mathrm{d}} , $$ {#eq:cok-mix}
where $c_{p,\mathrm{w}}$ is the value for water and $c_{p,\mathrm{d}}$ the value for the dry part. This rule adds the parts by mass. It leaves out the heat taken to melt fat or to change the proteins, and it does not hold below $\qty{0}{°C}$, where the water freezes.

::: example ex:cok-egg-heat (The energy to cook an egg)
A raw egg is $\qty{76.15}{g}$ of water in each $\qty{100}{g}$ [@usda2019sr]. Find its specific heat capacity from @eq:cok-mix, with $c_{p,\mathrm{d}} = \qty{1700}{J/(kg K)}$. How much energy does an egg of $\qty{60}{g}$ take to warm from $\qty{4}{°C}$ to $\qty{85}{°C}$? A gas hob of $\qty{2.0}{kW}$ heats the pot with an efficiency of about 40 percent, a model value. How long would the hob need to supply this energy?

*Estimate.* Three quarters water and one quarter dry part gives about $\qty{3.6}{kJ/(kg K)}$. Then $0.06 \times 3600 \times 80 \approx \qty{17}{kJ}$, a few seconds of the hob.

*Solution.* By @eq:cok-mix,
$$ c_p = 0.7615 \times \qty{4184}{J/(kg K)} + 0.2385 \times \qty{1700}{J/(kg K)} = \qty{3590}{J/(kg K)} . $$
By @eq:cok-heat,
$$ Q = \qty{0.060}{kg} \times \qty{3590}{J/(kg K)} \times \qty{81}{K} = \qty{17.4}{kJ} . $$
The pot receives $0.40 \times \qty{2000}{W} = \qty{800}{W}$, so the time is $\qty{17400}{J}/\qty{800}{W} = \qty{22}{s}$.

*Check.* $c_p$ lies between the values of the dry part and of water, nearer to water, as it must. The egg needs the energy of $\qty{22}{s}$ of the hob, yet it takes many minutes to cook. Its water bath already holds this energy many times over.
:::

The same holds for a roast. A piece of meat of $\qty{1}{kg}$ with 70 percent water has $c_p = \qty{3440}{J/(kg K)}$ by @eq:cok-mix. Warming it from $\qty{5}{°C}$ to $\qty{60}{°C}$ takes $\qty{189}{kJ}$, which an oven of $\qty{2}{kW}$ supplies in about a minute and a half. A roast still needs an hour. So the time to cook is not set by the energy, nor by the power of the cooker. It is set by how fast heat can get from the surface to the centre. @sec:cok-diffusion finds that rate.

::: check chk:cok-heat-flow
1. A pan of copper, $\lambda = \qty{401}{W/(m K)}$, has a bottom $\qty{2.0}{mm}$ thick and carries $\qty{5.0e4}{W/m^2}$. What difference of temperature is across it?
2. Why does a crust that is full of air slow the heating of bread inside?
3. A potato is 79 percent water. Use @eq:cok-mix with $c_{p,\mathrm{d}} = \qty{1700}{J/(kg K)}$ to find its specific heat capacity.
:::

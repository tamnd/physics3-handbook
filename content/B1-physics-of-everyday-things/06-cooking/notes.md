---
title: Notes
---

## History

::: note {for=history}
**Fourier and the flow of heat.** How does heat move through a solid body? Fourier answered this question in 1822 with two laws. The flux of heat is in proportion to the gradient of the temperature. A small part of a body warms by what flows in minus what flows out. Together they give the heat equation of @sec:cok-diffusion. To solve it in a slab, Fourier wrote the start as a sum of sines and cosines, the series of @eq:cok-slab-series [@fourier1822].

**The physics of the egg.** A boiled egg has long been a test of the physics of cooking. Vega and Mercadé-Prieto put eggs in baths of $\qty{60}{°C}$ to $\qty{70}{°C}$ for long times and measured how the white and the yolk set. They compared the times with a model of conduction and found that the yolk sets over a narrow range of temperature [@vega2011].
:::

## Sources and further reading

- **Heat transfer.** Bergman and his colleagues give conduction in walls, slabs and spheres, with tables of the series solutions and the properties of materials [@bergman2011]. The text is for engineering courses and uses the calculus of this chapter.
- **The properties of water.** The NIST WebBook gives the density, the heat capacity, the conductivity and the boiling point of water at any temperature and pressure. Its values come from the formulation of Wagner and Pruss [@lemmon2026; @wagner2002].
- **Eggs.** Vega and Mercadé-Prieto describe the eggs of the water bath and the setting of the yolk [@vega2011]. The paper needs only the heat equation of this chapter.
- **Food composition.** The USDA tables give the water in each food and the masses of common portions [@usda2019sr].
- **The microwave oven.** Vollmer explains the oven for teachers, from the magnetron to the modes of the box, with simple experiments such as the bar of chocolate [@vollmer2004].
- **Water and microwaves.** Gezahegn and his colleagues measured the permittivity of water from $\qty{915}{MHz}$ to $\qty{2450}{MHz}$ and up to $\qty{120}{°C}$ [@gezahegn2021]. Their tables give the depth to which the waves reach.

## Model limits

- **Constant properties.** The heat equation of @sec:cok-diffusion takes $k$, $\rho$ and $c_p$ as constants. In real food they change as it cooks. Meat loses water and shrinks, and the proteins of an egg take a little heat as they set.
- **The surface temperature.** The models hold the surface at the temperature of the water. A cold egg first cools the water around it, and a pot that is too small may stop boiling for a while.
- **One material.** The model egg has one $D$ and no shell. The yolk has a smaller $D$ than the white, and the shell and its air cell slow the heat a little. Vega and Mercadé-Prieto found that an egg in a bath near $\qty{65}{°C}$ warms faster than such a model predicts [@vega2011].
- **Shape.** An egg is not a sphere and a steak is not an endless slab. A steak loses heat through its edges too, and an egg is longer than it is wide. The square law still holds for bodies of one shape.
- **The heat transfer coefficient.** @sec:cok-surface takes $h$ as a constant. In still air it grows a little with the difference of temperature, and in boiling it depends on the bubbles. The values of @fig:cok-h are model values inside wide ranges.
- **The model oven.** @fig:cok-hotspots adds two modes with equal power. A real oven runs many modes at once, and the food itself changes them, so the pattern of hot spots differs from oven to oven.
- **The lab.** The readings of @sec:cok-egg-lab are simulated from the model of @sec:cok-egg, so they cannot test it. Only eggs cooked in a real kitchen can.

## Uses today

- **Cooking in a water bath.** A bath held at the final temperature of the food lets the centre reach it without overcooking the outside. The time of @eq:cok-slab-time sets the shortest stay in the bath.
- **Food safety.** Tables of cooking and cooling times, such as those for turkeys in @sec:cok-diffusion, follow the square law. They are checked with thermometers at the centre.
- **Pans.** Makers put a layer of aluminium or copper in the bottom of a steel pan. In this layer the heat spreads sideways before it reaches the food.
- **Microwaves in food factories.** Large ovens at $\qty{915}{MHz}$ heat packed food to kill germs. The longer wavelength reaches deeper into the food [@gezahegn2021].

## Talk about it

- A recipe gives one time for a boiled egg. What should it also say, so that the time works in your kitchen?
- Is it better to cook a large roast at a lower oven temperature for longer? Use the erf profile of @sec:cok-diffusion to argue.
- Why might a cook on a high mountain use a pressure cooker?
- Should you put a single cup in the middle of the turntable or near its edge? Use @fig:cok-hotspots to argue.

## Where it goes

Food is mostly water, so the time to cook it is set by how fast heat diffuses. The time grows as the square of the size, over the diffusivity $D$. The same heat equation describes the cooling of a planet and the spread of dye in water, with other values of $D$. In A1 the light of the Sun leaves the core by a random walk. Its distance grows as the square root of the number of steps, the same square law. The next chapter asks at what temperature water boils and freezes, and how the pressure changes it.

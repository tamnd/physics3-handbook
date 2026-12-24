---
title: Radiation
---

Sit by a campfire on a cold night, and your face burns while your back freezes. The air between you and the fire is as cold as the air behind you. Now let somebody walk past the flames. For a moment the warmth on your face is gone, as if a lamp had been switched off. No flow of air starts and stops so fast. This heat comes straight from the embers, in lines, as light does.

## Every body glows

It is light, but of a kind that the eye does not see.

::: definition def:htr-radiation (Thermal radiation)
**Thermal radiation** is the electromagnetic radiation that a body sends out because of its temperature. It carries energy away from the body, and it needs no matter to travel in. Heat transfer by radiation is the net energy that bodies of different temperature exchange in this way.
:::

You do it too, and so do the chair, the wall and the ice in the freezer. How much a surface sends out depends on its temperature and on what it is made of. The law of Stefan and Boltzmann, which Q1 states and tests (@law:bbr-stefan), gives the power that leaves each square metre:
$$ M = \varepsilon \sigma T^4 , \qquad \sigma = \const{sigma} . $$ {#eq:htr-stefan}
Here $T$ is the absolute temperature. The *emissivity* $\varepsilon$ is a number between 0 and 1. A black body has $\varepsilon = 1$, and nothing at the same temperature sends out more. A wall at \qty{20}{°C} with $\varepsilon = 1$ would send out \qty{419}{W/m^2}, day and night. Why does it not cool down at once? Because the other walls send it the same amount.

The surface of the Sun sends out about 150000 times as much per square metre as the wall. The two also differ in the kind of light (@fig:htr-spectra). The peak of the Sun is at a wavelength of \qty{0.50}{\micro m}, in the middle of the visible light. A body at \qty{20}{°C} has its peak near \qty{10}{\micro m}, far in the infrared. Hardly any wavelength belongs to both. That is why the colour of a thing says little about its emissivity at room temperature. White paint throws back the light of the Sun, yet in the infrared it is almost black.

::: figure fig:htr-spectra {fig=t1-05-spectra width=0.9}
The radiation of a black body at \qty{5772}{K}, the temperature of the surface of the Sun, and at \qty{20}{°C}. The axis of the wavelength is logarithmic, and each curve is scaled to its own peak. The band marks the visible light.
:::

| Surface | $\varepsilon$ | Surface | $\varepsilon$ |
| --- | --- | --- | --- |
| water | 0.96 | red brick | 0.93 |
| white paper | 0.95 to 0.98 | wood | 0.80 to 0.90 |
| glass | 0.94 | rusted iron | 0.61 to 0.85 |
| white paint | 0.89 to 0.97 | polished stainless steel | 0.07 to 0.17 |
| black gloss paint | 0.90 | polished copper | 0.02 |

The table gives emissivities near room temperature [@lienhard2024, Table 10.1]. Almost everything in a house is nearly black in the infrared. The one great exception is bare, bright metal. By Kirchhoff's law (@law:bbr-kirchhoff) a surface absorbs at each wavelength the same share as it emits. A bright metal therefore sends out little and also takes in little. It reflects the rest, and works as a mirror for heat.

## The net flow

A body in a room gives and takes at the same time. Let it have the area $A$, the emissivity $\varepsilon$ and the temperature $T_\mathrm{s}$, and let the walls around it be large and at $T_\mathrm{w}$. The room is then filled with the radiation of a black body at $T_\mathrm{w}$, and the body absorbs the share $\varepsilon$ of it. The heat flow rate out of the body is the difference,
$$ \Phi = \varepsilon \sigma A \left(T_\mathrm{s}^4 - T_\mathrm{w}^4\right) . $$ {#eq:htr-radiation}
Both temperatures must be in kelvins, since a fourth power does not forgive another zero. The formula needs walls that are large compared with the body, and one emissivity over all the wavelengths that matter. In most rooms both conditions hold.

Fourth powers are awkward beside the plain differences of @eq:htr-fourier and @eq:htr-convection. But in a room the two temperatures are close to each other, and then we can do better.

::: derivation der:htr-linear (The radiative coefficient)
Write the difference of fourth powers as a product, $T_\mathrm{s}^4 - T_\mathrm{w}^4 = (T_\mathrm{s} - T_\mathrm{w})(T_\mathrm{s} + T_\mathrm{w})(T_\mathrm{s}^2 + T_\mathrm{w}^2)$. Let $T_\mathrm{m}$ be the mean of the two temperatures. The second factor is $2T_\mathrm{m}$. When the two differ by little, the third is close to $2T_\mathrm{m}^2$. So
$$ \Phi \approx h_\mathrm{r} A\,(T_\mathrm{s} - T_\mathrm{w}) , \qquad h_\mathrm{r} = 4\varepsilon\sigma T_\mathrm{m}^3 . $$ {#eq:htr-linear}
:::

::: lean der:htr-linear
Lean checks the algebra of this derivation for $T_\mathrm{m} \ne 0$. It shows that the exact flow is $h_\mathrm{r} A(T_\mathrm{s} - T_\mathrm{w})$ times $1 + \bigl((T_\mathrm{s} - T_\mathrm{w})/(2T_\mathrm{m})\bigr)^2$. So the size of the part left out is exact here, not an estimate.
:::

So near room temperature radiation behaves like convection, with the coefficient $h_\mathrm{r}$. For $\varepsilon = 0.9$ and $T_\mathrm{m} = \qty{293}{K}$ it is \qty{5.1}{W/(m^2 K)}. Add the \qty{2.5}{W/(m^2 K)} of the air beside a wall, and the sum is \qty{7.6}{W/(m^2 K)}. Its inverse is \qty{0.13}{m^2 K/W}, the resistance that the builders use indoors. We borrowed that number in @sec:htr-conduction, and now we know what is in it: two thirds radiation, one third convection.

::: example ex:htr-cold-wall (Cold walls in a warm room)
You sit in a room whose air is at \qty{20}{°C}. Your clothes are at \qty{27}{°C} outside, with $\varepsilon = 0.95$, and \qty{1.6}{m^2} of them face the walls. All three are model values. How much heat do you lose by radiation if the walls are at \qty{20}{°C}, and how much if they are bare brick at \qty{12}{°C}?

*Solve.* In kelvins the clothes are at \qty{300.15}{K} and the warmer walls at \qty{293.15}{K}. By @eq:htr-radiation,
$$ \Phi = 0.95 \times \const{sigma} \times \qty{1.6}{m^2} \times \left(300.15^4 - 293.15^4\right)\,\unit{K^4} = \qty{63}{W} . $$
With walls at \qty{285.15}{K} the same formula gives \qty{130}{W}.

*Check.* The linear form has $T_\mathrm{m} = \qty{296.65}{K}$ in the first case. Then $h_\mathrm{r} = \qty{5.6}{W/(m^2 K)}$, and $5.6 \times 1.6 \times 7 = \qty{63}{W}$ again. The air is the same in both rooms, yet the colder walls take twice as much. A body at rest makes only about \qty{100}{W}, so you shiver in air at \qty{20}{°C}. This is the reason why an old house can feel cold with the heating on.
:::

For hotter bodies the fourth power runs away from the straight line (@fig:htr-pan). An iron pan with a dull black oxide has $\varepsilon = 0.94$. At \qty{200}{°C} each square metre of it sends out \qty{2280}{W} more than it takes in. The straight line that fits at \qty{20}{°C} would give less than half of that. A polished steel pan at the same temperature, with $\varepsilon = 0.10$, gives only \qty{240}{W}. It keeps its heat longer, and your hand beside it notices little.

::: figure fig:htr-pan {fig=t1-05-pan width=0.85}
The net power that a square metre of a hot pan radiates into a kitchen at \qty{20}{°C}, against the temperature of the pan. The dashed line is the linear form of @eq:htr-linear for the black pan, with $T_\mathrm{m} = \qty{293}{K}$.
:::

A *thermos flask* uses the mirror. The vacuum between its two walls stops conduction and convection, but radiation crosses a vacuum with ease. For two parallel walls with the emissivity $\varepsilon$ each, the net flux density is $\sigma(T_1^4 - T_2^4)/(2/\varepsilon - 1)$, which @exr:htr-shield derives. With hot water at \qty{95}{°C} inside a room at \qty{20}{°C}, walls of $\varepsilon = 0.95$ would pass \qty{564}{W/m^2}. Bright metal with $\varepsilon = 0.10$ passes \qty{33}{W/m^2}.

## A thermometer that does not touch

Point an *infrared thermometer* at a pot, pull the trigger, and a number appears. Inside, a lens gathers the infrared of a small spot onto a sensor. The device turns the power into a temperature with the law of Stefan and Boltzmann, but it cannot know the emissivity. The maker sets it, most often to 0.95. For water, skin, food, wood and paint this is close enough.

Bright metal fools it. Take the polished steel pan with $\varepsilon = 0.10$, and let water at \qty{80}{°C} stand in it. The pan sends out only a tenth of what a black body would send. The other nine tenths that reach the lens are the reflected radiation of the kitchen (@fig:htr-ir-thermometer). In our simple model, with $T^4$ at all wavelengths, a device set to 0.95 shows \qty{28}{°C}. You would put your hand on that pan. The cure costs nothing: stick a piece of paper tape on the metal and read the tape, or read the water itself.

::: figure fig:htr-ir-thermometer {fig=t1-05-ir-thermometer width=0.95}
An infrared thermometer reads a steel pan of hot water at \qty{80}{°C}. (a) From bright metal the lens gets a little radiation of the pan and much reflected radiation of the room. (b) A piece of paper tape on the pan takes its temperature and sends out nearly the radiation of a black body.
:::

::: check chk:htr-radiation
1. The absolute temperature of a lamp filament rises by \qty{10}{\%}. By how many percent does its radiation grow?
2. A radiator of \qty{1.5}{m^2} with white paint, $\varepsilon = 0.92$, is at \qty{60}{°C} in a room at \qty{20}{°C}. Find its net radiation with @eq:htr-radiation.
3. On the evening of a hot day you stand near a wall. It feels warm on your cheek before you touch it. Why?
4. An emergency blanket is a thin foil with a bright metal film. Conduction through it is easy. How can it keep a person warm?
5. The infrared thermometer reads \qty{31}{°C} on a bright kettle of boiling water. What went wrong, and how do you get a true reading?
:::

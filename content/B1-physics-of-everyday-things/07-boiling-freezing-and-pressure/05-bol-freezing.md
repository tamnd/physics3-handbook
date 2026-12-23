---
title: Freezing, pressure and salt
---

Street sellers who make ice cream by hand pack the churn in crushed ice and a few handfuls of coarse salt. Try it with a can of soft drink. Packed in plain ice it cools slowly. Packed in ice with salt it is cold enough to drink in a few minutes, and frost grows on the outside of the can. Ice at $\qty{0}{°C}$ cannot cool anything below $\qty{0}{°C}$, so where does the cold come from? Pressure has moved the boiling point a long way. We first ask whether it moves the freezing point too, and then turn to salt.

## Pressure hardly moves the freezing point

The Clausius-Clapeyron equation (@eq:bol-cc-slope) came from the balance between water and its vapour. The same reasoning holds at any border between two phases. Along the line where ice and water live together, the temperature of melting changes with the pressure as
$$ \frac{\mathrm{d}T}{\mathrm{d}p} = \frac{T\,\Delta v}{\Delta h} , $$ {#eq:bol-clapeyron}
where $\Delta h$ is the latent heat of the change, the change of enthalpy of each kilogram, and $\Delta v$ is its change in volume. For boiling, $\Delta v$ is large, since a kilogram of steam fills more than a cubic metre. Putting $\Delta v \approx RT/(pM)$ and $\Delta h = L_\mathrm{v}$ in @eq:bol-clapeyron gives back @eq:bol-cc-slope.

For melting, $\Delta v$ is tiny, and it is negative. Water at $\qty{0.01}{°C}$ has the density $\qty{999.79}{kg/m^3}$ [@lemmon2026], while ice has $\qty{916.7}{kg/m^3}$ [@haynes2016]. A kilogram of ice takes $\qty{1.0909e-3}{m^3}$, and when it melts it shrinks to $\qty{1.0002e-3}{m^3}$. So $\Delta v = \qty{-9.07e-5}{m^3/kg}$, and with $\Delta h = L_\mathrm{f} = \qty{334}{kJ/kg}$,
$$ \frac{\mathrm{d}T}{\mathrm{d}p} = \frac{\qty{273.15}{K} \times (\qty{-9.07e-5}{m^3/kg})}{\qty{334e3}{J/kg}} = \qty{-7.41e-8}{K/Pa} . $$
One more atmosphere lowers the melting point by only $\qty{0.0075}{K}$. The pressure cooker adds an atmosphere and raises the boiling point by $\qty{20}{K}$. The same push moves the melting point by less than a hundredth of a kelvin. Squeezing ice does help it melt, because water takes less room than ice, but the effect is far too small to notice in a kitchen.

## Salt in the water

Salt does what pressure cannot. Sea water freezes near $\qty{-2}{°C}$, and the brine in an ice cream churn stays liquid far below that. To see why, look at the border between ice and water at $\qty{0}{°C}$ (@fig:bol-brine). Molecules leave the ice all the time, shaken loose by their motion, and molecules from the water join it. At $\qty{0}{°C}$ the two streams are equal, so the ice neither grows nor shrinks.

::: figure fig:bol-brine {fig=b1-07-brine width=1}
Ice and water at the melting point, drawn as dots, not to scale. (a) Pure water: as many molecules join the ice each second as leave it. (b) Salt water: ions take some places in the liquid, so fewer water molecules reach the ice, and more leave it than join it.
:::

Now dissolve some salt. Each grain splits into ions of sodium and chlorine, which spread through the water. They take some places next to the ice, so fewer water molecules arrive there each second. The ice itself holds no salt, and molecules leave it as fast as before. More leave than join, and the ice melts. To stop the melting we have to slow the leaving, which means cooling. The freezing point drops until the two streams are equal again.

The drop depends on how many particles are dissolved, not on what they are. Let $b$ be the amount of dissolved substance, in moles, for each kilogram of water. Each formula unit breaks into $i$ particles, so $i = 2$ for table salt. For weak solutions the balance of the two streams gives
$$ \Delta T_\mathrm{f} = i K_\mathrm{f}\, b , \qquad K_\mathrm{f} = \frac{R T_\mathrm{f}^2}{L_\mathrm{f}} , $$ {#eq:bol-freezing}
where $T_\mathrm{f} = \qty{273.15}{K}$ is the freezing point of pure water and $\Delta T_\mathrm{f}$ is the drop below it. You can derive it from the vapour pressure in @exr:bol-freezing-derive. With $L_\mathrm{f} = \qty{334}{kJ/kg}$, $K_\mathrm{f} = \qty{1.857}{K kg/mol}$.

::: definition def:bol-freezing-depression (Freezing-point depression)
The **freezing-point depression** $\Delta T_\mathrm{f}$ is the amount by which a dissolved substance lowers the freezing point of a liquid. In a weak solution it grows in proportion to the number of dissolved particles in each kilogram of the liquid, as in @eq:bol-freezing.
:::

::: example ex:bol-brine (Salt water for the churn)
A brine has 5 percent salt by mass, and another has 15 percent. Find the freezing point of each from @eq:bol-freezing, and compare with the data.

*Estimate.* One mole of salt, $\qty{58}{g}$, in a kilogram of water gives two moles of particles, so a drop near $2 \times \qty{1.9}{K}$. The first brine holds about that much salt, so it should freeze near $\qty{-4}{°C}$.

*Solution.* A kilogram of the first brine holds $\qty{0.050}{kg}$ of salt in $\qty{0.950}{kg}$ of water. With the molar mass $\qty{0.05844}{kg/mol}$,
$$ b = \frac{0.050}{0.950 \times \qty{0.05844}{kg/mol}} = \qty{0.9006}{mol/kg} . $$
Then $\Delta T_\mathrm{f} = 2 \times \qty{1.857}{K kg/mol} \times \qty{0.9006}{mol/kg} = \qty{3.34}{K}$, and the brine freezes at $\qty{-3.34}{°C}$. The second brine has $b = 0.15/(0.85 \times 0.05844) = \qty{3.0197}{mol/kg}$ and freezes at $\qty{-11.22}{°C}$ by the model. The measured freezing points are $\qty{-3.03}{°C}$ and $\qty{-11.03}{°C}$ [@bodnar1993].

*Check.* The model is $\qty{0.3}{K}$ too cold at 5 percent, an error of about a tenth. The ions pull on each other, so they act like fewer than two free particles each. The rule was made for weak solutions, and 5 percent is not weak.
:::

@tbl:bol-brine sets the model beside the data over the whole range. Up to 10 percent the model is too cold by about a tenth. Between 15 and 20 percent the two cross, and above that the data fall below the model. In strong brine each ion holds a shell of water molecules round it. That water is no longer free, so the salt acts as if it were dissolved in less water.

: Freezing point of salt water by @eq:bol-freezing and from the data [@bodnar1993]. {#tbl:bol-brine}

| Salt by mass (%) | $b$ (mol/kg) | Model (°C) | Data (°C) |
|---:|---:|---:|---:|
| 1 | 0.1728 | −0.64 | −0.57 |
| 3.5 | 0.6206 | −2.30 | −2.07 |
| 5 | 0.9006 | −3.34 | −3.03 |
| 10 | 1.9013 | −7.06 | −6.61 |
| 15 | 3.0197 | −11.22 | −11.03 |
| 20 | 4.2779 | −15.89 | −16.71 |

The same reasoning works at the other end. Dissolved particles take places at the surface of the water, so fewer molecules escape into the air, and $p_\mathrm{s}$ falls a little. The water has to be hotter to boil, by $\Delta T_\mathrm{b} = i K_\mathrm{b}\, b$ with $K_\mathrm{b} = R T_\mathrm{b}^2/L_\mathrm{v} = \qty{0.513}{K kg/mol}$. The constant is small because $L_\mathrm{v}$ is large. A pinch of salt in the pasta water hardly changes its boiling point (@mis:bol-pasta-salt).

## Ice and salt

We can now answer the can in the ice. Crushed ice is always wet on its surface. Salt dissolves in this thin film and makes a strong brine, whose freezing point lies far below $\qty{0}{°C}$. The ice touching the brine is now warmer than the freezing point of the liquid around it, so it melts.

Melting needs $L_\mathrm{f}$ for each kilogram, and nothing supplies it from outside fast enough. So the heat comes from the ice, the brine and the can, and all of them cool. The colder the mix, the more salt it takes to keep the brine liquid, and the more ice dissolves into it. The fall stops when the brine holds as much salt as it can at that temperature.

@fig:bol-freezing shows where this happens. The freezing point falls as the salt grows, until the curve meets a flat line at $\qty{-21.2}{°C}$ and 23.2 percent salt [@bodnar1993]. Below this point no liquid can exist: the brine freezes all at once into a mix of ice and salt crystals.

::: definition def:bol-eutectic (Eutectic point)
The **eutectic point** of two substances is the lowest temperature at which a liquid mix of them can exist, together with its make-up. For salt and water it is $\qty{-21.2}{°C}$ at 23.2 percent salt by mass.
:::

::: figure fig:bol-freezing {fig=b1-07-freezing width=0.85}
The freezing point of salt water against the salt by mass. The solid curve is a fit to measured data [@bodnar1993], and the dashed curve is the model of @eq:bol-freezing. The curve ends at the eutectic point, $\qty{-21.2}{°C}$ and 23.2 percent salt. Below the curve, ice forms in the brine. Below the line at $\qty{-21.2}{°C}$, the whole mix is solid ice and salt.
:::

A mix of ice and salt therefore cools towards $\qty{-21.2}{°C}$. In a real bowl it stops a few kelvins short, because heat leaks in from the air and the hands. That is cold enough to freeze ice cream, which is mostly water with sugar and fat dissolved in it. The same physics clears icy roads in cold countries. Salt cannot melt ice below $\qty{-21.2}{°C}$, and well above that it works slowly, so in hard frost the roads get sand instead.

::: check chk:bol-freezing
1. A pressure of ten atmospheres pushes on ice. By how much does its melting point change, and in which direction?
2. Find the freezing point of brine with 10 percent salt by mass from @eq:bol-freezing. Is the model too warm or too cold here?
3. Why can a mix of ice and salt not cool below $\qty{-21.2}{°C}$?
:::

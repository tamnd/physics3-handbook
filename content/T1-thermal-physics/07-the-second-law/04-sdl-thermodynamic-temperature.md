---
title: The thermodynamic temperature
---

Chapter 1 built its scale of temperature on a gas. A gas thermometer fails below about \qty{1}{K}, where helium condenses, and above about \qty{1400}{K}, where the bulb softens. Even inside that range, the scale needs a limit of low filling to free it from the gas. Carnot's theorem offers something better: a ratio that belongs to no substance at all.

## A ratio that belongs to no substance

Take two reservoirs and any reversible engine between them. By part (b) of @thm:sdl-carnot, the efficiency is the same for every such engine, so the ratio $Q_\mathrm{c}/Q_\mathrm{h}$ is too. It depends on the two reservoirs and on nothing else. Label each reservoir by the reading $\theta$ of any thermometer, even a poor one of mercury. Then the ratio is some function of the two readings, $Q_\mathrm{c}/Q_\mathrm{h} = F(\theta_\mathrm{h}, \theta_\mathrm{c})$.

Can that function be any function at all? Three reservoirs and two engines show that it cannot.

::: derivation der:sdl-ratio (The ratio of the heats splits into two)
Take three reservoirs with the readings $\theta_1 > \theta_2 > \theta_3$. A reversible engine A works between the first two. It takes $Q_1$ at $\theta_1$ and gives $Q_2$ at $\theta_2$, so $Q_2/Q_1 = F(\theta_1, \theta_2)$. A second reversible engine B takes the same heat $Q_2$ at $\theta_2$ and gives $Q_3$ at $\theta_3$, so $Q_3/Q_2 = F(\theta_2, \theta_3)$.

The middle reservoir gains $Q_2$ and loses $Q_2$ in each cycle, so nothing about it changes. The pair is then one reversible engine between $\theta_1$ and $\theta_3$, and $Q_3/Q_1 = F(\theta_1, \theta_3)$. But $Q_3/Q_1$ is also the product of the two ratios, so
$$ F(\theta_1, \theta_3) = F(\theta_1, \theta_2)\, F(\theta_2, \theta_3) . $$
This holds for every $\theta_2$ between the other two. Hold $\theta_2$ at a fixed reference $\theta_0$ and write $\phi(\theta) = F(\theta_0, \theta)$, a function of one reading. A reversible engine can also run backward, which turns its ratio upside down, so $F(\theta_1, \theta_0) = 1/\phi(\theta_1)$. Hence
$$ \frac{Q_\mathrm{c}}{Q_\mathrm{h}} = F(\theta_\mathrm{h}, \theta_\mathrm{c}) = \frac{\phi(\theta_\mathrm{c})}{\phi(\theta_\mathrm{h})} . $$ {#eq:sdl-ratio}
The ratio of the heats is a ratio of one function at the two temperatures.
:::

::: lean der:sdl-ratio
Lean checks the last step of this derivation. It takes any $F$ that is never zero and obeys $F(\theta_1, \theta_3) = F(\theta_1, \theta_2)\,F(\theta_2, \theta_3)$. It shows that $F$ is a ratio of the values of one function at the two readings. That two engines in a row act as one is an assumption here.
:::

## The scale from the engine

The function $\phi$ grows with the temperature, since a reversible engine gives out less heat than it takes in. So $\phi$ can itself serve as a temperature, and it is the one that Thomson chose.

::: definition def:sdl-thermodynamic-temperature (The thermodynamic temperature)
The **thermodynamic temperature** $T$ is the temperature for which every reversible engine between two reservoirs has
$$ \frac{Q_\mathrm{c}}{Q_\mathrm{h}} = \frac{T_\mathrm{c}}{T_\mathrm{h}} , $$ {#eq:sdl-thermodynamic-temperature}
where $Q_\mathrm{h}$ is the heat taken in at $T_\mathrm{h}$ and $Q_\mathrm{c}$ the heat given out at $T_\mathrm{c}$. The unit is fixed by one choice: the kelvin of @sec:tem-absolute-zero.
:::

The definition fixes only ratios of temperatures, so one number must set the size of the step. Until 2019 that number was $T = \qty{273.16}{K}$ at the triple point of water, and since then it is the value of the Boltzmann constant. In principle you could measure the temperature of any body with a reversible engine between it and a cell at the triple point. Measure the two heats, $Q$ and $Q_\mathrm{tp}$, and
$$ T = \qty{273.16}{K} \times \frac{Q}{Q_\mathrm{tp}} . $$
No gas and no mercury appear, and no property of any substance, which is why the scale is called absolute.

::: example ex:sdl-boiling (The boiling point from a reversible engine)
A reversible engine works between water that boils at one standard atmosphere and a cell at the triple point of water. In each cycle it takes \qty{1000.0}{J} from the boiling water and gives \qty{732.1}{J} to the cell. Find the temperature of the boiling water, in kelvins and in degrees Celsius.

*Solve.* By @eq:sdl-thermodynamic-temperature, the boiling water is at
$$ T = \qty{273.16}{K} \times \frac{1000.0}{732.1} = \qty{373.12}{K} . $$
By @eq:tem-celsius, that is $373.12 - 273.15 = \qty{99.97}{°C}$.

*Check.* @sec:tem-absolute-zero gives about \qty{99.97}{°C} for the boiling point, measured with gas and other thermometers. The engine has the efficiency $1 - 732.1/1000.0 = 0.268$, the Carnot efficiency between these two temperatures. No real engine is reversible, so nobody measures a temperature this way. The engine is a thought measurement, and it fixes what the real thermometers try to read.
:::

## The same as the gas scale

Does this new $T$ agree with the $T$ of Chapter 1? Run one more reversible engine: the Carnot cycle of an ideal gas from @sec:eng-carnot. There the temperatures were those of the ideal-gas scale, and @eq:eng-carnot-ratio gave $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$ on that scale. Carnot's theorem says that every reversible engine has the same ratio. So the ratio of any two temperatures is the same on both scales, and both give \qty{273.16}{K} at the triple point. The two scales are one scale wherever a gas thermometer works.

That closes the promise of @sec:tem-gas-thermometer. The ideal-gas scale was a scale of one kind of substance, freed from each gas by a limit. The thermodynamic scale belongs to no substance, and the two agree. Every $T$ in Chapters 2 to 6 keeps its meaning, and from here on $T$ is the thermodynamic temperature. Below \qty{1}{K} and above \qty{1400}{K}, other thermometers take over, such as magnetic salts in the cold and the light of a hot body. Each is tied to $T$ through a law of physics, and checked against the gas scale where the ranges meet.

## The bottom of the scale

Line up reversible engines in a chain. The first takes $Q_\mathrm{h}$ from a hot reservoir at $T_\mathrm{h}$, and each one gives its waste heat to the next reservoir down. Choose the reservoirs so that every engine gives out the same work $w$. By @eq:sdl-thermodynamic-temperature, the heat at each reservoir is proportional to its temperature, with the factor $Q_\mathrm{h}/T_\mathrm{h}$. Each engine gives out $w$ less heat than it takes in, so its two temperatures differ by $T_\mathrm{h} w/Q_\mathrm{h}$. Equal work means equal steps of temperature, at every height on the scale. @fig:sdl-chain shows it, and the moving figure lets you choose $w$.

::: figure fig:sdl-chain {fig=t1-07-chain width=0.8 interactive=sdl-chain}
A chain of reversible engines. The first takes \qty{100}{J} at \qty{400}{K}, and each gives out \qty{20}{J} of work. The reservoirs below are at 320, 240, 160 and \qty{80}{K}, in equal steps, and the heats are 80, 60, 40 and \qty{20}{J}. A fifth engine would need a cold reservoir at \qty{0}{K}.
:::

How far down can the chain go? A fifth engine in @fig:sdl-chain would take \qty{20}{J} at \qty{80}{K} and give out \qty{20}{J} of work. Its cold reservoir would be at $T = 0$ and receive nothing. That engine would turn all its heat into work, which the Kelvin statement forbids. So no reversible engine can have a cold reservoir at $T = 0$, and no temperature on the scale is negative. The scale has a natural bottom, the absolute zero that @sec:tem-absolute-zero found at the end of a line of gas readings. Here it appears with no gas at all.

## Thomson's two scales

Thomson's first scale of 1848 rested on Carnot and the caloric [@thomson1848]. Suppose the heat that falls through an engine is all kept, as a fluid. Then the natural scale gives equal work for each degree of fall from the same heat. On that scale, \qty{-273}{°C} lay infinitely far down, and no zero existed [@chang2004]. Clausius showed in 1850 that the heat is not kept: part of it becomes the work [@clausius1850]. He kept Carnot's principle and gave up the caloric, and in 1851 Thomson did the same [@thomson1851]. In 1854 Joule and Thomson set the temperature proportional to the heats of a perfect engine [@joule1854]. That is @eq:sdl-thermodynamic-temperature, and it puts the zero near \qty{-273}{°C}. The kelvin of 2019 still rests on this scale, measured now through the Boltzmann constant.

::: check chk:sdl-thermodynamic-temperature
1. A reversible engine takes \qty{500}{J} from a body and gives \qty{300}{J} to a cell at the triple point of water. Find the temperature of the body.
2. Why does the definition of $T$ need a reversible engine? What would go wrong with a real engine?
3. In @fig:sdl-chain, let each engine give out \qty{25}{J}. Find the temperatures of the reservoirs, and the number of engines in the chain.
4. A gas thermometer filled with nitrogen and a reversible engine measure the same bath. Do they give the same reading? What must be done to the gas thermometer to make them agree?
:::

---
title: Calorimetry
---

No meter reads heat directly, so how do we measure the heat capacity of a copper block? We let the block warm a body whose heat capacity we know, such as water, and read a thermometer. This is **calorimetry**, the measurement of heat. Its tools are a vessel that keeps heat in, a thermometer and the first law.

## The method of mixtures

Put a few bodies at different temperatures together in a closed vessel. Heat flows from the hotter to the colder, until all of them reach one final temperature $T_\mathrm{f}$. Now suppose that no heat crosses the walls of the vessel and that no work is done. The first law then says that the internal energy of the whole stays the same. Body $i$ has the fixed heat capacity $C_i$ and starts at $T_i$. Its internal energy changes by $C_i(T_\mathrm{f} - T_i)$, and these changes add up to zero:
$$ \sum_i C_i \,(T_\mathrm{f} - T_i) = 0 . $$
Solve for $T_\mathrm{f}$:
$$ T_\mathrm{f} = \frac{\sum_i C_i T_i}{\sum_i C_i} . $$ {#eq:cal-mixture}
The final temperature is a mean of the starting temperatures, each weighted by its heat capacity. So it lies between the lowest and the highest of them, and the body with the largest $C$ pulls it hardest. For two bodies the rule reads: the heat lost by the hot body equals the heat gained by the cold one.

The rule holds under four conditions. No heat leaves or enters the vessel. No work is done, so a stirrer must turn slowly. Each $C_i$ stays fixed over its range of temperature. No body melts or boils, since @sec:cal-latent-heat shows that this takes heat with no change of temperature.

## The answer to the prediction

We can now answer the question of @fig:cal-predict. Each block has a mass of \qty{1}{kg}, so its heat capacity is its $c$ in joules per kelvin. Copper has \qty{385}{J/K}, and the water has \qty{4186}{J/K}. By @eq:cal-mixture,
$$ T_\mathrm{f} = \frac{385 \times 100 + 4186 \times 20}{385 + 4186} \,\unit{°C} = \qty{26.7}{°C} . $$
For aluminium, put 897 in place of 385, and $T_\mathrm{f} = \qty{34.1}{°C}$. The aluminium warms its water twice as much as the copper (@fig:cal-mixture). The two blocks have the same mass and the same temperature, yet aluminium has 2.3 times the specific heat capacity of copper. As it cools, it gives the water \qty{59}{kJ}, against \qty{28}{kJ} from the copper. If you guessed that the two warm the water alike, you took temperature for heat (@sec:cal-misconceptions).

::: figure fig:cal-mixture {fig=t1-04-mixture width=1 interactive=cal-mixture}
A block of \qty{1}{kg} at \qty{100}{°C} in \qty{1}{kg} of water at \qty{20}{°C}, with no heat lost. The block (dark) cools and the water (coloured) warms until both reach $T_\mathrm{f}$. (a) Copper ends at \qty{26.7}{°C}. (b) Aluminium ends at \qty{34.1}{°C}. The time scale is a sketch.
:::

Run the rule backward and it measures $c$. Drop a block of mass $m$ at $T_\mathrm{b}$ into water of heat capacity $C_\mathrm{w}$ at $T_\mathrm{w}$, and read $T_\mathrm{f}$. The heat that the water gains is the heat that the block loses, so
$$ c = \frac{C_\mathrm{w}\,(T_\mathrm{f} - T_\mathrm{w})}{m\,(T_\mathrm{b} - T_\mathrm{f})} . $$
The lab of @sec:cal-kettle-lab measures the $c$ of coins in this way.

## The vessel takes heat too

The water sits in a cup, with a thermometer and a stirrer in it. All of them warm with the water, so their heat capacity adds to the sum in @eq:cal-mixture. We often state the heat capacity $C_\mathrm{cal}$ of the vessel as a *water equivalent*. That is the mass of water $C_\mathrm{cal}/c$ that has the same heat capacity. An aluminium cup of \qty{0.20}{kg} has $C_\mathrm{cal} = \qty{179}{J/K}$, the same as \qty{43}{g} of water. In \qty{200}{g} of water such a cup is not a small effect. To measure $C_\mathrm{cal}$, pour a known mass of hot water into a known mass of cold water in the cup. Then use @eq:cal-mixture with $C_\mathrm{cal}$ as the unknown.

::: example ex:cal-tea (Milk in tea)
A mug holds \qty{0.25}{kg} of tea at \qty{85}{°C}. You add \qty{0.030}{kg} of milk at \qty{5}{°C}, from the fridge. Take $c = \qty{4186}{J/(kg.K)}$ for the tea and \qty{3930}{J/(kg.K)} for the milk. (a) Find the final temperature if the mug takes no heat. (b) The tea was poured into a ceramic mug of \qty{0.30}{kg} at \qty{20}{°C}, with $c = \qty{850}{J/(kg.K)}$. Find the final temperature now.

*Solve.* (a) The heat capacities are $0.25 \times 4186 = \qty{1046.5}{J/K}$ for the tea and $0.030 \times 3930 = \qty{117.9}{J/K}$ for the milk. By @eq:cal-mixture,
$$ T_\mathrm{f} = \frac{1046.5 \times 85 + 117.9 \times 5}{1046.5 + 117.9} \,\unit{°C} = \qty{76.9}{°C} . $$
(b) The mug adds $0.30 \times 850 = \qty{255}{J/K}$ at \qty{20}{°C}:
$$ T_\mathrm{f} = \frac{1046.5 \times 85 + 117.9 \times 5 + 255 \times 20}{1046.5 + 117.9 + 255} \,\unit{°C} = \qty{66.7}{°C} . $$

*Check.* Both answers lie between \qty{5}{°C} and \qty{85}{°C}, as a weighted mean must. The cold mug costs the tea \qty{10}{K}, more than the milk does. That is why some people warm the pot first.
:::

## The vacuum flask

A good calorimeter keeps heat in for the minutes that a measurement takes. The vacuum flask of James Dewar does this well. It has two walls of glass with a vacuum between them, so no air can carry heat across. The walls are silvered, so they reflect most of the heat that would cross as radiation. Chapter 5 treats these three ways for heat to travel.

A flask slows the loss of heat, but it does not stop it. Some heat still creeps along the glass at the neck and through the stopper, and a little crosses as radiation. Coffee in a good flask is still hot the next morning, but it is cooler than it was. In a school lab a cup of expanded polystyrene, with a lid, does a similar job for a few minutes.

## The cooling correction

During a mixture the heat leaks out while the block and the water are still evening out. So the highest reading falls short of the $T_\mathrm{f}$ of @eq:cal-mixture. A correction recovers most of the loss. Read the temperature every \qty{10}{s} for several minutes after the mixing. After the fast rise, the water cools slowly along a nearly straight line. Draw this line back to the moment of mixing, and read the temperature there. That is the temperature that the water would have reached if all the heat had moved at once, before any of it leaked.

@fig:cal-cooling shows the gain. Use the highest reading, \qty{33.2}{°C}, to find the $c$ of aluminium by the formula above. It gives \qty{827}{J/(kg.K)}, which is \qty{8}{\%} low. The corrected \qty{34.0}{°C} gives about \qty{890}{J/(kg.K)}, within \qty{1}{\%} of the value of the tables. The correction works well when the mixing is fast and the cooling slow, as here.

::: figure fig:cal-cooling {fig=t1-04-cooling width=1}
The cooling correction, on a model of a mixture in a cup that leaks heat. A block of aluminium of \qty{1}{kg} at \qty{100}{°C} goes into \qty{1}{kg} of water at \qty{20}{°C} at $t = \qty{60}{s}$. The highest reading is \qty{33.2}{°C}. The line drawn back from the slow cooling gives \qty{34.0}{°C} at the moment of mixing. With no loss, the water would reach \qty{34.1}{°C}.
:::

::: check chk:cal-calorimetry
1. You mix \qty{0.50}{kg} of water at \qty{80}{°C} with \qty{0.30}{kg} of water at \qty{20}{°C}. Find the final temperature.
2. A metal block of \qty{0.20}{kg} at \qty{100}{°C} goes into \qty{0.40}{kg} of water at \qty{20.0}{°C}. The mixture ends at \qty{23.6}{°C}. Find the specific heat capacity of the metal, and say which metal of @fig:cal-materials it could be.
3. Find the water equivalent of a steel cup of \qty{0.15}{kg}, with $c = \qty{449}{J/(kg.K)}$.
4. In @fig:cal-cooling, the highest reading is below the value with no loss. Does the correction raise or lower the value of $c$ that you find for the block?
:::

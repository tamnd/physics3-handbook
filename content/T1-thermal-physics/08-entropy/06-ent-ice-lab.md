---
title: "Lab: the entropy of melting ice"
---

A few cubes of ice keep a jug of lemonade cold through a long lunch. Cold water added in their place would be warm by the first course. The difference is the heat that ice takes in while it melts. You can measure that heat at home to a few per cent with a vacuum flask, a scale and one probe (@fig:ent-lab-setup). One division by the temperature then gives the entropy of melting, a number that the tables quote to five figures.

::: figure fig:ent-lab-setup {fig=t1-08-lab-setup width=0.95}
The kit of @lab:ent-ice-fusion, not to scale. (a) The cubes lie in a bowl until they are wet, and a towel dries them. (b) They drop into warm water in a vacuum flask, which stands on a kitchen scale. The probe goes through the stopper and is joined to an Arduino.
:::

::: lab lab:ent-ice-fusion (The entropy of melting ice) {kind=home kit=maker}
*Goal.* Melt five different masses of ice in warm water. Find the latent heat of fusion from the slope of a line, and from it the entropy of fusion. Then count the entropy that one run has made.

*Kit.* You need the vacuum flask of @lab:cal-kettle, whose heat capacity you know, a kitchen scale that reads to \qty{1}{g} and a kettle. Take the DS18B20 probe and the Arduino of @lab:tem-jar-zero. Add about \qty{0.5}{kg} of ice cubes, a bowl, a clean dry towel and a thermometer for the room.

*Steps.*

1. Put the cubes in the bowl and wait, for some twenty minutes, until each is wet all over and has lost its frost. Now the ice is at \qty{0}{°C}. Ice straight from the freezer is far colder and would spoil the result.
2. Mix hot and cold water to the start temperature of the table below. Weigh \qty{0.300}{kg} of it into the flask. Close the flask, swirl it for a minute and write down the temperature $T_1$.
3. Set the scale to zero with the flask on it. Take the cubes for this run, dry each with the towel, and drop them into the flask at once, without a splash. Read their mass $m$.
4. Close the flask and swirl it gently, with a reading every \qty{10}{s}. The temperature falls fast, then slowly. When it has stopped falling, write down the lowest value $T_\mathrm{f}$.
5. Open the flask and check that no ice is left. If there is some, close it and go on.
6. Empty the flask, and repeat steps 2 to 5 for the other masses. After the run with \qty{100}{g}, go on reading for ten more minutes, to see how fast the cold flask warms.

| Ice, about | Start at about |
| --- | --- |
| \qty{40}{g} | \qty{29}{°C} |
| \qty{60}{g} | \qty{32}{°C} |
| \qty{80}{g} | \qty{35}{°C} |
| \qty{100}{g} | \qty{37}{°C} |
| \qty{120}{g} | \qty{39}{°C} |

These starts are for a room at \qty{22}{°C}. Each run then begins about as far above the room as it ends below it. While the water is warm the flask loses a little heat, and while it is cold it takes a little in. The two errors partly cancel.

::: safety
Water from the kettle scalds, so pour the cold water first and add the hot water to it. Never put ice into a flask of hot water, because the glass inside may crack. Do not shake a closed flask of warm water hard: the air in it can push the stopper out. Wipe up spilled water at once, and keep it away from the Arduino and its cable.
:::
:::

## The latent heat

Let $C_\mathrm{fl}$ be the heat capacity of the flask and $m_\mathrm{w}$ the mass of the warm water. The water and the flask give out heat as they cool from $T_1$ to $T_\mathrm{f}$. It melts the ice, and it warms the water from the ice to $T_\mathrm{f}$. With $T_\mathrm{ice} = \qty{0}{°C}$,
$$ (m_\mathrm{w}c + C_\mathrm{fl})(T_1 - T_\mathrm{f}) = mL + mc\,(T_\mathrm{f} - T_\mathrm{ice}) . $$ {#eq:ent-lab-balance}
Move the last term to the left, and call the result $Q_\mathrm{melt}$, the heat that did the melting. It should be $mL$. A plot of $Q_\mathrm{melt}$ against $m$ is then a straight line through zero with the slope $L$.

*Simulated readings.* The readings below are simulated, not measured. They belong to a flask of \qty{30}{J/K} in a room at \qty{22.0}{°C}. A small flow of heat, \qty{0.1}{W} for each kelvin, leaks through its walls and stopper. Each temperature is rounded to the step of the probe, \qty{0.0625}{K} [@maxim2019ds18b20], and each mass to \qty{1}{g}.

| $m$ (g) | $T_1$ (°C) | $T_\mathrm{f}$ (°C) | $Q_\mathrm{melt}$ (kJ) |
| --- | --- | --- | --- |
| 41 | 29.6875 | 17.0625 | 13.30 |
| 60 | 32.2500 | 14.3125 | 19.47 |
| 81 | 34.7500 | 11.3750 | 26.20 |
| 99 | 36.7500 | 8.8125 | 32.27 |
| 121 | 39.1875 | 6.3125 | 39.07 |

Take the fourth run. The water and the flask have $0.300 \times 4186 + 30 = \qty{1285.8}{J/K}$, and they cooled by \qty{27.9375}{K}, so they gave out \qty{35.92}{kJ}. To warm \qty{99}{g} of new water to \qty{8.8125}{°C} took \qty{3.65}{kJ}. The rest, \qty{32.27}{kJ}, melted the ice.

The five points lie close to a line (@fig:ent-lab-curves). The least-squares slope is \qty{323(2)}{kJ/kg}, and the line passes zero ice at \qty{0.1}{kJ}, as good as zero.

::: figure fig:ent-lab-curves {fig=t1-08-lab-curves width=1}
Simulated readings of @lab:ent-ice-fusion. (a) The temperature in the flask during the run with \qty{99}{g} of ice. (b) The heat that melted the ice against the mass of the ice, for the five runs, with the least-squares line. Its slope is the latent heat.
:::

*What pulls the slope down.* Two small errors do not cancel, and both make $L$ too small. The first is the leak. The water is cold for most of a run, so heat comes in from the room and melts some of the ice for free. The ten extra minutes measure it. The cold flask warmed by \qty{0.46}{K}. With its \qty{1700}{J/K}, that is \qty{1.3}{W}. A run has about five such minutes, which makes \qty{0.4}{kJ} out of \qty{32}{kJ}, or \qty{1}{\%}. Put it back, and $L$ becomes \qty{327}{kJ/kg}. The second error is water on the ice. The scale counts it as ice, but it is melted already. A film only \qty{0.07}{mm} thick on a cube of \qty{25}{g} weighs \qty{0.4}{g}, which is \qty{1.5}{\%} of the cube. No towel takes all of it away, so the true $L$ may be up to \qty{5}{kJ/kg} higher. Together with the uncertain heat capacity of the flask, we state $L = \qty{327(6)}{kJ/kg}$.

## The entropy

The ice melted at \qty{273.15}{K}, so one kilogram of it gained
$$ \frac{L}{T} = \frac{\qty{327}{kJ/kg}}{\qty{273.15}{K}} = \qty{1.20(2)}{kJ/(kg.K)} . $$
This is the milestone of the book: the entropy of a change that you watched, from a kitchen scale and one thermometer. The accepted values are \qty{333.4}{kJ/kg} and \qty{1.221}{kJ/(kg.K)} [@feistel2006]. The lab lies \qty{2}{\%} below them, on the side where the wet film puts it.

How much entropy did the fourth run make? Count everyone who took part, as in @sec:ent-increase.

- The ice melted: $32\,270/273.15 = \qty{+118.1}{J/K}$.
- The water from it warmed to \qty{8.8125}{°C}: $0.099 \times 4186 \ln(281.96/273.15) = \qty{+13.2}{J/K}$.
- The warm water and the flask cooled: $1285.8 \ln(281.96/309.90) = \qty{-121.5}{J/K}$.

The sum is \qty{+9.8}{J/K}. It comes to only a twelfth of the first number, but it is there, and in each of the five runs it is positive. @fig:ent-lab-count shows how it grew while the ice melted. Most of it was made in the first minute, when the ice lay in water at \qty{37}{°C}. Heat that falls through a large difference of temperature makes the most entropy.

::: figure fig:ent-lab-count {fig=t1-08-lab-count width=0.9 interactive=ent-ice}
The entropy count for the run with \qty{99}{g} of ice, computed from the simulation. The ice and the water from it gain (above), the warm water and the flask lose (below), and the thick curve is the sum. It never turns down.
:::

::: check chk:ent-ice-lab
1. Why must the ice be wet before you dry it?
2. A run with \qty{80}{g} of ice cools the water and the flask, \qty{1286}{J/K} together, from \qty{35.0}{°C} to \qty{11.8}{°C}. Find the latent heat from this run.
3. You start all five runs at \qty{25}{°C}. In which direction does the leak push the slope, more than before or less?
4. Someone forgets the flask and takes $C_\mathrm{fl} = 0$. Does $L$ come out too large or too small, and by about how much?
:::

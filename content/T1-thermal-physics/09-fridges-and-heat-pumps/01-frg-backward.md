---
title: Engines run backward
---

A fridge and a heat pump are the same machine with a different job. Each takes heat from a cold body and gives heat to a warmer one, and each needs work to do it. They differ in which of the two heats you pay for. @fig:frg-energy-diagrams draws both as energy diagrams, in the style of @fig:eng-energy-diagram with every arrow turned round.

::: figure fig:frg-energy-diagrams {fig=t1-09-energy-diagrams width=1}
Energy diagrams for one cycle, with the arrows as wide as their energies. (a) A fridge takes in \qty{100}{J} of work, takes \qty{150}{J} of heat from its cold inside and gives \qty{250}{J} to the kitchen. (b) A heat pump takes in \qty{100}{J} of work, takes \qty{290}{J} of heat from the air outside and gives \qty{390}{J} to the house.
:::

In each cycle the machine takes the heat $Q_\mathrm{c}$ from the cold reservoir and the work $W_\mathrm{in}$, and gives the heat $Q_\mathrm{h}$ to the hot reservoir. All three are positive numbers, and the arrows give their directions. Over a whole cycle the machine returns to its first state, so the first law gives
$$ Q_\mathrm{h} = Q_\mathrm{c} + W_\mathrm{in} . $$ {#eq:frg-first-law}
In (a) of the figure, $250 = 150 + 100$, and in (b), $390 = 290 + 100$.

::: definition def:frg-cop (Fridge, heat pump and coefficient of performance)
A **refrigerator**, or fridge, is a cyclic machine that takes in work to move heat out of a cold space. A **heat pump** is the same kind of machine used to give heat to a warm space. The **coefficient of performance** $K$ is the energy that the machine delivers, divided by the work that it takes in:
$$ K_\mathrm{fr} = \frac{Q_\mathrm{c}}{W_\mathrm{in}} , \qquad K_\mathrm{hp} = \frac{Q_\mathrm{h}}{W_\mathrm{in}} . $$ {#eq:frg-cop}
:::

The ratio $K_\mathrm{fr}$ is the one that @eq:sdl-fridge-limit limits. A coefficient of performance is not an efficiency. An efficiency compares the work out with the heat in, and the first law keeps it below 1. A coefficient compares a heat with the work in, and nothing stops it from passing 1. The fridge of (a) has $K_\mathrm{fr} = 150/100 = 1.5$, and the heat pump of (b) has $K_\mathrm{hp} = 390/100 = 3.9$.

::: derivation der:frg-plus-one (The two coefficients differ by one)
Divide @eq:frg-first-law by $W_\mathrm{in}$:
$$ \frac{Q_\mathrm{h}}{W_\mathrm{in}} = \frac{Q_\mathrm{c}}{W_\mathrm{in}} + 1 , \qquad\text{so}\qquad K_\mathrm{hp} = K_\mathrm{fr} + 1 . $$ {#eq:frg-plus-one}
For one machine between the same two bodies, the heat out always beats the heat in by the work. The fridge of (a), used to warm the kitchen, would have $K_\mathrm{hp} = 2.5$.
:::

So a heat pump always gives more heat than the work that it takes in, even a poor one. An electric heater turns each joule of electrical energy into one joule of heat, so it is a heat pump with $K_\mathrm{hp} = 1$ and $Q_\mathrm{c} = 0$. Any machine that takes some heat from the cold air does better.

::: example ex:frg-kitchen (The heat from a kitchen fridge in a day)
A fridge uses \qty{0.80}{kW.h} of electrical energy in a day, by the meter at its plug. Its coefficient is $K_\mathrm{fr} = 1.5$. Find the heat that it takes from its inside in a day, and the heat that it gives to the kitchen, as a mean power.

*Solve.* Nearly all of the electrical energy becomes work on the fluid of the fridge, so $W_\mathrm{in} = \qty{0.80}{kW.h}$. By @eq:frg-cop, $Q_\mathrm{c} = 1.5 \times 0.80 = \qty{1.20}{kW.h}$. By @eq:frg-first-law, $Q_\mathrm{h} = 1.20 + 0.80 = \qty{2.00}{kW.h}$, which is \qty{7.2}{MJ}. Spread over the \qty{86400}{s} of a day, that is $7.2 \times 10^6/86400 = \qty{83}{W}$.

*Check.* The fridge warms the kitchen like a lamp of \qty{83}{W} that never goes off. The heat that it takes from its inside leaked in through its walls and its door seals, from the same kitchen.
:::

## The open door

@ex:frg-kitchen holds the answer to the Predict. With the door open, the inside of the fridge is part of the kitchen. The fridge takes heat from the air of the kitchen, and the coils at its back give that heat back to the same air, together with the work. Each joule of electrical energy that the fridge takes from the mains ends as a joule of heat in the room. @fig:frg-fridge-door draws the flows.

::: figure fig:frg-fridge-door {fig=t1-09-fridge-door width=0.8 interactive=frg-fridge-door}
A fridge with its door open in a closed kitchen, drawing \qty{100}{W} with $K_\mathrm{fr} = 1.5$. It takes \qty{150}{W} of heat from the air at its open door and gives \qty{250}{W} to the air from the coils at its back. The kitchen gains \qty{100}{W}, the electrical power.
:::

So the kitchen grows warmer, never cooler. Worse, with its door open the fridge never reaches its set temperature, so its motor runs all the time. An air conditioner avoids that by putting its two sides in different places. It is a fridge whose cold box is the room, and whose warm coils sit outside, in the air of the street. The heat that it takes from the room leaves the room for good. Many air conditioners have a valve that swaps the roles of the two sides. In winter the same unit then takes heat from the street and gives it to the room, as a heat pump.

::: check chk:frg-backward
1. A heat pump gives \qty{3.6}{kJ} of heat to a house for \qty{1.0}{kJ} of work. Find $K_\mathrm{hp}$, the heat that it takes from outside and $K_\mathrm{fr}$ of the same machine.
2. A freezer has $K_\mathrm{fr} = 1.2$ and takes \qty{60}{W} of heat from its inside. Find its electrical power and the heat that it gives to the room.
3. Why is a coefficient of performance not limited to 1, while an efficiency is?
4. An air conditioner and a fridge with its door open both take heat from the air of a room. Why does only one of them cool the room?
:::

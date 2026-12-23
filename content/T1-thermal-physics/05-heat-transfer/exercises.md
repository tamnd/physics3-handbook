---
title: Exercises
---

## Conduction

::: exercise exr:htr-box {level=1 kind=computation}
A cool box for a picnic has walls of polystyrene foam, \qty{3.0}{cm} thick, with $k = \qty{0.027}{W/(m.K)}$ and a total area of \qty{0.90}{m^2}. The inside is held at \qty{0}{°C} by ice, and the outer face is at \qty{30}{°C}. (a) Find the heat flow rate into the box. (b) How much heat comes in during one day? (c) Melting \qty{1}{kg} of ice takes \qty{334}{kJ}. How much ice melts in a day?
:::

::: figure fig:htr-exr-profile {fig=t1-05-exr-profile width=0.75}
The temperature through a wall of three layers, for @exr:htr-read-profile. Each layer is \qty{10}{cm} thick.
:::

::: exercise exr:htr-read-profile {level=1 kind=data}
@fig:htr-exr-profile shows the temperature through a wall of three layers of equal thickness, in the steady state. (a) Which layer is the best insulator? (b) The middle layer has $k = \qty{0.040}{W/(m.K)}$. Find the heat flux density. (c) Find the conductivities of the other two layers.
:::

::: exercise exr:htr-igloo {level=2 kind=estimation}
Two people sit in an igloo while it is \qty{-30}{°C} outside. Its wall is \qty{30}{cm} of packed snow, with $k = \qty{0.19}{W/(m.K)}$, and has an area of \qty{14}{m^2}. The air at its faces counts as in @sec:htr-conduction. Each person gives out about \qty{100}{W}. Estimate the temperature of the air inside. Does the wall melt?
:::

::: figure fig:htr-exr-bridge {fig=t1-05-exr-bridge width=0.7}
One square metre of an insulated wall, cut open. Steel bolts run through the glass wool from face to face. For @exr:htr-bridge.
:::

::: exercise exr:htr-bridge {level=2 kind=computation}
The panel of @fig:htr-exr-bridge has \qty{1.0}{m^2} of glass wool, \qty{10}{cm} thick, with $k = \qty{0.038}{W/(m.K)}$. Five steel bolts of \qty{16}{mm} diameter go through it, with $k = \qty{60.5}{W/(m.K)}$. One face of the panel is at \qty{20}{°C} and the other at \qty{0}{°C}. (a) Find the heat flow rate through the wool. (b) Find it through the five bolts, and compare their area with that of the wool. (c) Why do builders put a piece of plastic between the head of a bolt and the wall?
:::

::: exercise exr:htr-wind-window {level=2 kind=computation}
In a storm the layer of air outside a building thins, and its $h$ rises from \qty{25}{W/(m^2 K)} to \qty{60}{W/(m^2 K)}. (a) By how many percent does the heat loss of a single pane grow, and that of a double pane? Use the values of @ex:htr-window. (b) The brick wall of @ex:htr-room-wall has its \qty{10}{cm} of glass wool. By how much does its loss grow? (c) An old house needs far more heating on a windy day than on a calm one. If the walls and the panes do not explain it, what does?
:::

## Contact

::: exercise exr:htr-floors {level=1 kind=context}
A bathroom is to have a floor that does not feel cold to bare feet when the room is at \qty{20}{°C}. The choice is concrete, cork or oak. (a) Read the three contact temperatures from @fig:htr-contact-curve, and put the floors in order. (b) The owner chooses concrete, and heats it from below to \qty{33}{°C}. What will the three floors feel like now, if all are at this temperature? (c) For a heated floor, which of the three passes the heat of the pipes best into the room?
:::

::: exercise exr:htr-sauna {level=1 kind=computation}
In a sauna the bench and everything else are at \qty{90}{°C}. Use the effusivities of @ex:htr-spoons, and a skin at \qty{33}{°C}. (a) Find the contact temperature with the oak bench. (b) Find it with a stainless steel handle. (c) At \qty{60}{°C} skin burns within seconds. What should the handle of the door be made of?
:::

::: exercise exr:htr-tongue {level=2 kind=context}
Children in cold countries are told never to put the tongue on a metal pole in winter. Take a tongue at \qty{35}{°C} with the effusivity of skin, and a pole at \qty{-20}{°C}. (a) Find the contact temperature for a pole of steel and for a pole of oak, with the values of @ex:htr-spoons. (b) What happens to the water on the tongue in each case? (c) Somebody is stuck. Warm water frees the tongue, but a sharp pull does not. Explain why the steel holds on so firmly.
:::

::: exercise exr:htr-uptake-ratio {level=2 kind=derivation}
The conductivity of steel is 88 times that of oak. Does a finger lose 88 times as much heat to it? (a) Use @eq:htr-uptake and @eq:htr-contact to show that the heat that leaves each square metre of the finger in a short time $t$ is about
$$ \frac{Q}{A} \approx \frac{b_1 b_2}{b_1 + b_2}\,(T_1 - T_2)\,\sqrt{t} . $$
(b) Find the ratio of the heat lost to steel and to oak. (c) What does the formula become when $b_2$ is much larger than $b_1$? Say in words what limits the loss then.
:::

## Convection

::: figure fig:htr-exr-flask {fig=t1-05-exr-flask width=0.45}
A thermos flask, cut open. For @exr:htr-flask.
:::

::: exercise exr:htr-flask {level=2 kind=data}
The flask of @fig:htr-exr-flask has two walls of steel with a vacuum between them. It is filled with \qty{1.0}{kg} of water at \qty{95}{°C}. After 12 hours in a room at \qty{20}{°C} the water is at \qty{65}{°C}. (a) Find the time constant, and the product $hA$ for the whole flask. Leave out the heat capacity of the steel. (b) How much power does the flask lose at the start? (c) Predict the temperature after 24 hours. (d) Conduction and convection cannot cross a vacuum. Name two ways by which the heat still gets out.
:::

::: exercise exr:htr-steel-ball {level=3 kind=computation}
A steel ball of \qty{10}{mm} diameter comes out of an oven at \qty{300}{°C} and cools in a jet of air at \qty{20}{°C}, with $h = \qty{50}{W/(m^2 K)}$. The steel has $k = \qty{14.9}{W/(m.K)}$, $\rho = \qty{7900}{kg/m^3}$ and $c = \qty{477}{J/(kg.K)}$. (a) Show that the time constant of a ball of radius $r$ is $\tau = \rho c r/(3h)$, and find it. (b) When is the ball at \qty{50}{°C}? (c) Newton's law needs one temperature all through the ball. Compare the difference of temperature inside the ball with the difference between its surface and the air. (d) In a bath of oil with $h = \qty{1000}{W/(m^2 K)}$, does the law still hold?
:::

::: figure fig:htr-exr-can {fig=t1-05-exr-can width=0.85}
The temperature of two equal cans of water against the time, one in still air and one in front of a fan. The room is at \qty{20}{°C}. Simulated readings, for @exr:htr-can.
:::

::: exercise exr:htr-can {level=2 kind=data}
Two equal cans, each with \qty{0.33}{kg} of water and a surface of \qty{0.030}{m^2}, cool from \qty{60}{°C} (@fig:htr-exr-can). (a) Read from the figure how long each can takes to lose half of its excess over the room. (b) Find the two time constants. (c) Find $h$ for still air and for the fan. (d) How long would each can take to cool from \qty{60}{°C} to \qty{25}{°C}?
:::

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

## Radiation

::: figure fig:htr-exr-frost {fig=t1-05-exr-frost width=0.8}
Two cars on a clear and calm night, one in the open and one under a roof. The air is at \qty{3}{°C}. The arrows are the radiation that leaves the roof of each car and the radiation that falls on it. For @exr:htr-frost.
:::

::: exercise exr:htr-frost {level=2 kind=computation}
In the morning the car in the open has frost on its roof, and the other has none (@fig:htr-exr-frost). Yet the air never fell below \qty{3}{°C}. A clear sky sends down as much radiation as a black body at \qty{-18}{°C}, a model value. The roof has $\varepsilon = 0.90$ and is insulated from below. (a) Find the net flux density that it radiates when it is at \qty{3}{°C}. (b) The air warms the roof with $h = \qty{5}{W/(m^2 K)}$. Show that the two flows balance near \qty{-6}{°C}. (c) Why is there no frost under the other roof? (d) Why is there none on a windy night?
:::

::: exercise exr:htr-ir-pan {level=2 kind=data}
A cook reads four things in a kitchen at \qty{21}{°C} with an infrared thermometer set to 0.95. The water in a steel pot shows \qty{88}{°C}, the bright outside of the pot \qty{33}{°C}, a wooden spoon in the water \qty{84}{°C}, and an ice cube \qty{-3}{°C}. (a) Which reading is wrong, and why? (b) Assume that the steel is as hot as the water. Find its emissivity, with the balance of @lab:htr-cup-cooling. (c) The cook turns the device setting to this emissivity and reads the pot again. What does it show now? (d) Why is it better to read a piece of tape than to change the setting?
:::

::: exercise exr:htr-shield {level=3 kind=derivation}
Two large parallel walls face each other in a vacuum. They are at $T_1$ and $T_2$, and both have the emissivity $\varepsilon$, so each reflects the share $1 - \varepsilon$ of what falls on it. (a) Let $J_1$ and $J_2$ be all the radiation that leaves the first and the second wall per square metre, sent out and reflected. Write an equation for each. (b) Show that the net flux density is
$$ q = \frac{\sigma\,(T_1^4 - T_2^4)}{2/\varepsilon - 1} . $$
(c) A thin sheet of the same metal is hung between the walls and touches neither. By what factor does the flow fall? (d) Spacecraft are wrapped in twenty such sheets. What do they gain?
:::

## The heat equation

::: figure fig:htr-exr-rod {fig=t1-05-exr-rod width=0.8}
The temperature along an aluminium rod at one moment, a short time after its middle was heated. The dashed line touches the curve at B. For @exr:htr-rod.
:::

::: exercise exr:htr-rod {level=1 kind=data}
@fig:htr-exr-rod shows the temperature along an insulated aluminium rod, with $k = \qty{237}{W/(m.K)}$. (a) Say for each of the places A, B and C whether it is warming, cooling or neither at this moment. (b) At which of the three is the heat flux density largest? Read the slope of the dashed line and find it. (c) Sketch the curve as it looks a little later, and after a long time.
:::

::: exercise exr:htr-pipe {level=1 kind=context}
In a cold country the surface of the ground has a mean of \qty{5}{°C} over the year and swings by \qty{15}{K} up and down. Take dry soil with $\ell = \qty{1.9}{m}$ for the year. (a) What is the lowest temperature at the surface? (b) How deep must a water pipe lie so that it never freezes? (c) How long after the coldest day at the surface is the pipe in the greatest danger?
:::

::: exercise exr:htr-well {level=2 kind=estimation}
(a) Show from @eq:htr-ground that at the depth $\pi\ell$ the ground is warmest when the surface is coldest. (b) Estimate this depth in dry soil for the year and for the day. (c) What share of the swing at the surface is left there? (d) The soil is wet, and its $D$ is twice as large. How deep must a well be now for its water to be warmest in midwinter?
:::

## The lab

::: exercise exr:htr-lab-scale {level=2 kind=data}
In the run of @lab:htr-cup-cooling the open mug was \qty{8}{g} lighter after \qty{90}{min}, on a scale that shows whole grams. To evaporate \qty{1}{kg} of water at these temperatures takes \qty{2.36}{MJ}. (a) How much heat did the vapour take? (b) Use the table to find all the heat that the open mug lost, with $C = \qty{1270}{J/K}$. (c) What share of it went into evaporation? Give an uncertainty from the step of the scale. (d) Does this agree with the shares of @fig:htr-lab-share?
:::

::: figure fig:htr-exr-oil {fig=t1-05-exr-oil width=0.85}
Three equal mugs of water that cool from \qty{70}{°C} in a room at \qty{21}{°C}: one open, one with a lid, and one with a thin film of cooking oil on the water. Simulated readings, for @exr:htr-oil.
:::

::: exercise exr:htr-oil {level=2 kind=context}
Two friends argue about the lid of @lab:htr-cup-cooling. One says that it works like a blanket and holds the warm air in. The other says that it stops the vapour. They pour a few drops of cooking oil on a third mug (@fig:htr-exr-oil). (a) How long does each mug take to fall from \qty{70}{°C} to \qty{50}{°C}? (b) Who is right? (c) Use the times to estimate the share of evaporation in the loss of the open mug over this range. (d) A bowl of hot soup with drops of fat on it burns the tongue long after clear soup has cooled. Why?
:::

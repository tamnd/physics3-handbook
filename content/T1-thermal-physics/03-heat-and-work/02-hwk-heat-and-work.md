---
title: Heat and work
---

How can you make a cup of tea warmer? You can stand it on a hot plate, or you can stir it hard for a long time. Both raise its temperature, and both give the tea energy. Yet the two ways look nothing alike. One needs a hotter body, and the other needs a force that moves. This section names the two ways and shows that, once the energy is in the tea, nothing tells which way it came.

## A system and its boundary

To keep track of energy we first say what we are watching. The *system* is the part of the world that we choose, such as the tea in a cup or a gas under a piston. Everything else is its surroundings. Between the two runs the boundary, which may be a real wall or a line that we draw in thought (@fig:hwk-boundary). Energy can reach the system only across the boundary, and it can cross in two ways.

::: figure fig:hwk-boundary {fig=t1-03-boundary width=0.8}
A gas in a cylinder under a piston. The dashed line is the boundary of the system, the gas. The hot plate below gives it the heat $Q$ through the bottom of the cylinder. The force on the piston gives it the work $W$ as the piston moves in.
:::

The first way needs a difference of temperature. Put the cylinder on a hot plate, and energy flows through its bottom into the cooler gas. Nothing visible moves. Chapter 1 called a wall that lets this happen diathermal, and a wall that stops it adiabatic (@sec:tem-equilibrium).

::: definition def:hwk-heat (Heat)
**Heat** is the energy that crosses the boundary of a system because the temperature on one side differs from the temperature on the other. We write it $Q$, and we count it positive when it goes into the system.
:::

The second way needs a force that moves its point of contact. Push the piston in, and your force does work on the gas, as in M1: the force times the distance along it. A paddle that turns in water, a spoon that stirs tea and a current in a wire all do work in this sense. We write the work done on the system $W$, and we count it positive when the surroundings do work on the system. When the gas pushes the piston out, $W$ is negative.

Seen from the molecules, the two ways differ in order. A piston that moves in hits the molecules of the gas from one side, all in step, and they bounce back faster. That is the picture of the pressure from @sec:gas-kinetic-pressure, with a wall that moves. A hot wall does something else. Its atoms jiggle at random, faster than the molecules of the cool gas, and at each hit they pass some energy on. No part of the wall needs to move as a whole.

::: example ex:hwk-falling-weight (A weight that stirs water)
A weight of \qty{10}{kg} falls \qty{2.0}{m} at a slow, steady speed. Its cord turns a paddle in \qty{1.0}{kg} of water in a closed can. Find the work done on the water, and the rise of its temperature. Chapter 4 shows that \qty{4186}{J} warms \qty{1}{kg} of water by \qty{1}{K}.

*Solve.* The weight falls at a steady speed, so the cord pulls with its weight, $mg$. The work that reaches the water is
$$ W = mgh = \qty{10}{kg} \times \qty{9.81}{m/s^2} \times \qty{2.0}{m} = \qty{196}{J} . $$
That warms the water by $196/4186 = \qty{0.047}{K}$.

*Check.* To warm the water by \qty{1}{K}, the weight must fall $4186/196 = 21$ times. A paddle wheel warms water by little. So Joule needed a thermometer that he could read to a small part of a degree.
:::

## The stirred cup and the heated cup

Now take two cups that hold \qty{0.25}{kg} of tea each, both at \qty{20}{°C} (@fig:hwk-cups). Stand the first on a hot plate until it has taken in \qty{1.05}{kJ} of heat. Stir the second with a small motor until the stirrer has done \qty{1.05}{kJ} of work on it. Each cup is now at \qty{21}{°C}, with the same volume and the same pressure. In the language of Chapter 1, the two cups are in the same state.

::: figure fig:hwk-cups {fig=t1-03-cups width=1 interactive=hwk-stirred-cup}
Two cups of \qty{0.25}{kg} of tea, both at \qty{20}{°C} at the start. (a) A hot plate gives the first cup \qty{1.05}{kJ} of heat. (b) A stirrer does \qty{1.05}{kJ} of work on the second cup. Both end at \qty{21}{°C}, in the same state.
:::

Hand the two cups to a friend. Can any measurement on the tea say which cup was heated and which was stirred? No. The thermometer, the scales and every other test give the same readings for both. The tea of each cup holds more energy than before, by the same amount. But it holds no record of the way that energy came in.

A pond makes a good picture. Rain falls on it, and a stream runs into it. Some water leaves by a stream out of it, and some evaporates. We can measure the water of the pond, and we can measure each flow. But once the rain is in the pond, it is water like the rest, and no one can point to the rain in it. The water of the pond is like the internal energy of @sec:hwk-internal-energy. Rain and the stream are like heat and work. Each is a way for energy to arrive, not a part of what the system holds.

## Heat is energy on the move

So a body does not contain heat, and it does not contain work. It contains internal energy. Heat and work are names for energy while it crosses a boundary, the way a deposit is money on its way into an account. Once the deposit is made, the bank has money, not deposits. This is why this book says "the heat given to the gas" and never "the heat in the gas".

Everyday speech blurs this. We say that a stove gives off heat, which is fine, but also that a hot pan holds a lot of heat, which is not. A hot pan has a high temperature and a large internal energy. Heat is what flows out of it into the cooler air and the cooler food.

Where we draw the boundary can change the name. Take an electric kettle. If the system is the water, the hot element gives it heat, since the element is hotter than the water. If the system is the water and the element together, nothing hotter touches it. A current flows in through the wires, and the electric force does work on the charges. The process is the same, but its name follows the boundary. So always say first what the system is.

::: check chk:hwk-heat-and-work
1. A mass of \qty{5.0}{kg} falls \qty{1.5}{m} at a steady speed and turns a paddle in water. How much work does it do on the water?
2. You close the outlet of a bicycle pump and push the handle in fast. The air inside gets warmer. Is the energy that the air gains heat or work?
3. A pan of water stands on a gas flame. Take the water as the system. Does it gain energy by heat or by work?
4. Two equal cups of water end at the same temperature. One was stirred, and the other was heated. Can a thermometer tell them apart? Can any other test?
:::

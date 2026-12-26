---
title: The milestone check
---

Two labs carry the two laws of this book. One follows the entropy of a piece of ice as it melts. The other runs an engine on a mug of hot water and asks how far it stays below the limit of the second law. This page puts them together. Do each step on paper before you read the result. If a step is difficult, read the section in brackets again.

The numbers of the labs are simulated readings, not a measurement. Put the numbers of your own runs in their place.

## The entropy of melting ice

*The latent heat.* Warm water in a flask cools from $T_1$ to $T_\mathrm{f}$, melts the ice of mass $m$ and warms the water that comes from it. The first law gives the balance of @eq:ent-lab-balance. Five runs, plotted as heat against mass, give the slope \qty{323(2)}{kJ/kg}. The leak through the flask took \qty{1}{\%} of it, so $L = \qty{327(6)}{kJ/kg}$ (@lab:ent-ice-fusion).

*The entropy.* The ice takes in all of this heat at \qty{273.15}{K}, so each kilogram gains
$$ \frac{L}{T} = \frac{\qty{327(6)}{kJ/kg}}{\qty{273.15}{K}} = \qty{1.20(2)}{kJ/(kg.K)} . $$

*The comparison.* Feistel and Wagner give \qty{333.4}{kJ/kg} and \qty{1.221}{kJ/(kg.K)} for ice at normal pressure [@feistel2006]. Our latent heat is lower by \qty{6}{kJ/kg}, about one standard uncertainty. So the two agree. The difference also has the sign that we expect, because water on the ice makes the result too small.

*The second law.* In the run with \qty{99}{g} of ice, the ice gained \qty{118.1}{J/K}, and the water from it gained another \qty{13.2}{J/K} as it warmed. The warm water and the flask lost \qty{121.5}{J/K}. The sum is \qty{+9.8}{J/K}. Energy was only passed on, but entropy was made (@sec:ent-increase).

## The engine and its limit

*The limit.* At the start of @lab:eng-stirling the water stood at \qty{80.0}{°C} and the top plate at \qty{29.75}{°C}. No engine between these two temperatures can beat
$$ \eta_\mathrm{C} = 1 - \frac{\qty{302.90}{K}}{\qty{353.15}{K}} = 0.142 . $$
This is an upper bound. The probe reads the water, and the bottom plate is a few kelvins cooler. If it is \qty{3}{K} cooler, the limit is 0.135 (@sec:eng-carnot).

*The engine.* The gas of the toy goes from \qty{80}{cm^3} to \qty{82}{cm^3} and back. With a perfect regenerator its ideal cycle would reach $\eta_\mathrm{C}$. With none, the hot plate must also warm the gas in each turn. Then @ex:eng-toy, done again for these two temperatures, gives $\eta = 0.0092$. That is one fifteenth of the limit.

*The friction.* The speed falls along a straight line with the difference of temperature, and it reaches zero at $\Delta T_0 = \qty{7.8(4)}{K}$. So dry friction takes the share $7.8/50.25 = 0.16(1)$ of the ideal work at the start. The table sums it up.

| | no regenerator | perfect regenerator |
| --- | --- | --- |
| the ideal cycle | 0.0092 | 0.142 |
| after the dry friction | 0.0078 | 0.120 |

A toy of this kind has a poor regenerator, so its true value lies between the two columns, and likely near the first. The lab cannot say where. For that you must measure the heat that leaves the water and the work of the engine, and this engine drives nothing but the air. What the lab does show is the mark of the second law. Every loss moves the engine down from the limit, and none moves it up.

## Check yourself

1. Why do we divide the latent heat by \qty{273.15}{K} and not by the temperature of the warm water?
2. You run the engine on water at \qty{80}{°C} again and lay a bag of ice on the top plate, which settles at \qty{10}{°C}. Find the Carnot limit, and the share of the ideal work that the dry friction takes.
3. The toy drives nothing, so in the end all the heat that it takes from the water goes to the room. Find the entropy that is made when \qty{1.00}{kJ} passes from \qty{353.15}{K} to \qty{302.90}{K}. Multiply it by \qty{302.90}{K}. What do you find?

Answers. 1. The entropy that the ice gains is its heat over its own temperature. The ice stays at \qty{273.15}{K} until the last of it has melted. The entropy that the water loses uses the temperature of the water. 2. The limit is $1 - 283.15/353.15 = 0.198$. The friction takes $7.8/70 = 0.11$, a smaller share than before. 3. The room gains \qty{3.301}{J/K} and the water loses \qty{2.832}{J/K}, so \qty{0.470}{J/K} is made. Times \qty{302.90}{K} this is \qty{142}{J}. It is the work that a Carnot engine would have given from the same heat (@eq:ent-lost-work).

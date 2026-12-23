---
title: Misconceptions
---

Engines are everywhere, and so are the stories about them. Words like "waste heat" and "lost energy" make it sound as if better engineering could get rid of the cold side. Here are six common slips, each with the evidence against it.

::: misconception mis:eng-hundred (An engine with no friction would turn all its heat into work)
Take away every loss of friction and every leak, and the cycle still has to give heat to a cold reservoir. Between steam at \qty{820}{K} and a river at \qty{290}{K}, no engine can do better than $\eta = 0.646$ (@ex:eng-steam-limit). An ideal Otto cycle with $r = 10$ reaches $0.602$, and a perfect Stirling engine on a cup of hot water reaches $0.146$. The limit $1 - T_\mathrm{c}/T_\mathrm{h}$ comes from the temperatures alone (@sec:eng-carnot). Friction only takes a real engine further below it.
:::

::: misconception mis:eng-energy-lost (An engine uses up energy)
An engine moves energy, and it destroys none. In each cycle the heat $Q_\mathrm{h}$ that comes in leaves again, as the work $W_\mathrm{out}$ and the heat $Q_\mathrm{c}$ (@sec:eng-cycles). The work does not stay either. A car at a steady speed on a flat road pushes the air aside and flexes its tyres, and all of its work ends as heat in the air and the road. What an engine does is take energy from a hot place and pass part of it on as work on the way to a cold place.
:::

::: misconception mis:eng-waste-heat-fault (The heat given to the cold side is a fault of design)
No cycle can turn heat into work with nothing given to a colder body. This is the second law in the form of Kelvin, which @sec:eng-cycles takes as an assumption and Chapter 7 states in full. A station that gives out \qty{1}{GW} of work at $\eta = 0.34$ must give about \qty{1.94}{GW} to its river or its cooling towers (@ex:eng-river). Engineers can make that share smaller by raising $T_\mathrm{h}$ or lowering $T_\mathrm{c}$, but never zero. A combined cycle station uses the hot exhaust of its gas turbine to drive a steam cycle, which is why it gets to about $0.45$.
:::

::: misconception mis:eng-carnot-fastest (Real stations should run as close to a Carnot cycle as they can)
A Carnot engine takes in heat across a difference of temperature that tends to zero. So its heat flows slowly, and an engine that reaches the Carnot efficiency gives no power at all. A station sells power, so it lets the heat flow across a real difference. Curzon and Ahlborn showed that an engine run for the most power has $\eta \approx 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ (@sec:eng-real). Between \qty{838}{K} and \qty{298}{K} that gives $0.40$, close to the $0.36$ that West Thurrock reached, and far from the Carnot $0.64$.
:::

::: misconception mis:eng-fuel (A diesel engine is more efficient because diesel fuel holds more energy)
A kilogram of diesel fuel and a kilogram of petrol hold the same energy to within a few per cent [@heywood1988]. The fuel does not appear in @eq:eng-otto or @eq:eng-diesel at all. A diesel engine does better because it compresses its air more, by a ratio of 12 to 24 against 8 to 12 for a petrol engine (@sec:eng-otto-diesel). The petrol engine cannot follow, because its mixture of fuel and air would knock. At the same compression ratio, the Otto cycle is in fact the more efficient of the two.
:::

::: misconception mis:eng-stirling-flame (A Stirling engine needs something hot to run)
A Stirling engine needs a difference of temperature, and it does not matter which side is warm. The simulated readings of @lab:eng-stirling show a toy that runs on a bowl of ice, with the air of the room as its hot reservoir. It turns the other way, at about half a turn a second for a difference of \qty{17}{K}. A difference of a few kelvins is too small for the toy, but not because nothing is hot. Below about \qty{8}{K} its work in one turn no longer pays for its friction.
:::

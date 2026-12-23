---
title: Misconceptions
---

Nearly everyone owns a fridge, and more and more people own a heat pump. Most ideas about them come from the kitchen and the sales room. Some of those ideas run against the first law, and some against the second. Here are six of them, each with the evidence against it.

::: misconception mis:frg-open-door (An open fridge cools a hot kitchen)
The fridge takes heat from the air at its door. It gives that heat back to the same air at its back, with the work on top. In a closed kitchen the net effect is a heater with the power of the fridge (@sec:frg-backward). A fridge of \qty{100}{W} with $K_\mathrm{fr} = 1.5$ takes \qty{150}{W} from the room and gives \qty{250}{W} back. An air conditioner cools a room only because its warm side is outside.
:::

::: misconception mis:frg-free-energy (A coefficient above 1 makes energy from nothing)
A heat pump with $K_\mathrm{hp} = 3.9$ gives \qty{3.9}{J} of heat for each joule of electrical energy, but the other \qty{2.9}{J} come from the outside air. The first law holds at every step: $Q_\mathrm{h} = Q_\mathrm{c} + W_\mathrm{in}$ (@sec:frg-backward). In @ex:frg-saved, system 372 took \qty{14513}{kW.h} of its \qty{19481}{kW.h} from the air. A heat pump moves energy, and makes none.
:::

::: misconception mis:frg-cold-air (Cold air has no heat left to pump)
Air at \qty{-5}{°C} is still at \qty{268}{K}, far above the absolute zero, and its molecules still carry energy. A heat pump can take heat from it as long as its cold coils run colder still. The limit of @eq:frg-hp-limit falls as the air cools, but it never falls to 1 (@sec:frg-carnot-limits). On its coldest day, at a mean of \qty{-1.8}{°C}, system 372 still gave 2.59 joules of heat for each joule (@sec:frg-real).
:::

::: misconception mis:frg-makes-cold (A fridge makes cold and pumps it into the box)
There is no such thing as cold to pump. A fridge takes heat out of its box, and gives that heat and the work to the kitchen through the coils at its back. The fluid boils in the evaporator because its pressure there is low, and the boiling takes heat from the box (@sec:frg-vapour-compression). Touch the back of a running fridge: it is warm, since that is where the heat goes.
:::

::: misconception mis:frg-hot-water (Hotter water warms a house better)
Hotter water warms a room faster, but it costs more work for each joule. A higher flow temperature raises the lift, and the coefficient falls with it (@sec:frg-carnot-limits). In the model day of @sec:frg-real, water at \qty{55}{°C} needs \qty{62.9}{kW.h} for the same heat for which water at \qty{35}{°C} needs \qty{47.3}{kW.h}. Large radiators and warm floors let the water stay cool.
:::

::: misconception mis:frg-above-one (A coefficient of performance cannot be more than 1)
That limit belongs to an efficiency, which compares the work out of an engine with the heat in. A fridge or a heat pump compares a heat with the work in, and the heat it moves can be several times the work (@sec:frg-backward). The heat pumps of heatpumpmonitor.org had a median of 3.94 over a year, and even the kitchen fridge of @lab:frg-fridge-cop reached 1.6. For a heat pump the coefficient is never below 1, since $K_\mathrm{hp} = K_\mathrm{fr} + 1$ by @eq:frg-plus-one and $K_\mathrm{fr}$ is never negative.
:::

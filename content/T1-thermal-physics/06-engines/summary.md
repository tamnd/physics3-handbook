---
title: Summary
---

- A heat engine works in a cycle between two reservoirs. In each turn it takes the heat $Q_\mathrm{h}$ from the hot one at $T_\mathrm{h}$ and gives out the work $W_\mathrm{out}$. It gives the heat $Q_\mathrm{c}$ to the cold one at $T_\mathrm{c}$. The gas ends each turn in its first state, so the first law gives $W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c}$. The thermal efficiency is $\eta = W_\mathrm{out}/Q_\mathrm{h}$. The engine of Newcomen, as Smeaton measured it in 1767, had $\eta = 0.0066$, and Watt's about $0.036$.
- A petrol engine runs close to the Otto cycle. It has an adiabatic squeeze, heat in at a fixed volume, an adiabatic stroke of work and heat out at a fixed volume. Its efficiency $\eta = 1 - r^{1-\gamma}$ depends only on the compression ratio $r$ and on $\gamma$. With $r = 10$ and air, $\eta = 0.602$. Knocking keeps $r$ between 8 and 12. A diesel engine squeezes only air, to $r$ of 12 to 24, so it does better, even though at one ratio the Otto cycle wins.
- The Stirling cycle has two isotherms joined by two steps at a fixed volume. A perfect regenerator stores the heat of one step at a fixed volume and gives it back in the other, and then $\eta = 1 - T_\mathrm{c}/T_\mathrm{h}$. A toy on a cup of water at \qty{70}{°C} does about \qty{32}{mJ} of ideal work in a turn.
- The Carnot cycle has two isotherms and two adiabats. For an ideal gas the adiabats give $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$, so its efficiency is $\eta_\mathrm{C} = 1 - T_\mathrm{c}/T_\mathrm{h}$. Carnot's theorem, proved in Chapter 7, says that no engine between the two reservoirs does better. Steam at \qty{820}{K} and a river at \qty{290}{K} allow at most $0.646$.
- Real stations reach between a half and two thirds of their Carnot limit. In 2025 the heat rates of the EIA give $0.34$ for coal, $0.33$ for nuclear and $0.45$ for a combined cycle of gas. An engine run for the most power has about the Curzon-Ahlborn efficiency $\eta_\mathrm{CA} = 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$, close to what real stations reach. A gas turbine with a steam cycle on its exhaust does better than either: $0.35$ and $0.30$ give $0.545$.
- In the lab the speed of a toy Stirling engine on a cooling mug grows in a straight line with the difference of temperature. The simulated readings give $0.0544(10)$ turns a second for each kelvin. The engine stops at a difference of \qty{7.8(4)}{K}, where the work of a turn no longer pays for the friction. On ice it runs backward.
- Even an engine with no friction cannot reach $\eta = 1$, and no engine destroys energy. The heat to the cold side is the second law at work, not a fault of design. A Carnot engine gives no power. A diesel engine wins by its compression ratio and not by its fuel, and a Stirling engine needs a difference of temperature, not a flame.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_\mathrm{h}$ | the temperature of the hot reservoir | @sec:eng-cycles |
| $T_\mathrm{c}$ | the temperature of the cold reservoir | @sec:eng-cycles |
| $Q_\mathrm{h}$ | the heat from the hot reservoir in one cycle | @sec:eng-cycles |
| $Q_\mathrm{c}$ | the heat to the cold reservoir in one cycle | @sec:eng-cycles |
| $W_\mathrm{out}$ | the work out in one cycle | @sec:eng-cycles |
| $\eta$ | the thermal efficiency of an engine | @sec:eng-cycles |
| $r$ | the compression ratio | @sec:eng-otto-diesel |
| $\rho$ | the cutoff ratio of the Diesel cycle | @sec:eng-otto-diesel |
| $\eta_\mathrm{C}$ | the Carnot efficiency | @sec:eng-carnot |
| $\eta_\mathrm{CA}$ | the Curzon-Ahlborn efficiency | @sec:eng-real |

---
title: Exercises
---

## Engines and cycles

::: exercise exr:eng-diagram {level=1 kind=computation}
An engine takes \qty{1200}{J} from its hot reservoir in each cycle and gives \qty{900}{J} to its cold one. (a) Find the work out in each cycle. (b) Find its efficiency. (c) It runs at 40 cycles a second. Find its power, and the heat that it gives to the cold reservoir each second.
:::

::: exercise exr:eng-car-budget {level=1 kind=estimation}
A car uses \qty{6.0}{L} of petrol for each \qty{100}{km} at a steady \qty{100}{km/h}. Take \qty{34}{MJ} as the heat of one litre of petrol. (a) Find the power of the fuel that the engine burns. (b) The engine has $\eta = 0.25$. Find the power of its work and the heat that it gives out each second. (c) Where does the work go, and where does it end?
:::

::: exercise exr:eng-inventors {level=1 kind=context}
Two inventors bring their engines to a patent office. The first engine takes \qty{1000}{J} from a hot reservoir in each cycle, gives \qty{1000}{J} of work and gives \qty{100}{J} to a cold reservoir. The second works between \qty{400}{K} and \qty{300}{K}. It takes \qty{1000}{J}, gives \qty{400}{J} of work and gives \qty{600}{J} to the cold reservoir. (a) Which law does the first engine break? (b) Does the second pass the first law? Compare its efficiency with @eq:eng-limit. (c) Which of the two claims can only be refused with the law that this chapter takes as an assumption?
:::

::: exercise exr:eng-watt-duty {level=2 kind=data source=thurston1878}
Thurston gives the duty of an engine of Newcomen as 105 thousand foot-pounds for each pound of coal, and Watt's best as 320 thousand [@thurston1878]. Take one foot-pound as \qty{1.356}{J}, one pound as \qty{0.4536}{kg} and \qty{30}{MJ/kg} for coal. (a) Find the efficiency of each. (b) By what factor did Watt improve on Newcomen? (c) A modern coal station has $\eta = 0.34$. Give its duty in foot-pounds for each pound of coal.
:::

## The Otto and the Diesel cycles

::: exercise exr:eng-otto-table {level=1 kind=computation}
(a) Find the efficiency of the Otto cycle of air, with $\gamma = 1.40$, for $r = 6$, 8 and 12. (b) How much does the efficiency gain from $r = 8$ to $r = 12$? (c) The hot gas of a real engine has $\gamma$ nearer 1.3. Find the efficiency for $r = 8$ and 12 again.
:::

::: exercise exr:eng-otto-states {level=2 kind=computation}
An Otto cycle with $r = 9$ takes in air at \qty{300}{K} and \qty{100}{kPa}. The burning heats it to \qty{1800}{K}. Take $\gamma = 1.40$. (a) Find the temperature and the pressure after the compression. (b) Find the pressure at the top of the cycle, and the temperature and pressure at the end of the stroke of work. (c) Find the efficiency from the four temperatures, as $1 - (T_4 - T_1)/(T_3 - T_2)$, and check it with @eq:eng-otto.
:::

::: exercise exr:eng-knock {level=1 kind=computation}
The mixture of fuel and air enters a petrol engine at \qty{320}{K}. (a) Find its temperature after an adiabatic squeeze with $r = 8$, 10 and 12, with $\gamma = 1.40$. (b) Explain why a higher $r$ makes knocking more likely. (c) Why does it help to cool the air before it enters the engine?
:::

::: exercise exr:eng-diesel-derive {level=3 kind=derivation}
Derive @eq:eng-diesel. The ideal Diesel cycle has an adiabat from $V_1$ to $V_2 = V_1/r$ and heat in at a fixed pressure from $V_2$ to $V_3 = \rho V_2$. Then come an adiabat from $V_3$ back to $V_1$ and heat out at the fixed volume $V_1$. (a) Write $Q_\mathrm{h}$ and $Q_\mathrm{c}$ with the heat capacities of @sec:cal-cp-cv. (b) Write $T_2$, $T_3$ and $T_4$ in terms of $T_1$, $r$, $\rho$ and $\gamma$. (c) Find $\eta$, and show that it becomes @eq:eng-otto when $\rho \to 1$.
:::

::: exercise exr:eng-diesel-numbers {level=2 kind=computation}
A diesel engine has $r = 20$ and $\rho = 2.5$, and takes in air at \qty{300}{K}. Take $\gamma = 1.40$. (a) Find the temperatures at the corners of its cycle. (b) Find its efficiency from @eq:eng-diesel. (c) Compare it with an Otto cycle at $r = 20$ and at $r = 10$.
:::

## The Stirling and the Carnot cycles

::: exercise exr:eng-stirling-air {level=1 kind=computation}
An ideal Stirling cycle takes \qty{0.050}{mol} of air between \qty{600}{K} and \qty{300}{K}, and between two volumes in the ratio 3. (a) Find the work in one turn. (b) Find the heat that the hot isotherm takes in, and the efficiency with a perfect regenerator. (c) With no regenerator, the hot reservoir must also warm the air at a fixed volume, with $C_V = \tfrac52 nR$. Find the efficiency then.
:::

::: exercise exr:eng-regenerator {level=2 kind=derivation}
(a) Take an ideal gas. Show that the heat it gives out as it cools at the fixed volume $V_\mathrm{max}$ equals the heat it needs to warm at $V_\mathrm{min}$. (b) Why would this fail if $C_V$ depended on the volume? (c) A regenerator is a mesh that is hot at one end and cold at the other. Why must it not have one temperature all through?
:::

::: exercise exr:eng-carnot-steps {level=2 kind=computation}
A Carnot cycle takes \qty{0.200}{mol} of air, with $\gamma = 1.40$, between \qty{500}{K} and \qty{300}{K}. The hot isotherm runs from \qty{2.0}{L} to \qty{5.0}{L}. (a) Find the volumes at the two other corners. (b) Find $Q_\mathrm{h}$, $Q_\mathrm{c}$ and $W_\mathrm{out}$. (c) Find the work done by the gas on each adiabat, and show that the two cancel.
:::

::: exercise exr:eng-carnot-hotter {level=1 kind=computation}
A Carnot engine gives out its heat at \qty{300}{K} and has $\eta = 0.25$. (a) Find the temperature of its hot reservoir. (b) To what must that temperature rise for $\eta = 0.50$? (c) What would the cold reservoir need for $\eta = 1$?
:::

::: exercise exr:eng-ocean {level=2 kind=estimation}
A plant for the thermal energy of the ocean runs an engine between surface water at \qty{25}{°C} and deep water at \qty{5}{°C}. (a) Find its Carnot efficiency and its Curzon-Ahlborn efficiency. (b) The plant gives \qty{100}{MW} of electric power with $\eta = 0.03$. Find the heat that it takes from the warm water and gives to the cold water each second. (c) Why are such plants large and rare, even though their heat is free?
:::

## Real engines and power stations

::: exercise exr:eng-heat-rates {level=1 kind=data source=eia2025}
The tested heat rates of 2025 are 10040 Btu for each kilowatt hour for coal stations and 7535 for combined cycles. They are 10443 for nuclear stations and 10975 for gas turbines on their own [@eia2025]. One kilowatt hour is 3412.14 Btu. (a) Find the efficiency of each. (b) Rank them. (c) Why is a gas turbine on its own worse than a combined cycle that contains one?
:::

::: exercise exr:eng-combined-three {level=2 kind=computation}
(a) Use @eq:eng-combined to find the efficiency of a gas turbine with $\eta_1 = 0.38$ and a steam cycle with $\eta_2 = 0.33$. (b) A gas turbine has $\eta_1 = 0.40$. What must $\eta_2$ be for the pair to reach 0.60? (c) Show that @eq:eng-combined can be written $1 - \eta = (1 - \eta_1)(1 - \eta_2)$, and explain it in words.
:::

::: exercise exr:eng-ca-derive {level=3 kind=derivation}
Derive @eq:eng-ca for an engine that is ideal inside. Heat flows from the hot reservoir to the gas at $T_1$ at the rate $K(T_\mathrm{h} - T_1)$. It flows from the gas at $T_2$ to the cold reservoir at the rate $K(T_2 - T_\mathrm{c})$. Inside, the engine is a Carnot engine between $T_1$ and $T_2$, so $T_2 = (1 - \eta)T_1$. (a) Use the two rates and @eq:eng-carnot-ratio to find $T_1$ in terms of $\eta$. (b) Show that the power is $P = \tfrac12 K\,(T_\mathrm{h} + T_\mathrm{c} - uT_\mathrm{h} - T_\mathrm{c}/u)$ with $u = 1 - \eta$. (c) Find the $u$ that gives the most power, and hence $\eta_\mathrm{CA}$.
:::

::: exercise exr:eng-ca-stations {level=2 kind=data source=curzon1975}
(a) Check the Carnot and the Curzon-Ahlborn limits of the three stations of @tbl:eng-ca from their temperatures. (b) A modern coal station raises steam at \qty{600}{°C} and cools at \qty{20}{°C}. Find its two limits. (c) The best such stations reach about 0.45. Is that closer to the Carnot or to the Curzon-Ahlborn limit?
:::

## Lab: a toy Stirling engine

::: exercise exr:eng-lab-power {level=2 kind=data}
Use the simulated readings of @lab:eng-stirling. The ideal work in one turn is \qty{32.2}{mJ} at $\Delta T = \qty{50}{K}$ and in proportion to $\Delta T$. (a) Find the ideal work in one turn, and the ideal power, at $t = 0$, 20 and \qty{50}{min}. (b) In this toy all of that power goes to friction. Why does the power fall faster than $\Delta T$? (c) Estimate the dry friction in one turn from the stall at \qty{7.8}{K}.
:::

::: exercise exr:eng-cycle-program {level=2 kind=computation}
Write a short program, in Go or in another language, that takes the gas of @fig:eng-otto-pv round its cycle. (a) On each adiabat, sum the work $p\,\Delta V$ over $k$ small steps of volume by the trapezoid rule. Find the heats of the two steps at a fixed volume from $C_V$. (b) Print $W_\mathrm{out}$, $Q_\mathrm{h} - Q_\mathrm{c}$ and $\eta$ for $k = 100$ and $k = 1000$, and compare them with @eq:eng-otto. (c) By what factor does the error fall when $k$ grows tenfold?
:::

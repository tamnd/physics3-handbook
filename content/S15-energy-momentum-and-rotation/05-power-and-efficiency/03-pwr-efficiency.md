---
title: Efficiency
---

Touch a phone charger after an hour of charging, or the bonnet of a car after a drive, and both feel warm. The charger should fill the battery, and the engine should drive the car. But part of the energy went into thermal energy that nobody asked for. This section puts a number on the share of the energy that does the job.

## Useful energy and wasted energy

A machine takes in energy and gives it out again in other forms. An electric motor that lifts a load takes in energy from the electric supply. It gives the load gravitational potential energy, and that is the job you want done. It also warms its coils and its bearings, and that thermal energy spreads into the air. The first part is the *useful* energy, and the second part is *wasted*. The job decides which part is useful: the thermal energy of a lamp is wasted, but a heater exists to give it.

We write the efficiency with the Greek letter eta, $\eta$. The **efficiency** of a machine is the useful energy out, divided by the energy in:
$$ \eta = \frac{E_\text{out}}{E_\text{in}} . $$ {#eq:pwr-efficiency}

Here $E_\text{out}$ is only the useful part of the energy that leaves. Both energies are in joules, so $\eta$ has no unit. You can write it as a decimal, such as 0.65, or as a percentage, 65 %.

A machine that runs steadily takes in its energy and gives out its useful energy over the same time $\Delta t$. Divide the top and the bottom of @eq:pwr-efficiency by $\Delta t$, and the ratio stays the same. So the efficiency is also the useful power out divided by the power in:
$$ \eta = \frac{P_\text{out}}{P_\text{in}} . $$ {#eq:pwr-efficiency-power}

Can a machine give out more useful energy than it takes in? By @law:cen-energy, the energy that leaves a steady machine, useful and wasted together, equals the energy that enters it. The useful part cannot be more than the whole, so $\eta$ is never more than 1. Every real machine that does work also warms a little, so its efficiency is always less than 1.

::: example ex:pwr-motor (A motor that lifts a load)
An electric motor lifts a load of \qty{10}{kg} by \qty{2.0}{m} at a steady speed, @fig:pwr-ex-motor. In \qty{4.0}{s} it takes in \qty{300}{J} of energy from the electric supply. Find its efficiency, its power in and its useful power out.

Inputs: $m = \qty{10}{kg}$; $h = \qty{2.0}{m}$; $E_\text{in} = \qty{300}{J}$; $t = \qty{4.0}{s}$; $g = \const{g}$.

Estimate: with $g \approx \qty{10}{m/s^2}$, the load gains about $10 \times 10 \times 2 = \qty{200}{J}$. So the efficiency is near $200 / 300$, about two thirds.

*The useful energy.* The load rises at a steady speed, so its kinetic energy does not change. The useful energy out is its gain in $U_g$ (@eq:kpe-gravity):
$$ E_\text{out} = m g h = \qty{10}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{196.2}{J} . $$

*The efficiency.* By @eq:pwr-efficiency,
$$ \eta = \frac{E_\text{out}}{E_\text{in}} = \frac{\qty{196.2}{J}}{\qty{300}{J}} = 0.654 , $$
or about 65 %. The other $\qty{300}{J} - \qty{196.2}{J} = \qty{103.8}{J}$ warms the motor and the air around it.

*The powers.* The motor takes in
$$ P_\text{in} = \frac{E_\text{in}}{t} = \frac{\qty{300}{J}}{\qty{4.0}{s}} = \qty{75}{W} , $$
and it gives out
$$ P_\text{out} = \frac{E_\text{out}}{t} = \frac{\qty{196.2}{J}}{\qty{4.0}{s}} = \qty{49.05}{W} \approx \qty{49}{W} . $$
Their ratio is $\eta = P_\text{out} / P_\text{in} = 0.654$ again, as @eq:pwr-efficiency-power says.

Units: a kilogram times $\mathrm{m/s^2}$ times a metre is a joule. A joule divided by a joule has no unit, and a joule per second is a watt.

Check: $\eta$ is less than 1, as it must be. A perfect motor, with $\eta = 1$, would need only \qty{196.2}{J}. A motor with the same efficiency that lifts the load more slowly takes in the same energy, but at a lower power.
:::

::: figure fig:pwr-ex-motor {fig=s15-05-ex-motor width=1}
The motor of @ex:pwr-motor. (a) It winds up a cord and lifts a load of \qty{10}{kg} by \qty{2.0}{m}. (b) The Sankey diagram of the lift, to scale. Of \qty{300}{J} from the supply, \qty{196}{J} (65 %) becomes $U_g$ of the load and \qty{104}{J} (35 %) becomes thermal energy.
:::

## Engines, lamps and muscles

The efficiencies of real machines spread over a wide range, @tbl:pwr-efficiencies. A petrol engine turns about 30 % of the chemical energy of its fuel into work that drives the car [@urone2022]. The other 70 % warms the engine, the exhaust gas and the cooling water, @fig:pwr-car. In winter the heater of the car uses part of this waste to warm the people inside.

| Machine or body | Efficiency |
| --- | --- |
| large electric motor | about 98 % |
| coal power station | about 42 % |
| petrol engine | about 30 % |
| muscles, in cycling or climbing | about 20 % |
| LED lamp | about 25 % |
| filament lamp | about 8 % |

: Typical efficiencies. The value for LED lamps comes from a report of the US Department of Energy of 2022 [@doe2022ssl], and the others come from @urone2022. {#tbl:pwr-efficiencies}

::: figure fig:pwr-car {fig=s15-05-car width=0.9}
The Sankey diagram of a petrol engine, for each \qty{100}{J} of chemical energy in its fuel. About \qty{30}{J} becomes work that drives the car, and about \qty{70}{J} becomes thermal energy of the engine, the exhaust gas and the cooling water.
:::

An old filament lamp of \qty{60}{W} gives out only about \qty{5}{W} as light. The other \qty{55}{W} warms the lamp and the room [@urone2022]. So its efficiency is $\qty{5}{W} / \qty{60}{W} = 0.083$, about 8 %. Lamp makers measure light in lumens. A common LED lamp gives out 81 lumens for each watt that it takes in. White light of its colour carries 323 lumens in each watt, so 81 lumens are $81 / 323 = 0.25$ of a watt of light. Each watt that goes into the lamp gives out a quarter of a watt as light: the lamp turns about 25 % of its power into light, and the rest warms the lamp [@doe2022ssl]. An LED lamp needs much less power for the same light, and it stays cool enough to touch (@fig:pwr-lamps).

::: figure fig:pwr-lamps {fig=s15-05-lamps width=1}
The Sankey diagrams of two lamps, for each \qty{100}{J} of electrical energy. (a) A filament lamp gives out about \qty{8}{J} as light, and the rest as thermal energy. (b) An LED lamp gives out about \qty{25}{J} as light, three times as much as the filament lamp.
:::

Your muscles work like an engine that burns food. When you cycle or climb, they turn about 20 % of the chemical energy of the food into work [@urone2022]. The other 80 % warms your body, so you grow hot on a long climb. The engines in @tbl:pwr-efficiencies waste more than half of their energy, but a large electric motor wastes only a few percent. Why do engines do so badly? An engine that runs on heat takes in heat at a high temperature and gives out heat at a lower one. These two temperatures set a limit to its efficiency, and for real engines this limit is well below 100 %. T1 shows why.

## A chain of machines

The motor of @ex:pwr-motor runs on electricity, and the electricity comes from a power station. A coal power station turns about 42 % of the chemical energy of the coal into electrical energy [@urone2022]. The power lines then lose about 5 % of the electrical energy as thermal energy of the wires, so their efficiency is 0.95 [@eia2023td]. Each machine in a chain passes on its share of the energy that it gets, so the efficiencies multiply:
$$ \eta = \eta_1 \eta_2 \eta_3 . $$ {#eq:pwr-chain}

::: example ex:pwr-chain (From coal to a lifted load)
The motor of @ex:pwr-motor takes its energy from a coal power station with $\eta_1 = 0.42$, through power lines with $\eta_2 = 0.95$. Find the efficiency of the whole chain, and the chemical energy of the coal that one lift needs.

Inputs: $\eta_1 = 0.42$; $\eta_2 = 0.95$; $\eta_3 = 0.654$ (the motor); $E_\text{out} = \qty{196.2}{J}$ (the useful energy of the lift).

Estimate: $0.4 \times 1 \times 0.65 = 0.26$, about a quarter.

*The whole chain.* By @eq:pwr-chain,
$$ \eta = \eta_1 \eta_2 \eta_3 = 0.42 \times 0.95 \times 0.654 = 0.261 \approx 0.26 . $$

*The coal.* By @eq:pwr-efficiency for the whole chain,
$$ E_\text{in} = \frac{E_\text{out}}{\eta} = \frac{\qty{196.2}{J}}{0.260946} = \qty{751.88}{J} \approx \qty{752}{J} . $$

*Step by step.* The station sends $0.42 \times \qty{751.88}{J} = \qty{315.79}{J}$ into the lines, and it wastes $\qty{751.88}{J} - \qty{315.79}{J} = \qty{436.09}{J}$. The lines pass on $0.95 \times \qty{315.79}{J} = \qty{300.0}{J}$ to the motor, and they waste \qty{15.79}{J}. The motor wastes \qty{103.8}{J}, and \qty{196.2}{J} ends as $U_g$ of the load.

Units: each $\eta$ has no unit, so $E_\text{in}$ is in joules, like $E_\text{out}$.

Check: the four parts add up to $\qty{436.09}{J} + \qty{15.79}{J} + \qty{103.8}{J} + \qty{196.2}{J} = \qty{751.88}{J}$, so no energy is lost from the count. Even with $\eta_2 = 1$, the chain would have only $0.42 \times 0.654 = 0.275$, less than its worst machine.
:::

In @fig:pwr-chain, drawn to scale, the band from the coal is wide, and most of it bends away at the power station. So the power station decides the efficiency of the chain, far more than the lines or the motor. In the moving version of @fig:pwr-chain, you set the efficiency of each machine, and the diagram and the total efficiency update.

::: figure fig:pwr-chain {fig=s15-05-chain width=1 interactive=pwr-sankey}
The Sankey diagram of the chain of @ex:pwr-chain, to scale. Of \qty{752}{J} of chemical energy in the coal, \qty{436}{J} is wasted at the power station, \qty{15.8}{J} in the power lines and \qty{104}{J} in the motor. The other \qty{196}{J}, 26 %, ends as $U_g$ of the load.
:::

S19 shows how to find the electrical power that a motor or a lamp takes in, from the current and the voltage of the supply.

::: check chk:pwr-efficiency
1. A motor takes in \qty{500}{J} and gives out \qty{400}{J} of useful energy. Find its efficiency.
2. A lamp takes in \qty{10}{W} and gives out \qty{2.0}{W} as light. Find its efficiency, and the power that warms the room.
3. A seller says that his motor has an efficiency of 110 %. Why can this not be true?
4. Two machines in a chain have efficiencies of 0.50 and 0.80. Find the efficiency of the chain.
5. In a Sankey diagram of a lamp, the band that comes in is \qty{4.0}{cm} wide, and the band of light is \qty{0.8}{cm} wide. Find the efficiency of the lamp.
:::

---
title: Engines and cycles
---

Why does a steam engine need cold water as well as a fire? The engines that Smeaton measured filled a cylinder with steam and then sprayed cold water into it. The steam condensed, and the air outside pushed the piston down. Without the cold spray the engine stopped. This section shows that every engine needs a cold body as well as a hot one. It also sets up the picture that the rest of the chapter uses.

## Hot and cold reservoirs

An engine takes heat from something hot, such as a flame, the hot gas of a furnace or the water of a reactor. It must also give heat to something cold, such as the air, a river or the sea. We describe both by an ideal body whose temperature stays fixed.

::: definition def:eng-reservoir (Heat reservoir)
A **heat reservoir** is a body whose temperature stays fixed while it gives out or takes in heat. It must be large, or kept at its temperature by a fuel or a flow, so that each joule barely changes its temperature.
:::

A furnace kept hot by its fuel acts as a reservoir at a high temperature $T_\mathrm{h}$. A river acts as one at a low temperature $T_\mathrm{c}$. The river does warm a little, as @ex:eng-river shows, but the engine sees nearly the same $T_\mathrm{c}$ all the time.

## The cycle

A gas that expands in a cylinder does work only until the piston reaches the end. To go on, an engine must bring its gas back to where it began and start again. So every engine that runs for hours works in a cycle.

::: definition def:eng-cycle (Thermodynamic cycle)
A **thermodynamic cycle** is a series of processes that brings a system back to its first state. Every function of state then takes its first value again, so over one turn the change of the internal energy is $\Delta U = 0$.
:::

On the $p$-$V$ diagram a cycle is a closed path. @sec:hwk-pv-work showed that the net work done by the gas in one turn, the closed integral $\oint p\,\mathrm{d}V$ (math3:N2), is the area inside the path. On a clockwise path the gas does more work as it expands than is done on it as it is squeezed. So a clockwise path gives out work, and that is the path of an engine.

## The heat engine

Now we can put the reservoirs and the cycle together. An engine sits between a hot and a cold reservoir and runs its cycle again and again.

::: definition def:eng-heat-engine (Heat engine)
A **heat engine** is a device that works in a cycle. In each turn it takes the heat $Q_\mathrm{h}$ from a hot reservoir at $T_\mathrm{h}$ and gives out the work $W_\mathrm{out}$. It gives the heat $Q_\mathrm{c}$ to a cold reservoir at $T_\mathrm{c}$.
:::

In this chapter $Q_\mathrm{h}$, $Q_\mathrm{c}$ and $W_\mathrm{out}$ are positive numbers, and the arrows of a diagram show which way each one goes (@fig:eng-energy-diagram). Over one turn $\Delta U = 0$. The heat into the engine is $Q_\mathrm{h} - Q_\mathrm{c}$, and the work done on it is $-W_\mathrm{out}$, so the first law $\Delta U = Q + W$ gives
$$ W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c} . $$ {#eq:eng-first-law}
The work comes out of the heat. Each joule that the hot reservoir gives either leaves as work or goes on to the cold reservoir.

::: figure fig:eng-energy-diagram {fig=t1-06-energy-diagram width=0.8 interactive=eng-energy-flows}
The energy diagram of a heat engine. In each turn the engine, the circle, takes the heat $Q_\mathrm{h}$ from the hot reservoir above. It gives out the work $W_\mathrm{out}$ to the right and the heat $Q_\mathrm{c}$ to the cold reservoir below. The width of each arrow is in proportion to its energy, here for an efficiency of 0.34.
:::

## The efficiency

The fuel pays for $Q_\mathrm{h}$, and the work is what we want from it. Their ratio tells us how good an engine is.

::: definition def:eng-efficiency (Thermal efficiency)
The **thermal efficiency** $\eta$ of a heat engine is the work that it gives out for each joule of heat from the hot reservoir,
$$ \eta = \frac{W_\mathrm{out}}{Q_\mathrm{h}} = 1 - \frac{Q_\mathrm{c}}{Q_\mathrm{h}} . $$ {#eq:eng-efficiency}
:::

The second form follows from @eq:eng-first-law. The efficiency of an engine is a pure number, often given as a percentage. A coal power station has $\eta = 0.34$: of each \qty{100}{J} from its fuel, \qty{34}{J} leave as electric energy and \qty{66}{J} warm a river or the air.

Could an engine have $Q_\mathrm{c} = 0$ and $\eta = 1$? The first law allows it. Experience says no. Every engine ever built gives heat to something colder, and we take this as a law. No engine that works in a cycle can take heat from one reservoir and turn it all into work. This is the *second law of thermodynamics*, in the form that Kelvin gave it. Chapter 7 states it with care, gives its other forms and shows what follows. In this chapter we take it as a fact of experience. It answers half of the question of the chapter: an engine must give some heat to a cold body, so $\eta < 1$. How large $Q_\mathrm{c}$ must be is the other half, and @sec:eng-carnot answers it.

## Newcomen and Watt

From 1712 the engines of Thomas Newcomen pumped water out of English mines [@thurston1878]. Steam at about the pressure of the air filled a large cylinder under a piston. A jet of cold water into the cylinder condensed the steam. The air above then pushed the piston down and worked the pump through a beam. Each jet cooled the whole cylinder, and the next charge of steam had to warm it again. Most of the heat of the fire went into this warming and cooling, and none of it did work.

James Watt saw the waste. In his patent of 1769 he condensed the steam in a separate vessel, kept cold, while the cylinder stayed hot [@thurston1878]. The hot and the cold parts of the engine were now apart, as in @fig:eng-energy-diagram. The engineers of the time measured an engine by its *duty*. It is the weight of water in pounds that the engine raised by one foot for each bushel of coal, and a bushel weighed 84 pounds.

::: example ex:eng-duty (The duty of the engines of Newcomen)
Smeaton's fifteen engines had a mean duty of 5.59 million pounds raised one foot [@thurston1878]. Find their efficiency. Take one foot-pound as \qty{1.356}{J}, one pound as \qty{0.4536}{kg} and \qty{30}{MJ/kg} as the heat that coal gives when it burns.

*Solve.* The work for each bushel is $5.59 \times 10^6 \times \qty{1.356}{J} = \qty{7.58}{MJ}$. The bushel has a mass of $84 \times 0.4536 = \qty{38.1}{kg}$, so it gives $38.1 \times \qty{30}{MJ} = \qty{1.14}{GJ}$ of heat. By @eq:eng-efficiency,
$$ \eta = \frac{\qty{7.58}{MJ}}{\qty{1143}{MJ}} = 0.0066 . $$
The engines turned less than one per cent of the heat of the coal into work.

*Check.* The engines of Watt raised a little more than 30 million pounds one foot for each bushel [@thurston1878]. The same steps give $\eta = 0.036$, about five times as much, as @fig:eng-opening shows. The heat of the coal of the time is the least sure number here. Any value from 25 to \qty{32}{MJ/kg} leaves the efficiency below one per cent.
:::

::: check chk:eng-cycles
1. An engine takes \qty{2.0}{kJ} from a hot reservoir in each turn and gives \qty{1.5}{kJ} to a cold one. Find its work in each turn and its efficiency.
2. A power station gives out \qty{600}{MW} of electric power with an efficiency of 0.40. Find the heat that it takes from its fuel each second, and the heat that it gives to its cooling water.
3. Why must an engine that runs for hours work in a cycle?
4. An inventor shows an engine that takes \qty{1000}{J} from a flame in each turn and gives out \qty{1000}{J} of work, with no other exchange. Which law does it break?
:::

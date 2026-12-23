---
title: "Lab: a Peltier module"
---

A Peltier module is a flat square of ceramic, four centimetres across, with pairs of small semiconductor blocks inside. Put it between a hot body and a cold one, and it gives out an electric current: it is an engine. Drive a current through it, and it moves heat from one face to the other: it is a fridge. The same module, a resistor and the Arduino of @lab:tem-jar-zero measure it both ways against the limits of @sec:sdl-carnot-theorem, and @fig:sdl-lab-setup shows the kit.

::: figure fig:sdl-lab-setup {fig=t1-07-lab-setup width=1}
The kit of @lab:sdl-peltier, not to scale. A heat sink stands in a bowl of water, with the module on its top face and a steel cup of water on the module. Probe 1 is in the cup and probe 2 in the bowl. (a) As an engine, the module drives a current through a resistor, and the Arduino reads the voltage. (b) As a fridge, a supply of \qty{5}{V} drives the module through a meter.
:::

::: lab lab:sdl-peltier (A Peltier module as an engine and as a fridge) {kind=home kit=maker}
*Goal.* Run a Peltier module as an engine between a cup of hot water and a bowl of cold water, and find its efficiency. Then drive it as a fridge that cools the cup, and find the heat that it moves for each joule of work. Compare both with the reversible limits.

*Kit.* You need a module of the type TEC1-12706, with a resistance of about \qty{2}{\ohm} [@hebei2004tec]. You also need the aluminium heat sink of a computer chip and a little thermal paste. Add a steel cup with a flat bottom, a bowl that holds \qty{2}{L} of water and a block of foam. You need a resistor of \qty{3.3}{\ohm} rated for \qty{5}{W}, a supply of \qty{5.0}{V} that gives \qty{3}{A}, and a meter with a range of \qty{10}{A}. Add a kitchen scale, a kettle and two DS18B20 probes on the Arduino.

*Steps, part 1.*

1. Put both probes in one glass of water at room temperature, and log them for a minute. Write down the difference between their readings, so that you can take it off later.
2. Stand the heat sink in the bowl, fins down. Pour in \qty{2.0}{kg} of water at about \qty{15}{°C}, up to a little below its top face. Spread thermal paste on both faces of the module, and press it onto the heat sink.
3. Join the resistor across the two leads of the module, and its ends to the pins A0 and GND of the Arduino.
4. Weigh \qty{150}{g} of water at about \qty{80}{°C} into the cup. Put probe 1 in the cup and probe 2 in the bowl, and set the cup on the module.
5. Log the two temperatures and the voltage across the resistor every \qty{10}{s} for \qty{10}{min}. If the voltage reads zero, swap the two wires at the Arduino.
6. Weigh \qty{150}{g} of water at about \qty{71}{°C} into the cup again, and stand it on the foam. Log it for \qty{4}{min}. This run gives the heat that the cup loses to the air.

*Steps, part 2.*

7. Take the resistor off. Fill the cup with \qty{150}{g} of fresh water and the bowl with \qty{2.0}{kg}, both at room temperature. Set the cup on the module.
8. Join the supply to the module through the meter. Switch on, and watch probe 1 for the first minute. If the cup warms, switch off and swap the leads.
9. Log the two temperatures for \qty{10}{min}, and write down the current every two minutes.

::: safety
Never drive the module without the heat sink in water. Without it the hot face soon passes \qty{100}{°C}, and the module fails. Keep to \qty{5}{V}. Water from the kettle scalds, so set the bowl on a flat, steady table. Keep the water away from the Arduino, the supply and the meter, and dry your hands before you touch them.
:::
:::

## The analysis of part 1

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from a model of the module with a Seebeck coefficient of \qty{0.048}{V/K}, a resistance of \qty{2.0}{\ohm} and a conductance of \qty{0.54}{W/K}. Each contact with the cup and the heat sink adds a resistance to the flow of heat. The cup loses heat to a room at \qty{21}{°C}. Each temperature is rounded to the step of the probe, \qty{0.0625}{K}.

| $t$ (min) | cup (°C) | bowl (°C) | $V$ (V) |
| --- | --- | --- | --- |
| 0 | 80.0000 | 15.0000 | 1.206 |
| 1 | 76.7500 | 15.1875 | 1.143 |
| 2 | 73.7500 | 15.3750 | 1.083 |
| 3 | 70.8125 | 15.5000 | 1.027 |
| 4 | 68.1250 | 15.6875 | 0.973 |
| 5 | 65.5000 | 15.8125 | 0.923 |
| 6 | 63.0625 | 16.0000 | 0.875 |
| 7 | 60.7500 | 16.1250 | 0.830 |
| 8 | 58.5625 | 16.2500 | 0.787 |
| 9 | 56.4375 | 16.3750 | 0.746 |
| 10 | 54.5000 | 16.5000 | 0.707 |

: The module as an engine: the cup, the bowl and the voltage across the resistor. Simulated readings. {#tbl:sdl-lab-engine}

*The heat in.* Take the efficiency at minute 3. From minute 2 to minute 4 the cup cooled by \qty{5.625}{K}. Its water has the heat capacity $0.150 \times 4186 = \qty{628}{J/K}$, so it lost $628 \times 5.625/120 = \qty{29.4}{W}$. Not all of that went into the module. On the foam, in step 6, the cup cooled at \qty{0.57}{K/min} near \qty{71}{°C}, \qty{50}{K} above the room. That is $628 \times 0.57/60 = \qty{6.0}{W}$ to the air. So the module took in $\Phi_\mathrm{h} = 29.4 - 6.0 = \qty{23.4}{W}$.

*The work out.* At minute 3 the voltage is \qty{1.027}{V}, so the resistor takes the power $P = V^2/R = 1.027^2/3.3 = \qty{0.320}{W}$. That power is the work of the engine each second. The efficiency is
$$ \eta = \frac{P}{\Phi_\mathrm{h}} = \frac{0.320}{23.4} = 0.0137 . $$

*Against Carnot.* The cup is at \qty{343.96}{K} and the bowl at \qty{288.65}{K}. By @eq:sdl-limit, no engine between them can beat $1 - 288.65/343.96 = 0.161$. The module reaches $0.0137/0.161 = 0.085$ of the limit, less than a tenth. Where does the rest of the heat go? Most of it crosses the module by plain conduction, from the hot face to the cold one. That is heat across a finite difference, the irreversible process of @sec:sdl-irreversible, and it gives no work. The current also heats the resistance of the module, which wastes more. @fig:sdl-lab-readings draws the readings of both parts.

::: figure fig:sdl-lab-readings {fig=t1-07-lab-readings width=1}
Simulated readings of @lab:sdl-peltier. (a) Part 1: the temperatures of the cup and the bowl against the time. (b) Part 1: the voltage across the resistor. (c) Part 2: the module driven as a fridge. The cup falls below the bowl after a few seconds and ends at \qty{10.5}{°C}, while the bowl warms to \qty{22.5}{°C}.
:::

*The errors.* The probes read in steps of \qty{0.0625}{K}, which is \qty{1}{\%} of the fall of \qty{5.625}{K}. Each probe may be off by up to \qty{0.5}{K} [@maxim2019ds18b20], but a fall is a difference of one probe, so the offset cancels. The loss to the air is the larger doubt. On the foam the cup loses heat through its base as well, and on the module it does not. A loss of \qty{4}{W} instead of \qty{6}{W} would give $\eta = 0.320/25.4 = 0.0126$, still less than a tenth of the limit. The simulated cup is water only. A real steel cup of \qty{100}{g} holds about \qty{50}{J/K} more, \qty{8}{\%} of the \qty{628}{J/K} of the water, so weigh yours empty and add its heat capacity.

## The analysis of part 2

| $t$ (min) | cup (°C) | bowl (°C) | $I$ (A) |
| --- | --- | --- | --- |
| 0 | 21.0000 | 21.0000 | 2.080 |
| 2 | 18.3125 | 21.3125 | 2.041 |
| 4 | 16.0000 | 21.6875 | 2.006 |
| 6 | 13.9375 | 21.9375 | 1.975 |
| 8 | 12.1250 | 22.2500 | 1.948 |
| 10 | 10.5000 | 22.5000 | 1.923 |

: The module as a fridge at \qty{5.0}{V}: the cup, the bowl and the current. Simulated readings. {#tbl:sdl-lab-fridge}

*The heat moved.* In \qty{10}{min} the cup cooled by \qty{10.5}{K}, so its water lost $628 \times 10.5 = \qty{6594}{J}$. The air of the room warmed it at the same time. Step 6 gives a loss to the air of $6.0/50 = \qty{0.12}{W/K}$, and the cup was on average \qty{5.25}{K} below the room. So the air gave it $0.12 \times 5.25 \times 600 = \qty{378}{J}$, which the module also had to move. In all, $Q_\mathrm{c} = 6594 + 378 = \qty{6972}{J}$.

*The work in.* The current fell from \qty{2.08}{A} to \qty{1.92}{A}, about \qty{2.00}{A} on average. The supply did the work $W_\mathrm{in} = 5.00 \times 2.00 \times 600 = \qty{6000}{J}$. So the module moved
$$ \frac{Q_\mathrm{c}}{W_\mathrm{in}} = \frac{6972}{6000} = 1.16 $$
joules of heat for each joule of work.

*Against the limit.* At the end the cup is at \qty{283.65}{K} and the bowl at \qty{295.65}{K}. By @eq:sdl-fridge-limit, a reversible fridge between them could move $283.65/12.0 = 23.6$ joules for each joule. Earlier in the run the difference was smaller and the limit larger. So the module did at most $1.16/23.6 = 0.049$ of the best, about \qty{5}{\%}. Does the first law hold as well? The bowl checks it: its water and heat sink take \qty{8572}{J/K}, and they warmed by \qty{1.5}{K}, which is \qty{12.9}{kJ}. The first law asks for $Q_\mathrm{c} + W_\mathrm{in} = \qty{13.0}{kJ}$.

*The answer to the Predict.* The cup grows colder than the bowl, and it goes on cooling while the bowl warms. Heat flows from the colder body to the warmer one. That does not break the Clausius statement, since it is not the only result. The supply does \qty{6.0}{kJ} of work, and all of it ends as heat in the bowl. Switch the supply off, and heat flows back from the bowl to the cup by itself.

::: check chk:sdl-peltier-lab
1. Find the electric power of the module at minute 0 and at minute 10 of part 1.
2. Why must you take the loss to the air off the cooling of the cup in part 1?
3. Name two processes inside the module that make it irreversible.
4. In part 2, suppose that you swap the leads of the supply. What happens to the cup and to the bowl? Does that break any law?
:::

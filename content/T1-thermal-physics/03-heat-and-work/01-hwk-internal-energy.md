---
title: Internal energy
---

A cup of hot tea sits still on a table. It has no speed, so in the language of M1 its kinetic energy is zero. It stays at the height of the table, so its potential energy does not change. Yet it warms your hands, and it can melt an ice cube. Where is the energy that does this? It is inside the tea, in the motion of its molecules.

## The energy inside a body

In M1 a body had kinetic energy when it moved as a whole, and potential energy from its place in a field. Inside the body, its molecules move as well. In a gas they fly from wall to wall. In a liquid they slide past one another, and in a solid they shake about fixed places. Molecules of two or more atoms also turn and vibrate. Forces act between the molecules, and those forces give a potential energy of the bonds.

::: definition def:hwk-internal-energy (Internal energy)
The **internal energy** $U$ of a system is the energy of its molecules, in the frame where the system as a whole is at rest. It is the kinetic energy of their motion, from place to place, in rotation and in vibration. To that it adds the potential energy of the forces between them.
:::

So the total energy of a body is its kinetic energy as a whole, plus its potential energy, plus $U$. A ball that flies across a room has all three. Thermal physics studies the third, so we take systems at rest, with no change of height, and follow $U$ only. Inside the molecules there is more energy, in the electrons, the nuclei and the chemical bonds. We leave it out of $U$ until a process changes it, as burning does. @fig:hwk-molecules shows what $U$ holds in a gas and in a solid.

::: figure fig:hwk-molecules {fig=t1-03-molecules width=1}
What the internal energy holds. (a) The atoms of helium fly from place to place, and $U$ is their kinetic energy. (b) The molecules of nitrogen fly and also turn. (c) The atoms of a solid shake about their places, and the bonds between them, drawn as springs, hold potential energy as they stretch.
:::

## The internal energy of an ideal gas

For one kind of system we can already compute $U$. Why is the ideal gas the easy case? In a monatomic ideal gas, such as helium or argon, the molecules are single atoms. They do not turn or vibrate in any way that holds energy, and they exert no forces on one another between collisions. So $U$ is the kinetic energy of the atoms as they move from place to place, and nothing more. @sec:gas-kinetic-temperature found its mean for one atom, $\tfrac32 k_\mathrm{B} T$ (@eq:gas-mean-energy). For $N$ atoms, or $n$ moles,
$$ U = \tfrac32 N k_\mathrm{B} T = \tfrac32 nRT . $$ {#eq:hwk-u-monatomic}

So the internal energy of a given ideal gas depends on its temperature and on nothing else. Squeeze the gas into half the volume at the same temperature, and $U$ stays the same. Double its kelvin temperature, from 300 to \qty{600}{K}, and $U$ doubles. By the ideal-gas law, $nRT = pV$, so we can also write $U = \tfrac32 pV$.

Molecules of nitrogen and oxygen, the main parts of air, have two atoms each. Near room temperature they turn as well as fly, and their rotation holds energy too. For such a gas
$$ U = \tfrac52 nRT . $$ {#eq:hwk-u-diatomic}
Chapter 4 explains where the $\tfrac52$ comes from. Again $U$ is proportional to $T$, with a larger factor (@fig:hwk-u-gases). For liquids and solids there is no simple formula, because the forces between the molecules matter. Chapter 4 measures their internal energy by heating them.

::: figure fig:hwk-u-gases {fig=t1-03-u-gases width=0.8}
The internal energy of one mole of helium, $\tfrac32 RT$, and of one mole of air, $\tfrac52 RT$, against the kelvin temperature. Both are straight lines through the origin. At \qty{300}{K} they reach \qty{3.74}{kJ} and \qty{6.24}{kJ}.
:::

::: example ex:hwk-balloon (The energy in a balloon of helium)
A party balloon holds \qty{10}{L} of helium at \qty{20}{°C} and \qty{101.3}{kPa}. Find its internal energy.

*Solve.* Helium is monatomic, so by @eq:hwk-u-monatomic and the ideal-gas law
$$ U = \tfrac32 pV = 1.5 \times \qty{101300}{Pa} \times \qty{0.010}{m^3} = \qty{1520}{J} . $$

*Check.* The amount is $n = pV/RT = 1013/(8.314 \times 293.15) = \qty{0.416}{mol}$, and $\tfrac32 nRT$ gives the same \qty{1520}{J}. That is the work to lift a mass of \qty{1}{kg} through \qty{155}{m}, held in a balloon that weighs a few grams.
:::

## A function of state

Look again at a cup of tea at \qty{25}{°C}. Did it reach that temperature from a kettle, or from a long time of stirring? No test on the tea can say. Its molecules move in the same way in both cases, so its internal energy is the same. This is the answer to the question of @fig:hwk-predict: the two cups end in the same state, with the same energy.

Three quantities give the state of a fixed amount of gas: its pressure, its volume and its temperature. By the ideal-gas law, any two of them fix the third. The internal energy depends on nothing but the state.

::: definition def:hwk-function-of-state (Function of state)
A **function of state** is a quantity that has one value in each state of a system, whatever happened to the system before.
:::

The temperature, the pressure, the volume and the internal energy are all functions of state. So when a system goes from a state 1 to a state 2, the change $\Delta U = U_2 - U_1$ is the same by every path between them. Think of a walk over a hill. Your height above the sea depends only on where you stand. The distance that you walk to get there depends on the path that you take. The internal energy is like the height. @sec:hwk-heat-and-work shows that heat and work are like the distance.

::: example ex:hwk-room (The air in a room, before and after heating)
@exr:gas-room-energy took the air of a room of \qty{50}{m^3} at \qty{101.3}{kPa}. A heater warms it from 15 to \qty{22}{°C}. The room is not airtight, so air leaks out and the pressure stays the same. Find the internal energy of the air in the room before and after. Take air as a diatomic ideal gas.

*Solve.* By @eq:hwk-u-diatomic and the ideal-gas law, $U = \tfrac52 nRT = \tfrac52 pV$. The pressure and the volume of the room are the same before and after, so
$$ U = 2.5 \times \qty{101300}{Pa} \times \qty{50}{m^3} = \qty{12.7}{MJ} $$
both times. The heating did not change the internal energy of the air in the room.

*Check.* Before, the room holds $n = pV/RT = \qty{2114}{mol}$ at \qty{288.15}{K}. After, it holds \qty{2064}{mol} at \qty{295.15}{K}. Each molecule has \qty{2.4}{\%} more energy, and \qty{2.4}{\%} of the molecules have left. The energy of the heater went into the walls and the furniture, and out with the air that leaked.
:::

::: check chk:hwk-internal-energy
1. Find the internal energy of \qty{2.0}{mol} of argon at \qty{400}{K}.
2. A monatomic ideal gas is squeezed to half its volume, and its pressure doubles. Did its internal energy change?
3. Find the internal energy of \qty{1.0}{mol} of nitrogen at \qty{300}{K}. By how much does it grow when the gas warms to \qty{310}{K}?
4. Take a gas in a cylinder. Which of these are functions of state: its temperature, the work done on it in the last hour, its volume, its internal energy?
:::

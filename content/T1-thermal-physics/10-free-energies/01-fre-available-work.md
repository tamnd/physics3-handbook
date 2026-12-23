---
title: The work you can get
---

A steel bottle of compressed air stands in the corner of a workshop. Connect it to a drill and open the valve, and the drill bores through oak. Yet the air in the bottle is as cool as the air in the room. The internal energy of an ideal gas depends only on its temperature, as @sec:hwk-internal-energy showed. So a mole of air in the bottle has no more energy than a mole of air outside. Somebody must pay for the holes in the oak, and it cannot be the gas.

## The room pays

Let the gas expand slowly and watch the heat. It pushes a piston, gives out work, and would cool. But the room is warm and feeds it, so the gas stays at the temperature of the room. Its energy does not change, and every joule of work came in as a joule of heat. The room has paid.

The bottle still holds something of value. Its gas has little room and so a low entropy. As it spreads out, it can take in heat at the temperature of the room. For any system in a room at $T_0$ this was worked out in @eq:ent-work-out. The most work comes out when no entropy is made, and it is
$$ W_\mathrm{max} = T_0\,\Delta S - \Delta U . $$ {#eq:fre-max-work}

Read it as a list of who pays. The last term, $-\Delta U$, is the energy that the system itself gives up. The first, $T_0\,\Delta S$, is the most heat that the room can add. If the entropy of the system grows, the room helps. If it falls, the room takes a share, and that share is lost for work.

::: example ex:fre-gas-work (A mole of gas at room temperature)
One mole of an ideal gas at \qty{298.15}{K} expands from \qty{10}{bar} to \qty{1.0}{bar}, in a room at the same temperature. Find the most work that it can give.

*Estimate.* Work at a fixed temperature comes in portions of $RT$, which is about \qty{2.5}{kJ/mol} here. Ten times the volume should give a few of them.

*Solve.* The temperature is the same at both ends, so $\Delta U = 0$. The volume grows to ten times its first value, so the entropy grows by $R\ln 10 = 8.314 \times 2.3026 = \qty{19.14}{J/K}$. Then
$$ W_\mathrm{max} = T_0\,\Delta S = 298.15 \times 19.14 = \qty{5.71}{kJ} . $$

*Check.* The unit is $\unit{K} \times \unit{J/K} = \unit{J}$. The number is 2.3 portions of $RT$, as we guessed. All of it is heat from the room. A gas that only doubles its volume gives \qty{1.72}{kJ} by the same rule.
:::

Hot water is the other way round. A kilogram that cools from \qty{80}{°C} to \qty{20}{°C} gives up \qty{251.2}{kJ}. As it cools its entropy falls by \qty{779}{J/K}, and somebody has to take this entropy. The room takes it at \qty{293}{K}, and with it \qty{228.5}{kJ} of heat. Only \qty{22.7}{kJ} are left as work. @fig:fre-room puts the two cases side by side.

::: figure fig:fre-room {fig=t1-10-room width=1}
Who pays for the work, in a room of fixed temperature. (a) A mole of gas goes from \qty{10}{bar} to \qty{1}{bar}. Its energy stays the same, and the room pays all the work. (b) A kilogram of water cools from \qty{80}{°C} to \qty{20}{°C}. Most of the energy that it gives up must go to the room as heat.
:::

## The air takes its share

The drill does not get all of the work. When a piston moves out, it pushes away the air of the room, at the pressure $p_0$. If the volume of the system grows by $\Delta V$, this takes the work $p_0\,\Delta V$. It lifts the atmosphere a little, and it turns no drill. It is the lower strip in @fig:fre-push. What is left for use is
$$ W_\mathrm{use} \le T_0\,\Delta S - \Delta U - p_0\,\Delta V . $$ {#eq:fre-useful-work}

::: figure fig:fre-push {fig=t1-10-push width=0.85}
The work of a mole of gas that expands from \qty{10}{bar} to \qty{1}{bar} at \qty{298.15}{K}. The whole area under the curve is \qty{5.71}{kJ}. The strip below \qty{1}{bar}, \qty{2.23}{kJ}, pushes the air of the room away. The part above it, \qty{3.48}{kJ}, can drive a machine.
:::

For the mole of gas in @fig:fre-push the air takes \qty{2.23}{kJ} of \qty{5.71}{kJ}. The gas stops when its pressure is that of the room. If it is also as warm as the room, nothing can make it move any more, and it has no work left to give. The same is true of every system. It can give work until it has the temperature and the pressure of its surroundings.

::: definition def:fre-available-work (Available work)
The **available work** of a system is the most useful work that it can give as it comes to the temperature $T_0$ and the pressure $p_0$ of its surroundings. It trades heat with nothing else, and
$$ W_\mathrm{av} = (U - U_0) + p_0\,(V - V_0) - T_0\,(S - S_0) . $$ {#eq:fre-available-work}
Here $U$, $V$ and $S$ belong to the system as it is now. $U_0$, $V_0$ and $S_0$ belong to the same system at $T_0$ and $p_0$. Engineers call the available work the exergy.
:::

This is @eq:fre-useful-work for the road from the state now to the state of rest. The available work belongs to the system and its surroundings together. A bucket of ice water can drive a small engine in a kitchen, and it is worth nothing in a cold store at \qty{0}{°C}.

::: example ex:fre-three-boxes (The three boxes)
Find the available work of the three boxes of @fig:fre-predict. Take $p_0 = \qty{100}{kPa}$ and $T_0 = \qty{293.15}{K}$, and treat the air as an ideal gas.

*Solve.* (a) The volume of the water hardly changes. Its entropy falls by $C\ln(T/T_0)$ on the way to the temperature of the room, so
$$ W_\mathrm{av} = C\left[(T - T_0) - T_0\ln\frac{T}{T_0}\right] = 4186 \times (20.000 - 19.347) = \qty{2.73}{kJ} . $$

(b) The gas has the temperature of the room, so $U = U_0$. At the pressure $p_0$ it would fill $V_0 = pV/p_0 = \qty{2.0}{m^3}$. With $nRT_0 = pV = \qty{200}{kJ}$,
$$ W_\mathrm{av} = pV\ln\frac{p}{p_0} - (p - p_0)\,V = 200 \times 5.298 - 199 = \qty{861}{kJ} . $$

(c) An empty bottle has $U = 0$ and $S = 0$. With no gas in it, $V_0$ is zero as well. Only the middle term of @eq:fre-available-work is left:
$$ W_\mathrm{av} = p_0\,V = 100 \times 0.010 = \qty{1.0}{kJ} . $$

*Check.* The order is (b), (a), (c). The bottle of air beats the warm water by 300 to 1. Yet it is the water that has \qty{84}{kJ} more energy than at the temperature of the room. The \qty{861}{kJ} would lift a car of \qty{1500}{kg} by \qty{58}{m}. That is why divers and welders treat such bottles with respect.
:::

Did you give the empty bottle a zero? It holds no energy at all, and still it can do work. Fit it with a piston, and the air of the room drives the piston in. The first steam engines of Newcomen ran like that, with a nearly empty space below the piston and the atmosphere above it (@sec:eng-cycles). Energy and available work are two different things.

## Far from the room

@fig:fre-water shows the available work of a kilogram of water against its temperature, with the energy beside it. The curve is flat near the temperature of the room. Water at \qty{40}{°C} is nearly worthless as a source of work. At \qty{80}{°C} the difference of temperature is three times as large, and the available work is eight times as large. The energy grew only three times.

::: figure fig:fre-water {fig=t1-10-water width=1}
A kilogram of water in a room at \qty{20}{°C}. (a) The available work against the temperature of the water. It is zero at the temperature of the room and positive on both sides. (b) The energy above that of water at \qty{20}{°C}, on a scale ten times as coarse. The colder water has less energy than water at \qty{20}{°C}, and it can still give work.
:::

Look at the left end of the curve. Water at \qty{0}{°C} has *less* energy than water at the temperature of the room, and it can still give \qty{3.0}{kJ} for each kilogram. An engine can stand between the room and the cold water, with the room as its hot side. What counts is the distance from the surroundings, on either side.

This changes what it means to waste something. A power station may heat a town with its cooling water at \qty{40}{°C}. It gives away much energy and almost no work. A boiler at home burns gas at \qty{1900}{°C} to make water at \qty{40}{°C}. It keeps almost every joule and throws away almost all the work. The bill for the gas does not show this, but the available work does.

::: check chk:fre-available-work
1. Two moles of an ideal gas at \qty{300}{K} expand slowly to three times their volume, in a room at \qty{300}{K}. Find the most work, and say who pays it.
2. A system gives up \qty{500}{J} of energy, and its entropy falls by \qty{1.0}{J/K}. The room is at \qty{300}{K}. Find the most work.
3. The volume of the system in question 2 grows by \qty{1.0}{L}, and the air is at \qty{100}{kPa}. How much of the work is useful?
4. A stone lies on the floor. It has the temperature and the pressure of the room, and a large internal energy. What is its available work?
5. The entropy of water that cools falls. Why is this no conflict with the second law?
:::

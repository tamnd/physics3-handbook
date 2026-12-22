---
title: "Work on a $p$-$V$ diagram"
---

The hot gas in the cylinder of a car engine pushes a piston down and turns the wheels. How much work does it do? In M1 the work was a force times a distance. Here the force on the piston falls as the gas expands, so no single force will do. This section finds the work from the pressure and the volume, and shows it as an area on the $p$-$V$ diagram of @sec:gas-laws.

## Slow enough to have a state

A gas has one pressure and one temperature only when it is in equilibrium. Slam a piston into a cylinder, and the gas next to the piston is squeezed before the far end feels anything. For a moment the gas has no single pressure, and its state is no point on the $p$-$V$ diagram. Move the piston slowly instead, and the gas evens itself out at every step. It passes through a chain of equilibrium states.

::: definition def:hwk-quasi-static (Quasi-static process)
A **quasi-static process** is one slow enough that the system stays close to equilibrium at every moment. It then has a pressure, a volume and a temperature at each step, and its states form a path on the $p$-$V$ diagram.
:::

Slow here means slow next to the time that the gas needs to even out. A pressure wave crosses a cylinder of \qty{10}{cm} at the speed of sound, in about \qty{0.3}{ms}. So a piston that moves in a tenth of a second is slow, and the processes of this section are quasi-static.

## The work done on a gas

Take a gas at pressure $p$ in a cylinder, under a piston of area $A$ (@fig:hwk-boundary). The gas pushes the piston out with the force $pA$. To move the piston slowly, the surroundings must push back on it with the same force, $pA$, directed into the gas. Let the piston move out a small distance $\mathrm{d}x$, so that the volume grows by $\mathrm{d}V = A\,\mathrm{d}x$. The force of the surroundings points against the motion, so it does the work $-pA\,\mathrm{d}x = -p\,\mathrm{d}V$ on the gas. Add up the steps from the volume $V_1$ to $V_2$:
$$ W = -\int_{V_1}^{V_2} p\,\mathrm{d}V . $$ {#eq:hwk-work}

Here $W$ is the work done on the gas, as in the first law, @eq:hwk-first-law. When the gas expands, $\mathrm{d}V$ is positive and $W$ is negative, since the gas does work on its surroundings. When it is squeezed, $W$ is positive. The formula holds for any shape of container, since a wall that bulges out moves the same way as a piston.

## Work as an area

The integral in @eq:hwk-work is the area under the path on the $p$-$V$ diagram, from $V_1$ to $V_2$ (@fig:hwk-area). Each thin strip has the height $p$ and the width $\mathrm{d}V$, so its area is $p\,\mathrm{d}V$. When the path runs to the right, the gas expands and does work equal to this area, so $W$ is minus the area. When the path runs to the left, the surroundings do the work and $W$ is plus the area.

::: figure fig:hwk-area {fig=t1-03-area width=1}
The work as an area on the $p$-$V$ diagram. (a) A gas expands from $V_1$ to $V_2$. The tinted area under the path is the work that the gas does, $-W$, and each thin strip adds $p\,\mathrm{d}V$. (b) A gas goes round a closed path, clockwise. The tinted area inside is the net work that the gas does in one turn.
:::

A product of a pressure and a volume is an energy. A kilopascal times a litre is $\qty{1000}{Pa} \times \qty{0.001}{m^3}$, which is one joule. So on a diagram in kilopascals and litres, you can read the work straight off in joules.

## Four processes of an ideal gas

Four simple paths come up again and again. Each keeps one thing fixed, and @fig:hwk-four-processes draws them from one state. For each we find $W$ from @eq:hwk-work. For an ideal gas $U$ depends on nothing but the temperature, by @sec:hwk-internal-energy, and that gives $\Delta U$. The first law then gives the heat, $Q = \Delta U - W$.

::: figure fig:hwk-four-processes {fig=t1-03-four-processes width=0.8 interactive=hwk-four-processes}
Four quasi-static processes of a monatomic ideal gas, from one state at \qty{1.0}{L} and \qty{300}{kPa}. At a fixed volume the pressure falls to \qty{100}{kPa}. At a fixed pressure the gas expands to \qty{3.0}{L}. At a fixed temperature it follows the isotherm to \qty{100}{kPa}. With no heat it follows the steeper adiabat to \qty{48}{kPa}.
:::

*At a fixed volume* the process is *isochoric*, as for gas in a closed rigid can on a stove. The piston does not move, so $W = 0$, and all the heat goes into the internal energy, $Q = \Delta U$. The path is an upright line on the diagram, with no area under it.

*At a fixed pressure* the process is *isobaric*, as for gas under a free piston that carries a fixed weight. The path is a level line, and the area under it is a rectangle:
$$ W = -p\,(V_2 - V_1) = -p\,\Delta V . $$
For a monatomic ideal gas $\Delta U = \tfrac32 p\,\Delta V$, so $Q = \tfrac52 p\,\Delta V$. As the gas is heated, more than half of the heat goes into $U$, and the rest leaves again as work on the piston.

*At a fixed temperature*, we speak of an **isothermal process**. The gas sits in good contact with a large body at the temperature $T$, and it moves slowly enough to stay at that temperature. The path is an isotherm, $p = nRT/V$, and the integral gives
$$ W = -\int_{V_1}^{V_2} \frac{nRT}{V}\,\mathrm{d}V = -nRT \ln\frac{V_2}{V_1} . $$ {#eq:hwk-isothermal-work}
The temperature does not change, so $\Delta U = 0$, and $Q = -W$. As the gas expands, it gives out as work all the heat that it takes in. As it is squeezed, all the work done on it leaves as heat.

*With no heat*, we speak of an **adiabatic process**. The gas sits in a cylinder with an adiabatic wall, or it changes too fast for heat to cross. Heat creeps through a wall in seconds, while the pressure evens out in a millisecond. So a quick push can be quasi-static and adiabatic at once. For an ideal gas the path keeps the product $pV^\gamma$ fixed, so for any two states on it
$$ p_1 V_1^\gamma = p_2 V_2^\gamma , $$ {#eq:hwk-adiabat}
where $\gamma = 5/3$ for a monatomic gas and $\gamma = 7/5$ for air near room temperature. Chapter 4 derives this law, and it shows that $\gamma$ is the ratio of two heat capacities [@schroeder2000]. With $Q = 0$, the first law gives $W = \Delta U$. Now $U = \tfrac32 pV$ for a monatomic gas and $\tfrac52 pV$ for air, and in each case the factor equals $1/(\gamma - 1)$. So
$$ W = \Delta U = \frac{p_2 V_2 - p_1 V_1}{\gamma - 1} . $$ {#eq:hwk-adiabatic-work}

Why is the adiabat steeper than the isotherm? As a gas expands with no heat, it pays for its work out of its internal energy. So it cools, and its pressure falls faster than it would at a fixed temperature. Squeezed with no heat, a gas warms instead.

| Process | Fixed | $W$ | $\Delta U$ | $Q$ |
| --- | --- | --- | --- | --- |
| isochoric | $V$ | $0$ | $\tfrac32 nR\,\Delta T$ | $\Delta U$ |
| isobaric | $p$ | $-p\,\Delta V$ | $\tfrac32 nR\,\Delta T$ | $\Delta U - W$ |
| isothermal | $T$ | $-nRT \ln(V_2/V_1)$ | $0$ | $-W$ |
| adiabatic | $Q = 0$ | $\Delta U$ | $\tfrac32 nR\,\Delta T$ | $0$ |

The table gives $\Delta U$ for a monatomic ideal gas. For air, put $\tfrac52$ in place of $\tfrac32$.

::: example ex:hwk-pump (Squeezing the air in a bicycle pump)
You close the outlet of a bicycle pump that holds \qty{100}{mL} of air at \qty{101.3}{kPa} and \qty{20}{°C}. You push the handle until the air fills \qty{50}{mL}. Find the work done on the air in two cases. (a) You push slowly, so that the air stays at \qty{20}{°C}. (b) You push fast, so that no heat leaves. In (b) find also the final pressure and temperature.

*Solve.* (a) The process is isothermal, and $nRT = p_1 V_1 = \qty{101.3}{kPa} \times \qty{0.100}{L} = \qty{10.13}{J}$. By @eq:hwk-isothermal-work,
$$ W = -\qty{10.13}{J} \times \ln\frac{50}{100} = \qty{10.13}{J} \times \ln 2 = \qty{7.02}{J} . $$
The pressure doubles to \qty{202.6}{kPa}, and the \qty{7.02}{J} leaves the air as heat. Of this work, the atmosphere outside the piston does $\qty{101.3}{kPa} \times \qty{0.050}{L} = \qty{5.07}{J}$, and your hand only \qty{1.95}{J}.

(b) The process is adiabatic, with $\gamma = 7/5$ for air. By @eq:hwk-adiabat the pressure grows by the factor $2^{1.4} = 2.639$, to $p_2 = \qty{267.3}{kPa}$. Then $p_2 V_2 = \qty{13.37}{J}$, and by @eq:hwk-adiabatic-work
$$ W = \frac{\qty{13.37}{J} - \qty{10.13}{J}}{0.4} = \qty{8.09}{J} . $$
By the ideal-gas law, $T$ is proportional to $pV$, so $T_2 = \qty{293.15}{K} \times 13.37/10.13 = \qty{387}{K}$, or about \qty{114}{°C}.

*Check.* The fast push needs more work, since the hot air pushes back harder all the way. That is why a pump gets warm when you use it hard: the air heats the barrel at each stroke.
:::

## Two paths, one change of $U$

Can we take a gas from one state to another by more than one path? Yes, and the work depends on the path. The change of the internal energy does not, because $U$ is a function of state, as @sec:hwk-internal-energy showed. So the heat, $Q = \Delta U - W$, must depend on the path too, as the two paths of @fig:hwk-two-paths show.

::: figure fig:hwk-two-paths {fig=t1-03-two-paths width=1 interactive=hwk-pv-path}
Two paths between the same states of a gas, 1 at \qty{1.0}{L} and \qty{100}{kPa}, and 2 at \qty{2.0}{L} and \qty{200}{kPa}. (a) Up at a fixed volume, then out at a fixed pressure: the gas does \qty{200}{J} of work. (b) Out first, then up: the gas does \qty{100}{J}. The other path is dashed in each panel.
:::

::: example ex:hwk-two-paths (The heat and the work along two paths)
A monatomic ideal gas goes from state 1, at \qty{1.0}{L} and \qty{100}{kPa}, to state 2, at \qty{2.0}{L} and \qty{200}{kPa}. Find $\Delta U$, $W$ and $Q$ along each path of @fig:hwk-two-paths.

*Solve.* For a monatomic ideal gas $U = \tfrac32 pV$, and on both paths
$$ \Delta U = \tfrac32 \left( \qty{200}{kPa} \times \qty{2.0}{L} - \qty{100}{kPa} \times \qty{1.0}{L} \right) = \tfrac32 \times \qty{300}{J} = \qty{450}{J} . $$
On path (a) no work is done in the upright part. In the level part, at \qty{200}{kPa}, $W = -\qty{200}{kPa} \times \qty{1.0}{L} = \qty{-200}{J}$. So $Q = \qty{450}{J} + \qty{200}{J} = \qty{650}{J}$. On path (b) the level part is at \qty{100}{kPa}, so $W = \qty{-100}{J}$ and $Q = \qty{550}{J}$.

*Check.* The two paths differ by \qty{100}{J} in the work and by \qty{100}{J} in the heat, so $Q + W$ is \qty{450}{J} on both. Path (a) does more work because it expands at the higher pressure.
:::

This is the hill walk of @sec:hwk-internal-energy again. $\Delta U$ is the change of height, the same by every path. $W$ and $Q$ are like the distance that you walk, and they depend on the way. So it makes sense to ask how much internal energy a gas has, but not how much heat or work it has.

## Round a cycle

Let a gas go round a closed path and come back to its first state. Then $\Delta U = 0$ for the whole turn. The work is the area under the path where it runs to the left, less the area under it where it runs to the right. What is left equals the area inside the loop in size (@fig:hwk-area). When the loop runs clockwise, this net work done on the gas is negative, so the gas does net work on its surroundings. By the first law, it takes in the same amount as net heat. When the loop runs anticlockwise, both signs turn over.

Take the cycle of @exr:gas-cycle, with the curve from C back to A as an isotherm at $pV = \qty{200}{J}$. From A to B the gas is squeezed at \qty{100}{kPa}, so $W = \qty{100}{J}$. From B to C the volume is fixed, so $W = 0$. From C to A the gas expands along the isotherm, and by @eq:hwk-isothermal-work $W = -\qty{200}{J} \times \ln 2 = \qty{-138.6}{J}$. In one turn $W = \qty{-38.6}{J}$. So the gas gives out \qty{38.6}{J} of work, the area inside the loop, and it takes in \qty{38.6}{J} of net heat. This is how an engine turns heat into work, and Chapter 6 builds engines on it.

::: check chk:hwk-pv-work
1. A gas expands at a fixed pressure of \qty{200}{kPa} from \qty{3.0}{L} to \qty{5.0}{L}. Find the work done on it.
2. A path on the $p$-$V$ diagram runs from right to left. Is the work done on the gas positive or negative?
3. \qty{0.10}{mol} of an ideal gas expands slowly at \qty{300}{K} from \qty{2.0}{L} to \qty{6.0}{L}. Find $W$ and $Q$.
4. A gas is squeezed with no heat. Does its temperature rise or fall? Why?
5. A gas goes round a cycle anticlockwise on the $p$-$V$ diagram. Is the net work done on the gas positive or negative? Does the gas take in heat or give it out?
:::

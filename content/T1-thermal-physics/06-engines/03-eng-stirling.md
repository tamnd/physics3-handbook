---
title: The Stirling engine
---

Can an engine run with its fire outside the cylinder? In 1816 Robert Stirling, a Scottish minister, patented an engine in which the same air stays shut inside and is heated and cooled through the walls [@walker1980]. The steam engines of his time could burst their boilers, and his engine needed none. Today a toy version runs on a cup of hot water, and it is the engine of the lab of this chapter.

## The Stirling cycle

The ideal **Stirling cycle** takes $n$ moles of an ideal gas between two volumes, $V_\mathrm{min}$ and $V_\mathrm{max}$, and two temperatures, $T_\mathrm{c}$ and $T_\mathrm{h}$. It has four steps (@fig:eng-stirling b).

- 1 to 2: the gas is squeezed from $V_\mathrm{max}$ to $V_\mathrm{min}$ at the fixed temperature $T_\mathrm{c}$, and it gives heat to the cold reservoir.
- 2 to 3: it is warmed from $T_\mathrm{c}$ to $T_\mathrm{h}$ at the fixed volume $V_\mathrm{min}$.
- 3 to 4: it expands from $V_\mathrm{min}$ to $V_\mathrm{max}$ at the fixed temperature $T_\mathrm{h}$, and it takes heat from the hot reservoir.
- 4 to 1: it is cooled from $T_\mathrm{h}$ to $T_\mathrm{c}$ at the fixed volume $V_\mathrm{max}$.

The steps at a fixed volume do no work. On the two isotherms the work comes from @eq:hwk-isothermal-work. The gas does $nRT_\mathrm{h}\ln(V_\mathrm{max}/V_\mathrm{min})$ on the hot isotherm, and $nRT_\mathrm{c}\ln(V_\mathrm{max}/V_\mathrm{min})$ is done on it on the cold one. So in one turn
$$ W_\mathrm{out} = nR\,(T_\mathrm{h} - T_\mathrm{c}) \ln\frac{V_\mathrm{max}}{V_\mathrm{min}} . $$ {#eq:eng-stirling-work}
The work grows in proportion to the difference of temperature. On an isotherm $\Delta U = 0$, so the heat from the hot reservoir on step 3 to 4 equals the work of that step, $nRT_\mathrm{h}\ln(V_\mathrm{max}/V_\mathrm{min})$.

## The regenerator

The two steps at a fixed volume also move heat. On step 4 to 1 the gas gives out $C_V(T_\mathrm{h} - T_\mathrm{c})$, and on step 2 to 3 it takes in the same amount. If that heat came from the flame and went to the cold side, it would pass through the engine and do no work.

Stirling's answer was a *regenerator*, a plug of fine wire mesh in the path of the gas between the hot side and the cold side. As the hot gas flows through it towards the cold side, it leaves its heat in the mesh. On the way back the cold gas takes the heat up again. With a perfect regenerator the flame gives only the heat of the hot isotherm, and the efficiency is
$$ \eta = \frac{nR\,(T_\mathrm{h} - T_\mathrm{c})\ln(V_\mathrm{max}/V_\mathrm{min})}{nRT_\mathrm{h}\ln(V_\mathrm{max}/V_\mathrm{min})} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} . $$
The ratio of the volumes cancels, and so do $n$ and the kind of gas. Only the two temperatures are left. @sec:eng-carnot shows that no engine between two reservoirs can do better.

## The toy engine on a cup

A toy Stirling engine is a short, wide can, closed by a metal plate at the bottom and one at the top (@fig:eng-stirling a). Set on a cup of hot water, the bottom plate is the hot side, and the top plate, in the air of the room, is the cold side. Inside, a light disc of foam, the *displacer*, nearly fills the can. When it rises, it pushes the air down to the hot plate, and when it falls, it pushes the air up to the cold plate. A small *power piston* in a tube on the top is pushed out by the air when the air is hot and drawn in when it is cool. A crank turns the flywheel, and it moves the displacer a quarter of a turn ahead of the power piston.

::: figure fig:eng-stirling {fig=t1-06-stirling width=1 interactive=eng-stirling}
(a) A toy Stirling engine on a cup of hot water, in cross-section and not to scale. The foam displacer moves the air between the hot plate below and the cold plate above. The power piston at the top turns the flywheel. (b) The ideal Stirling cycle of the toy of @ex:eng-toy on the $p$-$V$ diagram. The shaded area is the work in one turn, about \qty{32}{mJ}.
:::

The power piston sweeps a small volume, a few cubic centimetres against the \qty{80}{cm^3} of air in the can. So the ratio of the volumes is close to 1. The gap round the displacer is a poor regenerator, since the air flows past the foam and not through a mesh.

::: example ex:eng-toy (The work of a toy engine in one turn)
A toy engine holds air between \qty{80}{cm^3} and \qty{82}{cm^3}, at about \qty{101}{kPa}. Its hot plate is at \qty{70}{°C} and its cold plate at \qty{20}{°C}. Treat it as an ideal Stirling cycle, and find the work in one turn. Find the efficiency with a perfect regenerator and with none.

*Solve.* The temperatures are $T_\mathrm{h} = \qty{343}{K}$ and $T_\mathrm{c} = \qty{293}{K}$. Take the amount of air at the mean temperature, \qty{318}{K}:
$$ n = \frac{pV}{RT} = \frac{\qty{101e3}{Pa} \times \qty{82e-6}{m^3}}{\qty{8.314}{J/(mol.K)} \times \qty{318}{K}} = \qty{3.13e-3}{mol} . $$
By @eq:eng-stirling-work, with $\ln(82/80) = 0.0247$,
$$ W_\mathrm{out} = \qty{3.13e-3}{mol} \times \qty{8.314}{J/(mol.K)} \times \qty{50}{K} \times 0.0247 = \qty{0.032}{J} . $$
The hot isotherm takes in $nRT_\mathrm{h}\ln(82/80) = \qty{0.221}{J}$, so with a perfect regenerator $\eta = 0.032/0.221 = 0.146$, which is $1 - 293/343$. With no regenerator the flame must also warm the air by \qty{50}{K} at a fixed volume, $C_V\,\Delta T = \tfrac52 nR \times \qty{50}{K} = \qty{3.26}{J}$. Then $\eta = 0.032/(0.221 + 3.26) = 0.0093$.

*Check.* At two turns a second the ideal engine gives \qty{64}{mW}, about the power of a small LED. A real toy gives much less, since friction in the crank and the seal of the piston takes most of the work. That is why it stops at once if you touch the flywheel.
:::

The toy wastes nearly all of its heat, and that does not matter for a toy. In a real Stirling engine a good regenerator is what makes it worth building.

::: check chk:eng-stirling
1. An ideal Stirling cycle takes \qty{0.010}{mol} of a gas between \qty{400}{K} and \qty{300}{K}, and between two volumes in the ratio 2. Find the work in one turn.
2. Find its efficiency with a perfect regenerator.
3. The gas is air, with $C_V = \tfrac52 nR$. Find the efficiency with no regenerator.
4. Why does a toy engine turn more slowly as its cup of water cools?
:::

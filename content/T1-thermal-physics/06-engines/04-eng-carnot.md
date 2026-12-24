---
title: The Carnot cycle
---

Give an engine a hot reservoir at $T_\mathrm{h}$ and a cold one at $T_\mathrm{c}$. Which cycle gets the most work from each joule of heat? Sadi Carnot, a young French engineer, asked this in 1824 [@carnot1824]. His answer did not depend on the steam, the air or any other working substance. It depended on the two temperatures only.

## Carnot's idea

Carnot saw where an engine wastes its chances. Whenever heat flows from a hot body to a cooler one with no engine between them, the flow could have done work and did not. So the best engine never lets heat cross a difference of temperature. It takes in heat only while its gas is at $T_\mathrm{h}$, the temperature of the hot reservoir. It gives out heat only while its gas is at $T_\mathrm{c}$. In between, the gas must change its temperature with no heat at all, so it must follow an adiabat.

## The cycle

Carnot's rule leaves only one shape for the best cycle. It is made of isotherms where heat flows and adiabats where none does.

::: definition def:eng-carnot-cycle (Carnot cycle)
The **Carnot cycle** is a cycle of two isotherms and two adiabats, all quasi-static. From A to B the gas expands at $T_\mathrm{h}$ and takes the heat $Q_\mathrm{h}$ from the hot reservoir. From B to C it expands adiabatically and cools to $T_\mathrm{c}$. From C to D it is squeezed at $T_\mathrm{c}$ and gives the heat $Q_\mathrm{c}$ to the cold reservoir. From D to A it is squeezed adiabatically and warms back to $T_\mathrm{h}$.
:::

@fig:eng-carnot-pv draws the cycle for an ideal gas. Each isotherm is gentler than each adiabat, so the path is a curved quadrilateral that runs clockwise.

::: figure fig:eng-carnot-pv {fig=t1-06-carnot-pv width=0.8 interactive=eng-carnot}
The Carnot cycle of \qty{0.096}{mol} of air between \qty{500}{K} and \qty{300}{K}. A is at \qty{1.0}{L} and \qty{400}{kPa}, B at \qty{2.0}{L}, C at \qty{7.17}{L} and D at \qty{3.59}{L}. The isotherms are solid, the adiabats dashed. In one turn the gas takes in \qty{277}{J} at \qty{500}{K} and gives out \qty{166}{J} at \qty{300}{K}. The shaded area is the work, \qty{111}{J}.
:::

::: derivation der:eng-carnot (The heats of the Carnot cycle of an ideal gas)
On an isotherm the internal energy of an ideal gas stays the same. So the heat that the gas takes in equals the work that it does. By @eq:hwk-isothermal-work,
$$ Q_\mathrm{h} = nRT_\mathrm{h}\ln\frac{V_\mathrm{B}}{V_\mathrm{A}} , \qquad Q_\mathrm{c} = nRT_\mathrm{c}\ln\frac{V_\mathrm{C}}{V_\mathrm{D}} . $$
The adiabat from B to C and the one from D to A join the same two temperatures. By @eq:cal-adiabat-temp,
$$ T_\mathrm{h} V_\mathrm{B}^{\gamma - 1} = T_\mathrm{c} V_\mathrm{C}^{\gamma - 1} , \qquad T_\mathrm{h} V_\mathrm{A}^{\gamma - 1} = T_\mathrm{c} V_\mathrm{D}^{\gamma - 1} . $$
Divide the first by the second. The temperatures cancel, and $(V_\mathrm{B}/V_\mathrm{A})^{\gamma - 1} = (V_\mathrm{C}/V_\mathrm{D})^{\gamma - 1}$, so $V_\mathrm{B}/V_\mathrm{A} = V_\mathrm{C}/V_\mathrm{D}$. The two logarithms (math3:N1) are thus equal, and dividing each heat by its temperature gives
$$ \frac{Q_\mathrm{h}}{T_\mathrm{h}} = \frac{Q_\mathrm{c}}{T_\mathrm{c}} . $$ {#eq:eng-carnot-ratio}
:::

::: lean der:eng-carnot
Lean checks this derivation for $\gamma > 1$. With the integral of Mathlib it finds the two heats on the isotherms. With the two adiabats it shows that $Q_\mathrm{h}/T_\mathrm{h} = Q_\mathrm{c}/T_\mathrm{c}$ and that the efficiency is $1 - T_\mathrm{c}/T_\mathrm{h}$. The gas law and the adiabats of Chapter 4 are assumptions here.
:::

The two adiabats add nothing to the net work. On the way down the gas does the work $C_V(T_\mathrm{h} - T_\mathrm{c})$, and on the way up the same work is done on it. The net work comes from the isotherms, and @eq:eng-first-law gives $W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c}$.

## The Carnot efficiency

Put @eq:eng-carnot-ratio into @eq:eng-efficiency. The ratio $Q_\mathrm{c}/Q_\mathrm{h}$ equals $T_\mathrm{c}/T_\mathrm{h}$, and the efficiency depends only on the temperatures.

::: definition def:eng-carnot-efficiency (Carnot efficiency)
The **Carnot efficiency** between a hot reservoir at $T_\mathrm{h}$ and a cold one at $T_\mathrm{c}$ is
$$ \eta_\mathrm{C} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} , $$ {#eq:eng-carnot}
with both temperatures in kelvins. It is the efficiency of the Carnot cycle between the two reservoirs.
:::

For the cycle of @fig:eng-carnot-pv, $\eta_\mathrm{C} = 1 - 300/500 = 0.40$, and indeed $111/277 = 0.40$. The ideal Stirling cycle with a perfect regenerator of @sec:eng-stirling has the same efficiency. It too takes in heat only at $T_\mathrm{h}$ and gives it out only at $T_\mathrm{c}$, since the regenerator trades the rest inside the engine.

We derived @eq:eng-carnot for an ideal gas. Carnot claimed more. No engine of any kind between the same two reservoirs can do better, and every engine that can run backward does as well. Chapter 7 derives this from the second law, as *Carnot's theorem*. Here we use it as a fact. For any heat engine between $T_\mathrm{h}$ and $T_\mathrm{c}$,
$$ \eta \le 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} . $$ {#eq:eng-limit}
This is the answer to the question of the chapter. An engine can turn all its heat into work only if $T_\mathrm{c} = 0$. Every real cold reservoir is near \qty{290}{K}, so every engine must give a large share of its heat away.

The limit tells an engineer what to do. Raise $T_\mathrm{h}$, as far as the steel of the boiler and the blades of the turbine allow. Lower $T_\mathrm{c}$, by cooling with a river or the sea and not with warm air.

::: example ex:eng-steam-limit (The limit for a coal power station)
A coal station raises steam at \qty{820}{K}, and its condenser is cooled by a river at \qty{290}{K}. Find its Carnot limit. Compare it with the coal stations of the United States, which turned 0.34 of the heat of their coal into electric energy in 2025 [@eia2025].

*Solve.* By @eq:eng-carnot, $\eta_\mathrm{C} = 1 - 290/820 = 1 - 0.354 = 0.646$.

*Check.* The real stations reach $0.34/0.646 = 0.53$ of their limit. The rest is lost to friction and to heat that crosses differences of temperature, in the boiler above all. @sec:eng-real looks at why a real station cannot come close to the limit, even with no friction.
:::

::: example ex:eng-river (A power station and its river)
A power station gives out \qty{1.0}{GW} of electric power with an efficiency of 0.34. Its cooling water comes from a river that carries \qty{100}{m^3} of water each second. Find the heat that the station gives to the river each second, and the rise of temperature of the river.

*Solve.* By @eq:eng-efficiency, the station takes $\qty{1.0}{GW}/0.34 = \qty{2.94}{GW}$ from its fuel. By @eq:eng-first-law, it gives $2.94 - 1.0 = \qty{1.94}{GW}$ to the river. Each second the river carries \qty{1.0e5}{kg} of water, with $c = \qty{4186}{J/(kg.K)}$, so it warms by
$$ \Delta T = \frac{\qty{1.94e9}{W}}{\qty{1.0e5}{kg/s} \times \qty{4186}{J/(kg.K)}} = \qty{4.6}{K} . $$

*Check.* The station gives the river nearly twice its electric power as heat. Warm water holds less oxygen for the fish, so stations on small rivers use cooling towers, which give the heat to the air.
:::

::: simulation sim:eng-cycle (Four cycles, corner by corner) {sim=cycle}
The program `sims/T1/cycle` takes the four cycles of this chapter from corner to corner. For each step it finds the work and the heat in closed form. It also checks the first law, in every step and round every cycle. It then compares each efficiency with the Carnot limit between the highest and the lowest temperature of the gas. The Otto cycle with $r = 10$ has 0.602, and its limit is 0.880, because its gas gets as hot as \qty{2500}{K}. The Diesel cycle with $r = 18$ and $\rho = 2$ has 0.632 against 0.843. The Carnot cycle of @fig:eng-carnot-pv has 0.400, its own limit. The toy of @ex:eng-toy reaches its limit of 0.146 with a perfect regenerator and only 0.0093 with none. Set the Otto cycle with the flags `-r` and `-t3`, the Diesel cycle with `-rd` and `-rho`, and the gas with `-gamma`. The program also writes the points of each cycle for a $p$-$V$ diagram.
:::

## Carnot's book

Carnot published his *Reflections on the Motive Power of Fire* in 1824, at the age of 28 [@carnot1824]. He thought of heat as a fluid, the caloric, that falls from a hot body to a cold one like water over a mill wheel. The work then depends on how far the heat falls, and not on the substance that carries it. The picture was wrong, since the heat that reaches the cold body is less than the heat that left the hot one. Yet his result survived. About twenty-five years later Kelvin and Clausius kept the cycle and the limit, and they dropped the caloric. Chapter 7 tells that story.

::: check chk:eng-carnot
1. Find the Carnot efficiency between \qty{600}{K} and \qty{300}{K}.
2. Find it between water boiling at \qty{100}{°C} and a room at \qty{20}{°C}.
3. A Carnot engine takes \qty{1000}{J} at \qty{500}{K} in each turn, and gives heat out at \qty{300}{K}. Find $Q_\mathrm{c}$ and $W_\mathrm{out}$.
4. A Carnot engine works between \qty{500}{K} and \qty{300}{K}. Which raises its efficiency more: a hot reservoir \qty{10}{K} hotter, or a cold one \qty{10}{K} colder?
:::

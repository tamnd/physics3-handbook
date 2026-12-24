---
title: The Otto and the Diesel cycles
---

A car engine has no furnace and no river. It burns its fuel inside the cylinder and throws the hot gas out into the air. Can the picture of @sec:eng-cycles still describe it? It can, once we replace the real engine by an ideal cycle of a gas. That cycle shows what sets the efficiency of a car, and why a diesel engine beats a petrol engine.

## The four strokes

In 1876 Nikolaus Otto built the engine that most cars still use. Each cylinder repeats four strokes of the piston, and the crankshaft turns twice in one cycle (@fig:eng-four-strokes).

1. *Intake.* The piston moves down with the inlet valve open, and it draws in a mixture of air and petrol vapour.
2. *Compression.* Both valves close, and the piston moves up. It squeezes the mixture to about a tenth of its volume.
3. *Power.* A spark lights the mixture, which burns in a few thousandths of a second. The pressure leaps, and the hot gas drives the piston down.
4. *Exhaust.* The outlet valve opens, and the piston moves up and pushes the burnt gas out.

::: figure fig:eng-four-strokes {fig=t1-06-four-strokes width=1}
The four strokes of a petrol engine: intake, compression, power and exhaust. The arrow on each piston shows which way it moves. In the first stroke the inlet valve on the left is open, and in the last the outlet valve on the right is open. The spark comes at the top of the compression stroke.
:::

## The Otto cycle

The real engine takes in new gas in each cycle and burns it, so its gas does not go round a cycle. To find what limits its efficiency, we replace it by an ideal model. A fixed amount of air, an ideal gas with a fixed $\gamma$, stays in the cylinder. The burning becomes heat from a hot reservoir, taken in so fast that the piston has no time to move. The exhaust and the intake become a loss of heat to the air outside at a fixed volume. This brings the gas back to its first state.

The ideal cycle that results is the **Otto cycle**. It has four steps between the largest volume $V_1$ and the smallest $V_2$ (@fig:eng-otto-pv).

- 1 to 2: the gas is squeezed adiabatically from $V_1$ to $V_2$, and it warms from $T_1$ to $T_2$.
- 2 to 3: it takes in the heat $Q_\mathrm{h}$ at the fixed volume $V_2$, and it warms to $T_3$.
- 3 to 4: it expands adiabatically back to $V_1$, and it cools to $T_4$.
- 4 to 1: it gives out the heat $Q_\mathrm{c}$ at the fixed volume $V_1$, and it cools back to $T_1$.

The ratio $r = V_1/V_2$ is the *compression ratio* of the engine.

::: figure fig:eng-otto-pv {fig=t1-06-otto-pv width=0.8 interactive=eng-otto}
The Otto cycle of \qty{0.020}{mol} of air on the $p$-$V$ diagram, with $r = 10$. State 1 is at \qty{0.50}{L}, \qty{100}{kPa} and \qty{300}{K}, state 2 at \qty{2.51}{MPa} and \qty{754}{K}. The heat $Q_\mathrm{h} = \qty{728}{J}$ takes the gas to \qty{8.33}{MPa} and \qty{2500}{K} at state 3. State 4 is at \qty{332}{kPa} and \qty{995}{K}. The shaded area is the work in one turn, \qty{438}{J}.
:::

::: derivation der:eng-otto (The efficiency of the Otto cycle)
Heat crosses the boundary only in the two steps at a fixed volume, where the gas does no work. By @sec:cal-cp-cv, the heat in each is $C_V$ times the change of temperature, so
$$ Q_\mathrm{h} = C_V\,(T_3 - T_2) , \qquad Q_\mathrm{c} = C_V\,(T_4 - T_1) . $$
The other two steps are adiabats between the same two volumes. By @eq:cal-adiabat-temp, each multiplies the temperature by $r^{\gamma - 1}$ on the way in:
$$ T_2 = T_1\,r^{\gamma - 1} , \qquad T_3 = T_4\,r^{\gamma - 1} . $$
Subtract the first from the second. Then $T_3 - T_2 = r^{\gamma - 1}(T_4 - T_1)$, so $Q_\mathrm{c}/Q_\mathrm{h} = r^{1 - \gamma}$. By @eq:eng-efficiency,
$$ \eta = 1 - \frac{1}{r^{\gamma - 1}} . $$ {#eq:eng-otto}
:::

::: lean der:eng-otto
Lean checks this derivation for any $C_V \ne 0$ and any ratio $r > 0$. The two adiabats, with $TV^{\gamma-1}$ fixed on each, are assumptions here. From them and the two heats at a fixed volume, Lean shows that $1 - Q_\mathrm{c}/Q_\mathrm{h} = 1 - 1/r^{\gamma-1}$.
:::

The efficiency of the Otto cycle depends on the compression ratio and on $\gamma$, and on nothing else. It does not depend on how hot the burning makes the gas, nor on the fuel. A larger $r$ gives a larger efficiency.

::: example ex:eng-otto-ten (A petrol engine with a compression ratio of 10)
Find the efficiency of the Otto cycle with $r = 10$ for air, with $\gamma = 1.40$. Find the work in one turn for the cycle of @fig:eng-otto-pv, and compare the efficiency with that of a car.

*Solve.* By @eq:eng-otto, $\eta = 1 - 10^{-0.4} = 1 - 0.398 = 0.602$. In @fig:eng-otto-pv the gas takes in $Q_\mathrm{h} = \qty{728}{J}$ in each turn, so it gives out $W_\mathrm{out} = 0.602 \times 728 = \qty{438}{J}$. The other \qty{290}{J} leave as $Q_\mathrm{c}$.

*Check.* A real petrol engine turns about 0.3 of the heat of its fuel into work at its best, half the ideal value. The burnt gas is hot, and its $\gamma$ is nearer 1.3 than 1.4, which by @eq:eng-otto gives 0.50. Heat also leaks to the cooled walls of the cylinder, and the burning takes time while the piston moves. Friction takes a share of the work, and at part load the engine works to suck air past the throttle.
:::

## Knocking

Why not raise the compression ratio further? At $r = 10$ the adiabat heats the mixture to about \qty{750}{K} before the spark, and a higher $r$ heats it more. When the unburnt mixture ahead of the flame gets too hot, it explodes by itself. A sharp wave of pressure rings through the cylinder with a metallic knock, and it can crack a piston. So petrol engines keep $r$ between about 8 and 12 [@heywood1988]. Petrol of a higher octane number resists the knock and allows a higher $r$.

## The Diesel cycle

In 1892 Rudolf Diesel found a way round the knock. His engine squeezes only air, with no fuel in it, so nothing can explode early. Squeezed to an eighteenth of its volume, air at \qty{300}{K} reaches \qty{953}{K}, by @eq:cal-adiabat-temp. That is hot enough to light the fuel as soon as it is sprayed in at the top of the stroke. The spray goes on while the piston starts to move out, so the fuel burns at a nearly fixed pressure. Diesel engines run with $r$ from about 12 to 24 [@heywood1988].

The ideal *Diesel cycle* differs from the Otto cycle in one step. The heat goes in at a fixed pressure, while the volume grows from $V_2$ to $V_3$ (@fig:eng-diesel a). The ratio $\rho = V_3/V_2$ is the *cutoff ratio*. The same steps as in @der:eng-otto, done in @exr:eng-diesel-derive, give
$$ \eta = 1 - \frac{1}{r^{\gamma - 1}}\,\frac{\rho^\gamma - 1}{\gamma\,(\rho - 1)} . $$ {#eq:eng-diesel}
The last factor is larger than 1 for every $\rho > 1$. At the same $r$ the Diesel cycle is thus less efficient than the Otto cycle. With $r = 18$ and $\rho = 2$ it gives 0.632, while an Otto cycle with $r = 18$ would give 0.685. But no petrol engine can run at $r = 18$, and the diesel engine beats the petrol engine with $r = 10$, which gives 0.602 (@fig:eng-diesel b).

::: figure fig:eng-diesel {fig=t1-06-diesel width=1}
(a) The Diesel cycle on the $p$-$V$ diagram, with $r = 18$ and $\rho = 2$: the heat goes in at a fixed pressure from 2 to 3. (b) The efficiency against the compression ratio for the Otto cycle and for the Diesel cycle with $\rho = 2$, both with $\gamma = 1.40$. The shaded bands show the usual compression ratios of petrol and of diesel engines [@heywood1988].
:::

::: check chk:eng-otto-diesel
1. Find the efficiency of the Otto cycle with $r = 8$ and $\gamma = 1.40$.
2. Find it again with $r = 8$ for a monatomic gas, with $\gamma = 5/3$.
3. Air at \qty{290}{K} is squeezed adiabatically with $r = 20$. Find its temperature.
4. Why does a diesel engine squeeze air with no fuel in it?
5. In @der:eng-otto, why does the heat in each step at a fixed volume equal $C_V$ times the change of temperature?
:::

---
title: Carnot's theorem
---

Chapter 6 found the efficiency $1 - T_\mathrm{c}/T_\mathrm{h}$ for a Carnot cycle of an ideal gas, and then took on trust that no engine does better. Could a cleverer cycle, or steam instead of air, beat it? The second law answers no, and the proof is the same trick of joined machines.

## Engines that can run backward

The proof needs one property of a reversible engine: every step of its cycle is reversible, so the whole cycle can be run backward. Run backward, the engine takes in the work $W_\mathrm{out}$ and the heat $Q_\mathrm{c}$ from the cold reservoir, and gives $Q_\mathrm{h}$ to the hot one. It is then a fridge, with the same three energies as the engine and all three arrows turned round. The Carnot cycle of @sec:eng-carnot is such an engine. On its isotherms heat crosses a difference that tends to zero, and its adiabats have no heat at all.

Can an irreversible engine do the same? Run a petrol engine backward, and it does not suck burnt gas in through its exhaust and give fuel back.

## The theorem and its proof

::: theorem thm:sdl-carnot (Carnot's theorem) {lean="none: an argument about machines that rests on the second law, with no statement in Lean"}
**Carnot's theorem** has two parts. (a) No engine that works between two reservoirs has a higher efficiency than a reversible engine between the same two reservoirs. (b) All reversible engines between the same two reservoirs have the same efficiency.
:::

::: proof
*Part (a).* Let R be a reversible engine with the efficiency $\eta_\mathrm{R}$, and X any engine with $\eta_\mathrm{X}$, between the same two reservoirs. Suppose that $\eta_\mathrm{X} > \eta_\mathrm{R}$. Let X take the heat $Q_\mathrm{h}$ from the hot reservoir in each cycle. It gives out the work $W = \eta_\mathrm{X} Q_\mathrm{h}$ and gives $Q_\mathrm{h} - W$ to the cold one.

Use all of this work to run R backward. As a fridge, R takes in $W$ and gives the heat $W/\eta_\mathrm{R}$ to the hot reservoir. Since $\eta_\mathrm{X} > \eta_\mathrm{R}$, this is more than $Q_\mathrm{h}$. In each cycle of the pair, the hot reservoir gains
$$ \frac{W}{\eta_\mathrm{R}} - Q_\mathrm{h} = Q_\mathrm{h}\left(\frac{\eta_\mathrm{X}}{\eta_\mathrm{R}} - 1\right) > 0 . $$
No work goes in or out, so by the first law the cold reservoir loses the same heat. The pair moves heat from cold to hot with no other result. That breaks the Clausius statement, so the supposition is false, and $\eta_\mathrm{X} \le \eta_\mathrm{R}$.

*Part (b).* Let R and R' both be reversible. Part (a) with X = R' gives $\eta_\mathrm{R'} \le \eta_\mathrm{R}$. Since R' can also run backward, part (a) with the roles swapped gives $\eta_\mathrm{R} \le \eta_\mathrm{R'}$. So $\eta_\mathrm{R} = \eta_\mathrm{R'}$.
:::

@fig:sdl-theorem shows the proof with numbers, and in the moving figure you choose the efficiency of X. Above the Carnot efficiency the pair pumps heat from cold to hot by itself. Below it, heat flows from hot to cold, which the second law allows.

::: figure fig:sdl-theorem {fig=t1-07-theorem width=1 interactive=sdl-carnot-theorem}
Carnot's theorem between \qty{400}{K} and \qty{300}{K}, where a reversible engine has $\eta_\mathrm{R} = 0.25$. (a) An engine X claims $\eta_\mathrm{X} = 0.30$: it takes \qty{100}{J}, gives out \qty{30}{J} of work and \qty{70}{J} of heat. Its work runs R backward, which takes \qty{90}{J} from the cold reservoir and gives \qty{120}{J} to the hot one. (b) The pair moves \qty{20}{J} from cold to hot with no work, against Clausius.
:::

## The efficiency of every reversible engine

Part (b) says something strong: the efficiency of a reversible engine cannot depend on its gas, its size or the shape of its cycle. It can depend only on the two reservoirs, and so only on their temperatures. Chapter 6 computed it for one reversible engine, the Carnot cycle of an ideal gas, and found $1 - T_\mathrm{c}/T_\mathrm{h}$. So every reversible engine between $T_\mathrm{h}$ and $T_\mathrm{c}$ has this efficiency, and part (a) turns @eq:eng-limit into a theorem:
$$ \eta \le \eta_\mathrm{C} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} , $$ {#eq:sdl-limit}
with the equal sign for a reversible engine only. Here $T$ is still the temperature of the ideal-gas thermometer. @sec:sdl-thermodynamic-temperature frees it from the gas.

::: simulation sim:sdl-cycle (Carnot's theorem with another gas) {sim=cycle}
Does the gas matter? The program `sims/T1/cycle` of Chapter 6 (@sim:eng-cycle) lets you change it with the flag `-gamma`. Put helium with $\gamma = 1.667$ into the Carnot cycle of @fig:eng-carnot-pv in place of air with $\gamma = 1.4$. The adiabats get steeper, so the gas cools to \qty{300}{K} after a shorter way: C moves from \qty{7.17}{L} to \qty{4.30}{L}. The efficiency stays at 0.400 to the last digit, as part (b) of the theorem says. A Stirling cycle with a perfect regenerator has another shape, and it too reaches $1 - T_\mathrm{c}/T_\mathrm{h}$. The Otto cycle takes in its heat at many temperatures. Between two reservoirs it is not reversible, and for it the gas does matter: the efficiency goes from 0.602 to 0.785. Both values lie below the limit of 0.880, as part (a) says. The runs are examples of the theorem, not a proof of it.
:::

The same argument limits a fridge. Suppose a fridge moved $Q_\mathrm{c}$ from the cold reservoir with less work than a reversible one. Run against a reversible engine, it would break the Kelvin statement. The best fridge is a reversible engine run backward. For it, $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$ still holds, and the work that it takes in is $W_\mathrm{in} = Q_\mathrm{h} - Q_\mathrm{c}$. So the most heat that any fridge can move for each joule of work is
$$ \frac{Q_\mathrm{c}}{W_\mathrm{in}} \le \frac{T_\mathrm{c}}{T_\mathrm{h} - T_\mathrm{c}} . $$ {#eq:sdl-fridge-limit}
Chapter 9 calls this ratio the coefficient of performance and applies it to fridges and heat pumps. A small difference of temperature makes the limit large, which is why a fridge does well when its two sides are close.

## The most work from a cooling body

A cup of hot water in a room is a hot body that cools, not a reservoir at a fixed temperature. How much work could any engine get from it? Let a reversible engine take a small heat from the water at its present temperature $T$ and give the rest to the room at $T_0$. Each small step is a Carnot engine with the efficiency $1 - T_0/T$. As the water cools, each step gives less.

::: example ex:sdl-max-work (The most work from a cup of hot water)
A cup holds \qty{0.25}{kg} of water at \qty{90}{°C} in a room at \qty{20}{°C}. Take $c = \qty{4186}{J/(kg.K)}$. Find the heat that the water gives out as it cools to the room, and the most work that any engine can get from it.

*Solve.* As the water cools by $\mathrm{d}T$, it gives the heat $\delta Q = -mc\,\mathrm{d}T$. A reversible engine turns the share $1 - T_0/T$ of it into work. From $T_1 = \qty{363.15}{K}$ down to $T_0 = \qty{293.15}{K}$,
$$ W_\mathrm{max} = \int_{T_0}^{T_1} mc\left(1 - \frac{T_0}{T}\right)\mathrm{d}T = mc\left[(T_1 - T_0) - T_0\ln\frac{T_1}{T_0}\right] . $$ {#eq:sdl-max-work}
The heat is $mc\,(T_1 - T_0) = 0.25 \times 4186 \times 70 = \qty{73.3}{kJ}$. The bracket is $70 - 293.15 \times 0.21413 = \qty{7.227}{K}$, so $W_\mathrm{max} = 0.25 \times 4186 \times 7.227 = \qty{7.56}{kJ}$.

*Check.* The share is $7.56/73.3 = 0.103$, about a tenth of the heat. The Carnot efficiency starts at $1 - 293.15/363.15 = 0.193$ and falls to zero as the water reaches the room. The share is close to half the starting value, as for a straight fall to zero.
:::

@fig:sdl-max-work draws the integral. The work is the area under the curve of the efficiency against the heat given out.

::: figure fig:sdl-max-work {fig=t1-07-max-work width=0.8}
The cup of @ex:sdl-max-work. The efficiency of a reversible engine, $1 - T_0/T$, against the heat that the water has given out as it cools from \qty{90}{°C} to \qty{20}{°C}. The shaded area under the curve is the most work, \qty{7.56}{kJ} out of \qty{73.3}{kJ}.
:::

::: check chk:sdl-carnot-theorem
1. An inventor claims an engine between \qty{500}{K} and \qty{300}{K} with $\eta = 0.45$. Find the Carnot efficiency. Is the claim possible?
2. Two reversible engines work between the same two reservoirs. One uses helium and the other steam. Compare their efficiencies.
3. Find the most heat that a fridge can move from \qty{270}{K} to \qty{300}{K} with \qty{1.0}{J} of work.
4. In @fig:sdl-theorem, suppose that X has $\eta_\mathrm{X} = 0.20$. Find the net heat between the reservoirs, and its direction.
:::

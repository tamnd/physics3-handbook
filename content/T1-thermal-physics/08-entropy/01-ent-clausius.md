---
title: "Clausius's inequality"
---

Some camping fridges have no motor and no compressor. You light a small gas flame at the back, and the box gets cold. A cold box that a flame keeps cold sounds like a trick. Such a fridge deals with three temperatures: the flame, the box and the air. Carnot's theorem speaks of two, so it cannot tell whether the maker's figures are honest. This section finds a rule for any number of temperatures.

## A sum to try on three engines

Start with engines between two reservoirs, where we know the answer. For each one, divide the heat that comes in by the temperature of the hot reservoir. Then divide the heat that goes out by the temperature of the cold one. @fig:ent-three-engines shows the two quotients for three engines.

- The Carnot cycle of @fig:eng-carnot-pv takes in \qty{277}{J} at \qty{500}{K} and gives out \qty{166}{J} at \qty{300}{K}. The quotients are $277/500 = \qty{0.55}{J/K}$ and $166/300 = \qty{0.55}{J/K}$. They are equal, as @eq:eng-carnot-ratio says.
- A coal station turns 0.34 of its heat into work, between steam at \qty{820}{K} and a river at \qty{290}{K}. For each \qty{1000}{J} that comes in, \qty{660}{J} goes out. The quotients are $1000/820 = \qty{1.22}{J/K}$ and $660/290 = \qty{2.28}{J/K}$.
- An inventor claims an engine that takes \qty{1000}{J} at \qty{400}{K} and gives out only \qty{600}{J} at \qty{300}{K}. The quotients are \qty{2.50}{J/K} and \qty{2.00}{J/K}.

::: figure fig:ent-three-engines {fig=t1-08-three-engines width=1}
Heat over temperature for three engines, in joules per kelvin. The left bar of each pair is the heat in, divided by the temperature of the hot reservoir. The right bar is the heat out, divided by the temperature of the cold one. (a) A Carnot cycle. (b) A coal station, for each \qty{1000}{J} of heat in. (c) The claim of an inventor.
:::

Before you read on, guess the rule that sorts the engines. In the best possible engine as much goes out as comes in. In a real station more goes out than comes in. The inventor's engine lets less go out, and Carnot's limit forbids it: between \qty{400}{K} and \qty{300}{K} no engine has an efficiency above 0.25, and the claim is 0.40.

Now give each heat a sign. A heat $Q_i$ that the system takes in counts as positive, and a heat that it gives out counts as negative. The sum of $Q_i/T_i$ is zero for the Carnot cycle, \qty{-1.06}{J/K} for the station and \qty{+0.50}{J/K} for the inventor's engine. The rule seems to be that the sum is never positive.

## The proof with many reservoirs

Rudolf Clausius proved this rule in 1854, for any cycle and any number of reservoirs [@clausius1854]. The short proof below follows Fermi [@fermi1937]. Its idea is to let all the heat come from one place. The law in the form of Kelvin (@sec:sdl-statements) says that no cycle can take heat from a single reservoir and turn all of it into work. So we must turn a cycle with many reservoirs into a cycle with one. @fig:ent-reservoirs shows the machine that does it.

::: figure fig:ent-reservoirs {fig=t1-08-reservoirs width=0.85}
The machine of the proof. The system S goes round a cycle and takes the heats $Q_1$, $Q_2$ and $Q_3$ from bodies at three temperatures. A small Carnot engine C feeds each body from one large reservoir at $T_0$, and replaces exactly the heat that the body gave to S. After one cycle only the reservoir and the works have changed.
:::

::: derivation der:ent-clausius (Clausius's inequality)
A system S goes once round a cycle and takes the heat $Q_i$ from a body at $T_i$, for $i = 1, 2, \dots, n$. Some of the $Q_i$ may be negative.

1. Put a small Carnot engine between each body and one large reservoir at $T_0$ (@fig:ent-reservoirs). Let it run so that it gives the body the heat $Q_i$, exactly what S took. The body is then as it was before. For some bodies the engine must run backward and use work.
2. By @eq:eng-carnot-ratio, the engine takes from the large reservoir the heat $Q_{0i} = T_0\,Q_i/T_i$.
3. Now look at the system and the engines together. After one cycle S, the bodies and the engines are all back in their first states. Only the reservoir at $T_0$ has given heat, in total
$$ Q_0 = \sum_{i=1}^{n} Q_{0i} = T_0 \sum_{i=1}^{n} \frac{Q_i}{T_i} . $$
4. By the first law, the whole machine has given out the work $W_\mathrm{out} = Q_0$. If $Q_0$ were positive, a cycle would turn heat from a single reservoir into work and do nothing else. Kelvin's form of the second law forbids that. So $Q_0 \le 0$.
5. The temperature $T_0$ is positive, so the sum itself obeys
$$ \sum_{i=1}^{n} \frac{Q_i}{T_i} \le 0 . $$ {#eq:ent-clausius-sum}
:::

::: lean der:ent-clausius
Lean checks the sum of this derivation for any finite number of bodies. Each Carnot engine obeys $Q_{0i}/T_0 = Q_i/T_i$, by assumption. Kelvin's form of the second law enters as $Q_0 \le 0$. Then the sum of $Q_i/T_i$ is at most zero. The step from the sum to the integral is not in Lean.
:::

When does the equals sign hold? Suppose that the cycle of S is reversible, so that it can run backward. Then every $Q_i$ changes its sign, and the backward cycle must obey the inequality as well. The sum cannot be negative in one direction, since it would then be positive in the other. So for a reversible cycle it is exactly zero.

In a real cycle the temperature often changes smoothly. A system may take in each small heat $\delta Q$ at a slightly different temperature. Then the bodies become many and their steps small, and the sum becomes an integral round the cycle.

::: theorem thm:ent-clausius (Clausius's inequality)
Let a system go round any cycle, and let it take in each small heat $\delta Q$ from a body at the temperature $T$. The heat counts as positive when the system takes it in. Then
$$ \oint \frac{\delta Q}{T} \le 0 , $$ {#eq:ent-clausius}
and for a reversible cycle the integral is zero. This is **Clausius's inequality**. The temperature $T$ is that of the body that gives the heat, in kelvins.
:::

## Whose temperature?

The $T$ in @eq:ent-clausius belongs to the body outside, and not to the system. In a real flow of heat the two differ. In a reversible one they must agree, since heat that crosses a difference of temperature cannot be sent back.

A garden wall shows how much this matters. On a summer day the wall takes in \qty{2.0}{MJ} from air at \qty{35}{°C}. At night it gives the \qty{2.0}{MJ} back to air at \qty{25}{°C}, and in the morning the wall is as it was. So the wall has gone round a cycle, with no piston and no engine. The sum is
$$ \frac{\qty{2.0e6}{J}}{\qty{308}{K}} - \frac{\qty{2.0e6}{J}}{\qty{298}{K}} = \qty{6494}{J/K} - \qty{6711}{J/K} = \qty{-218}{J/K} . $$
It is negative, as it must be. The heat fell from warm air to cool air by way of the wall, and it did no work as it passed.

::: example ex:ent-gas-fridge (The fridge that runs on a flame)
A camping fridge has a boiler that a flame keeps at \qty{450}{K}, and takes the heat $Q_\mathrm{b}$ from it. It takes the heat $Q_\mathrm{c}$ from the box at \qty{-18}{°C}, which is \qty{255}{K}. It gives all of this heat to the air at \qty{300}{K}, and it uses no work. How much heat can it take from the box for each joule from the flame?

*Solve.* The fridge works in a cycle, so by the first law it gives the air $Q_\mathrm{b} + Q_\mathrm{c}$. This heat goes out, so it counts as negative in @eq:ent-clausius-sum:
$$ \frac{Q_\mathrm{b}}{450} + \frac{Q_\mathrm{c}}{255} - \frac{Q_\mathrm{b} + Q_\mathrm{c}}{300} \le 0 . $$
Collect the terms with each heat:
$$ Q_\mathrm{c}\left(\frac{1}{255} - \frac{1}{300}\right) \le Q_\mathrm{b}\left(\frac{1}{300} - \frac{1}{450}\right) , \qquad \frac{Q_\mathrm{c}}{Q_\mathrm{b}} \le \frac{1.111 \times 10^{-3}}{5.88 \times 10^{-4}} = 1.89 . $$
The fridge is no trick. The law allows it up to \qty{1.89}{J} from the box for each joule from the flame.

*Check.* Build the same fridge from two ideal machines. A Carnot engine between \qty{450}{K} and \qty{300}{K} turns $1/3$ of the heat of the flame into work. A Carnot fridge between \qty{255}{K} and \qty{300}{K} moves $255/45 = 5.67$ joules for each joule of work. Together they move $5.67/3 = 1.89$ joules, the same number. A real one moves far less, since its heat crosses differences of temperature at each plate.
:::

::: check chk:ent-clausius
1. An engine takes \qty{600}{J} at \qty{600}{K} and gives out \qty{400}{J} at \qty{300}{K} in each cycle. Find $\sum Q_i/T_i$. Is the engine possible, and is it reversible?
2. A machine takes \qty{100}{J} at \qty{500}{K} and \qty{100}{J} at \qty{400}{K}, and gives out heat only at \qty{300}{K}. What is the least heat that it must give out?
3. An electric heater takes no heat and gives out \qty{1000}{J} to a room at \qty{293}{K}. Does it pass the test of Clausius?
4. The small engines of the proof are Carnot engines. A real engine that gives a body the same $Q_i$ takes less heat from the reservoir at $T_0$. Why would the proof then fail?
:::

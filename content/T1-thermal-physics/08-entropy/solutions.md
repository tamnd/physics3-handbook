---
title: Solutions
---

## Check yourself

::: answer chk:ent-ready
1. $Q = mL = 0.025 \times 334 = \qty{8.35}{kJ}$.
2. $Q = nRT\ln 2 = 0.10 \times 8.314 \times 300 \times 0.693 = \qty{173}{J}$.
3. It gives out $500 \times 300/500 = \qty{300}{J}$. Both quotients are \qty{1.0}{J/K}.
4. The slow one. A push that is a hair stronger drives the gas back along the same states. No small change makes a gas flow back out of the box by itself.
5. $\ln(T_2/T_1)$.
:::

::: answer chk:ent-clausius
1. $600/600 - 400/300 = \qty{-0.33}{J/K}$. The sum is negative, so the engine is possible, and it is not reversible.
2. The heats in give $100/500 + 100/400 = \qty{0.45}{J/K}$. At least as much must go out, so $Q \ge 0.45 \times 300 = \qty{135}{J}$.
3. Yes. The heater goes on in the same state, so it works in a cycle, and its sum is $-1000/293 = \qty{-3.41}{J/K}$. The law allows work to turn into heat without any limit.
4. We would know only that the engine takes *less* than $T_0\,Q_i/T_i$ from the reservoir. The law of Kelvin still says that the total is not positive. But a total that is smaller than $T_0\sum Q_i/T_i$ tells us nothing about the sign of the sum itself.
:::

::: answer chk:ent-state-function
1. The change of the entropy is $600/300 = \qty{2.0}{J/K}$ on both paths, so it takes in $2.0 \times 400 = \qty{800}{J}$.
2. Zero. The entropy is a function of state, and the state is the same.
3. Its entropy. Heat and work belong to a process, so a cup on the table has neither.
4. $3S$. The three litres are three parts, and their entropies add.
5. The entropy stays the same. With $\mathrm{d}S = 0$ the relation says $\mathrm{d}U = -p\,\mathrm{d}V$, so the energy falls by the work that the gas does.
:::

::: answer chk:ent-changes
1. $\Delta S = 0.50 \times 4186 \times \ln(313.15/293.15) = \qty{138}{J/K}$.
2. The ice takes in $0.030 \times 334 = \qty{10.0}{kJ}$. It gains $10\,020/273.15 = \qty{36.7}{J/K}$, and the hand loses $10\,020/306.15 = \qty{32.7}{J/K}$.
3. $\Delta S = nR\ln(1/3) = -2 \times 8.314 \times 1.099 = \qty{-18.3}{J/K}$. The squeezed gas gives this entropy to its surroundings.
4. The heat in is $350 \times 2.0 = \qty{700}{J}$, the work is $70 \times 2.0 = \qty{140}{J}$, and $\eta = 140/700 = 0.20$.
5. Less. The difference of temperature is smaller, and with no difference at all no entropy would be made. In fact it is \qty{4.0}{J/K}, one ninth, though the difference is still a third of the one in the example.
:::

## Exercises

::: answer exr:ent-three-claims
(a) A \qty{-0.067}{J/K}, B \qty{+0.10}{J/K}, C \qty{+0.40}{J/K}. (b) Only A. (c) Clausius's form: heat passes from cold to hot, and no work is used.
:::

::: solution exr:ent-three-claims
(a) For A the sum is $800/500 - 500/300 = 1.600 - 1.667 = \qty{-0.067}{J/K}$. For B it is $1.600 - 450/300 = \qty{+0.10}{J/K}$. For C it is $300/300 - 300/500 = \qty{+0.40}{J/K}$.

(b) Only A can exist, since only its sum is not positive. It is close to zero, so A would come close to the best engine possible.

(c) C moves heat from \qty{300}{K} to \qty{500}{K}, and it uses no work. That is exactly what Clausius's form of the law forbids.
:::

::: answer exr:ent-solar
(a) \qty{42}{MJ}. (b) \qty{27.5}{MJ}. (c) \qty{14.5}{MJ} of possible work.
:::

::: solution exr:ent-solar
(a) The heats in give $60/600 + 40/400 = 0.100 + 0.100 = \qty{0.200}{MJ/K}$. At least as much must go out at \qty{290}{K}, so $Q_\mathrm{out} \ge 0.200 \times 290 = \qty{58}{MJ}$. The work is at most $100 - 58 = \qty{42}{MJ}$.

(b) Now all of the heat comes in at \qty{400}{K}, and $100/400 = \qty{0.250}{MJ/K}$. The lake must take at least $0.250 \times 290 = \qty{72.5}{MJ}$, so the work is at most \qty{27.5}{MJ}.

(c) The plant lost \qty{14.5}{MJ} of possible work. The flow of \qty{60}{MJ} from \qty{600}{K} to \qty{400}{K} raised the sum by $60/400 - 60/600 = \qty{0.050}{MJ/K}$. Times \qty{290}{K}, this is \qty{14.5}{MJ}, the extra heat that the lake must take.
:::

::: answer exr:ent-fridge-formula
(a) See the solution. (b) A Carnot engine between the boiler and the air, and a Carnot fridge between the box and the air. (c) 1.42. (d) 5.67, as for a fridge that is driven by work.
:::

::: solution exr:ent-fridge-formula
(a) The fridge gives $Q_\mathrm{b} + Q_\mathrm{c}$ to the air, so
$$ \frac{Q_\mathrm{b}}{T_\mathrm{b}} + \frac{Q_\mathrm{c}}{T_\mathrm{c}} - \frac{Q_\mathrm{b} + Q_\mathrm{c}}{T_0} \le 0 . $$
Bring the terms with $Q_\mathrm{c}$ to one side and those with $Q_\mathrm{b}$ to the other:
$$ Q_\mathrm{c}\,\frac{T_0 - T_\mathrm{c}}{T_0T_\mathrm{c}} \le Q_\mathrm{b}\,\frac{T_\mathrm{b} - T_0}{T_0T_\mathrm{b}} . $$
Multiply by $T_0$ and divide. The factor $(T_\mathrm{b} - T_0)/T_\mathrm{b}$ is $1 - T_0/T_\mathrm{b}$, and the formula follows.

(b) The first factor is the efficiency of a Carnot engine between the boiler and the air. The second is the heat that a Carnot fridge moves out of the box for each joule of work.

(c) $(1 - 300/400) \times 255/45 = 0.25 \times 5.67 = 1.42$.

(d) As $T_\mathrm{b}$ grows without end, the first factor tends to 1 and the limit to $255/45 = 5.67$. Heat from an endlessly hot boiler would be as good as work.
:::

::: answer exr:ent-up-down
(a) Down. (b) The same. (c) Up. (d) Down. (e) The same.
:::

::: solution exr:ent-up-down
(a) Down: the water gives out heat as it freezes. The freezer and the kitchen gain more than the water loses.

(b) The same: the squeeze is reversible and no heat passes.

(c) Up: no heat passes, but the stirring is not reversible, as in @ex:ent-stir.

(d) Down: the gas gives out heat at a fixed temperature.

(e) The same: the gas is back in its first state. The friction has raised the entropy of the surroundings instead.
:::

::: answer exr:ent-third-path
(a) \qty{227.4}{K}. (b) \qty{462.8}{J}, less than on the other two paths. (c) \qty{1.419}{J/K}, the same as on the other two.
:::

::: solution exr:ent-third-path
(a) On the adiabat $TV^{\gamma-1}$ stays fixed, so $T = 300 \times (2.5/5.0)^{0.40} = \qty{227.36}{K}$.

(b) No heat enters on the adiabat. The warming takes $2.0785 \times (450 - 227.36) = \qty{462.8}{J}$. That is less than the \qty{484.7}{J} of path 1 and the \qty{571.1}{J} of path 2.

(c) $\int \delta Q/T = 2.0785 \times \ln(450/227.36) = \qty{1.419}{J/K}$, the same as on the other two paths.
:::

::: answer exr:ent-energy-of-s
(a) See the solution. (b) $T$. (c) $p$. (d) They are the two factors of $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$.
:::

::: hint exr:ent-energy-of-s
Solve @eq:ent-ideal-gas for $\ln T$, and use $nR/C_V = \gamma - 1$. For (b) and (c), take the derivative with the other variable fixed. Then put $U = C_VT$ back in.
:::

::: solution exr:ent-energy-of-s
(a) From @eq:ent-ideal-gas, $\ln(T/T_1) = \Delta S/C_V - (nR/C_V)\ln(V/V_1)$, and $nR/C_V = \gamma - 1$. So
$$ T = T_1 \left(\frac{V_1}{V}\right)^{\gamma - 1} e^{\Delta S/C_V} . $$
Multiply by $C_V$ to get $U$.

(b) At a fixed $V$ only the exponential changes, so $\partial U/\partial S = U/C_V = T$.

(c) At a fixed $S$, $U$ is in proportion to $V^{-(\gamma-1)}$, so $-\partial U/\partial V = (\gamma - 1)\,U/V$. With $U = C_VT$ and $(\gamma - 1)\,C_V = nR$, this is $nRT/V = p$.

(d) The two results are the two factors in $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$. One function $U(S, V)$ gives the temperature, the pressure and with them the gas law. Nobody can find the pressure from $U = C_VT$ by itself.
:::

::: answer exr:ent-coffee
(a) \qty{-194.9}{J/K}. (b) \qty{+214.2}{J/K}. (c) \qty{+19.3}{J/K}.
:::

::: solution exr:ent-coffee
(a) The heat capacity is $0.25 \times 4186 = \qty{1046.5}{J/K}$, so $\Delta S = 1046.5 \times \ln(293.15/353.15) = \qty{-194.9}{J/K}$.

(b) The room takes in $1046.5 \times 60 = \qty{62.8}{kJ}$ at \qty{293.15}{K}, so it gains $62\,790/293.15 = \qty{+214.2}{J/K}$.

(c) The sum is \qty{+19.3}{J/K}.
:::

::: answer exr:ent-two-warmings
(a) \qty{7.20}{J/K} at a fixed volume, \qty{10.08}{J/K} at a fixed pressure. (b) At a fixed pressure the gas also gains room.
:::

::: solution exr:ent-two-warmings
(a) At a fixed volume $\Delta S = \tfrac52 \times 0.50 \times 8.314 \times \ln 2 = \qty{7.20}{J/K}$. At a fixed pressure $\Delta S = \tfrac72 \times 0.50 \times 8.314 \times \ln 2 = \qty{10.08}{J/K}$.

(b) At a fixed pressure the gas also doubles its volume. The new room adds $nR\ln 2 = \qty{2.88}{J/K}$, which is the difference.
:::

::: answer exr:ent-trouton
(a) In \unit{J/(mol.K)}: nitrogen 72.1, methane 73.4, hexane 84.5, benzene 87.1, water 108.9. (b) A factor of 1.5, against 7.3 for the latent heats. (c) Each mole gains about the same room, and water also loses the order of its hydrogen bonds. (d) About \qty{33}{kJ/mol}.
:::

::: solution exr:ent-trouton
(a) Divide the latent heat by the boiling point: nitrogen \qty{72.1}{J/(mol.K)}, methane \qty{73.4}{J/(mol.K)}, hexane \qty{84.5}{J/(mol.K)}, benzene \qty{87.1}{J/(mol.K)} and water \qty{108.9}{J/(mol.K)}.

(b) $108.9/72.1 = 1.5$, against $40.651/5.580 = 7.3$ for the latent heats.

(c) Boiling gives each mole about the same gain of room, from a tight liquid to a thin gas, and room is what counts in the entropy of a gas. In liquid water the hydrogen bonds hold the molecules in some order. That order is lost in the steam, so water gains more than the others.

(d) Benzene is the nearest relative, so take \qty{87}{J/(mol.K)}. Then $L \approx 87 \times 384 = \qty{33.4}{kJ/mol}$. The NIST tables give \qty{33.2}{kJ/mol}. This rule of thumb, that one mole gains about \qty{85}{J/K} on boiling, is Trouton's rule.
:::

::: answer exr:ent-real-water
(a) See the solution. (b) \qty{1076.9}{J/K}. (c) \qty{1075.2}{J/K}. (d) The fixed $c$, but both are good to about one part in a thousand.
:::

::: solution exr:ent-real-water
(a) In \unit{J/(kg.K^2)}: 15.445, 14.272, 13.345, 12.562 and 11.884.

(b) The two end values count half. $\Delta S = 20 \times (15.445/2 + 14.272 + 13.345 + 12.562 + 11.884/2) = \qty{1076.9}{J/K}$.

(c) With a fixed $c$, $4186 \times \ln(353.16/273.16) = \qty{1075.2}{J/K}$.

(d) The fixed $c$ is closer: it is \qty{0.5}{J/K} too low, and the trapezoid rule is \qty{1.2}{J/K} too high. The curve of $c/T$ bends upward, so the straight tops of the trapezoids lie above it. Steps of \qty{5}{K} would cut that error by about sixteen. Both numbers are good to about one part in a thousand.
:::

::: answer exr:ent-small-difference
(a) and (b) See the solution. (c) \qty{36.1}{J/K}, against \qty{36.2}{J/K} in the example. (d) It falls to a quarter.
:::

::: solution exr:ent-small-difference
(a) The final temperature is $T$, so $\Delta S = mc\ln\dfrac{T^2}{(T+d)(T-d)} = mc\ln\dfrac{T^2}{T^2 - d^2} = -mc\ln(1 - d^2/T^2)$.

(b) For a small $x$, $\ln(1 - x) \approx -x$. With $x = d^2/T^2$ this gives $\Delta S \approx mc\,d^2/T^2$.

(c) Here $d = \qty{30}{K}$ and $T = \qty{323.15}{K}$, so $\Delta S \approx 4186 \times (30/323.15)^2 = \qty{36.1}{J/K}$. The example found \qty{36.2}{J/K}.

(d) It falls to a quarter. Small differences of temperature are cheap in entropy, and so good heat exchangers let heat cross only small ones.
:::

::: answer exr:ent-otto-ts
(a) \qty{689.2}{K} and \qty{783.5}{K}. (b) \qty{0.798}{J/K} for both. (c) 0.565. (d) The Carnot value is 0.833. The Otto cycle leaves out two corners of the rectangle.
:::

::: solution exr:ent-otto-ts
(a) After the squeeze $T_2 = 300 \times 8^{0.40} = \qty{689.2}{K}$. After the stroke of work $T_4 = 1800/8^{0.40} = \qty{783.5}{K}$.

(b) The heat capacity is $C_V = \tfrac52 \times 0.040 \times 8.314 = \qty{0.8314}{J/K}$. The heating gives $0.8314 \times \ln(1800/689.2) = \qty{0.798}{J/K}$. The cooling gives $0.8314 \times \ln(783.5/300) = \qty{0.798}{J/K}$, the same width.

(c) The heat in is $0.8314 \times (1800 - 689.2) = \qty{923.5}{J}$, the heat out $0.8314 \times (783.5 - 300) = \qty{402.0}{J}$. So $\eta = 1 - 402.0/923.5 = 0.565$, which is $1 - 8^{-0.40}$.

(d) The Carnot value is $1 - 300/1800 = 0.833$. The rectangle has the same width and touches both extreme temperatures all along its top and its base. The Otto cycle takes in most of its heat below \qty{1800}{K} and gives most of it out above \qty{300}{K}. So it leaves out the two corners of the rectangle, and its work is smaller by both of them.
:::

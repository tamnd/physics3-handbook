---
title: Changes of entropy
---

A cook lifts a hot iron pan from the stove and drops it into a sink of cold water. The pan loses entropy and the water gains some. Neither stays at one temperature while the heat flows, so we cannot divide the heat by one temperature. This section finds the change of entropy for the bodies that you meet most: one that warms, one that melts or boils, and a gas. Each comes from the same recipe. Pick a reversible path between the two states, and add up $\delta Q/T$ along it.

## A body that warms or cools

Warm a body of heat capacity $C$ from $T_1$ to $T_2$. For the reversible path, let it take its heat from a row of reservoirs, each a hair warmer than the one before. Each step of $\mathrm{d}T$ takes the heat $C\,\mathrm{d}T$ at the temperature $T$, so $\mathrm{d}S = C\,\mathrm{d}T/T$. If $C$ stays fixed over the range, the sum of the steps is a logarithm (math3:N1):
$$ \Delta S = \int_{T_1}^{T_2} \frac{C\,\mathrm{d}T}{T} = C \ln\frac{T_2}{T_1} . $$ {#eq:ent-heating}
The temperatures must be in kelvins. Take $C_V$ if the body warms at a fixed volume, and $C_p$ if it warms at a fixed pressure. For a solid or a liquid the two hardly differ. When the body cools, $T_2 < T_1$, the logarithm is negative and the body loses entropy.

::: example ex:ent-pan (A hot pan in the sink)
An iron pan of \qty{1.5}{kg} at \qty{200}{°C} goes into \qty{5.0}{kg} of water at \qty{20.0}{°C}. Take $c = \qty{449}{J/(kg.K)}$ for the iron and \qty{4186}{J/(kg.K)} for the water. No water boils away and no heat leaves the sink. Find the change of the entropy of the pan, of the water and of the two together.

*Solve.* The heat capacities are $1.5 \times 449 = \qty{673.5}{J/K}$ and $5.0 \times 4186 = \qty{20930}{J/K}$. By @eq:cal-mixture both end at \qty{25.6}{°C}, which is \qty{298.76}{K}. Then @eq:ent-heating gives
$$ \Delta S_\text{pan} = 673.5 \ln\frac{298.76}{473.15} = \qty{-309.7}{J/K} , \qquad \Delta S_\text{water} = 20\,930 \ln\frac{298.76}{293.15} = \qty{+396.9}{J/K} . $$
Together they gain \qty{87.2}{J/K}.

*Check.* The heat that passes is $673.5 \times 174.39 = \qty{117.5}{kJ}$. The water takes it in near \qty{296}{K}, and $117\,500/296 = \qty{397}{J/K}$. The pan gives it out between \qty{473}{K} and \qty{299}{K}, and the quotient \qty{310}{J/K} belongs to \qty{379}{K}, which lies between them.
:::

## Melting and boiling

A body that melts or boils is simpler still, because its temperature stands still. All of the heat $mL$ goes in at one temperature $T$, so
$$ \Delta S = \frac{mL}{T} . $$ {#eq:ent-melting}
The path is reversible if the surroundings are only a hair warmer than the body. Then a hair less would freeze it again.

One kilogram of ice at \qty{0}{°C} thus gains, as it melts,
$$ \Delta S = \frac{\qty{334}{kJ}}{\qty{273.15}{K}} = \qty{1.22}{kJ/K} . $$
For each kilogram this is the entropy of fusion of ice, \qty{1.22}{kJ/(kg.K)}. One kilogram of water that boils away at \qty{100}{°C} gains $2256/373.15 = \qty{6.05}{kJ/K}$, five times as much. That number is large because the steam fills 1600 times the volume of the water. The next part shows that a gas gains entropy when it gets more room.

@fig:ent-water-curve follows a kilogram of water from ice at \qty{-20}{°C} to steam at \qty{140}{°C}. Compare it with the heating curve of @fig:cal-heating-curve. There the temperature stands still while time runs on. Here the entropy jumps while the temperature stands still. The jumps are the steps where the order of the crystal breaks up, and where the molecules part company.

::: figure fig:ent-water-curve {fig=t1-08-water-curve width=0.9}
The entropy of \qty{1.0}{kg} of water at the pressure of the air, counted from ice at \qty{-20}{°C}. It rises slowly while the ice, the water and the steam warm. It jumps by \qty{1.22}{kJ/K} when the ice melts and by \qty{6.05}{kJ/K} when the water boils.
:::

How good are these numbers? Take the water from \qty{0}{°C} to \qty{100}{°C}. With a fixed $c$, @eq:ent-heating gives $4186 \ln(373.15/273.15) = \qty{1306}{J/K}$ for one kilogram. The NIST tables, which follow the real $c$ at each temperature, give \qty{1307}{J/K} [@lemmon2026]. For boiling they give \qty{6.05}{kJ/K}, as we found.

## An ideal gas

A gas can gain entropy in two ways, by getting warmer and by getting more room. The fundamental relation @eq:ent-fundamental keeps the two apart.

::: derivation der:ent-ideal-gas (The entropy of an ideal gas)
Solve @eq:ent-fundamental for $\mathrm{d}S$. For $n$ moles of an ideal gas $\mathrm{d}U = C_V\,\mathrm{d}T$, and $p/T = nR/V$. So
$$ \mathrm{d}S = \frac{\mathrm{d}U}{T} + \frac{p}{T}\,\mathrm{d}V = C_V\,\frac{\mathrm{d}T}{T} + nR\,\frac{\mathrm{d}V}{V} . $$
Each term now holds one variable. Integrate from $(T_1, V_1)$ to $(T_2, V_2)$, with $C_V$ fixed:
$$ \Delta S = C_V \ln\frac{T_2}{T_1} + nR \ln\frac{V_2}{V_1} . $$ {#eq:ent-ideal-gas}
:::

::: lean der:ent-ideal-gas
Lean checks this derivation for a fixed $C_V$ and any smooth path of $T > 0$ and $V > 0$. With the integral of Mathlib it adds up $C_V\,\mathrm{d}T/T + p\,\mathrm{d}V/T$ along the path. The result is @eq:ent-ideal-gas and does not depend on the path. The gas law is an assumption here.
:::

The result depends on the two end states and on nothing else, as it should. In @fig:ent-two-paths we found the two terms one after the other, \qty{0.843}{J/K} for the warming and \qty{0.576}{J/K} for the room.

A quick test is a slow expansion with no heat. It is reversible, so $\Delta S = 0$, and the gas must pay for its room by getting colder: $C_V \ln(T_2/T_1) = -nR\ln(V_2/V_1)$. With $nR = (\gamma - 1)\,C_V$ this says $T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}$. That is the adiabat of @eq:cal-adiabat-temp, found here with no new work.

::: example ex:ent-doubling (A mole of gas that doubles its volume)
One mole of an ideal gas goes from \qty{12}{L} to \qty{24}{L} at a fixed temperature. Find the change of its entropy, and answer the question of @fig:ent-predict.

*Solve.* The temperature is the same at both ends, so only the second term of @eq:ent-ideal-gas is left:
$$ \Delta S = nR \ln 2 = \qty{1.0}{mol} \times \qty{8.314}{J/(mol.K)} \times 0.6931 = \qty{5.76}{J/K} . $$
This holds for both ways of @fig:ent-predict, since the gas starts in the same state and ends in the same state. The entropy of the gas grows alike in (a) and in (b).

*Check.* In (a) at \qty{300}{K} the gas takes in $nRT\ln 2 = \qty{1729}{J}$ from the bath, and $1729/300 = \qty{5.76}{J/K}$. In (b) no heat enters, but (b) is not reversible, so its heat tells us nothing about $\Delta S$.
:::

If you guessed that the gas in (b) gains no entropy because it takes in no heat, you are in good company. The two ways do differ, but not in the gas. In (a) the bath gives up \qty{5.76}{J/K}, and in (b) nothing outside changes. Keep that in mind for the end of this section.

## The $T$-$S$ diagram

A $p$-$V$ diagram shows work as an area. Entropy lets us draw heat in the same way. On a reversible path $\delta Q = T\,\mathrm{d}S$, so in a diagram of $T$ against $S$ the area under the path is the heat that the system takes in. This is a **temperature-entropy diagram**, or $T$-$S$ diagram for short. A path to the right takes heat in, and a path to the left gives heat out.

What does the Carnot cycle look like here? Its two isotherms run level. On its two adiabats no heat flows, so the entropy stands still and they are upright. The curved loop of @fig:eng-carnot-pv becomes a rectangle (@fig:ent-ts-carnot).

::: figure fig:ent-ts-carnot {fig=t1-08-ts-carnot width=0.8 interactive=ent-ts-carnot}
The Carnot cycle of @fig:eng-carnot-pv on the $T$-$S$ diagram, with the entropy counted from A. The gas gains \qty{0.555}{J/K} from A to B and loses it again from C to D. The whole area under AB is the heat in, \qty{277}{J}. The pale area under DC is the heat out, \qty{166}{J}. The coloured rectangle between them is the work, \qty{111}{J}.
:::

Now the efficiency can be read off by eye. The work is the rectangle of height $T_\mathrm{h} - T_\mathrm{c}$, and the heat in is the taller one of height $T_\mathrm{h}$, on the same base. So $\eta = (T_\mathrm{h} - T_\mathrm{c})/T_\mathrm{h}$, which is @eq:eng-carnot. Any other cycle between the same two temperatures fits inside such a rectangle. It takes in some of its heat below $T_\mathrm{h}$, or gives some out above $T_\mathrm{c}$, so it does worse.

## Counting everyone who takes part

So far we looked at one body at a time. Now count every body that takes part in a process, and add the changes.

Let \qty{1000}{J} of heat flow through a metal bar, from a large body at \qty{400}{K} to one at \qty{300}{K}. The bodies are so large that their temperatures do not change. The hot one loses $1000/400 = \qty{2.50}{J/K}$, and the cold one gains $1000/300 = \qty{3.33}{J/K}$. The bar itself stays as it was. In total \qty{0.83}{J/K} of entropy is there that was not there before. The energy only moved, but the entropy has grown.

The hot pan did the same, and so did the ice cube in the glass. Mixing hot and cold water (@fig:ent-mixing) shows it once more, with nothing but water in play.

::: example ex:ent-mixing (Hot and cold water)
You pour \qty{1.0}{kg} of water at \qty{80}{°C} into \qty{1.0}{kg} at \qty{20}{°C}, and no heat leaves the bowl. How much entropy is made?

*Solve.* The masses are equal, so the water ends half way, at \qty{50}{°C}, or \qty{323.15}{K}. By @eq:ent-heating,
$$ \Delta S_\text{hot} = 4186 \ln\frac{323.15}{353.15} = \qty{-371.62}{J/K} , \qquad \Delta S_\text{cold} = 4186 \ln\frac{323.15}{293.15} = \qty{+407.85}{J/K} . $$
The sum is \qty{+36.2}{J/K}.

*Check.* The heat that passes is $4186 \times 30 = \qty{125.6}{kJ}$. The hot water gives it out at about \qty{338}{K}, the middle of its range, and the cold water takes it in at about \qty{308}{K}. Then $125\,580 \times (1/308.15 - 1/338.15) = \qty{36.2}{J/K}$.
:::

::: figure fig:ent-mixing {fig=t1-08-mixing width=0.95 interactive=ent-mixing}
Mixing \qty{1.0}{kg} of water at \qty{80}{°C} with \qty{1.0}{kg} at \qty{20}{°C}. (a) The heat that each part takes in. The two bars cancel, so the energy is conserved. (b) The change of the entropy of each part. The two bars do not cancel, and \qty{36.2}{J/K} is left over.
:::

Would other temperatures ever give a negative sum? For equal masses the two logarithms join into one:
$$ \Delta S = mc \ln\frac{T_\mathrm{f}^2}{T_1 T_2} , \qquad T_\mathrm{f} = \frac{T_1 + T_2}{2} . $$ {#eq:ent-mixing}
The mean of two numbers is never less than the square root of their product, and it is equal only when the numbers are equal. So $T_\mathrm{f}^2 \ge T_1T_2$, and the logarithm is never negative. Mixing makes entropy whenever the temperatures differ, and none when they agree.

One process of this section made no entropy in total. In (a) of @fig:ent-predict the gas gained \qty{5.76}{J/K} and the bath lost the same. That was the slow one, which can be run backward. The free expansion of (b), the pan, the ice cube and the bowl of water cannot, and each of them left more entropy behind. That is the pattern of the whole second law, and the rest of the chapter is about it.

::: check chk:ent-changes
1. Find the change of the entropy of \qty{0.50}{kg} of water that warms from \qty{20}{°C} to \qty{40}{°C}.
2. An ice cube of \qty{30}{g} melts at \qty{0}{°C} in a warm hand at \qty{33}{°C}. Find the change of the entropy of the ice and of the hand.
3. Two moles of an ideal gas are squeezed to a third of their volume at a fixed temperature. Find the change of their entropy.
4. On a $T$-$S$ diagram a cycle is a rectangle between \qty{350}{K} and \qty{280}{K} that is \qty{2.0}{J/K} wide. Find the heat in, the work and the efficiency.
5. You mix \qty{1}{kg} of water at \qty{60}{°C} with \qty{1}{kg} at \qty{40}{°C}. Without a calculation, say whether more or less entropy is made than in @ex:ent-mixing.
:::

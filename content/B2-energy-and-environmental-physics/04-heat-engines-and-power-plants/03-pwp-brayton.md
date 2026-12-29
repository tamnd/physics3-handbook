---
title: Gas turbines
---

A steam plant burns its fuel outside the working fluid. The flame heats tubes, and the tubes heat the water. A gas turbine burns its fuel inside the working fluid itself. Air is squeezed, gas burns in it, and the hot gas drives the turbine. No tube stands between the flame and the blades, so the gas can be far hotter than any steam. This section finds the efficiency of the ideal gas turbine and asks why real ones run so hot.

## Compressor, burner, turbine

::: figure fig:pwp-gas-turbine {fig=b2-04-gas-turbine width=0.9}
A gas turbine for a power station. The compressor squeezes outside air to about 20 times its pressure. Natural gas burns in it in the burner, at constant pressure. The hot gas expands through the turbine, which drives both the compressor and the generator on one shaft. The exhaust leaves at about $\qty{600}{°C}$. The numbers 1 to 4 mark the states between the parts.
:::

@fig:pwp-gas-turbine shows the three parts on one shaft. The compressor takes in air at state 1 and squeezes it to state 2. In the burner, fuel burns in the air at a constant pressure, and the gas reaches its highest temperature at state 3. The turbine lets the gas expand to the pressure of the outside air at state 4. The exhaust leaves into the air.

The turbine must drive the compressor before it can drive the generator. That is the first difference from the steam plant, whose pump needs less than 1 percent of the work of its turbine. Squeezing a gas takes far more work than squeezing a liquid.

::: definition def:pwp-pressure-ratio (Pressure ratio)
The **pressure ratio** $r_p$ of a gas turbine is the pressure at the exit of its compressor divided by the pressure at its inlet, $r_p = p_2/p_1$.
:::

The real engine is open. It takes in fresh air and throws out its exhaust. For a model we close the loop. We take the gas as air throughout, an ideal gas with a constant heat capacity. We replace the exhaust and the fresh air by a flow of heat out at constant pressure.

::: definition def:pwp-brayton-cycle (Brayton cycle)
The **Brayton cycle** is the ideal cycle of a gas turbine. An ideal gas is squeezed with no flow of heat from state 1 to state 2. It takes in heat at constant pressure to state 3. It expands with no flow of heat to state 4, back at the first pressure. It gives out heat at constant pressure back to state 1. All four steps are reversible.
:::

## The efficiency of the ideal cycle

::: figure fig:pwp-brayton {fig=b2-04-brayton width=1}
The ideal Brayton cycle of @ex:pwp-brayton, with $r_p = 20$, air at $\qty{288}{K}$ and gas at $\qty{1644}{K}$ out of the burner. (a) On a pressure-volume diagram: two adiabats joined by two lines of constant pressure. (b) On a temperature-entropy diagram: the adiabats are vertical, and the lines of constant pressure curve upward. The whole area under 2 to 3, light and dark, is the heat in. The dark area under 4 to 1 is the heat out, and the light area inside the cycle is the net work.
:::

::: derivation der:pwp-brayton (The efficiency of the ideal Brayton cycle)
For an adiabat of an ideal gas, $T V^{\gamma - 1}$ stays constant (T1, @eq:cal-adiabat-temp). With $V = nRT/p$, this becomes
$$ T\,p^{(1 - \gamma)/\gamma} = \text{constant} . $$ {#eq:pwp-adiabat-p}
The compressor and the turbine work across the same pressure ratio. So
$$ \frac{T_2}{T_1} = \frac{T_3}{T_4} = r_p^{(\gamma - 1)/\gamma} . $$
The burner and the exhaust work at constant pressure. With the heat capacity $c_p$ per kilogram, the heat in is $q_\mathrm{in} = c_p (T_3 - T_2)$ and the heat out is $q_\mathrm{out} = c_p (T_4 - T_1)$. Since $T_3 = T_2 T_4/T_1$, we have $T_3 - T_2 = (T_2/T_1)(T_4 - T_1)$. Then by T1, @eq:eng-efficiency,
$$ \eta = 1 - \frac{T_4 - T_1}{T_3 - T_2} = 1 - \frac{T_1}{T_2} = 1 - r_p^{(1 - \gamma)/\gamma} . $$ {#eq:pwp-brayton}
:::

The efficiency of the ideal cycle depends only on the pressure ratio. The hottest temperature does not appear. It has the same form as the Otto cycle of T1 (T1, @eq:eng-otto), with the ratio of pressures in place of the ratio of volumes. In both, the efficiency is fixed by how hot the compression makes the gas, $1 - T_1/T_2$.

::: example ex:pwp-brayton (A pressure ratio of 20)
An ideal Brayton cycle takes in air at $\qty{288.15}{K}$ and squeezes it by $r_p = 20$, with $\gamma = 1.4$. Find the temperature after the compressor and the efficiency.

*Estimate.* The exponent is $0.4/1.4 = 0.29$. Since $20^{0.25} \approx 2.1$ and $20^{0.33} \approx 2.7$, the temperature rises by a factor near 2.4, and the efficiency is near $1 - 1/2.4 = 0.58$.

*Solution.* By @der:pwp-brayton, $T_2/T_1 = 20^{0.2857} = 2.354$, so
$$ T_2 = \qty{288.15}{K} \times 2.354 = \qty{678}{K} , $$
about $\qty{405}{°C}$. By @eq:pwp-brayton, $\eta = 1 - 1/2.354 = 0.575$.

*Check.* From the temperatures, $1 - T_1/T_2 = 1 - 288.15/678 = 0.575$, the same. T1 found $\gamma = 1.401$ for nitrogen at $\qty{300}{K}$ (T1, @fig:cal-gas-heat-capacities), so $\gamma = 1.4$ fits air.
:::

A real machine of this size does less well. The OGT5-4000F of Omterra, formerly the SGT5-4000F of Siemens Energy, is a large gas turbine for power stations. It has a pressure ratio of 20.1 and an efficiency of 41 percent at its full output of $\qty{329}{MW}$ [@omterra2026ogt5]. The ideal cycle at the same ratio gives 0.576. Its exhaust leaves at $\qty{599}{°C}$.

## Why the gas turbine runs hot

The ideal efficiency does not depend on the hottest temperature. Yet makers push it as high as the blades allow. A large gas turbine of the F class of 2008 fires at over $\qty{1371}{°C}$ [@netl2019, p. 71]. Why go to such trouble?

The first reason is the work of the compressor. The ratio of the work of the compressor to the work of the turbine is
$$ \frac{w_\mathrm{c}}{w_\mathrm{t}} = \frac{T_2 - T_1}{T_3 - T_4} = \frac{T_2}{T_3} , $$
since $T_2/T_1 = T_3/T_4$. Take $r_p = 20$ and gas at $T_3 = \qty{1644}{K}$, near $\qty{1371}{°C}$. Then $T_2 = \qty{678}{K}$, and the compressor takes 41 percent of the work of the turbine. In the steam plant the pump took less than 1 percent.

A large back work makes the gas turbine fragile. Suppose that the compressor and the turbine each lose 10 percent, an assumed value. The compressor then needs $1/0.9$ of its ideal work, and the turbine gives 0.9 of its ideal work. The efficiency falls from 0.575 to 0.453, and the exhaust leaves at $\qty{793}{K}$, about $\qty{520}{°C}$. With a cooler $T_3$, the two works come closer together, and the same losses eat a far larger share of the difference. A hot $T_3$ keeps the turbine's work well above the compressor's.

The second reason is the work of each kilogram of air. The net work of the ideal cycle is $w = c_p \left[(T_3 - T_4) - (T_2 - T_1)\right]$. For a given $T_3$, it is largest at one pressure ratio. @exr:pwp-best-ratio shows that this happens when $T_2 = T_4 = \sqrt{T_1 T_3}$, so at
$$ r_p = \left(\frac{T_3}{T_1}\right)^{\gamma/(2(\gamma - 1))} . $$ {#eq:pwp-best-ratio}
For $T_1 = \qty{288}{K}$ the best ratio is 12.1 when the gas reaches $\qty{1200}{K}$, 15.4 at $\qty{1373}{K}$ and 21.1 at $\qty{1644}{K}$. A hotter gas allows a higher pressure ratio, which by @eq:pwp-brayton means a higher efficiency. It also gives more work from each kilogram of air, so a smaller machine gives the same power.

At the best ratio, the efficiency of @eq:pwp-brayton is $1 - T_1/T_2 = 1 - \sqrt{T_1/T_3}$. That is the same square root as the endoreversible efficiency of Section 1, with the air and the hottest gas as the two bodies.

::: figure fig:pwp-brayton-eta {fig=b2-04-brayton-eta width=0.82 interactive=pwp-brayton}
The efficiency of a gas turbine against its pressure ratio, with air at $\qty{288}{K}$ and $\gamma = 1.4$. The solid curve is the ideal cycle, @eq:pwp-brayton. The dashed curve has a compressor and a turbine that each lose 10 percent, an assumed value, with gas at $\qty{1644}{K}$. The dot is the OGT5-4000F, with a pressure ratio of 20.1 and an efficiency of 41 percent [@omterra2026ogt5]. In the moving figure the reader sets the pressure ratio, the hottest temperature and the losses of the machines.
:::

## The hot exhaust

The OGT5-4000F turns 41 percent of the heat of its fuel into work. At $\qty{329}{MW}$ it burns fuel at $\qty{329}{MW}/0.41 = \qty{802}{MW}$, so $\qty{473}{MW}$ is not turned into work. Almost all of it leaves in the exhaust, $\qty{724}{kg/s}$ of gas at $\qty{599}{°C}$ [@omterra2026ogt5].

The exhaust is mostly nitrogen. Cooling nitrogen from $\qty{599}{°C}$ to $\qty{15}{°C}$ gives out about $\qty{629}{kJ/kg}$, by the JANAF tables [@chase1998]. For $\qty{724}{kg/s}$ that is $\qty{455}{MW}$, close to the heat not turned into work.

That exhaust is as hot as the steam of a coal plant. A gas turbine by itself throws it away. Section 4 puts it to work in a steam cycle, and shows that the pair can reach over 60 percent.

::: check chk:pwp-brayton
1. Find the efficiency of an ideal Brayton cycle with $r_p = 10$ and $\gamma = 1.4$.
2. Does the efficiency of the ideal Brayton cycle depend on the hottest temperature of the gas?
3. In an ideal Brayton cycle, $T_2 = \qty{600}{K}$ and $T_3 = \qty{1500}{K}$. What share of the work of the turbine drives the compressor?
4. Find the best pressure ratio of @eq:pwp-best-ratio for $T_3 = 4T_1$ and $\gamma = 1.4$.
:::

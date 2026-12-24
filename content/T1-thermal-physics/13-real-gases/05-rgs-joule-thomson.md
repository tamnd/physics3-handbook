---
title: Cold from a valve
---

A diver goes under the ice of a lake with \qty{200}{bar} of air on her back. The first valve on the bottle lets the air down to about \qty{10}{bar}, and its metal gets cold enough for ice to jam it. Yet nothing in the valve cools anything. It has no pump and no cold fluid. Air streams through a narrow gap, and comes out at about \qty{-20}{°C} if it went in at \qty{12}{°C}. An ideal gas would come out as warm as it went in. So this cold is the work of the forces between the molecules. In 1895 the same effect turned air into a liquid by the litre.

## What a throttle keeps

James Joule and William Thomson, the later Lord Kelvin, measured this in the 1850s. They pressed a gas through a plug of cotton wool that kept out the heat (@fig:rgs-throttle). A plug is a throttle, like the narrow tube of the fridge in @sec:frg-vapour-compression. The gas flows through it slowly, and its pressure falls from $p_1$ to $p_2$.

::: figure fig:rgs-throttle {fig=t1-13-throttle width=0.9}
A throttle with one mole of gas, before and after. The left piston pushes the mole in and does the work $p_1V_1$ on it. The mole pushes the right piston back and gives the work $p_2V_2$. No heat gets in, so $U + pV$ is the same on both sides.
:::

Follow one mole. The gas behind it pushes it in and does the work $p_1V_1$. The mole pushes the gas ahead of it out and does the work $p_2V_2$. No heat enters, so $U_2 - U_1 = p_1V_1 - p_2V_2$. This is @eq:frg-throttle again:
$$ H_1 = H_2 . $$ {#eq:rgs-throttle}
A throttle keeps the enthalpy. For an ideal gas $H$ depends only on the temperature, so the temperature stays too.

A real gas has two reasons to do something else.

- *The pull.* The molecules move apart, and that costs energy, as in @eq:rgs-internal. The energy comes out of their motion, so the gas cools.
- *The product $pV$.* Where attraction rules, the dense gas has a $pV$ that is less than $RT$. It takes in less work than it gives out, and cools again. Where the size rules, $pV$ is more than $RT$ on the dense side. Then the gas takes in more work than it gives out, and that warms it.

So attraction cools the gas twice, and size warms it once. Which one wins depends on the temperature.

## How much it cools

::: definition def:rgs-joule-thomson (Joule-Thomson effect)
The change of the temperature of a gas in a throttle is the **Joule-Thomson effect**. The *Joule-Thomson coefficient* is the slope of the temperature against the pressure at fixed enthalpy:
$$ \mu_\mathrm{JT} = \left(\frac{\partial T}{\partial p}\right)_H . $$ {#eq:rgs-jt}
The pressure falls in a throttle, so a gas with a positive $\mu_\mathrm{JT}$ cools and one with a negative $\mu_\mathrm{JT}$ warms.
:::

::: derivation der:rgs-jt (The cooling from the equation of state)
For one mole $\mathrm{d}H = T\,\mathrm{d}S + V_\mathrm{m}\,\mathrm{d}p$. Change the pressure at a fixed temperature, and use the Maxwell relation @eq:mxr-ds-dp for the slope of $S$:
$$ \left(\frac{\partial H}{\partial p}\right)_T = V_\mathrm{m} - T\left(\frac{\partial V_\mathrm{m}}{\partial T}\right)_p . $$
At a fixed pressure, $\mathrm{d}H = C_p\,\mathrm{d}T$. In the throttle the two changes cancel, $C_p\,\mathrm{d}T + (\partial H/\partial p)_T\,\mathrm{d}p = 0$, so
$$ \mu_\mathrm{JT} = \frac{1}{C_p}\left[T\left(\frac{\partial V_\mathrm{m}}{\partial T}\right)_p - V_\mathrm{m}\right] . $$ {#eq:rgs-jt-state}
A thin gas has $V_\mathrm{m} = RT/p + B$ by @eq:rgs-shift. The ideal part cancels, and
$$ \mu_\mathrm{JT} = \frac{1}{C_p}\left(T\frac{\mathrm{d}B}{\mathrm{d}T} - B\right) . $$ {#eq:rgs-jt-virial}
For a van der Waals gas $B = b - a/(RT)$ by @eq:rgs-b-vdw, so
$$ \mu_\mathrm{JT} = \frac{1}{C_p}\left(\frac{2a}{RT} - b\right) . $$ {#eq:rgs-jt-vdw}
:::

::: lean der:rgs-jt
Lean checks this derivation from the Gibbs energy of the gas, with $C_p \ne 0$. The enthalpy stays the same along the throttle, by assumption. Lean finds the slope of the temperature for any equation of state. Then it finds @eq:rgs-jt-virial and @eq:rgs-jt-vdw for the two forms of $V_\mathrm{m}$.
:::

Here is the same count as above: $a$ stands twice in the bracket, and $b$ once. In the cold the first term wins, and the gas cools. In the heat $b$ wins, and the gas warms.

::: example ex:rgs-jt-nitrogen (Nitrogen in a valve)
Nitrogen at \qty{300}{K} has $B = \qty{-4.6}{cm^3/mol}$, and $B$ grows by \qty{0.192}{cm^3/mol} for each kelvin. $C_p$ is \qty{29.2}{J/(mol.K)}. How much does it cool in a valve from 11 to \qty{1}{bar}?

*Solve.* The bracket in @eq:rgs-jt-virial is $300 \times 0.192 + 4.6 = \qty{62.2}{cm^3/mol}$. So $\mu_\mathrm{JT} = 62.2\times 10^{-6}/29.2 = \qty{2.13e-6}{K/Pa}$, or \qty{0.21}{K} for each bar. For \qty{10}{bar} that is \qty{2.1}{K}.

*Check.* The measured coefficient at \qty{1}{bar} is the same, 0.21 kelvin for each bar [@lemmon2026]. The van der Waals constants in the table of @sec:rgs-van-der-waals give 0.24. Hardly a cold wind, but a bottle at \qty{200}{bar} has 20 times this drop. There the simple product would say \qty{42}{K}. The real gas cools by \qty{31}{K}, since $\mu_\mathrm{JT}$ gets smaller when the gas is dense.
:::

Joule and Thomson found \qty{0.26}{K} for air and \qty{1.2}{K} for carbon dioxide, for each atmosphere, at the temperature of a cool room [@joule1854]. Both numbers are right to about \qty{10}{\%}. They also saw that air at \qty{0}{°C} cools twice as much as at \qty{100}{°C}. And one gas did the opposite. Hydrogen came out of the plug warmer than it went in [@joule1862].

::: figure fig:rgs-jt-coefficient {fig=t1-13-jt-coefficient width=0.9}
The Joule-Thomson coefficient of four gases at \qty{1}{bar} [@lemmon2026]. Above the zero line a gas cools in a throttle, and below it the gas warms. At room temperature helium and hydrogen are below the line.
:::

## Where cooling turns into warming

::: definition def:rgs-inversion (Inversion temperature)
The **inversion temperature** $T_\mathrm{inv}$ is the temperature at which $\mu_\mathrm{JT}$ is zero. A thin gas cools in a throttle below it and warms above it.
:::

By @eq:rgs-jt-vdw the van der Waals gas has
$$ T_\mathrm{inv} = \frac{2a}{Rb} = \frac{27}{4}\,T_\mathrm{c} . $$ {#eq:rgs-inversion}
This is twice its Boyle temperature. Measured values for the thin gas are \qty{45}{K} for helium, \qty{200}{K} for hydrogen and \qty{607}{K} for nitrogen. The formula gives 35, 223 and \qty{854}{K}. It puts the gases in the right order and tells the story of @fig:rgs-jt-coefficient. A room is hot for hydrogen and cold for nitrogen.

At high pressure there is a second limit. Follow the lines of constant enthalpy in @fig:rgs-isenthalps from right to left, as a gas in a throttle does. When the pressure is some hundreds of bar, the molecules are packed closely and their size rules. The temperature rises at first. It reaches a peak and falls after that. The peaks form a curve. Only a gas that starts inside it cools from the first moment. For nitrogen the curve ends near \qty{390}{bar}, and beyond that no temperature helps.

::: figure fig:rgs-isenthalps {fig=t1-13-isenthalps width=1 interactive=rgs-throttle}
Nitrogen in a throttle [@lemmon2026]. Each thin line has one enthalpy, and a gas in a throttle moves along it to the left. The thick curve joins the peaks. Inside it the gas cools. In the moving figure you choose the start and the two pressures.
:::

## Air by the litre

From \qty{200}{bar} and \qty{300}{K} a throttle brings nitrogen down to \qty{269}{K}. The liquid needs \qty{77}{K}. Carl von Linde saw how to get there. Do not throw the cold gas away. Lead it back in a tube around the tube with the gas that is still on its way to the valve (@fig:rgs-linde). The next portion then reaches the valve at \qty{269}{K} and leaves it at about \qty{230}{K}. The one after that comes out near \qty{174}{K}, and so on, until drops fall from the valve. In May 1895 his machine in Munich gave about three litres of liquid air an hour [@linde2019].

::: figure fig:rgs-linde {fig=t1-13-linde width=1}
Linde's machine, with numbers for nitrogen that is squeezed to \qty{200}{bar}. The cold gas flows back past the gas that comes in, and takes over its heat. Only the liquid leaves the machine cold.
:::

::: example ex:rgs-linde (The share that turns to liquid)
Nitrogen enters the tubes of @fig:rgs-linde at \qty{200}{bar} and \qty{300}{K}. The gas that did not turn to liquid leaves at \qty{1}{bar} and is again at \qty{300}{K}. At \qty{300}{K} the enthalpy of one mole is \qty{7.82}{kJ} at \qty{200}{bar} and \qty{8.72}{kJ} at \qty{1}{bar}. The boiling liquid has \qty{-3.42}{kJ} [@lemmon2026]. Which share $y$ turns to liquid?

*Picture.* Draw a box around the tubes and the valve. No heat and no work cross its walls, so the enthalpy that goes in comes out.

*Solve.* One mole goes in, $y$ comes out as liquid and $1 - y$ as gas:
$$ 7.82 = y \times (-3.42) + (1-y) \times 8.72 , \qquad\text{so}\qquad y = \frac{8.72 - 7.82}{8.72 + 3.42} = 0.074 . $$

*Check.* Seven per cent on each pass is little, but the rest goes round again. All the cold comes from the difference $8.72 - 7.82$ at the *warm* end. An ideal gas has none there, and would give no liquid however long you ran the machine.
:::

Hydrogen fails in this machine, since a room is above its inversion temperature. Each pass would make it warmer. First you have to cool it well below \qty{200}{K}, with liquid nitrogen for example. Helium must start below \qty{45}{K}. Kamerlingh Onnes cooled it with liquid hydrogen, and that is how he had liquid helium in 1908. Today the oxygen for hospitals and steelworks comes from liquid air, and so does the argon in the bottle of a welder. The cold gas streams back past the warm one in those plants too.

::: check chk:rgs-joule-thomson
1. Why does the temperature of an ideal gas not change in a throttle?
2. Which of the four gases in @fig:rgs-jt-coefficient would you *not* use to cool something with a valve in a warm room?
3. Argon has $T_\mathrm{c} = \qty{150.7}{K}$. Estimate its inversion temperature from the van der Waals equation.
4. A can of spray for dusting keyboards holds a liquid under its own vapour. It gets icy after ten seconds of use. Is this the Joule-Thomson effect?
5. In @ex:rgs-linde the gas that flows back leaves at \qty{290}{K}, not at \qty{300}{K}. Does the share of liquid grow or shrink?
:::

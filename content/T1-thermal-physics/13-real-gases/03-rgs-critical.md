---
title: The critical point
---

A ship carries liquid methane at \qty{-162}{°C}, and a lorry carries liquid propane at the temperature of the air. Why not send methane at the temperature of the air too, in a stronger tank? No tank is strong enough. Above \qty{-83}{°C} methane has no liquid that stands apart from its gas. This is its critical temperature, and Chapter 12 found such a point at the end of the line between liquid and gas (@def:phs-critical-point). The van der Waals equation tells where it lies, and why it must exist.

## Where the loop ends

Raise the temperature of an isotherm with a loop. The maximum and the minimum come closer together, the level line between them gets shorter, and the liquid and the gas become more alike. At one temperature the maximum and the minimum meet. There the isotherm is level at a single point, and it no longer bends to either side. This is the *critical point* of the van der Waals gas. Its values are $T_\mathrm{c}$, $p_\mathrm{c}$ and $V_\mathrm{c}$.

::: derivation der:rgs-critical (The critical point from the two constants)
At the critical point both the slope and the bend of the isotherm are zero:
$$ \frac{\partial p}{\partial V_\mathrm{m}} = -\frac{RT}{(V_\mathrm{m}-b)^2} + \frac{2a}{V_\mathrm{m}^3} = 0 , \qquad \frac{\partial^2 p}{\partial V_\mathrm{m}^2} = \frac{2RT}{(V_\mathrm{m}-b)^3} - \frac{6a}{V_\mathrm{m}^4} = 0 . $$
Write the first as $RT/(V_\mathrm{m}-b)^2 = 2a/V_\mathrm{m}^3$ and the second as $2RT/(V_\mathrm{m}-b)^3 = 6a/V_\mathrm{m}^4$. Divide the first by the second:
$$ \frac{V_\mathrm{m} - b}{2} = \frac{V_\mathrm{m}}{3} , \qquad\text{so}\qquad V_\mathrm{c} = 3b . $$
Put this into the first equation: $RT_\mathrm{c} = 2a(2b)^2/(27b^3)$. The van der Waals equation then gives the pressure. All together,
$$ V_\mathrm{c} = 3b , \qquad T_\mathrm{c} = \frac{8a}{27Rb} , \qquad p_\mathrm{c} = \frac{a}{27b^2} . $$ {#eq:rgs-critical}
:::

::: lean der:rgs-critical
Lean checks this derivation for $a > 0$ and $b > 0$. It finds the two derivatives of the isotherm. Then it shows that both are zero at a volume above $b$ exactly at $V_\mathrm{m} = 3b$ and $T = 8a/(27Rb)$. So there is only one critical point. The pressure there is $a/(27b^2)$.
:::

$T_\mathrm{c}$ grows with the attraction and falls with the size. That is easy to believe. A liquid holds together only if the attraction can hold the molecules against their heat motion, and at $T_\mathrm{c}$ it just fails.

Turn @eq:rgs-critical round, and a measured critical point gives the two constants:
$$ a = \frac{27R^2T_\mathrm{c}^2}{64p_\mathrm{c}} , \qquad b = \frac{RT_\mathrm{c}}{8p_\mathrm{c}} . $$ {#eq:rgs-ab-critical}
This is how the table of constants in @sec:rgs-van-der-waals was made. The equation has only two constants, so it cannot fit all three of $T_\mathrm{c}$, $p_\mathrm{c}$ and $V_\mathrm{c}$. The volume is the test that is left over.

::: example ex:rgs-1873 (What van der Waals could predict)
Van der Waals took his constants from Regnault's measurements of carbon dioxide as a gas, at pressures of no more than \qty{27}{atm}. His unit of volume was the volume at \qty{0}{°C} and \qty{1}{atm}, and his unit of pressure the atmosphere. In these units he had $a = 0.00874$ and $b = 0.0023$ [@vanderwaals1890]. Find the critical point.

*Solve.* In these units $RT$ is 1.0064 at \qty{273.15}{K}, since $(1+a)(1-b) = 1.0064$. By @eq:rgs-critical, $RT_\mathrm{c} = 8a/(27b) = 0.06992/0.0621 = 1.126$. So $T_\mathrm{c} = 273.15 \times 1.126/1.0064 = \qty{305.6}{K}$, or \qty{32.4}{°C}. The pressure is $0.00874/(27 \times 0.0023^2) = \qty{61}{atm}$.

*Check.* Andrews had found \qty{30.9}{°C} and a pressure of a little more than \qty{70}{atm}. A thin gas, far from any liquid, had given away the temperature above which it can never be a liquid, to within \qty{2}{K}.
:::

At the critical point itself the van der Waals gas has the compressibility factor
$$ Z_\mathrm{c} = \frac{p_\mathrm{c}V_\mathrm{c}}{RT_\mathrm{c}} = \frac{a}{27b^2}\cdot 3b\cdot\frac{27b}{8a} = \frac38 = 0.375 . $$ {#eq:rgs-zc}
The constants have dropped out, so this should hold for every gas. The measured values are 0.304 for helium, 0.290 for argon, 0.289 for nitrogen, 0.286 for methane, 0.275 for carbon dioxide and 0.229 for water [@lemmon2026]. None of them is 0.375. But look again at how close they are to each other. The attractions differed by a factor of 160, and here all but water lie within \qty{6}{\%} of 0.29. The number in the equation is wrong, and the idea behind it is right.

## One law for all gases

Measure the pressure, the temperature and the volume of a gas in units of its own critical point. The new quantities have no units, and they are called *reduced*:
$$ p_\mathrm{r} = \frac{p}{p_\mathrm{c}} , \qquad T_\mathrm{r} = \frac{T}{T_\mathrm{c}} , \qquad V_\mathrm{r} = \frac{V_\mathrm{m}}{V_\mathrm{c}} . $$
Put $p = p_\mathrm{r}\,a/(27b^2)$ and the other two into @eq:rgs-vdw. The constants cancel, and what stays is
$$ p_\mathrm{r} = \frac{8T_\mathrm{r}}{3V_\mathrm{r} - 1} - \frac{3}{V_\mathrm{r}^2} . $$ {#eq:rgs-reduced}
There is no $a$ in it and no $b$. It is the same equation for helium and for water.

::: law law:rgs-corresponding (Law of corresponding states)
Two gases that have the same reduced temperature and the same reduced pressure have nearly the same compressibility factor and the same reduced volume. This is the **law of corresponding states**. It holds well for gases of small, round molecules without electric poles. It holds less well for long molecules and for polar ones such as water. It fails for helium and hydrogen in the cold, where quantum physics counts.
:::

The law says more than the equation that led to it. @eq:rgs-reduced is only one law that has no constants of the gas left. The real one has another shape, but it too is nearly the same for argon, krypton, methane and oxygen (@fig:rgs-reduced). It is enough that all of them have molecules of one kind of shape and one kind of force. Then a gas has only two scales of its own, one for the size and one for the strength of the force. Two critical values use them up.

::: figure fig:rgs-reduced {fig=t1-13-reduced width=1 interactive=rgs-corresponding}
The law of corresponding states [@lemmon2026]. (a) The densities of liquid and gas in equilibrium against the temperature, for eight fluids. (b) The same points in reduced units. They fall almost on one curve. The dashed curve is the van der Waals equation. In the moving figure you choose the fluids and stretch the axes yourself.
:::

::: example ex:rgs-methane (Methane from argon)
Argon and methane have the critical points \qty{150.7}{K}, \qty{4.863}{MPa} and \qty{190.6}{K}, \qty{4.599}{MPa}. The boiling point of argon is known at every pressure. Predict the boiling point of methane at \qty{1}{atm}.

*Solve.* The pressure \qty{0.1013}{MPa} is $p_\mathrm{r} = 0.1013/4.599 = 0.0220$ for methane. The corresponding pressure of argon is $0.0220 \times 4.863 = \qty{0.107}{MPa}$. The table says that argon boils at \qty{87.8}{K} at this pressure, so $T_\mathrm{r} = 87.8/150.7 = 0.583$. For methane this is $0.583 \times 190.6 = \qty{111.1}{K}$.

*Check.* The measured value is \qty{111.7}{K}. A gas of single atoms has told us, to within one kelvin, when natural gas boils. The same steps give krypton to \qty{0.02}{K}, and nitrogen to \qty{1.3}{K}.
:::

When van der Waals found this law in 1880, nobody had seen a glass of liquid hydrogen. Helium was known only from the light of the Sun. The law told the experimenters how cold they had to go. Heike Kamerlingh Onnes in Leiden worked out in advance from the isotherms of helium that its critical temperature must lie at about \qty{5}{K}. In 1908 he had the liquid in a glass. The critical temperature is \qty{5.2}{K}.

## Around the critical point

Back to the tube in Belfast. Andrews did one more thing. He took the gas at \qty{50}{°C} and squeezed it to 150 times the pressure of the air. Then he let it cool to the temperature of the room. In the end there was a liquid in the tube. At no moment had a surface appeared (@fig:rgs-around).

::: figure fig:rgs-around {fig=t1-13-around width=0.9}
Two ways from gas to liquid for carbon dioxide, in a plot of pressure against temperature. The solid line is where gas and liquid live together, and it ends at the critical point. Path A crosses the line, and a liquid appears with a surface. Path B goes around its end. The substance changes smoothly, and nobody can say where the gas ended.
:::

So what is a liquid? With a surface in view the question is easy: the denser of the two is the liquid. But the gas at the start of path B and the liquid at its end are joined by states without any break. Andrews wrote that the two are "only widely separated forms of the same condition of matter". Gas and liquid differ in their numbers, not in kind. A crystal is different. Its atoms stand in rows, and no one has ever found a way around from a liquid to a crystal.

You can watch the end of the line in a thick glass tube. The tube is filled with carbon dioxide at about the critical density and sealed. In the cold a sharp surface stands near the middle (@fig:rgs-tubes). Warm it slowly. The liquid swells and gets thinner, and the vapour above it gets denser. The surface becomes flatter and fainter, and at \qty{31}{°C} it is gone. It did not rise to the top or sink to the bottom. The two sides have become the same.

::: figure fig:rgs-tubes {fig=t1-13-tubes width=1}
A sealed tube of carbon dioxide at its critical density. The grey tone stands for the density, and the two numbers for each tube give it in \unit{kg/m^3} [@lemmon2026]. As the tube warms, the liquid and the vapour come closer together. At \qty{31}{°C} there is one fluid.
:::

Close to that moment the tube turns milky. The isotherm is almost level there, so a tiny change of the pressure makes a large change of the density. Heat motion by itself makes patches that are thinner and denser. They grow to the size of a wave of light and scatter it. This glow is called *critical opalescence*, and the statistical physics volume returns to it.

Above the critical point the fluid is dense as a liquid and fills its vessel as a gas. Such a *supercritical* fluid is useful. Carbon dioxide at \qty{45}{°C} and \qty{200}{bar} has a density of about \qty{810}{kg/m^3} and dissolves caffeine out of coffee beans. Let the pressure go, and it leaves as a gas, with nothing left in the coffee.

::: check chk:rgs-critical
1. Gas A has twice the $a$ and twice the $b$ of gas B. Compare their critical temperatures and critical pressures.
2. Nitrogen has $T_\mathrm{c} = \qty{126.2}{K}$. Can a bottle of nitrogen at room temperature hold a liquid?
3. The critical temperature of oxygen is \qty{154.6}{K}. At which temperature does it have the same reduced temperature as carbon dioxide at \qty{300}{K}?
4. You shake a bottle of carbon dioxide at \qty{20}{°C} and hear a liquid. In the sun, at \qty{40}{°C}, you hear nothing. Has the liquid leaked out?
5. Why can you go around the end of the line between liquid and gas, but not around the line between ice and water?
:::

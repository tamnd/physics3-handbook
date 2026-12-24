---
title: The van der Waals equation
---

In 1873 Johannes Diderik van der Waals, a schoolteacher in The Hague, handed in his thesis in Leiden. Its title was *On the continuity of the gaseous and liquid states*. He had read of Andrews's tube, and he wanted one equation for all that the tube shows. The equation that he found has two corrections to the ideal gas, and each of them is a single number.

## Two corrections

*The size.* The centres of the molecules cannot move in all of $V_\mathrm{m}$. As in @der:rgs-pair, a volume $b$ for each mole is closed to them. Without attraction the pressure is then $RT/(V_\mathrm{m} - b)$, which is more than in an ideal gas.

*The attraction.* A molecule in the middle of the gas is pulled equally from all sides. One that is about to hit the wall has neighbours only behind it. They pull it back, and it hits the wall more softly. The pull on one molecule grows with the density of its neighbours. The number of molecules that hit the wall grows with the density too. So the pressure is reduced by an amount that goes with the square of the density, $a/V_\mathrm{m}^2$.

::: definition def:rgs-vdw (Van der Waals equation)
The **van der Waals equation** for one mole of a gas is
$$ p = \frac{RT}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2} . $$ {#eq:rgs-vdw}
The constant $a$ measures the attraction of the molecules, and $b$ measures their size. Both belong to the gas and do not depend on the temperature.
:::

| Gas | $a$ (\unit{Pa.m^6/mol^2}) | $b$ (\unit{cm^3/mol}) |
| --- | --- | --- |
| Helium | 0.00345 | 23.6 |
| Hydrogen | 0.0247 | 26.6 |
| Nitrogen | 0.137 | 38.6 |
| Argon | 0.136 | 32.2 |
| Methane | 0.230 | 43.1 |
| Carbon dioxide | 0.366 | 42.8 |
| Water | 0.553 | 30.5 |

: The van der Waals constants of some gases, worked out from the measured critical point [@lemmon2026] with @eq:rgs-ab-critical of the next section. Tables in other books differ a little, because they start from other measurements. The value 0.364 for carbon dioxide in @exr:mxr-vdw-energy is one of these. {#tbl:rgs-ab}

Look down the two columns of numbers. The sizes are all alike, within a factor of two. The attractions differ by a factor of 160, from helium, the last gas that anyone made liquid, to water. The table says in two columns why helium is a gas nearly everywhere and water is not.

When the gas is thin, both corrections go into the second virial coefficient. For $V_\mathrm{m}$ much larger than $b$, the first term is $RT/V_\mathrm{m} \cdot (1 + b/V_\mathrm{m})$, so
$$ B = b - \frac{a}{RT} . $$ {#eq:rgs-b-vdw}
This has the shape of the lines in @fig:rgs-virial. It is negative in the cold and rises towards $b$ in the heat. It is not exact. For nitrogen it puts the Boyle temperature $a/(Rb)$ at \qty{426}{K}, and the measured one is \qty{326}{K}.

::: example ex:rgs-bottle (The bottle of carbon dioxide)
A steel bottle of \qty{10}{L} holds \qty{4.4}{kg} of carbon dioxide at \qty{300}{K}. What does the gauge show?

*Picture.* This is the third bottle of @fig:rgs-predict. There are \qty{100}{mol} in \qty{10}{L}, so $V_\mathrm{m} = \qty{0.10}{L/mol} = \qty{1.00e-4}{m^3/mol}$. That is only 2.3 times $b$, so expect large corrections.

*Solve.* The ideal-gas law gives $8.314 \times 300/10^{-4} = \qty{2.49e7}{Pa}$, or \qty{249}{bar}. The size makes it larger:
$$ \frac{RT}{V_\mathrm{m} - b} = \frac{8.314 \times 300}{(1.000 - 0.428) \times 10^{-4}} = \qty{4.36e7}{Pa} . $$
The attraction takes away $a/V_\mathrm{m}^2 = 0.366/10^{-8} = \qty{3.66e7}{Pa}$. The difference is \qty{0.70e7}{Pa}, or about \qty{70}{bar}.

*Check.* The measured pressure is \qty{67}{bar}. Two terms, each larger than the ideal pressure, nearly cancel, and what is left is within a few per cent.
:::

That answers the question of the three bottles for carbon dioxide. The gauges show \qty{282}{bar} for helium, \qty{280}{bar} for nitrogen and \qty{67}{bar} for carbon dioxide. Helium hardly attracts, so only the size counts. In nitrogen the attraction is stronger, but at this density the size has won. The equation gives 323 and \qty{270}{bar} for the first two. It is a good guide, but not a table.

## The energy

An ideal gas has the same energy in any volume. A real gas does not, since it costs energy to pull its molecules apart. The energy equation @eq:mxr-energy finds how much. The slope of the pressure is $(\partial p/\partial T)_V = R/(V_\mathrm{m} - b)$, so
$$ \left(\frac{\partial U}{\partial V}\right)_T = \frac{RT}{V_\mathrm{m} - b} - p = \frac{a}{V_\mathrm{m}^2} . $$ {#eq:rgs-internal}
Only the attraction appears. For one mole the energy is $U = C_VT - a/V_\mathrm{m}$ plus a constant, as @exr:mxr-vdw-energy asked you to show. A gas that expands with no heat and no work must get cooler, because its molecules climb out of each other's pull. This cooling is small in a rare gas and large in a dense one. The same pull cools the air in the machines that make liquid nitrogen, when it streams through a throttle at a high pressure.

## The loop

Now draw isotherms from @eq:rgs-vdw (@fig:rgs-isotherms). At high temperature they look like those of an ideal gas. Below \qty{304}{K} those of carbon dioxide have a loop. Come from the right, with a thin gas, and make it denser. The pressure rises to a maximum, falls to a minimum, and then rises steeply. The steep part at the left hardly gives way when it is pressed. That is how a liquid behaves. One equation describes both the gas and the liquid.

::: figure fig:rgs-isotherms {fig=t1-13-isotherms width=1 interactive=rgs-vdw}
Isotherms of carbon dioxide. (a) Measured [@lemmon2026]. Under the dashed curve gas and liquid lie together, and the pressure stays level. (b) From the van der Waals equation at the same temperatures. Below the critical temperature the isotherm has a loop. In the moving figure you choose $a$, $b$ and the temperature.
:::

But the part between the maximum and the minimum cannot be true. There the pressure rises when the volume grows. Suppose that one half of the substance shrinks a little by chance, and the other half swells. The pressure falls in the half that shrank and rises in the half that swelled. So the swollen half pushes the other together still more, and the difference grows. Such a state falls apart at once. In Andrews's tube it falls apart into a liquid and a gas.

At which pressure does this happen? The Helmholtz energy decides. The substance sits at a fixed temperature, and by @eq:fre-f-falls it settles where $F$ is lowest. For one mole, the slope of $F$ against $V_\mathrm{m}$ is $-p$. The van der Waals gas gives
$$ F = -RT\ln(V_\mathrm{m} - b) - \frac{a}{V_\mathrm{m}} + f(T) , $$ {#eq:rgs-f}
where $f(T)$ depends only on the temperature. You can check it with one derivative. Where the isotherm has a loop, this curve has a hump (@fig:rgs-maxwell).

::: derivation der:rgs-maxwell (Two phases under one tangent)
Let a share $x$ of the mole be gas with the molar volume $V_\mathrm{g}$ and the rest be liquid with $V_\mathrm{l}$. The volumes add, and so do the Helmholtz energies:
$$ V_\mathrm{m} = (1-x)V_\mathrm{l} + xV_\mathrm{g} , \qquad F = (1-x)F_\mathrm{l} + xF_\mathrm{g} . $$ {#eq:rgs-lever}
As $x$ runs from 0 to 1, this point moves along the straight line between two points of the curve. So the substance can choose any straight line that joins two points of its curve, if that has a lower $F$.

The lowest line is the one that touches the curve from below at both ends. No part of the curve lies under it. Now read what this common tangent says. Its slope is $-p$ at both ends, so the liquid and the gas have the same pressure $p_\mathrm{s}$. The slope of the line is also the fall over the distance:
$$ F_\mathrm{l} - F_\mathrm{g} = p_\mathrm{s}\,(V_\mathrm{g} - V_\mathrm{l}) . $$ {#eq:rgs-tangent}
On the other side, $F$ falls along the curve by the area under the isotherm:
$$ F_\mathrm{l} - F_\mathrm{g} = \int_{V_\mathrm{l}}^{V_\mathrm{g}} p\,\mathrm{d}V_\mathrm{m} . $$
The rectangle under the level line and the area under the loop are equal. So the line at $p_\mathrm{s}$ cuts off two pieces of the loop with the same area, one below the line and one above it.
:::

::: lean der:rgs-maxwell
Lean checks this derivation for any curve $F$ with the slope $-p$. The line of the slope $-p_\mathrm{s}$ touches the curve at $V_\mathrm{l}$ and $V_\mathrm{g}$, by assumption. Lean shows @eq:rgs-tangent and that the integral of $p - p_\mathrm{s}$ between the two volumes is zero. So the two areas are equal.
:::

::: definition def:rgs-maxwell (Maxwell construction)
The **Maxwell construction** replaces the loop of an isotherm by a level line that cuts off equal areas below and above. The line lies at the pressure $p_\mathrm{s}$ at which the gas and the liquid are in equilibrium. It ends at their molar volumes $V_\mathrm{l}$ and $V_\mathrm{g}$.
:::

::: figure fig:rgs-maxwell {fig=t1-13-maxwell width=1}
Carbon dioxide at \qty{280}{K} in the van der Waals equation. (a) The isotherm. The level line at \qty{52.6}{bar} cuts off two equal areas. (b) The Helmholtz energy of one mole. A straight term, which changes no conclusion, has been taken away so that the hump can be seen. The dashed line touches the curve at two points. On it the mole is part liquid and part gas.
:::

@eq:rgs-tangent can also be read as $F_\mathrm{l} + p_\mathrm{s}V_\mathrm{l} = F_\mathrm{g} + p_\mathrm{s}V_\mathrm{g}$. The two phases have the same Gibbs energy. This is the rule for two phases side by side, @eq:phs-equal-g of Chapter 12, so everything fits.

Maxwell gave the rule of equal areas in a lecture in 1875 [@maxwell1875]. He imagined the substance going out along the loop and back along the line. That is a cycle at one temperature, so by the second law it can give no work, and the two areas must cancel.

::: simulation sim:rgs-vdw (The level line for any gas) {sim=vdw}
The program `sims/T1/vdw` finds the level line by trial. It takes $a$ and $b$ from the measured critical point of a gas. Then it tries a pressure between the minimum and the maximum of the loop and compares the two areas. It halves the range of pressures until the areas are equal. For carbon dioxide at \qty{13.1}{°C}, the coldest isotherm of @fig:rgs-isotherms, the line lies at \qty{57.6}{bar}. It runs from 85.6 to \qty{235.2}{cm^3/mol}, and each piece of the loop has an area of \qty{20.0}{J/mol}. The measured line lies at \qty{48.6}{bar} and runs from 52.6 to \qty{292.8}{cm^3/mol} [@lemmon2026]. So the equation gives the right picture, but its liquid takes up far too much room. Near the critical point the two pieces shrink: at \qty{21.5}{°C} each has \qty{5.6}{J/mol} left. Choose another gas of @tbl:rgs-ab with the flag `-gas`, for example `-gas N2`, and the temperatures with `-t`.
:::

::: example ex:rgs-lever (How much of it is liquid?)
In a bottle at \qty{23.4}{°C} (\qty{296.5}{K}) carbon dioxide has $V_\mathrm{m} = \qty{100}{cm^3/mol}$. Measured liquid and gas in equilibrium at this temperature have the molar volumes 60.0 and \qty{196.1}{cm^3/mol}. Which share of the moles is liquid, and which share of the bottle does the liquid fill?

*Solve.* By @eq:rgs-lever the share of the gas is
$$ x = \frac{V_\mathrm{m} - V_\mathrm{l}}{V_\mathrm{g} - V_\mathrm{l}} = \frac{100 - 60.0}{196.1 - 60.0} = 0.294 , $$
so 0.706 of the moles are liquid. The liquid of one mole takes $0.706 \times 60.0 = \qty{42.4}{cm^3}$ out of 100. It stands a little under half-way up in an upright bottle.

*Check.* The gas fills more than half of the bottle and holds less than a third of the moles, as it should, since it is thinner.
:::

## On the loop for a while

The parts of the loop between the level line and the maximum, or the minimum, are not nonsense. There the pressure falls when the volume grows, so small disturbances die away. Only the split into two phases would lower $F$ further, and it needs a start: a first droplet, or a first bubble. If the substance is clean and quiet, it can wait there for a long time. Such a state is called *metastable*.

You have seen both kinds. Clean water in a smooth cup in a microwave oven can pass \qty{100}{°C} without boiling, and then boil over when a spoon touches it. Damp air without dust can be cooled far below the point where dew should form. The path of a fast particle shows up in it as a line of droplets. The minimum of the loop can even lie below zero. A liquid can be stretched, like a rope, and trees do it with the water in their trunks every sunny day.

::: check chk:rgs-van-der-waals
1. Which constant would you change to describe molecules that attract more strongly? Does the pressure go up or down?
2. Air at \qty{1}{bar} and \qty{300}{K} has $V_\mathrm{m} = \qty{24.9}{L/mol}$. Use the constants of nitrogen to say how large the two corrections are, in per cent.
3. Why does $b$ not appear in $(\partial U/\partial V)_T$?
4. On the level line in @fig:rgs-maxwell the volume doubles, and the pressure stays the same. What changes in the bottle?
5. What would follow for a cycle at one temperature if the two areas were not equal?
:::

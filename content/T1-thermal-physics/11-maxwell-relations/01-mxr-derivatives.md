---
title: Partial derivatives of thermodynamics
---

How fast does the energy of a gas change as it expands? The question has no answer until you say what else stays fixed. Take one mole of nitrogen at \qty{300}{K} in \qty{24.94}{L}, where its pressure is \qty{1.000}{bar}. It is close to an ideal gas, and its energy depends only on its temperature.

Let it expand in a cylinder that stands in a water bath, so that the temperature stays at \qty{300}{K}. Its energy does not change at all. Now let the same gas expand slowly from the same state behind an insulated wall, so that no heat enters and no entropy is made. Its entropy stays fixed, but the gas pushes the piston and does work, so its energy falls. By @eq:ent-fundamental with $\mathrm{d}S = 0$, $\mathrm{d}U = -p\,\mathrm{d}V$. The energy falls by \qty{100}{J} for each litre, since \qty{1}{bar} times \qty{1}{L} is \qty{100}{J}. @fig:mxr-held shows the two paths.

::: figure fig:mxr-held {fig=t1-11-held width=1}
One mole of nitrogen, as an ideal gas, expands from the state A at \qty{300}{K} and \qty{24.94}{L}. (a) The isotherm and the adiabat through A on a $p$-$V$ diagram. (b) The energy along each. At a fixed temperature it stays at \qty{6.24}{kJ}. At a fixed entropy it falls, with a slope of $-p = \qty{-100}{J/L}$ at A.
:::

So "the slope of $U$ along $V$" means nothing by itself. A state of a gas has two free variables, and a slope along one of them must say which other one is held. Thermodynamics writes the variable held fixed as a subscript:
$$ \left(\frac{\partial U}{\partial V}\right)_T = 0 , \qquad \left(\frac{\partial U}{\partial V}\right)_S = -p \qquad\text{for an ideal gas.} $$
Each is a partial derivative (math3:N2): the first holds $T$ and the second holds $S$. In mechanics the variables held are usually plain and the subscript is left out, but in thermodynamics you can never leave it out.

## Two rules for three variables

Any three of the variables of a gas, such as $p$, $V$ and $T$, are tied by its equation of state. Call them $x$, $y$ and $z$, with $z$ a function of $x$ and $y$. A small step changes $z$ by
$$ \mathrm{d}z = \left(\frac{\partial z}{\partial x}\right)_y \mathrm{d}x + \left(\frac{\partial z}{\partial y}\right)_x \mathrm{d}y . $$ {#eq:mxr-dz}
Two rules follow from this one line.

::: derivation der:mxr-cyclic (The reciprocal and the cyclic rules)
Hold $y$ fixed, so that $\mathrm{d}y = 0$. Then @eq:mxr-dz says $\mathrm{d}z = (\partial z/\partial x)_y\,\mathrm{d}x$, and the same step read backward gives $\mathrm{d}x$ from $\mathrm{d}z$:
$$ \left(\frac{\partial x}{\partial z}\right)_y = \frac{1}{(\partial z/\partial x)_y} . $$ {#eq:mxr-reciprocal}
Now hold $z$ fixed instead, so that $\mathrm{d}z = 0$ while $x$ and $y$ both move. @eq:mxr-dz becomes
$$ 0 = \left(\frac{\partial z}{\partial x}\right)_y \mathrm{d}x + \left(\frac{\partial z}{\partial y}\right)_x \mathrm{d}y , \qquad\text{so}\qquad \left(\frac{\partial y}{\partial x}\right)_z = -\frac{(\partial z/\partial x)_y}{(\partial z/\partial y)_x} . $$
Turn the slope at the bottom over with @eq:mxr-reciprocal, and move everything to one side:
$$ \left(\frac{\partial x}{\partial y}\right)_z \left(\frac{\partial y}{\partial z}\right)_x \left(\frac{\partial z}{\partial x}\right)_y = -1 . $$ {#eq:mxr-cyclic}
:::

::: lean der:mxr-cyclic
Lean checks both rules at a point where the two slopes of $z$ are not zero. Each quantity is written as a function of the other two near this point. The derivatives of these functions exist, by assumption. With the chain rule of Mathlib, Lean shows @eq:mxr-reciprocal and that the three slopes have the product $-1$.
:::

The minus sign surprises everyone once, so check it on an ideal gas, with $p = nRT/V$. At a fixed $T$, $(\partial p/\partial V)_T = -p/V$. At a fixed $p$, $V = nRT/p$, so $(\partial V/\partial T)_p = V/T$. At a fixed $V$, $(\partial T/\partial p)_V = T/p$, and the product is $(-p/V)(V/T)(T/p) = -1$.

## How a body answers heat and pressure

Two slopes of the volume describe how any body answers the world around it. They are measured on a bench with a thermometer, a pressure gauge and a scale.

::: definition def:mxr-response (Volume expansivity and isothermal compressibility)
The **volume expansivity** of a body is the share by which its volume grows for each kelvin, at a fixed pressure. Its **isothermal compressibility** is the share by which its volume shrinks for each pascal, at a fixed temperature:
$$ \alpha_V = \frac{1}{V}\left(\frac{\partial V}{\partial T}\right)_p , \qquad \kappa_T = -\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_T . $$ {#eq:mxr-alpha-kappa}
The minus sign makes $\kappa_T$ positive, since a body shrinks when squeezed. Older books call $\alpha_V$ the coefficient of volume expansion.
:::

For an ideal gas, the slopes above give $\alpha_V = 1/T$ and $\kappa_T = 1/p$. At \qty{300}{K} and \qty{1}{bar} that is \qty{3.3e-3}{K^{-1}} and \qty{1.0e-5}{Pa^{-1}}. Liquid water at \qty{25}{°C} is far stiffer: the NIST data of @fig:mxr-water-alpha give $\alpha_V = \qty{2.57e-4}{K^{-1}}$ and $\kappa_T = \qty{4.52e-10}{Pa^{-1}}$ [@lemmon2026]. Water also has a famous oddity: below \qty{3.98}{°C} its volume shrinks as it warms, and $\alpha_V$ is negative.

::: figure fig:mxr-water-alpha {fig=t1-11-water-alpha width=1}
Liquid water at \qty{0.101325}{MPa}, from the NIST WebBook [@lemmon2026]. (a) The density against the temperature, with its largest value, \qty{999.975}{kg/m^3}, near \qty{277.13}{K}. (b) The volume expansivity $\alpha_V$, from the slope of the density. It is negative below \qty{277.13}{K}, which is \qty{3.98}{°C}.
:::

The slopes of @fig:mxr-water-alpha come from the data by differences. The density at \qty{297.15}{K} and at \qty{299.15}{K} gives the slope at \qty{298.15}{K}. A second isobar, \qty{0.1}{MPa} higher, gives $\kappa_T$ in the same way.

::: example ex:mxr-vessel (Water heated in a full steel bottle)
A steel bottle is filled to the brim with water at \qty{25}{°C} and sealed. It is then warmed by \qty{1}{K}. Take the steel as rigid. Find the rise of the pressure.

*Solve.* The volume is fixed, so we need $(\partial p/\partial T)_V$. Nobody measures it directly, but the cyclic rule @eq:mxr-cyclic with $x = p$, $y = T$ and $z = V$ turns it into the two slopes of @eq:mxr-alpha-kappa:
$$ \left(\frac{\partial p}{\partial T}\right)_V = -\frac{(\partial V/\partial T)_p}{(\partial V/\partial p)_T} = \frac{\alpha_V}{\kappa_T} = \frac{2.57 \times 10^{-4}}{4.52 \times 10^{-10}} = \qty{5.69e5}{Pa/K} . $$
One kelvin raises the pressure by \qty{5.7}{bar}.

*Check.* For an ideal gas the same ratio is $(1/T)/(1/p) = p/T$, which is \qty{333}{Pa/K} at \qty{300}{K} and \qty{1}{bar}. That is the gas law, and water rises 1700 times faster. Real steel gives a little, so the true rise is somewhat smaller. It is still why a closed pipe full of water can burst in the sun.
:::

@fig:mxr-vessel shows the two steps behind the ratio. First let the water warm at a fixed pressure, so that it grows by $V\alpha_V\,\mathrm{d}T$. Then squeeze it back at a fixed temperature. That needs the pressure step $\alpha_V\,\mathrm{d}T/\kappa_T$, and the end state is the warm water in the full bottle.

::: figure fig:mxr-vessel {fig=t1-11-vessel width=1}
(a) Water fills a sealed steel bottle. (b) A warming of the water by \qty{1}{K} at a fixed volume as two steps. At a fixed pressure it grows by $V\alpha_V\,\mathrm{d}T$. At a fixed temperature a rise of the pressure of $\alpha_V\,\mathrm{d}T/\kappa_T = \qty{5.69}{bar}$ squeezes it back to its first volume.
:::

::: check chk:mxr-derivatives
1. One mole of an ideal gas at \qty{400}{K} fills \qty{20}{L}. Find $(\partial U/\partial V)_T$ and $(\partial U/\partial V)_S$.
2. For $p = nRT/V$, find $(\partial V/\partial p)_T$, and check that it is $1/(\partial p/\partial V)_T$.
3. Find $\alpha_V$ and $\kappa_T$ of an ideal gas at \qty{350}{K} and \qty{2.0}{bar}.
4. Water at \qty{2}{°C} has a negative $\alpha_V$. What happens to the pressure in a full sealed bottle of it when it warms by a little?
:::

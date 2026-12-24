---
title: Using the relations
---

The relations earn their keep when a slope of the entropy is wanted, and this section uses them four times. They give the entropy and the warming of a squeezed liquid, the gap between the two heat capacities and the energy of an expanding liquid.

## Entropy against pressure

When a body is squeezed at a fixed temperature, how does its entropy change? The last relation of @eq:mxr-maxwell-ft and the definition @eq:mxr-alpha-kappa answer at once:
$$ \left(\frac{\partial S}{\partial p}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_p = -V\alpha_V . $$ {#eq:mxr-ds-dp}
A body that expands when warmed loses entropy when squeezed, so to keep its temperature it must give out heat, $T\,\mathrm{d}S$ for each step.

::: example ex:mxr-squeeze (The entropy of squeezed water)
One kilogram of water at \qty{25}{°C} is squeezed slowly from \qty{1}{bar} to \qty{101}{bar} at a fixed temperature. Find the change of its entropy and the heat that it gives out, and compare them with the NIST data.

*Solve.* For one kilogram, $V = 1/\rho = 1/997.05 = \qty{1.0030e-3}{m^3}$. With $\alpha_V = \qty{2.573e-4}{K^{-1}}$, $V\alpha_V = \qty{2.580e-7}{m^3/K}$. If this stays fixed over the step of \qty{1.00e7}{Pa}, @eq:mxr-ds-dp gives
$$ \Delta S = -V\alpha_V\,\Delta p = -2.580 \times 10^{-7} \times 1.00 \times 10^{7} = \qty{-2.58}{J/K} . $$
The water gives out the heat $T\,|\Delta S| = 298.15 \times 2.58 = \qty{769}{J}$.

*Check.* The NIST isotherm at \qty{298.15}{K} gives the entropy itself at each pressure [@lemmon2026]. From \qty{0.1}{MPa} to \qty{10.1}{MPa} it falls by \qty{2.630}{J/(kg.K)}, \qty{1.9}{\%} more than our line, so the true heat is \qty{784}{J}. The slope at the high end is \qty{3.6}{\%} steeper than at the low end, since $V\alpha_V$ of water grows a little with the pressure.
:::

@fig:mxr-squeeze shows the data and the straight line from the slope at \qty{1}{bar}. The change is small, but no meter of entropy gave it: a thermometer and a scale did, by way of $\alpha_V$.

::: figure fig:mxr-squeeze {fig=t1-11-squeeze width=0.8}
The specific entropy of water at \qty{298.15}{K} against the pressure, from the NIST WebBook [@lemmon2026]. The dots are the data, from \qty{0.1}{MPa} to \qty{10.1}{MPa}. The dashed line has the slope $-V\alpha_V = \qty{-0.258}{J/(kg.K)}$ for each megapascal, from the expansion at \qty{0.1}{MPa}.
:::

Water below \qty{3.98}{°C} does the opposite: there $\alpha_V$ is negative, so squeezing it raises its entropy, and it takes in heat from the bath.

## The warming of a fast squeeze

Now squeeze the body fast, inside an insulated wall, so that its entropy stays fixed and its temperature changes by $(\partial T/\partial p)_S$. The cyclic rule @eq:mxr-cyclic with $x = T$, $y = p$ and $z = S$ gives
$$ \left(\frac{\partial T}{\partial p}\right)_S = -\frac{(\partial S/\partial p)_T}{(\partial S/\partial T)_p} = \frac{TV\alpha_V}{C_p} , $$ {#eq:mxr-dt-dp}
since heat at a fixed pressure gives $T\,\mathrm{d}S = C_p\,\mathrm{d}T$, as in @sec:ent-changes. For the kilogram of water at \qty{25}{°C} with $c_p = \qty{4181}{J/(kg.K)}$, this is $298.15 \times 2.580 \times 10^{-7}/4181 = \qty{1.84e-8}{K/Pa}$. A sudden step of \qty{100}{bar} warms the water by only \qty{0.18}{K}, and water near \qty{2}{°C} cools a little instead.

## The two heat capacities

@sec:cal-cp-cv found that a gas needs more heat to warm at a fixed pressure than at a fixed volume. For an ideal gas, $C_p - C_V = nR$. Liquids and solids are hard to hold at a fixed volume, as @ex:mxr-vessel showed, so $C_V$ is hard to measure. The relations give it from $C_p$.

::: derivation der:mxr-cp-cv (The gap between the heat capacities)
Write the entropy as a function of $T$ and $V$. By @eq:mxr-dz,
$$ \mathrm{d}S = \left(\frac{\partial S}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial S}{\partial V}\right)_T \mathrm{d}V . $$
Take a step at a fixed pressure and divide by $\mathrm{d}T$:
$$ \left(\frac{\partial S}{\partial T}\right)_p = \left(\frac{\partial S}{\partial T}\right)_V + \left(\frac{\partial S}{\partial V}\right)_T \left(\frac{\partial V}{\partial T}\right)_p . $$
Multiply by $T$: on the left stands $C_p$, and the first term on the right is $C_V$. In the last term, the Maxwell relation from $F$ turns $(\partial S/\partial V)_T$ into $(\partial p/\partial T)_V$. That is $\alpha_V/\kappa_T$, as in @ex:mxr-vessel, and $(\partial V/\partial T)_p = V\alpha_V$. So
$$ C_p - C_V = T \cdot \frac{\alpha_V}{\kappa_T} \cdot V\alpha_V = \frac{TV\alpha_V^2}{\kappa_T} . $$ {#eq:mxr-cp-cv}
:::

::: lean der:mxr-cp-cv
Lean checks this derivation from the Helmholtz energy alone, at a state with $V \ne 0$ and $(\partial p/\partial V)_T \ne 0$. The energy is twice continuously differentiable near this state, by assumption. With the same assumptions Lean also checks the energy equation of @der:mxr-energy.
:::

For an ideal gas, $\alpha_V = 1/T$ and $\kappa_T = 1/p$, so the right side is $TV p/T^2 = pV/T = nR$, the result of @sec:cal-cp-cv. The formula says more: every stable body has $\kappa_T > 0$, and $\alpha_V$ enters squared, so $C_p$ is never below $C_V$. The two are equal when $\alpha_V = 0$, as for water at \qty{3.98}{°C}.

For one kilogram of water at \qty{25}{°C}, with the numbers of @ex:mxr-squeeze,
$$ c_p - c_V = \frac{T\alpha_V^2}{\rho\kappa_T} = \frac{298.15 \times (2.573 \times 10^{-4})^2}{997.05 \times 4.523 \times 10^{-10}} = \qty{43.75}{J/(kg.K)} . $$
The WebBook lists the two capacities apart, \qty{4181.32}{J/(kg.K)} and \qty{4137.56}{J/(kg.K)}, a gap of \qty{43.75}{J/(kg.K)}. The formula from the expansion and the compressibility agrees with it to four figures. @fig:mxr-water-cp-cv shows that the agreement holds from \qty{2}{°C} to \qty{98}{°C}.

::: figure fig:mxr-water-cp-cv {fig=t1-11-water-cp-cv width=1}
Water at \qty{0.101325}{MPa}, from the NIST WebBook [@lemmon2026]. (a) The specific heat capacities $c_p$ and $c_V$ against the temperature. They meet at \qty{277.13}{K} and part above it. (b) The gap $c_p - c_V$ of the data, as dots, and $T\alpha_V^2/(\rho\kappa_T)$ of @eq:mxr-cp-cv from the density data only, as a line.
:::

::: example ex:mxr-copper (The two heat capacities of copper)
Copper at \qty{25}{°C} has a linear expansivity of \qty{16.5e-6}{K^{-1}} and a density of \qty{8960}{kg/m^3} [@haynes2016]. Its compressibility is \qty{7.30e-12}{Pa^{-1}} [@kittel2005], and $c_p = \qty{385}{J/(kg.K)}$, as in @ex:cal-copper. Find $c_p - c_V$, and compare it with $c_p$.

*Solve.* A cube grows by the same share along each edge, so its volume grows three times as fast: $\alpha_V = 3 \times 16.5 \times 10^{-6} = \qty{4.95e-5}{K^{-1}}$. By @eq:mxr-cp-cv for one kilogram,
$$ c_p - c_V = \frac{298.15 \times (4.95 \times 10^{-5})^2}{8960 \times 7.30 \times 10^{-12}} = \qty{11.2}{J/(kg.K)} . $$
That is \qty{2.9}{\%} of $c_p$, and for a mole of \qty{63.546}{g} the gap is \qty{0.71}{J/(mol.K)}.

*Check.* The rule of Dulong and Petit in @sec:cal-heat-capacity gives about $3R = \qty{24.9}{J/(mol.K)}$ for a solid. The gap of \qty{0.71}{J/(mol.K)} hides within the scatter of that rule, so for a solid "the heat capacity" means either one.
:::

## The energy equation

Does the energy of a body depend on its volume, at a fixed temperature? Joule found none for a gas that expands into a vacuum, and @sec:ent-changes used this. A Maxwell relation shows why, and finds the answer for any body.

::: derivation der:mxr-energy (The energy equation)
Divide @eq:ent-fundamental by $\mathrm{d}V$ at a fixed temperature:
$$ \left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial S}{\partial V}\right)_T - p . $$
The Maxwell relation from $F$ replaces the slope of the entropy:
$$ \left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial p}{\partial T}\right)_V - p . $$ {#eq:mxr-energy}
:::

The right side needs only the equation of state. For an ideal gas, $T(\partial p/\partial T)_V = TnR/V = p$, so the right side is zero. The energy of an ideal gas cannot depend on its volume, and nobody has to measure it. For water at \qty{25}{°C} and \qty{1}{bar}, with $(\partial p/\partial T)_V = \qty{5.69e5}{Pa/K}$ from @ex:mxr-vessel,
$$ \left(\frac{\partial U}{\partial V}\right)_T = 298.15 \times 5.69 \times 10^5 - 1.0 \times 10^5 = \qty{1.70e8}{Pa} . $$
The energy of water rises by \qty{170}{J} for each cubic centimetre that it grows at a fixed temperature. The molecules attract each other, and pulling them apart costs energy. This internal pressure of about \qty{1700}{bar} dwarfs the air outside, and Chapter 13 finds it in the van der Waals gas.

::: check chk:mxr-uses
1. A metal block has $\alpha_V = \qty{3.6e-5}{K^{-1}}$ and a volume of \qty{1.0e-4}{m^3}. Find $(\partial S/\partial p)_T$.
2. Why does water at \qty{2}{°C} take in heat when it is squeezed at a fixed temperature?
3. Use @eq:mxr-cp-cv to show that $C_p - C_V = nR$ for an ideal gas.
4. Show with @eq:mxr-energy that $(\partial U/\partial V)_T = 0$ for any gas with $p = Tg(V)$, where $g$ is a function of $V$ only.
:::

---
title: The dimension of a quantity
---

A length of 1.5 m is the same length as 150 cm and as 4.92 feet. The number changes with the unit, and the length does not. A quantity is a number times a unit, $x = \{x\}\,[x]$, where $\{x\}$ is the number and $[x]$ is the unit. For $L = 1.5\ \mathrm{m}$, $\{L\} = 1.5$ and $[L] = \mathrm{m}$. A change of unit divides the unit by some factor and multiplies the number by the same factor, so the product stays the same.

## Dimensions as powers

Under the units is a coarser idea. The metre, the foot and the mile are different units, but they all measure a length. The **dimension** of a quantity says which base quantities it is made of, and with which powers, whatever the units. The dimensions of the base quantities have their own symbols. They are $\mathsf{L}$ for length, $\mathsf{M}$ for mass, $\mathsf{T}$ for time, $\mathsf{I}$ for electric current, $\Theta$ for temperature, $\mathsf{N}$ for amount of substance and $\mathsf{J}$ for luminous intensity. The dimension of any quantity $Q$ is a product of powers of these:
$$ \dim Q = \mathsf{L}^{\alpha}\, \mathsf{M}^{\beta}\, \mathsf{T}^{\gamma}\, \mathsf{I}^{\delta}\, \Theta^{\varepsilon}\, \mathsf{N}^{\zeta}\, \mathsf{J}^{\eta} . $$ {#eq:dim-product}
In mechanics only $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$ appear. A speed is a length divided by a time, so $\dim v = \mathsf{L}\mathsf{T}^{-1}$. A force is a mass times an acceleration, so $\dim F = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$. The exponents $(\alpha, \beta, \gamma)$ of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$ form a column of three integers, and the column holds all that the dimension says. @fig:dim-columns draws the columns of ten quantities of mechanics.

::: figure fig:dim-columns {fig=f1-03-columns width=1 interactive=dim-columns}
The dimensions of ten quantities of mechanics as columns of the exponents of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. Each quantity has three bars, for $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. A bar up is a positive exponent, and a bar down a negative one.
:::

## Products add the columns

Since a dimension is a product of powers, the rules of powers apply. The dimension of a product is the product of the dimensions, and its column is the sum of the columns. A quotient subtracts the columns, and a power multiplies the column by the exponent. So the energy $F \times s$ has the column of a force plus the column of a length, $(1, 1, -2) + (1, 0, 0) = (2, 1, -2)$, which is $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$. The power, an energy per time, subtracts $(0, 0, 1)$ and gives $(2, 1, -3)$ (@fig:dim-column-sum).

::: figure fig:dim-column-sum {fig=f1-03-column-sum width=0.8}
Two steps of columns. A force times a length gives an energy, and an energy divided by a time gives a power. Each column is the sum or the difference of the two before it, row by row.
:::

The columns of a quantity do not depend on the unit. They do depend on the choice of base quantities: a system that took force as a base quantity would give mass a different column. This book uses the base quantities of the SI.

::: example ex:dim-gravitation (The dimension of the gravitational constant)
The law of gravitation gives the force between two masses $m_1$ and $m_2$ at the distance $r$ as $F = G m_1 m_2 / r^{2}$. Find the dimension of $G$ and its SI unit.

*The dimension.* Solve for $G = F r^{2}/(m_1 m_2)$ and subtract and add the columns:
$$ \dim G = \frac{\mathsf{M}\mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}^{2}}{\mathsf{M}^{2}} = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2} . $$
*The unit.* The same steps with the units give m³ kg⁻¹ s⁻², the unit of $G = \const[4]{G}$.
:::

::: example ex:dim-viscosity (The dimension of the viscosity)
A flat plate of area $A$ slides at the speed $v$ on a thin layer of oil of thickness $y$. The oil drags on the plate with the force $F = \eta A v / y$, where $\eta$ is the viscosity of the oil. Find the dimension of $\eta$. Then find $\eta$ for $A = \qty{0.10}{m^2}$, $v = \qty{0.20}{m/s}$, $y = \qty{1.0}{mm}$ and $F = \qty{2.0}{N}$.

*The dimension.* Solve for $\eta = F y/(A v)$:
$$ \dim \eta = \frac{\mathsf{M}\mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}}{\mathsf{L}^{2} \times \mathsf{L}\mathsf{T}^{-1}} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1} . $$
In units this is kg m⁻¹ s⁻¹, which is the same as Pa s.

*The value.* $\eta = (2.0 \times 0.0010)/(0.10 \times 0.20)$ Pa s $= 0.10$ Pa s.

*Check.* Water at 20 °C has about $1.0 \times 10^{-3}$ Pa s, so this oil is about 100 times as viscous as water.
:::

::: check chk:dim-dimensions
1. Find the dimension of a momentum $mv$.
2. Find the dimension of a pressure, a force per area.
3. A quantity has the column $(2, 1, -3)$ of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. Which quantity of @fig:dim-columns is it?
:::

---
title: Dimensionless groups
---

A **dimensionless group** is a product of powers of the quantities of a problem that has the dimension 1. Its value does not change when you change the units. For example, the group $v^{2}/(g L)$ of a speed, the acceleration of free fall and a length has the dimension $(\mathsf{L}\mathsf{T}^{-1})^{2}/(\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}) = 1$. A ball at 3 m/s on a rope of 1 m gives the same value in m and s as in feet and minutes.

Chapter 3 named such quantities dimensionless (@sec:dim-dimensionless). A group is a dimensionless quantity made from the list of a problem. A pure number times a group, a power of a group and a product of two groups are groups too.

## The groups of the pendulum

The pendulum of @sec:dan-pendulum has the list $T$, $L$, $m$, $g$ and $\theta_0$. Two groups come from it:
$$ \Pi_1 = T\sqrt{\frac{g}{L}} , \qquad \Pi_2 = \theta_0 . $$ {#eq:bpi-pendulum-groups}
No group can hold the mass $m$, because no other quantity of the list carries $\mathsf{M}$. The law of Chapter 4, $T = \sqrt{L/g}\,f(\theta_0)$, says the same thing in groups: $\Pi_1 = f(\Pi_2)$. The law is a relation between the two groups, and it has no other form.

@fig:bpi-collapse shows what this means for data. On the left are the periods of three pendulums against the amplitude: two on the Earth and one on the Moon. They give three curves. On the right the same periods are in the group $\Pi_1$, and the three curves become one. One curve in the plane of the two groups holds the law for every simple pendulum.

::: figure fig:bpi-collapse {fig=f1-05-collapse width=1}
Left: the period against the amplitude for pendulums of 1 m and 0.25 m on the Earth and of 1 m on the Moon. Right: the same periods as the group $T\sqrt{g/L}$. The marks of the three pendulums fall on one curve, $2\pi$ times the factor of @fig:dan-amplitude.
:::

## Why the law is a law of groups

Why must a law of physics be a relation between groups? The answer is the rule of homogeneity of Chapter 3. Each side of a law of physics has one dimension, so the law holds in every system of units. Take a unit of length 10 times smaller. The numbers of $L$ and $g$ become 10 times larger, and the number of $T$ stays the same. A true law must still hold. A group has the same value in the two systems, so a relation between groups holds in both. The relation $T = 2\sqrt{L}$, with $T$ in s and $L$ in m, fits a pendulum on the Earth, but it fails when the unit of length changes. It is a rule for one place and one set of units, not a law of nature.

::: example ex:bpi-is-group (Which products are groups?)
A ball of diameter $D$ moves at the speed $v$ in a fluid of density $\rho$ and viscosity $\eta$, and $F$ is the drag force on it. Find which of the three products $\rho v D/\eta$, $F/(\rho v D)$ and $v^{2}/(g D)$ are dimensionless.

*The dimensions.* $\dim\eta = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$ from @chk:bpi-ready, and $\dim\rho = \mathsf{M}\mathsf{L}^{-3}$.

*The first product.* $\dim(\rho v D) = \mathsf{M}\mathsf{L}^{-3}\,\mathsf{L}\mathsf{T}^{-1}\,\mathsf{L} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$, the dimension of $\eta$. So $\rho v D/\eta$ is a group. It is the Reynolds number $\mathrm{Re}$, and Chapter 6 uses it for models.

*The second product.* $\dim F/\dim(\rho v D) = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}/(\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}) = \mathsf{L}^{2}\mathsf{T}^{-1}$. It is not a group.

*The third product.* $\dim(v^{2}/(gD)) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}) = 1$. It is a group.
:::

::: check chk:bpi-groups
1. Show that $G M T^{2}/a^{3}$ is a group, where $G$ is the constant of gravitation, $M$ a mass, $T$ a time and $a$ a length.
2. A law reads $\Pi_1 = 3\Pi_2^{2}$. Is $\Pi_1/\Pi_2^{2} = 3$ the same law?
3. Why can a mass not be part of a group when it is the only quantity of the list with $\mathsf{M}$?
:::

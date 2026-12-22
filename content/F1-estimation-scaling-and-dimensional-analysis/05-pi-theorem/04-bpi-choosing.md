---
title: Choosing the groups
---

The pi theorem gives the number of groups of a problem. It does not say which groups to use. This section gives a method that always finds a set of groups, and three rules to prefer one set to another.

## Repeating quantities

The method of repeating quantities has three steps.

1. Choose $r$ quantities of the list whose columns in the dimension matrix are independent. These are the repeating quantities, and every group can use them.
2. For each other quantity $Q$, find the product of powers $P$ of the repeating quantities that has the dimension of $Q$. Then $Q/P$ is a group.
3. The $n - r$ other quantities give $n - r$ groups.

Step 2 has exactly one solution, because the $r$ columns are independent and the matrix has the rank $r$. The groups are independent, because each group holds one quantity that the other groups do not hold. So the groups are a basis of the null space. Do not use the quantity that you want to find as a repeating quantity. Then it comes in one group only, and the law gives it as a function of the other groups.

::: example ex:bpi-repeating (The groups of the drag on a sphere)
A smooth sphere of diameter $D$ moves at the speed $v$ through a fluid of density $\rho$ and viscosity $\eta$. The fluid pushes on the sphere with the drag force $F$. Find a set of groups.

*The count.* The list $F$, $\rho$, $v$, $D$, $\eta$ has $n = 5$. In the rows $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$, the columns of $\rho$, $v$ and $D$ are $(-3, 1, 0)$, $(1, 0, -1)$ and $(1, 0, 0)$. They are independent, so $r = 3$ and $k = 2$.

*The repeating quantities.* Take $\rho$, $v$ and $D$. The force is the quantity to find, so it is not one of them.

*The group of $F$.* The product $\rho^{x} v^{y} D^{z}$ has the dimension $\mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ of a force when $x = 1$ for $\mathsf{M}$, $-y = -2$ for $\mathsf{T}$ and $-3x + y + z = 1$ for $\mathsf{L}$. So $x = 1$, $y = 2$, $z = 2$, and the group is $F/(\rho v^{2} D^{2})$.

*The group of $\eta$.* The equations are $x = 1$, $-y = -1$ and $-3x + y + z = -1$, so $z = 1$. The group is $\eta/(\rho v D)$.

*The law.* $F/(\rho v^{2} D^{2}) = f\bigl(\eta/(\rho v D)\bigr)$, with one unknown function $f$.

*Check.* The second group is $1/\mathrm{Re}$ of @ex:bpi-is-group, so the law can also use $\mathrm{Re}$.
:::

## A change of basis

A null space has many bases, so a problem has many sets of groups. Take $\eta$, $v$ and $D$ as the repeating quantities for the drag. The groups are then $F/(\eta v D)$ and $\rho v D/\eta$. They are products of the groups of @ex:bpi-repeating:
$$ \frac{F}{\eta v D} = \frac{F}{\rho v^{2} D^{2}} \cdot \frac{\rho v D}{\eta} . $$
Any two independent groups of a problem hold the same information. A law in one set of groups can be written again in another set.

@fig:bpi-bases shows this for the drag. Write a group as $F^{a}\eta^{b}\rho^{x}v^{y}D^{z}$. When $a$ and $b$ are given, the three equations of the dimensions fix $x$, $y$ and $z$. So each group is a point $(a, b)$ of a plane, and the groups with integer exponents are the points of a grid. The pair $C_\mathrm{D}$, $\mathrm{Re}$ is one basis of the plane. The pair $C_\mathrm{D}\mathrm{Re}^{2}$, $\mathrm{Re}$ is another. Each point of the grid is a combination of each pair, with integer numbers.

::: figure fig:bpi-bases {fig=f1-05-bases width=0.8}
The groups of the drag on a sphere as points $(a, b)$, where $a$ is the exponent of $F$ and $b$ the exponent of $\eta$. Two bases of the plane are drawn as arrows: $C_\mathrm{D}$ and $\mathrm{Re}$, and $C_\mathrm{D}\mathrm{Re}^{2}$ and $\mathrm{Re}$.
:::

## Groups with a meaning

Which set is best? Three rules help.

- *Put the unknown in one group.* Then the law gives the unknown. For the drag, $F = \rho v^{2} D^{2} f(\mathrm{Re})$.
- *Use groups with a physical meaning.* The Reynolds number $\rho v D/\eta$ is the ratio of the order of the force of inertia of the fluid, $\rho v^{2} D^{2}$, to the order of the viscous force, $\eta v D$.
- *Use small integer exponents.* A group with the exponents 1, 2 and $-1$ is easier to read and to measure than a group with $\frac{7}{3}$.

For the drag force, the usual group with a meaning is the drag coefficient
$$ C_\mathrm{D} = \frac{F}{\frac{1}{2}\rho v^{2} A} . $$ {#eq:bpi-cd}
It compares the drag with the pressure $\frac{1}{2}\rho v^{2}$ of the moving fluid on the frontal area $A$. For a sphere $A = \pi D^{2}/4$. The factors $\frac{1}{2}$ and $\pi/4$ are pure numbers, so they do not change the group.

A new group can also remove a quantity. The product $C_\mathrm{D}\mathrm{Re}^{2}$ is a number times $\rho F/\eta^{2}$, so it holds no $v$ and no $D$. It is the right group when the speed is the unknown, as for a grain that falls through water at its final speed.

::: check chk:bpi-choosing
1. For the pendulum, take $L$, $m$ and $g$ as the repeating quantities. Which groups do $T$ and $\theta_0$ give?
2. For the drag, take $\eta$, $\rho$ and $D$ as the repeating quantities. Find the group of $F$.
3. Find the power $n$ for which $C_\mathrm{D}\mathrm{Re}^{n}$ holds no $\rho$.
:::

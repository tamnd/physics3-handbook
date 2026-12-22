---
title: The dimension matrix
---

Chapter 3 wrote the dimension of a quantity as a column of three exponents, of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. Put the columns of all the quantities of a problem side by side. The result is the **dimension matrix** of the problem: one column for each quantity and one row for each base dimension. For the pendulum, with the quantities in the order $T$, $L$, $m$, $g$, $\theta_0$,
$$ \mathbf{D} = \begin{pmatrix} 0 & 1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & -2 & 0 \end{pmatrix} . $$ {#eq:bpi-pendulum-matrix}
The rows are $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. A problem with $n$ quantities and three base dimensions has a $3 \times n$ matrix. With electric quantities a row for the current comes in, and with heat a row for the temperature.

## A group as a vector

A product of powers $T^{x_1} L^{x_2} m^{x_3} g^{x_4} \theta_0^{x_5}$ has a vector of exponents, $\mathbf{x} = (x_1, \dots, x_5)$. The exponent of $\mathsf{L}$ in the product is the first row of $\mathbf{D}$ times $\mathbf{x}$, and the same holds for $\mathsf{M}$ and $\mathsf{T}$. So the product is a group when
$$ \mathbf{D}\mathbf{x} = \mathbf{0} . $$ {#eq:bpi-null}
The groups of a problem are the vectors that the matrix sends to zero. These vectors make the **null space** of the matrix, and a basis of the null space gives a basis of the groups. A sum of two exponent vectors is the product of two groups, and a multiple of a vector is a power of a group.

::: example ex:bpi-pendulum-null (The groups of the pendulum from the null space)
Solve $\mathbf{D}\mathbf{x} = \mathbf{0}$ for the matrix of @eq:bpi-pendulum-matrix.

*The equations.* The three rows give
$$ \mathsf{L}:\ x_2 + x_4 = 0, \qquad \mathsf{M}:\ x_3 = 0, \qquad \mathsf{T}:\ x_1 - 2x_4 = 0 . $$
*The free exponents.* Three equations fix three exponents, so two stay free. Take $x_4$ and $x_5$ free. Then $x_2 = -x_4$, $x_3 = 0$ and $x_1 = 2x_4$.

*A basis.* $x_4 = 1$, $x_5 = 0$ gives $\mathbf{x}_1 = (2, -1, 0, 1, 0)$, the group $T^{2} g/L$. $x_4 = 0$, $x_5 = 1$ gives $\mathbf{x}_2 = (0, 0, 0, 0, 1)$, the group $\theta_0$. Every solution is $x_4\mathbf{x}_1 + x_5\mathbf{x}_2$.

*Check.* $T^{2}g/L$ is the square of $\Pi_1$ of @eq:bpi-pendulum-groups, so it carries the same law.
:::

@fig:bpi-matrix shows the matrix and the two vectors under it. Each row of the matrix times each vector gives zero.

::: figure fig:bpi-matrix {fig=f1-05-matrix width=1 interactive=bpi-matrix}
The dimension matrix of the pendulum, with a column for each quantity and a row for each base dimension. Under the line are the two exponent vectors of @ex:bpi-pendulum-null in the same columns, and the groups that they give.
:::

## The rank

The **rank** $r$ of the matrix is the number of its rows that are linearly independent, which is also the number of its independent columns. For the pendulum the columns of $T$, $m$ and $L$ are $(0, 0, 1)$, $(0, 1, 0)$ and $(1, 0, 0)$, and they are independent, so $r = 3$. The rank is the number of independent equations that the exponents of a group must obey. In the example three equations fixed three exponents, and the other two stayed free.

The rank is not always the number of base dimensions. If $\mathsf{M}$ and $\mathsf{T}$ come only in the combination $\mathsf{M}\mathsf{T}^{-2}$, the row of $\mathsf{T}$ is $-2$ times the row of $\mathsf{M}$, and the rank is 2. @sec:bpi-theorem gives such a problem.

::: check chk:bpi-matrix
1. Write the dimension matrix of $F$, $\rho$, $v$ and $A$ in the drag law $F = C\rho v^{2} A$ of Chapter 4.
2. Find its rank.
3. The vector $(1, -1, -2, -1)$ is in its null space. Which group is it?
:::

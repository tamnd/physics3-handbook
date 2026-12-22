---
title: The pi theorem
---

The groups of a problem are the null space of its dimension matrix, and linear algebra gives the size of a null space. That fact is the theorem.

::: theorem thm:bpi-pi (The pi theorem)
Take a law of physics $f(Q_1, \dots, Q_n) = 0$ between $n$ quantities whose dimension matrix has the rank $r$. Suppose that the list holds every quantity on which the law depends, and that the law holds in every system of units made by a change of the sizes of the base units. Then the law can be written as a relation
$$ \Phi(\Pi_1, \dots, \Pi_k) = 0 $$ {#eq:bpi-pi}
between $k = n - r$ independent dimensionless groups $\Pi_1, \dots, \Pi_k$ of the quantities.
:::

This is the **Buckingham pi theorem**. The name comes from the letter $\Pi$ that Buckingham used for the groups in 1914 [@buckingham1914]. The count $k = n - r$ is the rank-nullity theorem of linear algebra: a matrix with $n$ columns and the rank $r$ has a null space of dimension $n - r$. So the problem has $n - r$ independent exponent vectors, and every group is a product of powers of the $k$ groups of a basis.

Why can the law use only groups? Pick $r$ quantities of the list whose columns are independent. Change the sizes of the base units so that each of the $r$ quantities has the number 1. That is always possible, because the columns are independent. In these units each other quantity has the number of its group with the $r$ chosen quantities. The law must hold in these units too, so it is a relation between the groups only.

## The three conditions

Each condition can fail, and then the count is wrong.

- *The list is complete.* A missing quantity is a missing column. The law of a pendulum without $g$ in its list has no group with $T$ in it, as @sec:dan-limits found.
- *The law does not depend on the units.* A rule that holds only in one set of units, such as a rule of thumb with a number fitted in feet, is not a law of this kind.
- *The rank is the rank of the matrix.* The count uses $r$, not the number of base dimensions. The two can differ, as the next example shows.

::: example ex:bpi-rank-two (A matrix of rank 2)
Water rises to the height $h$ in a narrow glass tube of radius $r_\text{t}$ (@fig:bpi-capillary). Surface tension $\gamma_\mathrm{s}$ pulls it up, and the weight per volume $w = \rho g$ pulls it down. The water meets the glass at the contact angle $\theta$. Count the groups.

*The matrix.* With the quantities in the order $h$, $r_\text{t}$, $\gamma_\mathrm{s}$, $w$, $\theta$ and the rows $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$:
$$ \mathbf{D} = \begin{pmatrix} 1 & 1 & 0 & -2 & 0 \\ 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & -2 & -2 & 0 \end{pmatrix} . $$
*The rank.* The row of $\mathsf{T}$ is $-2$ times the row of $\mathsf{M}$, because $\mathsf{M}$ and $\mathsf{T}$ come only as $\mathsf{M}\mathsf{T}^{-2}$. The rows of $\mathsf{L}$ and $\mathsf{M}$ are independent, so $r = 2$.

*The count.* $k = 5 - 2 = 3$, not $5 - 3 = 2$. Three groups are $h/r_\text{t}$, $w r_\text{t}^{2}/\gamma_\mathrm{s}$ and $\theta$, so $h/r_\text{t} = f(w r_\text{t}^{2}/\gamma_\mathrm{s}, \theta)$.

*Check.* With $\rho$ and $g$ as two quantities in place of $w$, $n = 6$ and the rank is 3, because only $g$ has a $\mathsf{T}$ without an $\mathsf{M}$. The count is $6 - 3 = 3$ again.
:::

::: figure fig:bpi-capillary {fig=f1-05-capillary width=0.8}
Water in a narrow glass tube, for @ex:bpi-rank-two. The column stands at the height $h$ above the flat water of the dish. The tube has the inner radius $r_\text{t}$, and the water meets the glass at the contact angle $\theta$. Not to scale.
:::

For a tube that is narrow next to $\sqrt{\gamma_\mathrm{s}/w}$, the full theory gives the law of Jurin, $h/r_\text{t} = 2\cos\theta/(w r_\text{t}^{2}/\gamma_\mathrm{s})$. It has the form of the example. For water in clean glass, $\theta$ is near zero, and a tube of radius 0.5 mm gives $h = \qty{29.8}{mm}$.

## Five problems

The table gives the count for the problems of this chapter and of Chapter 4.

| Problem | Quantities | $n$ | $r$ | $k$ |
| --- | --- | --- | --- | --- |
| The pendulum | $T$, $L$, $m$, $g$, $\theta_0$ | 5 | 3 | 2 |
| An orbit | $T$, $a$, $G$, $M$ | 4 | 3 | 1 |
| The drag on a sphere | $F$, $\rho$, $v$, $D$, $\eta$ | 5 | 3 | 2 |
| Water in a tube | $h$, $r_\text{t}$, $\gamma_\mathrm{s}$, $w$, $\theta$ | 5 | 2 | 3 |
| The blast wave | $R$, $t$, $E$, $\rho_0$, $\gamma$ | 5 | 3 | 2 |

When $k = 1$, the one group must be a constant, and the law is a product of powers with one free number. That is the case of Rayleigh's method in Chapter 4. When $k \ge 2$, a free function remains, and a measurement or a theory must find it.

::: check chk:bpi-theorem
1. A problem has 7 quantities and a matrix of rank 3. How many groups does it have?
2. Add the mass $m$ of the planet to the list of an orbit. Find $n$, $r$ and $k$, and give the new group.
3. Why does a quantity whose column is all zeros always give one group of its own?
:::

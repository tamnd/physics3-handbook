---
title: The Pauli matrices
---

A magnet asks a question, and by Chapter 5 each question has a matrix. A spin one half has only two basis states, so its matrices have four entries. In 1927 Wolfgang Pauli wrote down the three that belong to the axes [@pauli1927]. We find them now, first from the results of one magnet and then from the ladder.

## Three tables

Take the magnet along $z$. It gives $+\frac12\hbar$ in the state $\lvert{+z}\rangle$ and $-\frac12\hbar$ in $\lvert{-z}\rangle$. In the basis of these two states the table has the results on its diagonal and zeros beside it:
$$ \hat{S}_z = \frac{\hbar}{2}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$ {#eq:spn-sz}

For the other two we use the steps of @eq:agm-roots, now with $\frac12$ for $l$.

::: derivation der:spn-steps (The tables of $\hat{S}_x$ and $\hat{S}_y$)
*Steps.* There are two rungs, $m = \frac12$ and $m = -\frac12$. The step up starts from the lower one. Its factor is
$$ \hbar\,\sqrt{\tfrac12 \cdot \tfrac32 - \bigl(-\tfrac12\bigr) \cdot \tfrac12} = \hbar\,\sqrt{\tfrac34 + \tfrac14} = \hbar . $$
So $\hat{S}_+\lvert{-z}\rangle = \hbar\,\lvert{+z}\rangle$, and $\hat{S}_+\lvert{+z}\rangle = 0$. The step down does the opposite. Write what becomes of each basis state into its column:
$$ \hat{S}_+ = \hbar\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} , \qquad \hat{S}_- = \hbar\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} . $$

*Components.* From $\hat{S}_\pm = \hat{S}_x \pm i\hat{S}_y$ you get $\hat{S}_x = \frac12(\hat{S}_+ + \hat{S}_-)$. The difference gives $\hat{S}_y = \frac{1}{2i}(\hat{S}_+ - \hat{S}_-)$, and $\frac1i = -i$.
:::

All three tables contain the factor $\hbar/2$. Take it out, and write
$$ \hat{S}_x = \tfrac12\hbar\,\hat{\sigma}_x , \qquad \hat{S}_y = \tfrac12\hbar\,\hat{\sigma}_y , \qquad \hat{S}_z = \tfrac12\hbar\,\hat{\sigma}_z . $$ {#eq:spn-s-sigma}
What is left are the **Pauli matrices**:
$$ \hat{\sigma}_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \hat{\sigma}_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} , \qquad \hat{\sigma}_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$ {#eq:spn-pauli}

Test them with the lists of Section 1. $\hat{\sigma}_x$ exchanges the two numbers. The list $(1, 1)/\sqrt2$ stays the same, and $(1, -1)/\sqrt2$ gets a minus sign. So the values are $+1$ and $-1$, and the states are $\lvert{+x}\rangle$ and $\lvert{-x}\rangle$, as they should be. $\hat{\sigma}_y$ makes $(-ib, ia)$ of $(a, b)$. From $(1, i)$ it makes $(1, i)$ again. So $\lvert{+y}\rangle$ belongs to $+1$. The choice that we made in @eq:spn-y was the right one. The ladder knows the sense of the axes, because it comes from the commutators.

::: figure fig:spn-pauli {fig=q2-09-pauli width=1}
The three Pauli matrices and their states. Each square is one entry of the table, and the hand in it shows its size and its phase. An empty square is a zero. Below each table stand the state with the value $+1$ and the state with the value $-1$, as pairs of hands.
:::

You have met these tables before. $\hat{\sigma}_z$ is the crystal at $0°$ of @sec:brk-observables, $\hat{\sigma}_x$ is the crystal at $45°$, and $\hat{\sigma}_y$ is the table of @ex:brk-spin.

## Squares and products

Multiply $\hat{\sigma}_x$ by itself. To exchange two numbers twice changes nothing, so the square is 1. The other two squares are 1 as well. This could not be different. The values are $+1$ and $-1$, and both have the square 1.

What about the product of two different ones?

::: theorem thm:spn-products (Products of the Pauli matrices) {lean="none: the box is planned together with the other boxes of this chapter"}
Each Pauli matrix has the square 1. For two different ones
$$ \hat{\sigma}_x\hat{\sigma}_y = i\,\hat{\sigma}_z , \qquad \hat{\sigma}_y\hat{\sigma}_z = i\,\hat{\sigma}_x , \qquad \hat{\sigma}_z\hat{\sigma}_x = i\,\hat{\sigma}_y , $$ {#eq:spn-products}
and in the other order the sign changes: $\hat{\sigma}_y\hat{\sigma}_x = -i\,\hat{\sigma}_z$, and so on.
:::

::: derivation der:spn-products (One product for all)
Multiply the tables:
$$ \hat{\sigma}_x\hat{\sigma}_y = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix} = i\,\hat{\sigma}_z . $$
In the other order the entries on the diagonal are $-i$ and $i$, so the sign changes.

The rest needs no tables. Multiply $\hat{\sigma}_x\hat{\sigma}_y = i\,\hat{\sigma}_z$ from the left by $\hat{\sigma}_x$. The square is 1, so $\hat{\sigma}_y = i\,\hat{\sigma}_x\hat{\sigma}_z$. Multiply by $-i$, and $\hat{\sigma}_x\hat{\sigma}_z = -i\,\hat{\sigma}_y$. If you multiply from the right by $\hat{\sigma}_y$ instead, you get $\hat{\sigma}_z\hat{\sigma}_y = -i\,\hat{\sigma}_x$.

These two are in the other order. For the order of @eq:spn-products start from $\hat{\sigma}_y\hat{\sigma}_x = -i\,\hat{\sigma}_z$. The same two steps, now with $\hat{\sigma}_y$ from the left and $\hat{\sigma}_x$ from the right, give $\hat{\sigma}_y\hat{\sigma}_z = i\,\hat{\sigma}_x$ and $\hat{\sigma}_z\hat{\sigma}_x = i\,\hat{\sigma}_y$.
:::

Subtract the two orders and you get the commutators:
$$ [\hat{\sigma}_x, \hat{\sigma}_y] = 2i\,\hat{\sigma}_z , \qquad \text{so} \qquad [\hat{S}_x, \hat{S}_y] = \frac{\hbar^2}{4} \cdot 2i\,\hat{\sigma}_z = i\hbar\,\hat{S}_z . $$ {#eq:spn-commutator}
This is the rule @eq:agm-algebra of every angular momentum. We put it in with the ladder, and it has come out again. Now add the two orders, and you get zero. This is special. No component of an ordinary angular momentum behaves like this. It holds for the spin one half and it makes the calculations short.

By the way, the three squares add up to $\hat{S}^2 = \frac{\hbar^2}{4}(1 + 1 + 1) = \frac34\hbar^2$. That is @eq:spn-length once more.

::: example ex:spn-spread (How open is the answer?)
An atom has the spin along $+z$. Find the spreads of $S_x$ and $S_y$, and compare them with the uncertainty relation.

*Means.* $\hat{\sigma}_x$ makes $(0, 1)$ of $(1, 0)$. The bracket with $(1, 0)$ is zero, so $\langle S_x\rangle = 0$. In the same way $\langle S_y\rangle = 0$.

*Spreads.* The square of $\hat{S}_x$ is the number $\hbar^2/4$. So $\Delta S_x = \hbar/2$, and the same holds for $\Delta S_y$.

*Limit.* The product of the spreads is $\hbar^2/4$. By @eq:agm-spreads it must be at least $\frac{\hbar}{2}\,|\langle S_z\rangle| = \frac{\hbar}{2} \cdot \frac{\hbar}{2} = \hbar^2/4$. The spin along $z$ is as sharp as the relation allows.
:::

## A number and an arrow

How many different questions can you ask a spin? Each question is a Hermitian table with two rows. Its diagonal has two real numbers. Beside the diagonal stand a complex number and its star. So four real numbers fix the table. Now take four real numbers $c_0$, $c_x$, $c_y$ and $c_z$, and build
$$ c_0 + c_x\hat{\sigma}_x + c_y\hat{\sigma}_y + c_z\hat{\sigma}_z = \begin{pmatrix} c_0 + c_z & c_x - ic_y \\ c_x + ic_y & c_0 - c_z \end{pmatrix} . $$ {#eq:spn-any-table}
Every Hermitian table has this form. You can read off the four numbers. So each question to a system with two states is a plain number $c_0$ and an arrow $\mathbf{c} = (c_x, c_y, c_z)$.

::: derivation der:spn-arrow-value (The two values of any table)
Leave out $c_0$ for the moment, and square the rest. The squares of the matrices are 1, so they give $c_x^2 + c_y^2 + c_z^2$. The mixed terms come in pairs, such as $c_xc_y(\hat{\sigma}_x\hat{\sigma}_y + \hat{\sigma}_y\hat{\sigma}_x)$. Each pair is zero, because the two orders have opposite signs. So the square is the number $|\mathbf{c}|^2$, and the values can only be $+|\mathbf{c}|$ and $-|\mathbf{c}|$. The diagonal entries $c_z$ and $-c_z$ add up to zero, so the table is not a plain number, and both values occur. The number $c_0$ shifts both.
:::

The two values are
$$ c_0 + |\mathbf{c}| \qquad \text{and} \qquad c_0 - |\mathbf{c}| . $$ {#eq:spn-values}
You never have to solve a quadratic equation again for a table with two rows.

::: example ex:spn-table (Read a table)
A table has the rows $(5, 1 - 2i)$ and $(1 + 2i, 1)$. Find its values.

*Number and arrow.* The number is half of the sum of the diagonal, $c_0 = 3$. Half of the difference is $c_z = 2$. The entry at the lower left is $1 + 2i$, so $c_x = 1$ and $c_y = 2$.

*Values.* The arrow has the length $\sqrt{1 + 4 + 4} = 3$. So the values are 6 and 0.

*Check.* By @eq:brk-det the product of the two values must be $5 \times 1 - |1 + 2i|^2 = 5 - 5 = 0$. Good.
:::

This holds for every system with two states, and not only for spins. The ammonia molecule in an electric field (@eq:brk-ammonia, with the energies of the dipole on the diagonal) has $c_0 = E_0$ and the arrow $(-\Delta/2,\; 0,\; d\mathcal{E})$. By @eq:spn-values its levels are $E_0 \pm \sqrt{(\Delta/2)^2 + (d\mathcal{E})^2}$. That is @eq:brk-ammonia-field without any work. Two electron levels in a crystal, two paths through an apparatus, two kinds of neutrino: each of them is a spin one half in disguise, with an arrow in a space of its own.

::: figure fig:spn-arrow {fig=q2-09-arrow width=1}
Ammonia in an electric field as an arrow. (a) The arrow $\mathbf{c}$ for four strengths of the field. The part from tunnelling stays the same, and the part from the field grows. (b) The two levels lie as far above and below $E_0$ as the arrow is long.
:::

::: check chk:spn-pauli
1. What does $\hat{\sigma}_x$ do to the state $\lvert{+z}\rangle$? What does $\hat{\sigma}_y$ do to it? Are these new states different?
2. Calculate $\hat{\sigma}_x\hat{\sigma}_y\hat{\sigma}_z$ without tables.
3. A quantity has the table $4 + 3\hat{\sigma}_x$. What can a measurement show? In which state is the larger value sure?
:::

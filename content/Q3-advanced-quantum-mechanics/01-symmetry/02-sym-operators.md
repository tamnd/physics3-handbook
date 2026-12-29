---
title: Two kinds of operators
---

A change of states gives a new state for each old one. We want to calculate with it, so we need an operator for it. The first test of the last section says that all probabilities stay as they are. This section shows two kinds of operators that do this. You know the first kind well. The second kind is a stranger, and later it will run the film backwards.

## The two marks of a unitary table

A turn, a shift and a step in time are done by unitary operators. They keep not only the size of each bracket but the bracket itself (@eq:brk-unitary):
$$ \langle\phi'\vert\psi'\rangle = \langle\phi\vert\psi\rangle . $$ {#eq:sym-unitary}
You can see from a table of numbers whether it is unitary. Look at its columns. Column $k$ is the list that comes out when the basis state $k$ goes in. The basis states have the length 1 and exclude each other, and this must still be true for what comes out. So a unitary table has two marks:

- *Lengths.* In each column the squares of the sizes add up to 1.
- *Right angles.* Take two different columns, put a star on the numbers of the first one, and multiply number by number. The products add up to zero.

These marks are also enough. Every list is a sum of basis states, $\lvert\psi\rangle = \sum_k\psi_k\lvert k\rangle$, and the operator is linear. So the bracket of the changed lists is a double sum over brackets of columns. By the two marks only the terms with equal columns are left, and they give $\sum_k\phi_k^*\psi_k$. This is the old bracket.

@fig:sym-table shows a unitary table of complex numbers, drawn as hands. The hands of two columns multiply to three hands that point in three directions. Put tip to tail, they close a triangle, so their sum is zero. You will meet this table again in Section 4.

::: figure fig:sym-table {fig=q3-01-table width=1}
A unitary table. (a) Each circle holds one number, drawn as a hand. All nine numbers have the size $1/\sqrt3 = 0.577$. (b) The products of the second and the third column, with a star on the second one. The three hands close a triangle, and their sum is zero.
:::

::: example ex:sym-unitary (Is this matrix unitary?)
Two devices act on a spin one half. The tables that are said to belong to them are
$$ \hat{A} = \begin{pmatrix} 0.6 & 0.8 \\ 0.8 & 0.6 \end{pmatrix} , \qquad \hat{B} = \begin{pmatrix} 0.6 & 0.8i \\ 0.8i & 0.6 \end{pmatrix} . $$
Can both be right?

*Lengths.* In each of the four columns the squares are 0.36 and 0.64, and they add up to 1. All four pass.

*Right angles for $\hat{A}$.* The products are $0.6 \times 0.8$ and $0.8 \times 0.6$, and the sum is 0.96. It should be zero. So $\hat{A}$ is not unitary. It would make two states out of $\lvert{+z}\rangle$ and $\lvert{-z}\rangle$ that you can hardly tell apart. The probability to take one for the other would be $0.96^2 = 0.92$, where it was 0 before.

*Right angles for $\hat{B}$.* The first column is $(0.6, 0.8i)$. With stars it is $(0.6, -0.8i)$. The products with the second column are $0.6 \times 0.8i$ and $-0.8i \times 0.6$, and the sum is zero. $\hat{B}$ is unitary.

*Read it.* Compare $\hat{B}$ with @eq:spn-turn. It is a turn around the axis $x$ with $\cos\frac{\alpha}{2} = 0.6$ and $-\sin\frac{\alpha}{2} = 0.8$, so $\alpha = -106.3°$. The first table has the same sizes as the second one. What saves the second one is the $i$.
:::

Two unitary operators in a row are unitary again, since each of them keeps all brackets. And each unitary operator can be undone, by its $\hat{U}^\dagger$.

## The star

Here is another change. Write a state as a list in some basis, and put a star on every number. We call this operator $\hat{K}$, and it is called *complex conjugation*:
$$ \hat{K}\,(\psi_1, \psi_2, \ldots) = (\psi_1^*, \psi_2^*, \ldots) . $$ {#eq:sym-star}
Now look at a bracket. In $\sum_k\phi_k^*\psi_k$ each number gets its star, so the bracket gets its star:
$$ \langle\phi'\vert\psi'\rangle = \langle\phi\vert\psi\rangle^* . $$ {#eq:sym-antiunitary}
A number and its star have the same size. So every probability stays, and $\hat{K}$ passes the first test.

But it is no table of numbers. Suppose there were a table for it. The lists $(1, 0)$ and $(0, 1)$ are real, and $\hat{K}$ leaves them unchanged. So the table would have the columns $(1, 0)$ and $(0, 1)$, and it would leave *every* list unchanged. But $\hat{K}$ makes $(1, -i)$ of $(1, i)$. The rule that breaks here is the rule for a factor. A linear operator lets a number pass, and $\hat{K}$ puts a star on it:
$$ \hat{K}\,(c\,\lvert\psi\rangle) = c^*\,\hat{K}\,\lvert\psi\rangle . $$ {#eq:sym-antilinear}
For sums nothing changes. An operator with this rule for factors is called *antilinear*.

::: example ex:sym-wave (The star on a running wave)
An electron runs to the right. Its wave function is $\psi(x) = g(x)\,e^{ikx}$, where $g$ is a wide real bell around $x = 0$ and $k = \qty{50}{nm^{-1}}$. What does $\hat{K}$ make of it?

*Before.* The momentum is about $p = \hbar k$. The velocity is $\hbar k/m_\mathrm{e} = \qty{5.8e6}{m/s}$, and the energy is $\hbar^2k^2/2m_\mathrm{e} = \qty{95}{eV}$.

*After.* The function $\psi^*(x) = g(x)\,e^{-ikx}$ has the momentum $-\hbar k$. The density is $g^2$ in both cases. So the electron is at the same place, with the same energy and the same speed, and it runs to the left.

*Read it.* On a list of values $\psi(x)$ the star leaves the place the same and turns the motion round, @fig:sym-conjugate. This is what a film shows when it runs backwards. A real wave function, such as the ground state of a box, does not change at all. It has no motion that could turn round.
:::

::: figure fig:sym-conjugate {fig=q3-01-conjugate width=1}
A wave and its star. Each hand shows the number $\psi(x)$ at one place. (a) In $e^{ikx}$ the hands turn to the left from place to place, and the wave runs to the right. (b) With a star on each number the hands turn to the right, and the wave runs to the left. The horizontal parts of the hands, which are the real parts, are the same in both rows.
:::

There is a trap here. $\hat{K}$ puts stars on the numbers of a list, and the list depends on the basis. For a spin in the basis $\lvert{\pm z}\rangle$ the state $\lvert{+y}\rangle$ is the list $(1, i)/\sqrt2$, and the star makes $\lvert{-y}\rangle$ of it. Take the basis $\lvert{\pm y}\rangle$ instead. There the same state is the list $(1, 0)$, and the star does nothing. So whoever writes $\hat{K}$ must say in which basis. In this book it is the basis $\lvert{\pm z}\rangle$ for spins and the places $x$ for wave functions, unless the text says something else.

## Antiunitary operators

An operator is called *antiunitary* if it is antilinear and puts a star on every bracket, as in @eq:sym-antiunitary. Complex conjugation is the simplest one. How many others are there? You can write down all of them at once.

::: derivation der:sym-star-table (A star and then a table)
Let $\hat{A}$ be any antiunitary operator. Look at the operator $\hat{U} = \hat{A}\hat{K}$, which first puts stars on the list and then lets $\hat{A}$ act.

*Factors.* A factor $c$ becomes $c^*$ in $\hat{K}$, and it becomes $c$ again in $\hat{A}$. So $\hat{U}$ is linear, and it has a table.

*Brackets.* A bracket gets two stars, and two stars are none. So $\hat{U}$ keeps every bracket, and it is unitary.

*Back to $\hat{A}$.* $\hat{K}$ twice does nothing, $\hat{K}\hat{K} = 1$. So $\hat{U}\hat{K} = \hat{A}\hat{K}\hat{K} = \hat{A}$.
:::

So every antiunitary operator has the form
$$ \hat{A} = \hat{U}\hat{K} . $$ {#eq:sym-star-table}
Put a star on the list, and then multiply it by a unitary table. Nothing else is possible.

The proof also shows how the two kinds combine. They behave like the signs $+$ and $-$. Two unitary operators in a row are unitary. A unitary and an antiunitary one are antiunitary together. Two antiunitary operators in a row are *unitary*, because the two stars cancel.

This has a consequence for the laboratory. Whatever a device does to a state, it does it in the course of time, and the Schrödinger equation is linear in the state. So a device acts with a unitary operator, as long as it leaves no trace of the state elsewhere. No device can put a star on an unknown state. An antiunitary operator can still belong to a symmetry. It compares two states that you prepare in two different ways. One electron may run to the right, for example, and the other one to the left.

One warning about writing. A bra and a ket stand on equal footing around a linear operator, but not around $\hat{K}$. So let an antiunitary operator act on a ket only, to its right, and take the bracket then.

::: check chk:sym-operators
1. Is the table with the rows $(1, 1)/\sqrt2$ and $(i, -i)/\sqrt2$ unitary?
2. A spin has the list $(0.6, 0.8i)$ in the basis $\lvert{\pm z}\rangle$. Along which direction does it point before $\hat{K}$ acts, and along which one afterwards?
3. $\hat{A}$ and $\hat{B}$ are antiunitary, and $\hat{U}$ is unitary. Of which kind are $\hat{A}\hat{U}$, $\hat{A}\hat{U}\hat{B}$ and $\hat{A}\hat{A}\hat{A}$?
:::

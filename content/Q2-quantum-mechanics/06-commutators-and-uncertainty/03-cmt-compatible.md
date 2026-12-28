---
title: Quantities that can be sharp together
---

An electron in empty space can have a sharp momentum. Its energy is then $p^2/2m$, and it is sharp too. Put the electron into a box, and in its lowest state only the energy is sharp. Its momentum points to the right or to the left, half and half. So energy and momentum can be sharp together in one place, and in another place they cannot. Can we know this in advance, without looking at every state? The commutator tells us.

## One basis for two quantities

A quantity has a sure value in its eigenvectors, and only there. For two quantities to be sharp together, a state must be an eigenvector of both operators. In the best case there are enough of these states for a whole basis. Then the two quantities are called **compatible observables**.

In such a basis both tables have entries on the diagonal only. Two tables of this kind commute, because the product multiplies entry with entry, in either order. So the commutator of compatible observables is zero. The other direction is the useful one, and it is true as well.

::: theorem thm:cmt-common (A common basis) {lean="none: Mathlib has the theorem for commuting diagonalizable operators; the box for this handbook is not written yet"}
Two observables with the operators $\hat{A}$ and $\hat{B}$ have a common basis of eigenvectors if and only if
$$ [\hat{A}, \hat{B}] = 0 . $$ {#eq:cmt-compatible}
:::

::: derivation der:cmt-common (From a zero to a common basis)
Take an eigenvector of the first quantity, $\hat{A}\,\lvert a\rangle = a\,\lvert a\rangle$. Let $\hat{B}$ act on it, and ask what $\hat{A}$ does to the result. The operators commute, so
$$ \hat{A}\,\bigl(\hat{B}\,\lvert a\rangle\bigr) = \hat{B}\,\hat{A}\,\lvert a\rangle = a\,\bigl(\hat{B}\,\lvert a\rangle\bigr) . $$
$\hat{B}\,\lvert a\rangle$ belongs to the value $a$ again. $\hat{B}$ never leads out of the states with one value of $A$.

*One state for this value.* If only one state belongs to $a$, then $\hat{B}\,\lvert a\rangle$ must be a multiple of it, $b\,\lvert a\rangle$. So $\lvert a\rangle$ is an eigenvector of $\hat{B}$ too, and nothing is left to do.

*Several states for this value.* If two or more states belong to $a$, their sums belong to it as well. Together they fill a plane or a larger space. $\hat{B}$ turns this space into itself. So inside it $\hat{B}$ is a smaller Hermitian table. Such a table has a basis of eigenvectors. They are eigenvectors of $\hat{B}$, and as members of the space they all have the value $a$. Do this for each value of $A$, and you have the common basis.
:::

The proof is written for tables with an end. For quantities like $\hat{p}$ the word "basis" needs the care of @sec:brk-continuous, but the result stays the same.

Now the electron. In empty space $\hat{H} = \hat{p}^2/2m$ commutes with $\hat{p}$. The plane waves are the common basis. In a box or on a spring, $[\hat{H}, \hat{p}] = i\hbar\,U'(\hat{x})$ is not zero, and there is no common basis. A force forbids it.

::: example ex:cmt-three-wells (Three wells in a row)
An electron can sit in one of three equal wells that stand in a row. It tunnels between neighbours. In a suitable unit, and measured from the energy of one well, the table of the energy is
$$ \hat{H} = \begin{pmatrix} 0 & -1 & 0 \\ -1 & 0 & -1 \\ 0 & -1 & 0 \end{pmatrix} , \qquad \hat{M} = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix} . $$
$\hat{M}$ is the mirror, which exchanges the first and the last well. Find the common states.

*Commutator.* $\hat{M}$ from the left exchanges the outer rows of $\hat{H}$, and $\hat{M}$ from the right exchanges its outer columns. Both give the rows $(0, -1, 0)$, $(-1, 0, -1)$ and $(0, -1, 0)$. So $[\hat{H}, \hat{M}] = 0$, and there is a common basis.

*States.* The mirror has the value $+1$ for the lists $(u, v, u)$ and $-1$ for $(u, 0, -u)$. The second kind is one single state, $(1, 0, -1)/\sqrt2$. $\hat{H}$ makes three zeros of it, so its energy is 0. For the first kind $\hat{H}$ gives $(-v, -2u, -v)$. This must be $E\,(u, v, u)$. So $-v = Eu$ and $-2u = Ev$, which means $E^2 = 2$. The states are $(1, \sqrt2, 1)/2$ with $E = -\sqrt2$ and $(1, -\sqrt2, 1)/2$ with $E = +\sqrt2$.

@fig:cmt-three-wells shows the three states. We did not need a cubic equation. The mirror has sorted the states before we started.
:::

::: figure fig:cmt-three-wells {fig=q2-06-three-wells width=1}
The common states of the energy and the mirror for three wells in a row. The bars are the amplitudes for the three wells. The energy is in units of the size of the numbers beside the diagonal, and $M$ is the value of the mirror.
:::

Look back at @der:sst-parity. The states of a well with a mirror in its middle are even or odd. That was this theorem, for the energy and the mirror. A level with one state only must have a value of the mirror.

## Names for states

In the last example the energy was enough to tell the states apart. Often it is not. Put four equal wells into the corners of a square, with tunnelling along the four sides. Here are two mirrors: $\hat{M}_1$ exchanges left and right, and $\hat{M}_2$ exchanges above and below. They commute with the energy and with each other. @fig:cmt-labels shows the four common states.

::: figure fig:cmt-labels {fig=q2-06-labels width=0.9}
An electron in four wells at the corners of a square. Each small square is a well, a plus or a minus is the sign of its amplitude, and all four amplitudes have the size $\frac12$. The columns are the values of the mirror $M_1$, left against right. The rows are the values of $M_2$, above against below. $E$ is the energy, with the unit of @fig:cmt-three-wells.
:::

Suppose you measure the energy and find 0. Which state is it? You cannot say, because two states have this energy. Any sum of the two has it too. Now measure $M_1$ as well. If you find $+1$, the state is the one at the lower left, and nothing is open any more. The pair of values "energy 0, first mirror $+1$" belongs to one state only. So it can be the name of this state:
$$ \lvert E, M_1\rangle = \lvert 0, +1\rangle . $$ {#eq:cmt-label}

The two mirrors without the energy would do as well. Each cell of @fig:cmt-labels has its own pair. But one mirror is not enough, since two states share each of its values.

A list of compatible quantities is complete if each list of values belongs to one state only. Then the values are the name of the state, and there is nothing more to know. Any further quantity that commutes with all of them is a function of them. How many you need depends on the system. For the eight corners of a cube the energy and one mirror leave some states open, and a third quantity tells them apart (@exr:cmt-cube). For the electron in an atom of hydrogen you will need four: the energy, two numbers for the angular momentum, and one for the spin. This is where the quantum numbers of chemistry come from.

## Compatible in the laboratory

What does a zero commutator mean for measurements? Measure $A$ and find $a$. Then measure $B$. Then measure $A$ again. If the two are compatible, you find the same $a$, for sure. The second measurement asks a question inside the space of $a$, and the state stays in this space. In @fig:cmt-labels, measure the energy, then a mirror, then the energy. The last result repeats the first.

If the two do not commute, the measurement in the middle can spoil the first value. This was the row of crystals in @fig:brk-tree. The crystal at $45°$ made the sure result of the first crystal a matter of chance again.

The places along two directions are compatible, $[\hat{x}, \hat{y}] = 0$. So a particle can be at a point. The place in one direction and the momentum in the other are compatible too, $[\hat{y}, \hat{p}_x] = 0$. The derivative along $x$ does not care about a factor $y$. This has a consequence that you can see with a laser pointer. Let light pass a slit that is narrow from left to right and long from top to bottom, @fig:cmt-cross. The slit makes $x$ sharp and $y$ less so. The spot on the wall grows from left to right, and hardly from top to bottom. A tall slit makes a wide, flat spot.

::: figure fig:cmt-cross {fig=q2-06-cross width=1}
Each direction has its own relation. (a) A slit four times as tall as it is wide. (b) The light far behind it, calculated and drawn as dark on white. The spot in the middle is four times as wide as it is tall. The weak spots beside it are made stronger than they are.
:::

## What if the commutator is not zero?

Then there is no common basis. This does not yet mean that there is no common state at all. Suppose that a state $\lvert\psi\rangle$ is sharp in both quantities, with the values $a$ and $b$. Then $\hat{A}\hat{B}\,\lvert\psi\rangle = ab\,\lvert\psi\rangle$, and the other order gives the same. So
$$ [\hat{A}, \hat{B}]\,\lvert\psi\rangle = 0 . $$ {#eq:cmt-one-state}
The commutator must turn this state into zero. That is the test for a single state.

For the place and the momentum the test always fails. $i\hbar\,\lvert\psi\rangle$ is not zero for any state. No state at all has a sharp place and a sharp momentum. For other pairs there can be a few.

::: example ex:cmt-common-vector (One common state, and no more)
Two observables of a system with three basis states have the tables
$$ \hat{A} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 2 \end{pmatrix} , \qquad \hat{B} = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 5 \end{pmatrix} . $$
In which states are both sharp?

The upper left corner holds the two crystals of @ex:cmt-crystals. So the commutator has the rows $(0, 2, 0)$, $(-2, 0, 0)$ and $(0, 0, 0)$. It is not zero, and there is no common basis.

Let it act on the list $(u, v, w)$. The result is $(2v, -2u, 0)$, and it is zero only for $u = v = 0$. So one state is left, $(0, 0, 1)$. In it $A$ is 2 for sure, and $B$ is 5 for sure.
:::

You will meet such a state again. In an atom two components of the angular momentum do not commute, but in some states both are zero for sure.

::: check chk:cmt-compatible
1. Which of these can be sharp together for a particle in space: $x$ and $p_y$; $p_x$ and $p_y$; $x$ and $p_x^2$?
2. In @fig:cmt-labels you measure $M_2$ and find $-1$. Which energies are possible in the next measurement? What do you need to know to be sure of the energy?
3. $\hat{A}$ commutes with $\hat{B}$, and $\hat{B}$ commutes with $\hat{C}$. Must $\hat{A}$ commute with $\hat{C}$? Look for an example among $\hat{x}$, $\hat{y}$ and $\hat{p}_x$.
:::

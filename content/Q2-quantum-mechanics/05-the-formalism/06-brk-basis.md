---
title: A change of basis
---

A map can have north at the top or your own street. The town is the same, but one of the maps is much easier to read. It is like this with states and operators too. A good basis can turn a hard problem into two easy ones. This section shows how a table looks in another basis, and then uses it on a molecule.

## An operator is a sum of projections

In @der:brk-mean the operator $\hat{A}$ took a state apart, multiplied each part by its value, and added the parts again. This works for every state. So we can write down the recipe without the state:
$$ \hat{A} = \sum_n a_n\,\lvert a_n\rangle\langle a_n\rvert . $$ {#eq:brk-spectral}
A Hermitian operator is a sum of projections, each with its value as a factor. If all values are 1, every state comes out as it went in:
$$ \sum_n \lvert a_n\rangle\langle a_n\rvert = 1 . $$ {#eq:brk-closure}
The 1 stands for the operator that changes nothing.

What is the table of a projection? The entry in row $j$ and column $k$ is component $j$ of the ket times the star of component $k$. For the state $(0.894, 0.447)$ of @ex:brk-eigen the four products are 0.8, 0.4, 0.4 and 0.2. @fig:brk-sum builds the whole instrument from its two states in this way.

::: figure fig:brk-sum {fig=q2-05-sum width=1}
The table of @ex:brk-eigen as a sum of two projections. The first belongs to the value $+1$ and the second to $-1$, so the second one is taken away. Accent fields are positive, grey ones negative, and a stronger tone means a larger number.
:::

@eq:brk-closure is a tool that you will use again and again. You may put this 1 into any bracket:
$$ \langle\phi\vert\psi\rangle = \sum_n \langle\phi\vert a_n\rangle\,\langle a_n\vert\psi\rangle . $$ {#eq:brk-ways}
In words: to go from $\lvert\psi\rangle$ to $\lvert\phi\rangle$, add up the amplitudes of all ways through the states in between. A film leaves only one of these ways open, as in @eq:brk-chain. Now put a crystal between the crossed films instead, and join its two beams again with a second crystal the other way round. If nothing marks the way, the two amplitudes $\sin\theta\cos\theta$ and $-\sin\theta\cos\theta$ add up to zero, and it stays dark. Block one of the two beams, and light comes through. The third film does exactly this.

## Functions of an operator

If a quantity has the values $a_n$, its square has the values $a_n^2$, with the same states and the same chances. The same holds for its root or any other function. So for a function $f$ we define
$$ f(\hat{A}) = \sum_n f(a_n)\,\lvert a_n\rangle\langle a_n\rvert . $$ {#eq:brk-function}
For the square this agrees with the product of the table with itself. Try it with the rows $(0.6, 0.8)$ and $(0.8, -0.6)$. Its values are $+1$ and $-1$, so the square must be the 1. And indeed $0.6^2 + 0.8^2 = 1$ on the diagonal and $0.6 \times 0.8 - 0.8 \times 0.6 = 0$ beside it.

::: example ex:brk-root (The root of a table)
Find the root of the table with the rows $(3, 1)$ and $(1, 3)$.

The eigenvalues are 4 and 2, with the states $(1, 1)/\sqrt2$ and $(1, -1)/\sqrt2$ (@chk:brk-observables). The two projections have the entries $\frac12$ everywhere, and $\frac12$ and $-\frac12$. So the entries of the root are
$$ \tfrac12(\sqrt4 + \sqrt2) = 1.707 \;\text{ on the diagonal}, \qquad \tfrac12(\sqrt4 - \sqrt2) = 0.293 \;\text{ beside it}. $$
Test it: $1.707^2 + 0.293^2 = 3.00$ and $2 \times 1.707 \times 0.293 = 1.00$. The root of a table is not the table of the roots.
:::

## The table of a turn

You know the components $\langle a_n\vert\psi\rangle$ in one basis and want them in another basis $\lvert b_m\rangle$. Put the 1 of the old basis into the bracket:
$$ \langle b_m\vert\psi\rangle = \sum_n U_{mn}\,\langle a_n\vert\psi\rangle , \qquad U_{mn} = \langle b_m\vert a_n\rangle . $$ {#eq:brk-change}
So a change of basis is a matrix, and its entries are the brackets of the new states with the old ones. For the turned films this is @eq:brk-turn, with the rows $(\cos\beta, \sin\beta)$ and $(-\sin\beta, \cos\beta)$. For the circular states the rows are the two bras $(1, -i)/\sqrt2$ and $(1, i)/\sqrt2$.

All observers must find the same brackets. This puts a condition on the table. Write $\hat{U}^\dagger$ for the table that you get by mirroring $\hat{U}$ at its diagonal and putting a star at each entry. We met this sign at the ladder operators. If $\hat{U}$ acts on a ket, $\hat{U}^\dagger$ acts on its bra. So the bracket of the new lists is $\langle\phi\rvert\,\hat{U}^\dagger\hat{U}\,\lvert\psi\rangle$, and it is the old one for all states if
$$ \hat{U}^\dagger\hat{U} = 1 . $$ {#eq:brk-unitary}
Such a matrix is called *unitary*. It turns the space of states and leaves all lengths and angles as they are. A Hermitian matrix equals its own $\hat{A}^\dagger$. A unitary one is undone by its $\hat{U}^\dagger$.

An operator gets a new table as well. Go back to the old basis, let the operator act, and return to the new one:
$$ \hat{A}' = \hat{U}\,\hat{A}\,\hat{U}^\dagger . $$ {#eq:brk-new-table}
The entries change, but the eigenvalues do not. They are what the meter shows. The best basis for a quantity is the one of its own eigenvectors. There its table has the values on the diagonal and zeros everywhere else.

## Ammonia in two bases

The ammonia molecule of @sec:sst-double-well is a good place to use this. For its lowest pair of levels two states are enough. In $\lvert\mathrm{a}\rangle$ the nitrogen atom is above the plane of the hydrogen atoms, and in $\lvert\mathrm{b}\rangle$ it is below. Both have the same energy $E_0$. Tunnelling leads from one to the other, so the table of the energy has entries beside the diagonal:
$$ \hat{H} = \begin{pmatrix} E_0 & -\Delta/2 \\ -\Delta/2 & E_0 \end{pmatrix} . $$ {#eq:brk-ammonia}
You know its eigenvectors. They are $\lvert\mathrm{e}\rangle = (1, 1)/\sqrt2$ with the energy $E_0 - \Delta/2$, and $\lvert\mathrm{o}\rangle = (1, -1)/\sqrt2$ with $E_0 + \Delta/2$. These are the even and the odd state of Chapter 2. The distance of the levels is $\Delta = \qty{98.7}{\micro eV}$, so the number beside the diagonal is $\qty{49.4}{\micro eV}$. In the basis of the energy, $\hat{H}$ has only its two levels on the diagonal.

Now ask on which side the nitrogen atom is, with $+1$ for above and $-1$ for below. In the basis of the places the table of this quantity has 1 and $-1$ on the diagonal. In the basis of the energy it has the rows $(0, 1)$ and $(1, 0)$. So each basis makes one of the two questions easy. No basis makes both easy at the same time.

An electric field $\mathcal{E}$ makes the two questions compete. The nitrogen end of the molecule is a little negative, so the molecule is a dipole with $d = \qty{4.92e-30}{C.m}$ [@shimizu1970]. We hold its axis along the field. Then the two places get the energies $E_0 + d\mathcal{E}$ and $E_0 - d\mathcal{E}$ on the diagonal. The determinant condition @eq:brk-det gives the levels
$$ E = E_0 \pm \sqrt{(\Delta/2)^2 + (d\mathcal{E})^2} . $$ {#eq:brk-ammonia-field}

::: figure fig:brk-ammonia {fig=q2-05-ammonia width=1}
Ammonia in an electric field along its axis. (a) The two levels, measured from $E_0$. The dashed lines are the energies of the two places without tunnelling. (b) The probability to find the nitrogen atom on its favourable side, in the lower state. The molecule goes from the basis of the energy to the basis of the places.
:::

@fig:brk-ammonia shows what follows. Without a field both states sit half above and half below. In a weak field the levels hardly move. At $\qty{1.6}{MV/m}$ the two terms under the root are equal. In a much stronger field the nitrogen atom of the lower state sits on one side. The levels then follow the straight lines of a fixed dipole. A real molecule also turns in space, which makes the effect of a field smaller.

The upper level rises with the field, and the lower one falls. Take a field that is weak on an axis and grows outwards. It pushes molecules in the upper state towards the axis and pulls the others away. In 1954 James Gordon, Herbert Zeiger and Charles Townes sorted a beam of ammonia like this. The sorted molecules made a steady radio wave of their own, in the first maser [@gordon1954].

::: check chk:brk-basis
1. Write down the projection on the state $\lvert\mathrm{C}_+\rangle$ as a table. Check that it is Hermitian and that its square is itself.
2. A quantity has the values 0 and 2, and its operator is $\hat{A}$. What is $\hat{A}^3$ in terms of $\hat{A}$?
3. By how much does a field of $\qty{0.30}{MV/m}$ lift the upper level of ammonia? Compare with $\Delta$.
:::

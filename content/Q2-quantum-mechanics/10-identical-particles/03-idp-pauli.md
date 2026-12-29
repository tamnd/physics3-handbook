---
title: No two in one state
---

What happens if you try to put two electrons into the same state? Nothing pushes them back, and nothing explodes. The mathematics of the last section has a simple answer: there is no such state.

## The principle

Take the antisymmetric state @eq:idp-pair and let the second state become equal to the first one, $b = a$:
$$ \psi_-(x_1, x_2) = \frac{a(x_1)\,a(x_2) - a(x_1)\,a(x_2)}{\sqrt2} = 0 . $$ {#eq:idp-zero}
The function is zero everywhere. This is not a state with a small probability. A wave function that is zero everywhere describes nothing at all.

::: law law:idp-pauli (The Pauli exclusion principle) {evidence=xp:idp-copper lean="none: the case of two particles is a target of the Lean list of Q2, not written yet"}
Two identical fermions are never in the same state.
:::

This is the **Pauli exclusion principle**. Wolfgang Pauli stated it in 1925, before there was a wave function to derive it from [@pauli1925]. He had studied tables of spectral lines and saw that some levels which should exist were always missing. One rule explained all the gaps: no two electrons of an atom agree in everything.

Mind the word *state*. The state of an electron contains its spin. Two electrons can share one function of the place, such as $\psi_1$ in a box or 1s in an atom. One of them must have the spin up and the other one the spin down. Then their states are different. A third electron finds no place there, because a spin one half has only two independent states. So each function of the place has room for two electrons.

And mind the word *same*. The state 1s around a nucleus here and the state 1s around a nucleus there are two different states. They look alike, but they are at different places. One gram of table salt has $4 \times 10^{22}$ electrons in 1s, two at each nucleus, and the principle is content.

There is a second way to read the minus sign. Put both electrons at the same place $x$, with the same spin. Then @eq:idp-sign says $\psi(x, x) = -\psi(x, x)$, so $\psi(x, x) = 0$. Two electrons with the same spin are never found at the same place, whatever their state is. It is the white line in @fig:idp-densities (c).

## Asking the copper

How well is this known? The best test asks for a thing that must not happen. An atom of copper has two electrons in 1s. Suppose that an electron from outside could sometimes ignore the rule. It would fall into the full 1s level, and an X-ray would come out, @fig:idp-copper.

::: experiment xp:idp-copper (Looking for the third electron)
Copper sends out X-rays of $\qty{8.04}{keV}$ when an electron from 2p falls into a hole in 1s. If two electrons already sit there, the third one feels less of the nucleus, and its X-ray would have only $\qty{7.73}{keV}$. The two lines can be told apart easily.

The electrons that are in the copper from the start prove nothing. If they were able to fall, they would have done it long ago. So Erik Ramberg and George Snow sent new electrons through the metal, with a strong current [@ramberg1990]. In 2005 a group in the Italian laboratory of Frascati repeated the test with a better detector [@bartalucci2006]. For ten days $\qty{40}{A}$ ran through a cylinder of thin copper foil, and for ten more days the current was off. With the current there should be more counts at $\qty{7.73}{keV}$. There were none that chance could not explain. If electrons break the rule at all, they do so in fewer than one of $10^{27}$ cases.
:::

::: figure fig:idp-copper {fig=q2-10-copper width=1}
The test with copper. (a) The normal X-ray needs a hole in 1s. (b) A new electron from the current would fall into a full 1s level. This X-ray has never been seen. The distances of the levels are not to scale.
:::

This is also the best proof that electrons are identical. If a new electron differed from the old ones in any way, however small, the sign would not apply to the pair. The rule would not protect the 1s level, and all matter would shine in X-rays until every electron had fallen down.

## Three electrons in a table

For three fermions the function must change its sign when *any* two of them are swapped. How do you build such a function from three states $a$, $b$ and $c$? You need all orders of the three, six products in all, and each with the right sign. There is a table that does it by itself. It is a determinant:
$$ \psi(x_1, x_2, x_3) = \frac{1}{\sqrt6}\begin{vmatrix} a(x_1) & a(x_2) & a(x_3) \\ b(x_1) & b(x_2) & b(x_3) \\ c(x_1) & c(x_2) & c(x_3) \end{vmatrix} . $$ {#eq:idp-determinant}
Each row belongs to a state, and each column belongs to a particle. This is a **Slater determinant**, named after John Slater. Two rules about determinants do all the work:

- Swap two columns, and the determinant changes its sign. This is the swap of two particles.
- If two rows are equal, the determinant is zero. This is the Pauli principle.

::: figure fig:idp-determinant {fig=q2-10-determinant width=1}
The six terms of the determinant for three electrons. In each square a dot says which particle (column) is in which state (row). Each row and each column has one dot. The sign is plus if you can reach the order with an even number of swaps, and minus if you need an odd number.
:::

For $N$ electrons the table has $N$ rows and $N$ columns, and the number under the root is $N! = 1 \times 2 \times \dots \times N$. This is also the number of terms. The ten electrons of neon need $10! = 3\,628\,800$ terms. Nobody writes them down. You need to know only which rows are in the table, that is, which states are filled.

## Five electrons in a box

::: example ex:idp-five (The energy of five)
A box of the length $\qty{1.00}{nm}$ contains five electrons. Leave out their repulsion. (a) What is the lowest energy? (b) What would it be for five bosons with the same mass?

*Plan.* The levels are $E_n = n^2E_1$, with $E_1 = h^2/8m_\mathrm{e}L^2 = \qty{0.376}{eV}$ (@eq:sst-box). Fill them from the bottom. Each level takes two electrons, one for each direction of the spin.

*(a)* Two electrons go to the level 1, two to the level 2, and the fifth one has to take the level 3, @fig:idp-five. The sum is $2 \times 1 + 2 \times 4 + 9 = 19$ units of $E_1$, or $\qty{7.14}{eV}$.

*(b)* Bosons may all sit in the lowest state. The sum is $5E_1 = \qty{1.88}{eV}$.

*Read it.* The five electrons need almost four times as much energy, and no force between them is in the calculation. The mean energy of an electron is $3.8\,E_1$. Add a sixth electron, and it still fits on the level 3. The seventh one has to pay for the level 4.
:::

::: figure fig:idp-five {fig=q2-10-five width=0.9}
Five particles in a box, in the state with the lowest energy. (a) Electrons. The arrows show the two directions of the spin. (b) Bosons with the spin 0.
:::

You see here why matter takes up space. Each new electron must go to a higher level or find new room. If you press the box together, all levels go up like $1/L^2$, and the filled box resists.

## Back to neon

Now you can say what is wrong with an atom that has all its electrons in 1s. The black line in @fig:idp-no-rule is calculated for such atoms. It takes the repulsion into account, in the way of an exercise at the end of the chapter (@exr:idp-all-in-one). For helium the rule makes no difference, and the calculated $\qty{23}{eV}$ are close to the measured $\qty{24.6}{eV}$. At lithium the two part. Its third electron should be bound with $\qty{34}{eV}$, and in fact it takes $\qty{5.4}{eV}$ to remove it. At sodium the ratio has grown to 31.

::: figure fig:idp-no-rule {fig=q2-10-no-rule width=0.9}
The energy that removes one electron. The dots are measured [@kramida2026]. The line is calculated for atoms in which all electrons may sit in 1s.
:::

In neon the ten electrons fill the lowest states: two in 1s, two in 2s and six in 2p. The eleventh electron of sodium finds all of them taken. It must go to 3s, far outside, and there it is easy to remove. Two questions are left open. Why do 2s and 2p together make a complete shell? And why is this electron bound with $\qty{5.1}{eV}$, and not with the $\qty{1.5}{eV}$ of the level 3 in hydrogen? @sec:idp-screening and @sec:idp-periodic-table answer them.

::: check chk:idp-pauli
1. Can two electrons in one atom agree in $n$, $l$ and $m_l$? Can three?
2. Three electrons are in a box, and all three have the spin up. Which levels do they fill, and what is the energy in units of $E_1$?
3. Two neutrons and two protons sit in the lowest state of a nucleus. Does this break the principle?
:::

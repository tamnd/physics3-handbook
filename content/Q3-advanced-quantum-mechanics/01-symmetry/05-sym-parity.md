---
title: Parity
---

A mirror on the wall exchanges front and back. There is a change that treats all three directions in the same way: it takes each point $\mathbf{r}$ to $-\mathbf{r}$, straight through the origin to the other side. All of space is turned inside out like a glove. This inversion is a mirror and a half turn in one. (Reflect $z$ first, and then turn by $180°$ around $z$.) Most systems allow the turn anyway. So asking about the inversion is the same as asking about the mirror.

## The operator

The operator of the inversion is called $\hat{\Pi}$. In Q2 you knew it for one direction and called it $\hat{M}$. On a wave function it does
$$ \hat{\Pi}\,\psi(\mathbf{r}) = \psi(-\mathbf{r}) . $$ {#eq:sym-parity}
Done twice, it does nothing, so $\hat{\Pi}\hat{\Pi} = 1$. Its values can only be $+1$ and $-1$. This is the [[parity]] of a state. For an electron with the angular momentum number $l$ it is $(-1)^l$ (@eq:agm-parity): s and d states are even, p and f states are odd.

Which kind of operator is it? There is no half inversion, so the quick answer of @sec:sym-wigner is of no use. On the wave functions @eq:sym-parity is clearly linear, but we should ask whether nature agrees. Use the relation between place and momentum. The inversion takes a particle at $x$ to $-x$. A particle that runs to the right runs to the left afterwards, so the momentum changes its sign too:
$$ \hat{\Pi}^\dagger\,\hat{x}\,\hat{\Pi} = -\hat{x} , \qquad \hat{\Pi}^\dagger\,\hat{p}\,\hat{\Pi} = -\hat{p} . $$ {#eq:sym-parity-xp}
Now change both sides of $[\hat{x}, \hat{p}] = i\hbar$. On the left stand two minus signs, and they cancel. So the left side stays. Then the right side must stay as well, and the $i$ must not get a star. The inversion is unitary.

Keep this argument in mind. The film that runs backwards changes only the sign of the momentum, and then the $i$ has to change.

## Arrows that do not turn round

What does the inversion do to the angular momentum? In $\mathbf{L} = \mathbf{r}\times\mathbf{p}$ both factors change their sign. So $\mathbf{L}$ stays as it is:
$$ \hat{\Pi}^\dagger\,\hat{\mathbf{L}}\,\hat{\Pi} = +\hat{\mathbf{L}} . $$ {#eq:sym-parity-l}
@fig:sym-vectors shows why. The particle jumps to the other side of its circle, and there it runs the other way. So it goes around in the same sense as before.

::: figure fig:sym-vectors {fig=q3-01-vectors width=1}
A particle on a circle. (a) Its place $\mathbf{r}$, its momentum $\mathbf{p}$ and its angular momentum $\mathbf{L}$. (b) After the inversion of all space, $\mathbf{r}$ and $\mathbf{p}$ have turned round. The particle goes around in the same sense, and $\mathbf{L}$ is the old one.
:::

A quantity that turns like an arrow, but keeps its sign in the inversion, is an **axial vector**. F4 called it a pseudovector (@sec:tns-invariants), and both names are in use. An ordinary vector such as $\mathbf{r}$ or $\mathbf{p}$ is called a *polar* vector when the difference matters. The spin has no picture as $\mathbf{r}\times\mathbf{p}$. But it is added to $\mathbf{L}$, and the sum is conserved. So it must behave as $\mathbf{L}$ does, and it is an axial vector too.

Products follow at once from the signs. @tbl:sym-parity lists the most important quantities. The last row is the interesting one. $\mathbf{S}\cdot\mathbf{p}$ tells whether a particle spins along its path or against it. It is a plain number, and still it changes its sign in the inversion.

| Quantity | After the inversion | Kind |
| --- | --- | --- |
| place $\mathbf{r}$, momentum $\mathbf{p}$, force $\mathbf{F}$ | changes sign | polar vector |
| electric field $\mathbf{E}$, electric dipole $\mathbf{d}$ | changes sign | polar vector |
| angular momentum $\mathbf{L}$, spin $\mathbf{S}$ | stays | axial vector |
| magnetic field $\mathbf{B}$, magnetic dipole $\boldsymbol{\mu}$ | stays | axial vector |
| energy, distance, charge, $\mathbf{r}\cdot\mathbf{p}$, $\mathbf{L}\cdot\mathbf{S}$ | stays | number |
| $\mathbf{S}\cdot\mathbf{p}$, $\mathbf{E}\cdot\mathbf{B}$ | changes sign | number |

: What the inversion $\mathbf{r} \to -\mathbf{r}$ does to some quantities. {#tbl:sym-parity}

## Integrals that must be zero

Parity saves you more work than any other symmetry. It tells you which brackets $\langle a\rvert\,\hat{O}\,\lvert b\rangle$ are zero before you write down an integral.

::: derivation der:sym-parity-rule (The parity rule)
Let $\lvert a\rangle$ and $\lvert b\rangle$ have the parities $\pi_a$ and $\pi_b$, and let the quantity $O$ have the sign $\pi_O$ in the inversion, so that $\hat{\Pi}^\dagger\hat{O}\hat{\Pi} = \pi_O\,\hat{O}$. Each of the three signs is $+1$ or $-1$. Look at the changed states around $\hat{O}$, in two ways.

*With the states.* $\hat{\Pi}\lvert b\rangle = \pi_b\lvert b\rangle$, and the same for $a$. So the bracket gets the factor $\pi_a\pi_b$.

*With the quantity.* $\langle a\rvert\,\hat{\Pi}^\dagger\hat{O}\hat{\Pi}\,\lvert b\rangle$ is $\pi_O$ times the bracket.

Both must be equal. If $\pi_a\pi_b$ and $\pi_O$ are different signs, the bracket equals minus itself, and it is zero.
:::

So the rule is
$$ \langle a\rvert\,\hat{O}\,\lvert b\rangle = 0 \qquad \text{unless} \qquad \pi_a\,\pi_O\,\pi_b = +1 . $$ {#eq:sym-parity-rule}
Count the odd things in the bracket. If their number is odd, the bracket is zero. In @fig:sym-integrals you see what happens in the integral. To every piece on the right there is an equal piece with the other sign on the left.

::: figure fig:sym-integrals {fig=q3-01-integrals width=1}
The functions under three integrals, for the lowest states $\psi_0$ and $\psi_1$ of a particle on a spring. Positive areas are red and negative ones grey. (a) $\psi_0\,x\,\psi_0$, with one odd factor. (b) $\psi_0\,x\,\psi_1$, with two odd factors. (c) $\psi_0\,x^2\,\psi_1$, with one odd factor. Only the integral (b) is not zero.
:::

The [[selection-rule]] for light is a case of this. The dipole of a transition contains the place $\mathbf{r}$, and this is odd. So the two states must have different parities. Light takes an atom from s to p, but never from s to s or from s to d (@eq:tdp-rule).

::: example ex:sym-six (Six brackets of hydrogen)
Which of these brackets must be zero by parity?

(1) $\langle\mathrm{1s}\rvert\,\hat{x}\,\lvert\mathrm{1s}\rangle$ (2) $\langle\mathrm{1s}\rvert\,\hat{z}\,\lvert\mathrm{2p}\rangle$ (3) $\langle\mathrm{1s}\rvert\,\hat{z}^2\,\lvert\mathrm{2s}\rangle$ (4) $\langle\mathrm{1s}\rvert\,\hat{z}^2\,\lvert\mathrm{2p}\rangle$ (5) $\langle\mathrm{1s}\rvert\,\hat{z}\,\lvert\mathrm{3d}\rangle$ (6) $\langle\mathrm{2s}\rvert\,\hat{p}_x\hat{x}\,\lvert\mathrm{2p}\rangle$

*Count the odd factors.* A p state, a place and a momentum are odd. An s state and a d state are even.

(1) One odd factor: zero. (2) Two: allowed. (3) Two: allowed. (4) Two from $z^2$ and one from 2p, together three: zero. (5) One: zero. (6) Two from $p_xx$ and one from 2p, together three: zero.

*Check.* For the state 2p with $m = 0$ the bracket (2) is 0.745 times the radius $a$ of Bohr. The atom has a dipole for this transition, and it shines.

*Read it.* The rule says "must be zero" or "may be different from zero". It never promises a value. For the state 2p with $m = 1$ the bracket (2) is zero as well, but for another reason. The turns around $z$ forbid it, and Chapter 3 says how.
:::

## Sorting a table

Suppose that you want the levels of a complicated system. You choose some basis states and write down the table of $\hat{H}$. Then a computer finds its eigenvalues. If the system has a mirror, sort the basis first. Put all even states in front and all odd ones behind them. $\hat{H}$ is even, so every entry between an even and an odd state is zero. The table falls apart into two blocks, @fig:sym-blocks.

::: figure fig:sym-blocks {fig=q3-01-blocks width=1}
The same table twice. It belongs to a box with a bump in its middle, in the basis of the eight lowest states of the empty box. Red circles stand for positive entries and grey ones for negative entries, and the area shows the size. (a) The states in the order of their energy. (b) First the four even states, then the four odd ones.
:::

Each block is a problem of its own. In place of one table with 8 rows you have two tables with 4 rows. The work for the eigenvalues of a table grows with about the third power of the number of rows. So the two halves need only $2 \times (\frac12)^3$, a quarter of the work. With more symmetries there are more and smaller blocks. When a table falls into blocks with one row each, the symmetry has solved the problem alone. This is what happened in the ring.

## The law may have it, and a state may not

A state with a sharp parity has no electric dipole. $\hat{\mathbf{d}}$ is odd, so its mean is zero by @eq:sym-parity-rule. If a level has only one state, this state has a sharp parity (@eq:sym-shared). So no atom in such a level has a dipole of its own.

But every chemist knows that ammonia has a dipole. How can that be? In the two lowest levels of ammonia the state is even or odd, and the mean dipole is zero in both. The two levels are only $\qty{98.7}{\micro eV}$ apart (@eq:brk-ammonia). A small electric field from a neighbour is enough to mix them. The mixed state has the nitrogen atom mostly on one side, and it has a dipole. The law of the molecule has the mirror, and this state does not. This is no contradiction, as you saw with the electron on atom 1 of the ring.

Is the law of *every* system symmetric in this way? For atoms and molecules it is, as far as light and electric forces are concerned. Their energies contain distances and products like $\mathbf{L}\cdot\mathbf{S}$, which all stay. A term like $\mathbf{S}\cdot\mathbf{p}$ would break the mirror, and there is no such term in the electric force. Whether some other force of nature has one is not a question for a calculation. You have to ask nature, and in @fig:sym-opening you have already seen its answer.

::: check chk:sym-parity
1. Is the torque $\mathbf{r}\times\mathbf{F}$ polar or axial? And the product $\mathbf{p}\times\mathbf{B}$?
2. Which of these can be different from zero for a particle on a spring: $\langle0\rvert\,\hat{x}^3\,\lvert1\rangle$, $\langle1\rvert\,\hat{p}\,\lvert3\rangle$, $\langle2\rvert\,\hat{x}\hat{p}\,\lvert0\rangle$?
3. A table for a system with a mirror has 10 even and 6 odd basis states. How many of its 256 entries are zero for sure?
:::

---
title: Two families
---

One particle is in the state $a$ and another one, of the same kind, is in the state $b$. What is the state of the pair? The product $a(x_1)\,b(x_2)$ will not do, because it says who is who. We need a function that contains the two states and still keeps the secret.

## Both products at once

There is a second product, $b(x_1)\,a(x_2)$. It tells the same story with the names exchanged. Each of the two products is forbidden, but a sum of them can have a sign:
$$ \psi_\pm(x_1, x_2) = \frac{a(x_1)\,b(x_2) \pm b(x_1)\,a(x_2)}{\sqrt2} . $$ {#eq:idp-pair}
Swap $x_1$ and $x_2$ in it. The two terms change places. With the plus sign nothing has happened, and with the minus sign the whole function has changed its sign. So $\psi_+$ is symmetric and $\psi_-$ is antisymmetric. The number $\sqrt2$ makes the total probability 1 if $a$ and $b$ are orthogonal, as two states of one box are.

What do the two states look like? Square the function. For real states $a$ and $b$ the density is
$$ |\psi_\pm|^2 = \tfrac12\,a(x_1)^2\,b(x_2)^2 + \tfrac12\,b(x_1)^2\,a(x_2)^2 \pm a(x_1)\,b(x_1)\,a(x_2)\,b(x_2) . $$ {#eq:idp-density}
The first two terms are what you would expect from two particles with names, if you do not know which one is in $a$. The last term is new. It is a cross term, like the one behind two slits (@eq:wfn-cross-term). There one particle had two ways. Here one pair has two ways to be described, and both amplitudes count.

::: figure fig:idp-densities {fig=q2-10-densities width=1 interactive=idp-plane}
The density on the plane of two places, for one particle in the lowest state of a box and one in the next state. Darker means more probable. (a) Two particles that differ. The picture is not its own mirror image. (b) Two identical particles with the plus sign. (c) The same with the minus sign. In the moving figure you choose the states and the sign.
:::

Look at the mirror line in @fig:idp-densities, where both particles are at the same place. Put $x_1 = x_2 = x$ into @eq:idp-pair. With the plus sign you get $\sqrt2\,a(x)\,b(x)$, and the density is $2\,a(x)^2\,b(x)^2$. This is twice as much as for two particles that differ. With the minus sign the two products cancel, and the density is exactly zero. So one sign brings the pair together, and the other one keeps it apart.

::: example ex:idp-same-half (Both in the same half)
One particle is in the state $\psi_1$ of a box and one in $\psi_2$. How probable is it to find both of them in the left half? Compare two particles that differ with the two signs.

*Particles that differ.* Each state has the mirror symmetry of the box, so each particle is in the left half with the probability $\frac12$. For both this gives $\frac12 \times \frac12 = \frac14$.

*Identical particles.* Integrate @eq:idp-density over the left half for $x_1$ and for $x_2$. The first two terms give $\frac18 + \frac18 = \frac14$ again. The cross term gives the square of
$$ \int_0^{L/2}\psi_1(x)\,\psi_2(x)\,\mathrm{d}x = \frac{2}{L}\int_0^{L/2}\sin\frac{\pi x}{L}\,\sin\frac{2\pi x}{L}\,\mathrm{d}x = \frac{4}{3\pi} = 0.424 . $$
The square is 0.180. So the probability is $0.250 + 0.180 = 0.430$ with the plus sign, and $0.250 - 0.180 = 0.070$ with the minus sign.

*Read it.* The right half gives the same. Particles that differ are found in the same half in 50 of 100 cases. With the plus sign it is 86 of 100, and with the minus sign it is 14 of 100. The states and the energy are the same in all three cases.
:::

## Bosons and fermions

Nature uses both signs. Particles with the plus sign are called **bosons**, after Satyendra Nath Bose. Particles with the minus sign are called **fermions**, after Enrico Fermi. Which family a particle belongs to can be read from its spin:

- Particles with the spin $\frac12$, $\frac32$, $\frac52$ and so on are fermions. Electrons, protons and neutrons have the spin $\frac12$.
- Particles with the spin 0, 1, 2 and so on are bosons. The photon has the spin 1.

No exception has ever been found. In this book the rule is a fact that we take from nature. Wolfgang Pauli derived it in 1940 from relativity and the theory of fields [@pauli1940]. The proof is long, and nobody has found a short one. Richard Feynman said to his students that this probably means that we do not understand the principle completely [@feynman1965]. At least you have seen a hint. A spin $\frac12$ gets a minus sign when it is turned by $360°$ (@sec:spn-full-turn). Take a belt and exchange its two ends without turning them. The belt then has one full twist. So a swap and a full turn have something to do with each other.

## Atoms count their parts

An atom of helium consists of six particles or of five. Is it a boson or a fermion? Swap two such atoms. You swap all electrons of the one with all electrons of the other, and the protons and neutrons as well. Every electron brings a factor $-1$, every proton does, and every neutron does. The sign of the atom is the product of all these factors. If the number of parts is even, the atom is a boson. If it is odd, the atom is a fermion.

A neutral atom has as many electrons as protons. Together they are an even number. So only the neutrons decide.

| Atom | Electrons | Protons | Neutrons | Sum | Family |
| --- | --- | --- | --- | --- | --- |
| hydrogen, $^1\mathrm{H}$ | 1 | 1 | 0 | 2 | boson |
| deuterium, $^2\mathrm{H}$ | 1 | 1 | 1 | 3 | fermion |
| helium 3, $^3\mathrm{He}$ | 2 | 2 | 1 | 5 | fermion |
| helium 4, $^4\mathrm{He}$ | 2 | 2 | 2 | 6 | boson |
| potassium 40, $^{40}\mathrm{K}$ | 19 | 19 | 21 | 59 | fermion |
| rubidium 87, $^{87}\mathrm{Rb}$ | 37 | 37 | 50 | 124 | boson |

: Atoms are bosons or fermions, and the number of their neutrons decides. {#tbl:idp-atoms}

Does an atom care about it? The two kinds of helium answer at once. Chemically they are twins, and one neutron more or less changes no bond. But cool them down. Liquid helium 4 begins to flow without any friction at $\qty{2.17}{K}$. Liquid helium 3 does nothing of the kind there. You have to cool it to about $\qty{2.5}{mK}$ under pressure, nearly a thousandth of that temperature, before it finds another way to do it. Volume T2 tells both stories.

There is a limit to this counting. An atom behaves as one boson or one fermion only as long as it stays whole. If two atoms come so close that their electrons mix, you have to count electrons again.

## Fewer states than you think

How many states does a pair have, if each particle can be in two states, $a$ and $b$? Two coins have four cases. The names of the coins matter here: head and tail is one case, tail and head is another one. For particles without names these two are not two cases, @fig:idp-two-lists.

::: figure fig:idp-two-lists {fig=q2-10-two-lists width=1}
Two particles and two states, $a$ and $b$. Each box is one state of the pair. (a) Two particles that differ have four. (b) Two bosons have three. (c) Two fermions have one.
:::

Bosons have three states: both in $a$, both in $b$, and $\psi_+$. Fermions have only $\psi_-$. Both in $a$ would be $a(x_1)\,a(x_2)$, and this function has the wrong sign.

The counting by itself brings bosons together. Suppose that all states of the pair are equally probable, as they are in warm matter with small distances between the levels. Two coins agree in 2 of 4 cases. Two bosons are in the same state in 2 of 3 cases. Two fermions are never in the same state. No force has been mentioned.

This is more than a game with numbers. Bose found in 1924 that the light in a hot oven must be counted in this way. With names on the photons the formula of Planck does not come out (@eq:bbr-planck-nu). With no names it does.

::: check chk:idp-two-signs
1. One particle is in the state $\psi_1$ of a box and one in $\psi_3$. The two have the minus sign. What is the density at $x_1 = x_2 = \frac12L$? And with the plus sign?
2. Lithium has $Z = 3$. The atom has 3 or 4 neutrons. Which of the two kinds is a boson?
3. Two particles share three states. How many states has the pair for particles that differ, for bosons and for fermions?
:::

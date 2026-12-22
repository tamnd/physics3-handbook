---
title: Symmetry and the modes
---

Take a bracelet of equal beads and turn it by one bead. It looks the same, and nobody can tell that you moved it. A straight row of equal beads looks the same only when you turn it end for end. Chapter 4 used such a symmetry to find the two modes of two equal masses before any algebra. In this section we read the modes of a chain and of a ring from their symmetries. Then we look at a chain of two kinds of masses.

## Mirror symmetry

Turn the chain end over end: block $j$ goes to the place of block $N + 1 - j$. A uniform chain with fixed ends looks the same after the turn, so each mode must go to itself or to itself with the sign changed. @eq:chn-sine-shape shows which:
$$ u_{n,N+1-j} = \sin\left(n\pi - \frac{jn\pi}{N + 1}\right) = (-1)^{n+1}\,u_{nj}. $$ {#eq:chn-mirror}
The odd modes, $n = 1, 3, 5, \dots$, are [symmetric]{.idx key="modes!symmetric"}: the two halves of the chain move as [mirror images]{.idx key="mirror symmetry"}. The even modes are [antisymmetric]{.idx key="modes!antisymmetric"}: each block moves opposite to its mirror block, and for odd $N$ the middle block stays at rest. @fig:chn-mirror shows the two kinds.

::: figure fig:chn-mirror {fig=m2-05-mirror width=1}
The modes of a chain of five masses, with the dashed mirror line through the middle block. The modes 1, 3 and 5 (top row) are symmetric about the line. The modes 2 and 4 (bottom row) are antisymmetric, and the middle block is at rest.
:::

A start that is symmetric about the middle has no share in the antisymmetric modes, because each term of @eq:chn-coefficients cancels its mirror term. That is why @ex:chn-middle has no even modes. The same holds the other way: an antisymmetric start excites only even modes. A symmetry halves the work, which matters for a computer when $N$ is large.

## A ring of masses

Join the last block of a chain to the first by one more spring, and bend the chain into a [ring]{.idx key="ring of masses"}, as in @fig:chn-ring. The ring has $N$ blocks and $N$ springs, and no ends. Block $N + 1$ is block 1 again, so the boundary condition of the ring is
$$ y_{j+N} = y_j. $$ {#eq:chn-ring}
The ring looks the same after a turn by one block. Its modes can travel around it without a change of shape. Try a [travelling wave]{.idx} $y_j = A\cos(\omega t - kja)$. The same steps as in @der:chn-sine-modes, with the sum of two cosines, give the dispersion relation @eq:chn-dispersion again. The condition @eq:chn-ring needs $kNa$ to be a whole number of turns, so
$$ k = \frac{2\pi p}{Na}, \qquad p = 0, \pm1, \pm2, \dots $$
with $-N/2 < p \le N/2$ by aliasing. The wave with $p > 0$ travels one way, and the wave with $-p$ the other way at the same frequency. So most frequencies of a ring belong to two modes. Two waves that travel in opposite directions add up to a [standing wave]{.idx}, so the ring also has standing modes. The mode $p = 0$ has $\omega = 0$: the whole ring turns, and no spring is stretched.

::: figure fig:chn-ring {fig=m2-05-ring width=1}
(a) A ring of eight blocks joined by eight springs, with a travelling mode of $p = 1$ at one instant. The arrows are the displacements along the ring, and the pattern moves around the ring without a change of shape. (b) The modes of the ring on the dispersion relation, at $ka = 2\pi p/8$ for $p = -3$ to 4. Each frequency except 0 and $2\omega_0$ has two modes.
:::

The ring is the model of a long crystal in which no atom is at an end. C1 Solid State Physics uses it for a crystal of $10^{23}$ atoms, where the ends matter little.

## Two kinds of masses

A [crystal of salt]{.idx key="crystal!of two kinds of atoms"} has two kinds of atoms. Its model in one line is a chain of masses $m$ and $2m$ in turn, joined by equal springs $\kappa$. The smallest piece that repeats is now a cell of two blocks, of length $2a$. The program `chain` finds the modes of a ring of 20 such cells. They lie on two curves, the two branches of @fig:chn-diatomic.

On the lower branch, at small $k$, the two kinds of blocks move together, and the branch starts as the straight line of long waves. On the upper branch the two blocks of each cell move against each other. Between the branches is a [gap]{.idx key="frequency gap"}, from $\omega_0$ to $1.414\,\omega_0$, where the chain has no mode, and the upper branch ends at $1.732\,\omega_0$. A drive in the gap does not travel, as a drive above the cut-off of @sec:chn-dispersion. C1 Solid State Physics derives the two branches and measures them in real crystals.

::: figure fig:chn-diatomic {fig=m2-05-diatomic width=0.85}
The two branches of a chain of masses $m$ and $2m$ in turn, with the cell length $2a$, from the program `chain`. The dots are the 40 modes of a ring of 20 cells. The shaded band from $\omega_0$ to $1.414\,\omega_0$ has no mode. The dashed curve is the uniform chain of masses $m$, for comparison.
:::

::: check chk:chn-symmetry
(a) A chain of six masses starts with $y_1 = -y_6$, $y_2 = -y_5$, $y_3 = -y_4$, all at rest. Which modes take part? (b) A ring of six blocks has which values of $ka$? How many different frequencies does it have?
:::

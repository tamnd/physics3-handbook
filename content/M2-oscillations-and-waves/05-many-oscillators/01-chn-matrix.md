---
title: The matrix method
---

When a long goods train starts, you hear its couplings pull tight one after another, from the locomotive to the last wagon. Each wagon feels only the couplings at its own two ends. A [chain]{.idx key="chain of beads"} of $N$ masses joined by springs works in the same way. In this section we write its equations and collect them in one matrix, as Chapter 4 did for two masses (@sec:cpl-eigenvalues). The method does not depend on the number of masses, so a computer can find the modes of any chain. The next section finds them by hand.

## A chain of N masses

::: model mod:chn-chain (A chain of N masses)
Put $N$ blocks of mass $m$ in a line on a straight track between two fixed walls (@fig:chn-chain). Join each block to its neighbours, and the two end blocks to the walls, with $N + 1$ equal springs of constant $\kappa$. At equilibrium the blocks are a distance $a$ apart, and no spring pulls on a block. The assumptions are those of @mod:cpl-two-masses:

- each spring obeys Hooke's law for the stretches of the motion;
- the springs have no mass, and there is no friction and no drag;
- the blocks move only along the track.
:::

The spring constant of one link is $\kappa$, the Greek letter kappa. From this chapter on the letter $k$ is the wave number of @sec:chn-dispersion, so the springs need a different letter.

Let $y_j$ be the displacement of block $j$ from its place at equilibrium, positive to the right, for $j = 1, 2, \dots, N$. The spring between block $j$ and block $j + 1$ is stretched by $y_{j+1} - y_j$, and it pulls block $j$ to the right with $\kappa(y_{j+1} - y_j)$. The spring on the left of block $j$ is stretched by $y_j - y_{j-1}$, and it pulls block $j$ to the left with $\kappa(y_j - y_{j-1})$. Newton's second law for block $j$ gives
$$ m\ddot y_j = \kappa(y_{j+1} - y_j) - \kappa(y_j - y_{j-1}) = \kappa(y_{j+1} - 2y_j + y_{j-1}). $$ {#eq:chn-chain}

::: figure fig:chn-chain {fig=m2-05-chain width=1}
(a) $N$ blocks of mass $m$ between two walls, joined by $N + 1$ springs of constant $\kappa$, a distance $a$ apart at equilibrium. The displacements $y_j$ are measured from equilibrium, positive to the right. (b) The two horizontal forces on block $j$, when $y_{j+1} > y_j > y_{j-1}$. The imaginary blocks 0 and $N + 1$ are the walls.
:::

@eq:chn-chain holds for the end blocks too, if we put
$$ y_0 = 0, \qquad y_{N+1} = 0. $$ {#eq:chn-fixed-ends}
These are the [boundary conditions]{.idx key="boundary conditions!fixed ends"} of a chain with fixed ends: the walls are "blocks" 0 and $N + 1$ that never move. Every chain in this chapter has fixed ends unless the text says otherwise. @sec:chn-symmetry treats a ring, which has no ends.

Each block feels only its two neighbours. The force on block $j$ depends on the difference between $y_j$ and the mean of $y_{j-1}$ and $y_{j+1}$, so a block that sits on the straight line through its neighbours feels no force.

::: check chk:chn-forces
A chain of four blocks with $\kappa = \qty{50}{N/m}$ has the displacements $y_1 = \qty{1.0}{cm}$, $y_2 = \qty{3.0}{cm}$, $y_3 = \qty{3.0}{cm}$ and $y_4 = \qty{1.0}{cm}$. Find the force on each block. Which blocks are pulled toward equilibrium?
:::

## The stiffness matrix

Collect the displacements in one column $\mathbf{y} = (y_1, y_2, \dots, y_N)$. Then the $N$ equations @eq:chn-chain are the matrix equation $\mathsf{M}\ddot{\mathbf{y}} = -\mathsf{K}\mathbf{y}$ of @eq:cpl-matrix, with the mass matrix $\mathsf{M} = m\mathsf{I}$ and the [stiffness matrix]{.idx}
$$ \mathsf{K} = \kappa\begin{pmatrix} 2 & -1 & & & \\ -1 & 2 & -1 & & \\ & \ddots & \ddots & \ddots & \\ & & -1 & 2 & -1 \\ & & & -1 & 2 \end{pmatrix}. $$ {#eq:chn-stiffness}
The empty places are zeros. Row $j$ holds the coefficients of @eq:chn-chain with the sign changed: $2\kappa$ on the diagonal and $-\kappa$ beside it. A matrix whose only entries other than zero lie on the diagonal and the two lines beside it is [tridiagonal]{.idx key="matrix!tridiagonal"}. @fig:chn-matrix-grid draws it as a grid. The matrix is symmetric, because the spring between $j$ and $j + 1$ pulls on both blocks with the same force.

::: figure fig:chn-matrix-grid {fig=m2-05-matrix-grid width=0.6}
The stiffness matrix of a chain of 8 blocks, in units of $\kappa$, as a grid of $8 \times 8$ squares. The diagonal squares hold 2, the squares on each side of the diagonal hold $-1$, and all other squares are empty, for 0. Row 4 is outlined: it gives the force on block 4 from blocks 3, 4 and 5.
:::

A mode is a motion $\mathbf{y} = \mathbf{u}\cos(\omega t - \varphi)$ in which every block moves with one angular frequency. Here $\mathbf{u} = (u_1, \dots, u_N)$ is the [shape of the mode]{.idx key="mode shape"}. Chapter 4 wrote the shape as $\mathbf{a}$, but in this chapter $a$ is the spacing. Put the mode into $\mathsf{M}\ddot{\mathbf{y}} = -\mathsf{K}\mathbf{y}$, and divide by $m\cos(\omega t - \varphi)$:
$$ \frac{\mathsf{K}}{m}\,\mathbf{u} = \omega^2\,\mathbf{u}. $$ {#eq:chn-eigen}
So $\omega^2$ is an [eigenvalue]{.idx} of $\mathsf{K}/m$, and the shape $\mathbf{u}$ is an eigenvector. A symmetric matrix of size $N \times N$ has $N$ real eigenvalues and $N$ eigenvectors at right angles to each other (Math 3.0 A1 Linear Algebra, the [spectral theorem]{.idx}). So the chain has $N$ modes, no more and no fewer.

::: example ex:chn-three (Three masses)
Find the modes of a chain of three blocks, and answer the questions of @fig:chn-predict.

*Estimate.* Two blocks have the frequencies $\sqrt{\kappa/m}$ and $\sqrt{3\kappa/m}$, by @eq:cpl-mode-1 and @eq:cpl-mode-2 with $k = k_\mathrm{c} = \kappa$. Three blocks should give one slower mode, with all blocks together, and one faster mode, with neighbours in opposite directions.

*Solution.* Write $\omega_0 = \sqrt{\kappa/m}$ and $w = \omega^2/\omega_0^2$, a number for this example only. Then @eq:chn-eigen needs $\det(\mathsf{K}/\kappa - w\mathsf{I}) = 0$:
$$ \det\begin{pmatrix} 2 - w & -1 & 0 \\ -1 & 2 - w & -1 \\ 0 & -1 & 2 - w \end{pmatrix} = (2 - w)\left[(2 - w)^2 - 2\right] = 0. $$
So $w = 2 - \sqrt2$, $2$ and $2 + \sqrt2$, and
$$ \omega_1 = 0.765\,\omega_0, \qquad \omega_2 = 1.414\,\omega_0, \qquad \omega_3 = 1.848\,\omega_0. $$
For each $w$ the first row gives $u_2 = (2 - w)u_1$. The second row then gives $u_3 = u_1$ for $w = 2 \pm \sqrt2$, and $u_3 = -u_1$ for $w = 2$. The shapes are $(1, \sqrt2, 1)$, $(1, 0, -1)$ and $(1, -\sqrt2, 1)$.

These are the answers to the questions of @fig:chn-predict. (a) Three modes. (b) All three starts are modes, if the middle bead of (a) and of (c) is out by $\sqrt2$ times the outer beads. (c) The order is (a), (b), (c), and each mode has one more change of sign than the one before. (d) No, because $(1, 1, 1)$ is not an eigenvector. The middle block would feel no force, and the outer blocks would.
:::

@fig:chn-modes-n3 draws the three modes as bar charts. The lowest mode has no change of sign, and the highest has a change of sign between each pair of neighbours. This rule holds for every chain, and the next section shows why.

::: figure fig:chn-modes-n3 {fig=m2-05-modes-n3 width=1}
The three modes of a chain of three blocks, as bars of the displacements $u_1$, $u_2$ and $u_3$ of @ex:chn-three. The walls are the zero bars at the two ends. Mode 1 (left) has the frequency $0.765\,\omega_0$, mode 2 (centre) $1.414\,\omega_0$ and mode 3 (right) $1.848\,\omega_0$. Count the changes of sign in each mode.
:::

For more than three or four blocks, a computer finds the eigenvalues. The program `chain` of @sim:chn-chain does this for any masses and springs.

::: simulation sim:chn-chain (The modes of a chain) {sim=chain}
The program `chain` (sims/M2/chain) finds the modes of a chain as the eigenvalues and the eigenvectors of its matrix by [Jacobi rotations]{.idx key="Jacobi rotation"}. For a uniform chain with fixed ends it compares them with the formula of @sec:chn-sine-modes, and they agree to $3 \times 10^{-14}\,\omega_0$ for $N$ up to 100. It also moves the chain, as a sum of modes and step by step, and it treats unequal masses, a ring and a chain of two kinds of masses. You choose $N$, the masses and the start.
:::

## The beaded string

The same equations describe a [string that carries beads]{.idx key="string!beaded"} (@fig:chn-beaded-string). Beads of mass $m$ sit a distance $a$ apart on a string with the tension $F_\mathrm{T}$, tied to two fixed posts. The beads move across the string, and $y_j$ is now the sideways displacement of bead $j$. The string between the beads has a negligible mass, and gravity is small next to the tension.

The piece of string between bead $j$ and bead $j + 1$ makes a small angle with the line of the posts, with the slope $(y_{j+1} - y_j)/a$. For a small angle the sideways part of its pull on bead $j$ is the tension times the slope, $F_\mathrm{T}(y_{j+1} - y_j)/a$. The piece on the left pulls with $-F_\mathrm{T}(y_j - y_{j-1})/a$. So bead $j$ obeys @eq:chn-chain with
$$ \kappa = \frac{F_\mathrm{T}}{a}. $$ {#eq:chn-string-kappa}
The tension does not change to first order in the small angles, so each piece of string acts as a spring of constant $F_\mathrm{T}/a$ for the sideways motion. The posts are the fixed ends of @eq:chn-fixed-ends. The lab of @sec:chn-beaded-string uses a beaded string, because you can see its modes.

::: figure fig:chn-beaded-string {fig=m2-05-beaded-string width=1}
(a) A string with the tension $F_\mathrm{T}$ between two posts carries $N$ beads of mass $m$, a distance $a$ apart. (b) Bead $j$, with the pulls of the two pieces of string on each side. Each pull has the size $F_\mathrm{T}$, and its sideways part is $F_\mathrm{T}$ times the slope of its piece. The sideways displacements are drawn much larger than in the motion.
:::

::: check chk:chn-kappa
Nuts of \qty{10}{g} sit \qty{10}{cm} apart on a cord with the tension \qty{20}{N}. Find $\kappa$ and $\omega_0 = \sqrt{\kappa/m}$.
:::

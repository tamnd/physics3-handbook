---
title: Any motion as a sum of modes
---

A chain rarely starts in one mode. Pull one block aside and let it go, and every block soon moves, with no steady shape. Chapter 4 wrote every motion of two masses as a sum of two modes (@eq:cpl-general). Here we do the same for $N$ masses, and our tool is the [orthogonality]{.idx key="orthogonality!of normal modes"} of the sine vectors.

## The sine vectors are orthogonal

::: derivation der:chn-orthogonal (The orthogonality of the sine vectors)
For two modes $n \ne n'$ of a chain with fixed ends,
$$ \sum_{j=1}^{N} u_{nj}\,u_{n'j} = \sum_{j=1}^{N}\sin\frac{jn\pi}{N + 1}\,\sin\frac{jn'\pi}{N + 1} = 0. $$ {#eq:chn-orthogonal}
The matrix $\mathsf{K}$ is symmetric, the masses are equal, and the two modes have different frequencies, because $\sin$ grows on the range of @eq:chn-omega-n. So @der:cpl-orthogonal applies with $\mathsf{M} = m\mathsf{I}$, and the two shapes are orthogonal.

For $n' = n$, write $\sin^2 x = (1 - \cos 2x)/2$:
$$ \sum_{j=1}^{N}\sin^2\frac{jn\pi}{N + 1} = \frac{N}{2} - \frac12\sum_{j=1}^{N}\cos\frac{2jn\pi}{N + 1} = \frac{N + 1}{2}. $$ {#eq:chn-norm}
The last step holds because the $N + 1$ angles $2jn\pi/(N + 1)$ for $j = 0$ to $N$ are spread evenly around the circle, so their cosines add up to zero, and the term $j = 0$ is 1.
:::

@fig:chn-orthogonality shows the sum for modes 1 and 2 of five masses. Mode 1 is symmetric about the middle and mode 2 changes sign there, so the products on the two halves cancel.

::: figure fig:chn-orthogonality {fig=m2-05-orthogonality width=1}
(a) Mode 1 and (b) mode 2 of a chain of five masses, as bars. (c) The products $u_{1j}u_{2j}$ of the two: the bars on the left are positive, the bars on the right are negative, and the middle bar is zero, so they add up to zero. (d) The products $u_{1j}u_{1j}$, which add up to $(N + 1)/2 = 3$.
:::

## The sum of the modes

Each mode is a solution of @eq:chn-chain, and the equation is [linear]{.idx key="linearity"}, so a sum of modes with any amplitudes is also a solution. With $N$ modes, each with an amplitude and a phase, the sum has $2N$ constants. That is enough to match any start, with $N$ displacements and $N$ velocities.

::: definition def:chn-superposition (Superposition of modes)
The **superposition of modes** writes any motion of a chain of $N$ masses as
$$ y_j(t) = \sum_{n=1}^{N} q_n(t)\,u_{nj}, \qquad q_n(t) = q_n(0)\cos\omega_n t + \frac{\dot q_n(0)}{\omega_n}\sin\omega_n t, $$ {#eq:chn-superposition}
where each [normal coordinate]{.idx key="normal coordinates"} $q_n$ swings as an oscillator at the frequency $\omega_n$ of its mode.
:::

To find the coefficients from the start, multiply @eq:chn-superposition by $u_{n'j}$, and add over $j$. By @eq:chn-orthogonal and @eq:chn-norm only the term $n = n'$ is left, so
$$ q_n(t) = \frac{2}{N + 1}\sum_{j=1}^{N} u_{nj}\,y_j(t). $$ {#eq:chn-coefficients}
At $t = 0$ this gives $q_n(0)$ from the start positions, and the same sum of the start velocities gives $\dot q_n(0)$. This is @eq:cpl-coefficients of Chapter 4 for $N$ masses.

::: example ex:chn-middle (The middle mass displaced)
A chain of five masses starts at rest. The middle block is displaced by $y_0$, and the other blocks are at zero. Find the amplitudes of the modes and the share of the energy in each mode.

*Estimate.* The start is symmetric about the middle, so the modes that change sign at the middle, the even modes, should not take part. A single displaced block makes a sharp peak, so the high modes should carry much of the energy.

*Solution.* Only $y_3 = y_0$ is not zero, so @eq:chn-coefficients gives $q_n(0) = \frac{2}{6}\,u_{n3}\,y_0 = \frac13\sin(n\pi/2)\,y_0$:
$$ q_1(0) = \tfrac13 y_0, \quad q_2(0) = 0, \quad q_3(0) = -\tfrac13 y_0, \quad q_4(0) = 0, \quad q_5(0) = \tfrac13 y_0. $$
Check at block 3: $\frac13(1 \cdot 1 + (-1)(-1) + 1 \cdot 1)\,y_0 = y_0$. The energy of a mode is given in @eq:chn-mode-energy below. With all $q_n(0)$ the same size, the shares are in the ratio of $\omega_n^2$, that is of $0.268$, $2$ and $3.732$ times $\omega_0^2$. So mode 1 has \qty{4.5}{\%} of the energy, mode 3 \qty{33.3}{\%} and mode 5 \qty{62.2}{\%}.
:::

@fig:chn-middle-start draws the start as the sum of its three modes, and the energies. Most of the energy of this start is in the highest mode.

::: figure fig:chn-middle-start {fig=m2-05-middle-start width=1}
(a) The start of @ex:chn-middle: block 3 is displaced and the others are at zero. (b) The three modes 1, 3 and 5 with the amplitudes $\frac13 y_0$, $-\frac13 y_0$ and $\frac13 y_0$. Add the bars of each block in (b) to get (a). (c) The share of the energy in each mode. The even modes have none.
:::

## The energy of each mode

The energy of the chain is the kinetic energy of the blocks plus the potential energy of the springs. Put @eq:chn-superposition into both. By the orthogonality, all the products of two different modes add up to zero, as in @der:cpl-mode-energy, and the energy is a [sum over the modes]{.idx key="energy!of normal modes"}:
$$ E = \sum_{n=1}^{N} E_n, \qquad E_n = \frac{N + 1}{4}\,m\left(\dot q_n^2 + \omega_n^2 q_n^2\right). $$ {#eq:chn-mode-energy}
Each $E_n$ is the energy of one oscillator, so it stays constant. The blocks pass energy to each other all the time, but the modes never do. For @ex:chn-middle the sum is $\frac{6}{4}\,m\omega_0^2\,\frac19\,(0.268 + 2 + 3.732)\,y_0^2 = \kappa y_0^2$, the energy of the two springs on each side of block 3, each stretched by $y_0$.

## A pluck

Pull block 5 of a chain of 20 masses aside, with the other blocks on two straight lines to the walls, and let go. This is the [plucked string]{.idx key="string!plucked"} of @sec:stw-pluck-point, made of beads. The program `chain` finds the energy of each mode with @eq:chn-coefficients and @eq:chn-mode-energy. Mode 1 has \qty{51.8}{\%} of the energy, and mode 2 has \qty{28.0}{\%}. The four largest shares, of the modes 1, 2, 3 and 6, add up to \qty{90.6}{\%}. To reach 99 percent we need the 14 largest. @fig:chn-pluck-energy shows the shares.

::: figure fig:chn-pluck-energy {fig=m2-05-pluck-energy width=0.9}
The share of the energy in each of the 20 modes of a chain of 20 masses plucked at block 5, from the program `chain`, on a logarithmic scale. Mode 1 has more than half. Modes 4, 8, 13 and 17 have little, because block 5 lies near one of their zeros.
:::

A smooth start, with no sharp corner, puts most of its energy in the low modes. The corner at block 5 needs short waves, so the high modes have some energy too. @fig:chn-pluck-motion shows the motion that follows. The corner splits into two corners that run along the chain and reflect at the walls. The mode energies add up to the energy of the start to $2 \times 10^{-15}$. The program also moves each block step by step with Newton's law, and the two motions agree to $2 \times 10^{-7}$ over one period of mode 1.

::: figure fig:chn-pluck-motion {fig=m2-05-pluck-motion width=1 interactive=chn-pluck}
The chain of 20 masses plucked at block 5, at six times from the start to half a period of mode 1, from the program `chain`. The curves are drawn through the blocks. The sharp corner of the start splits into two corners that move apart. On the site, the reader pulls any block and lets it go, and a bar chart shows the mode energies.
:::

::: check chk:chn-three-start
A chain of three masses starts at rest with $y_1 = \qty{1.0}{cm}$ and $y_2 = y_3 = 0$. (a) Find $q_1(0)$, $q_2(0)$ and $q_3(0)$. (b) Which mode has the largest share of the energy?
:::

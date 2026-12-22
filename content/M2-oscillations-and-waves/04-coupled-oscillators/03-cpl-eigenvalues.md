---
title: The eigenvalue problem
---

Put a second block on top of one of the two blocks, and the mirror of @sec:cpl-normal-modes no longer helps. The two sides are now different. With two different masses or two different outer springs there is no symmetry to give us the modes, and they are not $x_1 = \pm x_2$. In this section we find the modes of any two coupled oscillators with one method. The same method works for three, ten or a thousand masses, and Chapter 5 uses it for a chain.

## The equations as matrices

Let block 1 have the mass $m_1$ and the outer spring $k_1$, and block 2 the mass $m_2$ and the outer spring $k_2$. The coupling spring $k_\mathrm{c}$ joins them. The forces are those of @sec:cpl-equations, and Newton's second law gives
$$ m_1\ddot x_1 = -(k_1 + k_\mathrm{c})\,x_1 + k_\mathrm{c}x_2, \qquad m_2\ddot x_2 = k_\mathrm{c}x_1 - (k_2 + k_\mathrm{c})\,x_2. $$
Put the displacements in a column $\mathbf{x} = (x_1, x_2)$. Then the two equations are one equation of matrices:
$$ \mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}, \qquad \mathsf{M} = \begin{pmatrix} m_1 & 0 \\ 0 & m_2 \end{pmatrix}, \qquad \mathsf{K} = \begin{pmatrix} k_1 + k_\mathrm{c} & -k_\mathrm{c} \\ -k_\mathrm{c} & k_2 + k_\mathrm{c} \end{pmatrix}. $$ {#eq:cpl-matrix}

::: definition def:cpl-stiffness-matrix (Stiffness matrix and mass matrix)
For a system of coupled masses with the displacements $\mathbf{x}$, the **stiffness matrix** $\mathsf{K}$ gives the forces of the springs, $\mathbf{F} = -\mathsf{K}\mathbf{x}$. Its entry $\mathsf{K}_{ij}$ is the force on mass $i$, with the sign changed, when mass $j$ moves by a unit distance and the other masses stay at equilibrium. The [mass matrix]{.idx} $\mathsf{M}$ has the masses on its diagonal. The equation of motion is $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$.
:::

The letters $\mathsf{K}$ and $\mathsf{M}$ are in sans serif type, as matrices are in Math 3.0 A1 Linear Algebra. The italic letters $K$ and $M$ keep their meanings of M1: a kinetic energy and a mass.

When block 2 moves by a unit distance to the right, the coupling spring is stretched by that distance, and it pulls block 1 to the right with the force $k_\mathrm{c}$. So $\mathsf{K}_{12} = -k_\mathrm{c}$. When block 1 moves by a unit distance to the right, the same spring is compressed by that distance, and it pushes block 2 to the right with the same force. So $\mathsf{K}_{21} = -k_\mathrm{c}$ too. One spring acts on its two ends with forces of the same size. So $\mathsf{K}_{12} = \mathsf{K}_{21}$, and the stiffness matrix is symmetric. This is not a property of these springs only. It holds whenever the forces come from a potential energy, as M3 Analytical Mechanics shows.

::: check chk:cpl-matrix
Write $\mathsf{K}$ and $\mathsf{M}$ for two blocks of \qty{0.20}{kg} and \qty{0.30}{kg}, with outer springs of \qty{10}{N/m} and \qty{20}{N/m} and a coupling spring of \qty{5}{N/m}.
:::

## The condition for a mode

In a normal mode, both blocks oscillate with one angular frequency and one phase constant, up to a sign. So we try
$$ \mathbf{x}(t) = \mathbf{a}\cos(\omega t - \varphi), $$
where the column $\mathbf{a} = (a_1, a_2)$ gives the shape of the mode: the ratio of the two amplitudes, and their signs. Then $\ddot{\mathbf{x}} = -\omega^2\mathbf{x}$, and @eq:cpl-matrix becomes $-\omega^2\mathsf{M}\mathbf{a}\cos(\omega t - \varphi) = -\mathsf{K}\mathbf{a}\cos(\omega t - \varphi)$ at all times, so
$$ (\mathsf{K} - \omega^2\mathsf{M})\,\mathbf{a} = \mathbf{0}. $$ {#eq:cpl-eigen}

This is a pair of linear equations for $a_1$ and $a_2$, with no term on the right. The answer $\mathbf{a} = \mathbf{0}$ always works, but it is no motion. A set of linear equations with a square matrix has an answer other than zero only when the [determinant]{.idx} of the matrix is zero (Math 3.0 A1 Linear Algebra). So the normal frequencies are the roots of
$$ \det(\mathsf{K} - \omega^2\mathsf{M}) = 0. $$ {#eq:cpl-det}
For two masses, @eq:cpl-det is a quadratic equation in $\omega^2$, with two roots $\omega_1^2$ and $\omega_2^2$. For each root, @eq:cpl-eigen gives the ratio $a_2/a_1$, the shape of that mode. When all masses are equal, $\mathsf{M} = m\mathsf{I}$, and @eq:cpl-eigen reads $\mathsf{K}\mathbf{a} = m\omega^2\mathbf{a}$. Then the shapes are the [eigenvectors]{.idx key="eigenvector"} of $\mathsf{K}$, and $m\omega^2$ are its [eigenvalues]{.idx key="eigenvalue"}.

::: derivation der:cpl-eigen (The modes of the symmetric system as eigenvectors)
For two equal blocks with equal outer springs, $\mathsf{M} = m\mathsf{I}$, and
$$ \det(\mathsf{K} - m\omega^2\mathsf{I}) = (k + k_\mathrm{c} - m\omega^2)^2 - k_\mathrm{c}^2 = 0 , $$
so $k + k_\mathrm{c} - m\omega^2 = \pm k_\mathrm{c}$, and the two eigenvalues of $\mathsf{K}$ are
$$ m\omega_1^2 = k, \qquad m\omega_2^2 = k + 2k_\mathrm{c}. $$
For $m\omega_1^2 = k$, the first row of @eq:cpl-eigen is $k_\mathrm{c}a_1 - k_\mathrm{c}a_2 = 0$, so $\mathbf{a} = (1, 1)$. For $m\omega_2^2 = k + 2k_\mathrm{c}$, it is $-k_\mathrm{c}a_1 - k_\mathrm{c}a_2 = 0$, so $\mathbf{a} = (1, -1)$. These are the two modes of @sec:cpl-normal-modes, with $\omega_1^2 = k/m$ and $\omega_2^2 = (k + 2k_\mathrm{c})/m$.
:::

::: lean der:cpl-eigen
Lean checks this derivation for any real $k$ and $k_\mathrm{c}$, with $\lambda = m\omega^2$ and the stiffness matrix $\mathsf{K}$ of the symmetric system. It shows that $\det(\mathsf{K} - \lambda\mathsf{I}) = (k + k_\mathrm{c} - \lambda)^2 - k_\mathrm{c}^2$, and that this is zero exactly when $\lambda = k$ or $\lambda = k + 2k_\mathrm{c}$. It shows that $(1, 1)$ and $(1, -1)$ are eigenvectors for these eigenvalues. For $k_\mathrm{c} \ne 0$, it also shows that each eigenvector for $k$ has $a_2 = a_1$ and each eigenvector for $k + 2k_\mathrm{c}$ has $a_2 = -a_1$. Lean also checks @der:cpl-orthogonal, for any number of masses and any symmetric $\mathsf{K}$ and $\mathsf{M}$. It shows $(\omega_1^2 - \omega_2^2)\,\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$, and $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$ when $\omega_1^2 \ne \omega_2^2$.
:::

@fig:cpl-determinant draws the determinant against $\omega^2$ for the blocks of @ex:cpl-modes. It is a parabola that crosses zero at the two normal frequencies. A stronger coupling moves the second zero up and leaves the first zero where it is.

::: figure fig:cpl-determinant {fig=m2-04-determinant width=1}
The determinant $D = \det(\mathsf{K} - \omega^2\mathsf{M})$ against $\omega^2$ for two blocks of \qty{0.5}{kg} with outer springs of \qty{50}{N/m}. The coupling spring has $k_\mathrm{c} = \qty{5}{N/m}$, \qty{10}{N/m} or \qty{20}{N/m}. The zeros are at $\omega^2 = k/m$ for all three, and at $(k + 2k_\mathrm{c})/m$.
:::

The method has five steps:

1. Write the matrices $\mathsf{K}$ and $\mathsf{M}$ from the springs and the masses.
2. Solve $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ for the normal frequencies.
3. For each frequency, solve @eq:cpl-eigen for the shape $\mathbf{a}$ of the mode.
4. Write the general motion as a sum of the modes, each with its own amplitude and phase constant.
5. Find the amplitudes and the phase constants from the start.

## Unequal masses

::: example ex:cpl-unequal (Two blocks of 1 kg and 2 kg)
Two blocks of $m_1 = \qty{1.0}{kg}$ and $m_2 = \qty{2.0}{kg}$ are joined by three equal springs of $k = \qty{100}{N/m}$, with $k_1 = k_2 = k_\mathrm{c} = k$. Find the normal frequencies and the shapes of the modes.

The matrices are $\mathsf{K} = \begin{pmatrix} 200 & -100 \\ -100 & 200 \end{pmatrix}\,\mathrm{N/m}$ and $\mathsf{M} = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}\,\mathrm{kg}$. Let $\lambda$ be the number $\omega^2$ in $\mathrm{s^{-2}}$. Then @eq:cpl-det reads $(200 - \lambda)(200 - 2\lambda) - 100^2 = 0$, or $\lambda^2 - 300\lambda + 15\,000 = 0$, so $\lambda = 150 \mp \sqrt{7500} = 150 \mp 86.6$. The two normal frequencies are $\omega_1 = \sqrt{63.4}\ \mathrm{rad/s} = \qty{7.96}{rad/s}$ and $\omega_2 = \sqrt{236.6}\ \mathrm{rad/s} = \qty{15.4}{rad/s}$. The first row of @eq:cpl-eigen gives $a_2/a_1 = (200 - \lambda)/100$. So mode 1 has $a_2/a_1 = 1.37$: both blocks move the same way, and the heavy block moves more. Mode 2 has $a_2/a_1 = -0.37$: the blocks move in opposite directions, and the light block moves almost three times as far as the heavy one. The exact ratios are $(1 \pm \sqrt3)/2$.
:::

In both modes the heavy block and the light block move with the same frequency. The shapes are no longer $(1, \pm1)$, and they are not at right angles in the plane of $x_1$ and $x_2$. Their dot product is $1 + (1.366)(-0.366) = 0.50$, and the angle between them is $73.9^\circ$.

## The modes are orthogonal

The shapes of the modes are [orthogonal]{.idx key="orthogonality!of normal modes"} in another sense. Weight each product by the mass of its block: $a_1 b_1 m_1 + a_2 b_2 m_2 = (1)(1)(1) + (1.366)(-0.366)(2) = 0$. In matrices, $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$. This is true for any two modes with different frequencies.

::: derivation der:cpl-orthogonal (The modes are orthogonal with the weight of the masses)
Let $\mathbf{a}$ and $\mathbf{b}$ be the shapes of two modes, with $\mathsf{K}\mathbf{a} = \omega_1^2\mathsf{M}\mathbf{a}$ and $\mathsf{K}\mathbf{b} = \omega_2^2\mathsf{M}\mathbf{b}$. Multiply the first equation on the left by $\mathbf{b}^\mathsf{T}$ and the second by $\mathbf{a}^\mathsf{T}$:
$$ \mathbf{b}^\mathsf{T}\mathsf{K}\mathbf{a} = \omega_1^2\,\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{a}, \qquad \mathbf{a}^\mathsf{T}\mathsf{K}\mathbf{b} = \omega_2^2\,\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b}. $$
Both matrices are symmetric, so $\mathbf{b}^\mathsf{T}\mathsf{K}\mathbf{a} = \mathbf{a}^\mathsf{T}\mathsf{K}\mathbf{b}$ and $\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{a} = \mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b}$. Subtract the two equations:
$$ (\omega_1^2 - \omega_2^2)\,\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0. $$
When $\omega_1 \neq \omega_2$, this gives $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$.
:::

@fig:cpl-unequal-modes shows the two shapes of @ex:cpl-unequal. In the plane of $x_1$ and $x_2$ they make an angle of $73.9^\circ$. In the plane of $\sqrt{m_1}\,x_1$ and $\sqrt{m_2}\,x_2$, the products carry the weight of the masses, and the same two shapes are at right angles.

::: figure fig:cpl-unequal-modes {fig=m2-04-unequal-modes width=1}
The shapes of the two modes of @ex:cpl-unequal, $\mathbf{a} = (1, 1.37)$ and $\mathbf{b} = (1, -0.37)$. (a) In the plane of $x_1$ and $x_2$, the angle between them is $73.9^\circ$. (b) In the plane of $\sqrt{m_1}\,x_1$ and $\sqrt{m_2}\,x_2$, the angle is $90^\circ$.
:::

The orthogonality gives the amplitudes of the modes at once. Let the blocks start at rest at $\mathbf{x}(0)$. Then $\mathbf{x}(t) = c_1\mathbf{a}\cos\omega_1 t + c_2\mathbf{b}\cos\omega_2 t$, and at $t = 0$, $\mathbf{x}(0) = c_1\mathbf{a} + c_2\mathbf{b}$. Multiply on the left by $\mathbf{a}^\mathsf{T}\mathsf{M}$. The term in $\mathbf{b}$ goes to zero, and
$$ c_1 = \frac{\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0)}{\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a}}, \qquad c_2 = \frac{\mathbf{b}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0)}{\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{b}}. $$ {#eq:cpl-coefficients}
This is how a [Fourier coefficient]{.idx} is found in Chapter 8, with a sum over many masses in place of two.

::: check chk:cpl-coefficients
The blocks of @ex:cpl-unequal start at rest with $x_1 = 0$ and $x_2 = \qty{1.0}{cm}$. Find $c_1$ and $c_2$ from @eq:cpl-coefficients, and check that $c_1\mathbf{a} + c_2\mathbf{b} = \mathbf{x}(0)$.
:::

The method of this section does not depend on the number of masses. For $N$ masses, $\mathsf{K}$ and $\mathsf{M}$ are $N \times N$ matrices, @eq:cpl-det has $N$ roots, and there are $N$ normal modes, orthogonal with the weight of the masses. Chapter 5 finds them for a chain of equal masses. M3 Analytical Mechanics writes $\mathsf{K}$ and $\mathsf{M}$ from the potential and the kinetic energy of any system near a [stable equilibrium]{.idx key="equilibrium!stable"}, with angles and other coordinates in place of displacements.

::: simulation sim:cpl-chain (Normal modes from the matrices) {sim=chain}
The program `chain` finds the normal modes of masses joined by springs as the eigenvalues and the eigenvectors of a matrix made from $\mathsf{K}$ and $\mathsf{M}$. It also moves the masses, both as a sum of modes and step by step. Its test with two equal masses gives $\sqrt{k/m}$ in phase and $\sqrt{(k + 2k_\mathrm{c})/m}$ in opposite phase, to the round-off of the computer. You set the masses, the spring constants and the number of masses. Chapter 5 uses the same program for chains of many masses.
:::

---
title: The normal modes
---

The equations @eq:sml-linear tie every shift to every other one, through $\mathsf{M}$, through $\mathsf{K}$, or through both. Yet a system near a balance can move in simple patterns, in which all its parts swing at one frequency and pass the balance together. M2 called them the normal modes and found them for blocks and springs. This section finds them for any mass matrix. It also shows that their frequencies are real at a stable balance, and that a mass matrix with cross terms changes what "orthogonal" means.

## The condition for a mode

A [[normal-mode]] is a motion in which every shift is a cosine with the same frequency and the same phase,

$$ \boldsymbol\eta(t) = \mathbf{a}\cos(\omega t - \varphi) . $$

The column $\mathbf{a}$ is the shape of the mode. Put this trial into @eq:sml-linear. The second derivative gives $-\omega^2$ times the trial, and the cosine is a common factor:

$$ (\mathsf{K} - \omega^2\mathsf{M})\,\mathbf{a} = \mathbf{0} . $$ {#eq:sml-mode}

This is the eigenvalue problem @eq:eig-generalized of F3, for two symmetric matrices (math3:A2). It has a shape $\mathbf{a} \neq \mathbf{0}$ only if the matrix in brackets has no inverse, so

$$ \det(\mathsf{K} - \omega^2\mathsf{M}) = 0 . $$ {#eq:sml-det}

For $n$ coordinates this is a polynomial of degree $n$ in $\omega^2$, with $n$ roots. Each root fixes a shape, up to a factor. M2 used the same steps with masses on the diagonal. Nothing in them needs $\mathsf{M}$ to be diagonal, so they work for the rulers, the molecule and every system of this chapter.

## Real frequencies at a stable balance

A polynomial can have complex roots. A mode with a complex $\omega^2$ would grow or die away by itself, with no friction in the model. The energies rule that out.

::: derivation der:sml-real-frequencies (The frequencies are real at a stable balance)
Let $\mathbf{a}$ solve @eq:sml-mode, and let $\mathbf{a}^*$ be its complex conjugate, in case $\mathbf{a}$ is complex. Multiply @eq:sml-mode on the left by the row $\mathbf{a}^{*\mathsf{T}}$:
$$ \mathbf{a}^{*\mathsf{T}}\mathsf{K}\,\mathbf{a} = \omega^2\,\mathbf{a}^{*\mathsf{T}}\mathsf{M}\,\mathbf{a} . $$
For a real symmetric matrix $\mathsf{S}$, the number $\mathbf{a}^{*\mathsf{T}}\mathsf{S}\,\mathbf{a}$ equals its own conjugate, so it is real. Write $\mathbf{a} = \mathbf{u} + \mathrm{i}\mathbf{v}$ with real $\mathbf{u}$ and $\mathbf{v}$. Then it is $\mathbf{u}^\mathsf{T}\mathsf{S}\,\mathbf{u} + \mathbf{v}^\mathsf{T}\mathsf{S}\,\mathbf{v}$. For $\mathsf{M}$ this is greater than zero, because $\mathsf{M}$ is positive. So
$$ \omega^2 = \frac{\mathbf{u}^\mathsf{T}\mathsf{K}\,\mathbf{u} + \mathbf{v}^\mathsf{T}\mathsf{K}\,\mathbf{v}}{\mathbf{u}^\mathsf{T}\mathsf{M}\,\mathbf{u} + \mathbf{v}^\mathsf{T}\mathsf{M}\,\mathbf{v}} $$
is real. If $\mathsf{K}$ is positive too, the top is greater than zero, and so is $\omega^2$.
:::

So at a stable balance all $n$ values of $\omega^2$ are real and positive, and each mode is a true oscillation. The shapes can then be taken real. For a real shape the result reads

$$ \omega^2 = \frac{\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{a}}{\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a}} , $$ {#eq:sml-quotient}

twice the potential energy over twice the kinetic energy per unit $\omega^2$, both for the shape $\mathbf{a}$. If $\mathsf{K}$ has a direction in which $U$ falls, at least one $\omega^2$ is negative. Then $\omega$ is imaginary, and the shift in that mode grows like an exponential. The second half of this chapter meets such a balance on a turning hoop.

## Orthogonal with a weight

M2 showed in @der:cpl-orthogonal that two modes with different frequencies obey $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{b} = 0$. The proof used only that $\mathsf{K}$ and $\mathsf{M}$ are symmetric. So it holds for any mass matrix, and then @eq:sml-mode gives $\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{b} = \omega_b^2\,\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{b} = 0$ as well. Two modes are orthogonal with the weight $\mathsf{M}$, and also with the weight $\mathsf{K}$.

For masses on the diagonal, M2 drew the shapes in the plane of $\sqrt{m_1}\,x_1$ and $\sqrt{m_2}\,x_2$, where they meet at right angles. With cross terms in $\mathsf{M}$ no such scale of each axis works, and the weight must be used as it stands.

::: example ex:sml-ruler-shapes (Are the modes of the rulers orthogonal?)
*Problem.* @ex:lag-ruler-modes found the shapes $\mathbf{a} = (1, 1.43)$ and $\mathbf{b} = (1, -2.10)$ for the double pendulum of rulers, in the angles $(\theta_1, \theta_2)$. Find their plain product $\mathbf{a}^\mathsf{T}\mathbf{b}$ and their product with the weight $\mathsf{M}$ of @ex:sml-rulers-matrices.

*Solution.* The plain product is $1 + 1.43 \times (-2.10) = -2.00$, far from zero. The arrows make an angle of $119.6^\circ$ in the plane of the two angles. With the weight, use $6\mathsf{M}/(ml^2)$, the matrix with rows $(8, 3)$ and $(3, 2)$:
$$ \mathbf{a}^\mathsf{T}\begin{pmatrix} 8 & 3 \\ 3 & 2 \end{pmatrix}\mathbf{b} = 8 + 3(-2.10) + 3(1.43) + 2(1.43)(-2.10) = 8 - 6.30 + 4.29 - 6.01 = -0.02 . $$
Each term is of order 5, so $-0.02$ is zero to the three figures of the shapes. With the exact shapes $1.4305$ and $-2.0972$ it is $-0.0002$.

*Check.* The weight $\mathsf{K}$, as $6\mathsf{K}/(mgl)$ with 9 and 3 on its diagonal, gives $9 + 3(1.43)(-2.10) = -0.01$, also zero to the rounding.
:::

The plain product of the two shapes is not zero, and nothing is wrong. The two angles do not carry the same masses. In configuration space the measure of "at right angles" is the kinetic energy, not the plain product.

## A mode from orthogonality

Orthogonality is more than a check. If $n - 1$ shapes are known, the last one is fixed by being orthogonal to all of them. A system with one obvious mode then gives up its second one for free.

::: example ex:sml-pendulums (Two unequal pendulums)
*Problem.* Two pendulums of the same length $l = \qty{0.50}{m}$ hang side by side, with bobs of $m_1 = \qty{0.20}{kg}$ and $m_2 = \qty{0.30}{kg}$. A light spring with $k = \qty{2.0}{N/m}$ joins the bobs, and it is slack when both hang straight down. Find the two modes, with $g = \qty{9.81}{m/s^2}$.

*Solution.* Use the sideways shifts $x_1$ and $x_2$ of the bobs. For small swings
$$ K = \tfrac12 m_1\dot x_1^2 + \tfrac12 m_2\dot x_2^2 , \qquad U = \frac{m_1 g}{2l}\,x_1^2 + \frac{m_2 g}{2l}\,x_2^2 + \tfrac12 k\,(x_2 - x_1)^2 , $$
so $\mathsf{M}$ has $m_1$ and $m_2$ on its diagonal. Let both bobs swing together, with $\mathbf{a} = (1, 1)$. The spring keeps its length, and each bob swings as a lone pendulum at $\omega_1 = \sqrt{g/l} = \qty{4.43}{rad/s}$. Both bobs have this frequency, so this is a mode, for any two masses.

The second shape $\mathbf{b}$ obeys $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{b} = m_1 b_1 + m_2 b_2 = 0$, so $\mathbf{b} = (m_2, -m_1)$. The bobs swing against each other, with $x_2/x_1 = -m_1/m_2 = -0.667$, and $m_1x_1 + m_2x_2 = 0$: their centre of mass stays still. @eq:sml-quotient gives its frequency. The top is $(g/l)(m_1m_2^2 + m_2m_1^2) + k(m_1 + m_2)^2$, and the bottom is $m_1m_2^2 + m_2m_1^2 = m_1m_2(m_1 + m_2)$, so
$$ \omega_2^2 = \frac{g}{l} + \frac{k}{\mu} , \qquad \mu = \frac{m_1m_2}{m_1 + m_2} . $$ {#eq:sml-pendulums}
Here $\mu = \qty{0.12}{kg}$, $k/\mu = \qty{16.67}{s^-2}$ and $g/l = \qty{19.62}{s^-2}$. So $\omega_2^2 = \qty{36.29}{s^-2}$ and $\omega_2 = \qty{6.02}{rad/s}$.

*Check.* For equal masses $\mu = m/2$, and $\omega_2^2 = g/l + 2k/m$, as in @eq:eig-pendulums. Without the pendulums, $g \to 0$, this is the vibration of two masses on one spring, with the reduced mass of @sec:orb-two-body.
:::

::: figure fig:sml-pendulums {fig=m3-06-pendulums width=1}
The two unequal pendulums of @ex:sml-pendulums. (a) The two modes: both bobs in step at \qty{4.43}{rad/s}, and the bobs against each other at \qty{6.02}{rad/s}. In the second the heavy bob moves two thirds as far. (b) The two angular frequencies against the spring constant. The first stays at $\sqrt{g/l}$, and the second rises from it.
:::

@fig:sml-pendulums (b) shows the frequencies as the spring is changed. At $k = 0$ both modes have the frequency of a lone pendulum. Then any two shapes are modes, and orthogonality picks none of them. A spring, however weak, picks the pair of the figure.

## A bound from a guess

The quotient @eq:sml-quotient gives the exact $\omega^2$ for the shape of a mode. F3 called it the Rayleigh quotient, @eq:eig-rayleigh, and used it on any shape. For a shape that is not a mode it still gives a number, and that number is never below the lowest $\omega^2$. Write the guess as a sum of the modes. The weights $\mathsf{M}$ and $\mathsf{K}$ remove all the cross terms, and the quotient becomes a weighted mean of the values $\omega_\alpha^2$. A mean is never below its smallest term, and never above its largest. F3 checked the modes of a tower in this way, with masses on the diagonal of $\mathsf{M}$.

Try it on the rulers. Weld the bolt, so that the two rulers swing as one, with the shape $(1, 1)$. With the matrices of @ex:sml-rulers-matrices, times six, the top is $(g/l)(9 + 3) = 12\,g/l$. The bottom is $8 + 3 + 3 + 2 = 16$. So $\omega^2 \le \tfrac34\,g/l$, and $\omega_1 \le 0.866\sqrt{g/l}$. The exact value is $0.856\sqrt{g/l}$, so a guess with a wrong shape gives the frequency within \qty{1.2}{\%}. The error in $\omega^2$ is of second order in the error of the shape. The welded bolt is a constraint, and a constraint can only raise the lowest frequency.

::: check chk:sml-modes
1. For the double pendulum of point masses in the shifts $x_1$ and $x_2$ of @sec:sml-linearize, find the shape of the slower mode from @eq:sml-mode.
2. A mode has $\omega = \qty{3}{rad/s}$, and its shape $\mathbf{a}$, in metres, gives $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a} = \qty{2}{kg.m^2}$. What is $\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{a}$?
3. In @ex:sml-pendulums, what happens to the second mode when $m_2$ is made much larger than $m_1$?
4. A guess gives the quotient $0.80\,g/l$ for the rulers. What does it tell you about $\omega_1$, and what does it tell you about $\omega_2$?
:::

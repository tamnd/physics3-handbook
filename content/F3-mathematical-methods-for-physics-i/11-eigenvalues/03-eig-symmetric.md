---
title: Symmetric matrices
---

Hold cart 1 of the last section one centimetre to the right, and feel the push on cart 2. Now do it the other way round: hold cart 2 one centimetre to the right, and feel the push on cart 1. The two pushes are equal, because one spring makes them both. So the matrix $\mathsf{K}$ is symmetric, $\mathsf{K}^\mathsf{T} = \mathsf{K}$. The matrix of the sheet is symmetric too. Both gave two real eigenvalues and two eigenvectors at right angles, and that was not luck: every real symmetric matrix does. Many matrices in physics are of this kind, such as the stiffness matrix, the mass matrix and the inertia tensor of @sec:eig-molecules.

## Real eigenvalues, perpendicular eigenvectors

Take a symmetric 2 by 2 matrix with the entries $a$, $b$, $b$ and $d$. For it, @eq:eig-char2 has the roots
$$ \lambda = \frac{a + d}{2} \pm \sqrt{\Big(\frac{a - d}{2}\Big)^2 + b^2} . $$ {#eq:eig-sym2}
The number under the root is a sum of squares, so it is never negative, and both roots are real. They are equal only when $a = d$ and $b = 0$, that is, when the matrix is a multiple of $\mathsf{I}$.

The eigenvectors of two different eigenvalues are at right angles, for a symmetric matrix of any size. Take $\mathsf{A}\mathbf{v}_1 = \lambda_1\mathbf{v}_1$ and $\mathsf{A}\mathbf{v}_2 = \lambda_2\mathbf{v}_2$. Then
$$ \mathbf{v}_2^\mathsf{T}\mathsf{A}\mathbf{v}_1 = \lambda_1\,\mathbf{v}_2^\mathsf{T}\mathbf{v}_1 , \qquad \mathbf{v}_1^\mathsf{T}\mathsf{A}\mathbf{v}_2 = \lambda_2\,\mathbf{v}_1^\mathsf{T}\mathbf{v}_2 . $$
The left sides are transposes of each other, and each is a single number, so they are equal when $\mathsf{A}^\mathsf{T} = \mathsf{A}$. Subtract: $(\lambda_1 - \lambda_2)\,\mathbf{v}_1 \cdot \mathbf{v}_2 = 0$. With $\lambda_1 \ne \lambda_2$ the dot product is zero. M2 gives the same argument for the modes of a chain in @der:cpl-orthogonal. All $n$ eigenvalues are real too, and the notes at the end of the chapter show this with complex vectors.

## A rotation, a stretch and a rotation back

Lay the axes along the eigenvectors, and the map becomes simple. To do this, scale the eigenvectors to length 1, and make them the columns of a matrix $\mathsf{Q}$. The columns are at right angles and of length 1, so $\mathsf{Q}$ is orthogonal, $\mathsf{Q}^\mathsf{T}\mathsf{Q} = \mathsf{I}$, as in @eq:mtx-orthogonal. The $n$ equations $\mathsf{A}\mathbf{v}_i = \lambda_i\mathbf{v}_i$ are one matrix equation, $\mathsf{A}\mathsf{Q} = \mathsf{Q}\mathsf{\Lambda}$, where $\mathsf{\Lambda}$ is the diagonal matrix of the eigenvalues. Multiply on the right by $\mathsf{Q}^\mathsf{T}$:
$$ \mathsf{A} = \mathsf{Q}\,\mathsf{\Lambda}\,\mathsf{Q}^\mathsf{T} . $$ {#eq:eig-spectral}
This is the [spectral theorem]{.idx} for symmetric matrices (math3:A1, Chapter 12). Read from the right, it says how $\mathsf{A}$ acts on a vector. $\mathsf{Q}^\mathsf{T}$ turns the vector so that the eigenvectors lie along the axes. $\mathsf{\Lambda}$ stretches each axis by its eigenvalue. $\mathsf{Q}$ turns back. For the sheet, $\mathsf{Q}$ is the rotation by $45^\circ$, and $\mathsf{\Lambda}$ has the entries 3 and 1. In the turned axes, the [principal axes]{.idx} of $\mathsf{A}$, the map is two plain stretches.

## The energy bowl

The spring energy of the carts in @eq:eig-carts is
$$ U = \tfrac{1}{2}k x_1^2 + \tfrac{1}{2}k(x_2 - x_1)^2 + \tfrac{1}{2}k x_2^2 = \tfrac{1}{2}\,\mathbf{x}^\mathsf{T}\mathsf{K}\,\mathbf{x} . $$ {#eq:eig-energy}
Multiply out $\mathbf{x}^\mathsf{T}\mathsf{K}\mathbf{x}$ to check it: the cross term $-2kx_1x_2$ comes from the two entries $-k$. Over the plane of $(x_1, x_2)$, $U$ is a bowl, and its contours are ellipses, as in @fig:eig-ellipse. These ellipses lie aslant, and the cross term is to blame. So take new axes along the eigenvectors, and write the shift as $\mathbf{x} = q_1\mathbf{v}_1 + q_2\mathbf{v}_2$, that is, $\mathbf{x} = \mathsf{Q}\mathbf{q}$. By @eq:eig-spectral,
$$ U = \tfrac{1}{2}\,\mathbf{q}^\mathsf{T}\mathsf{\Lambda}\,\mathbf{q} = \tfrac{1}{2}\lambda_1 q_1^2 + \tfrac{1}{2}\lambda_2 q_2^2 . $$ {#eq:eig-energy-modes}
The cross term is gone. The kinetic energy $\tfrac{1}{2}m(\dot{x}_1^2 + \dot{x}_2^2) = \tfrac{1}{2}m(\dot{q}_1^2 + \dot{q}_2^2)$ keeps its form, because a turn keeps lengths. So each [[normal coordinate]] $q_i$ is an oscillator of its own, with $m\omega_i^2 = \lambda_i$. The motion of any start is the sum of the two, as in @eq:eig-start-c. @fig:eig-mode-split splits start C of @fig:eig-predict in this way.

::: figure fig:eig-mode-split {fig=f3-11-mode-split width=1}
Start C of @fig:eig-predict split into its modes. (a) The path of the point $(x_1, x_2)$ over \qty{5}{s}, in centimetres, with the two mode axes (accent). It stays inside a square whose sides lie along the axes. (b) The two normal coordinates against time: $q_1$ swings at \qty{1.01}{Hz} and $q_2$ at \qty{1.74}{Hz}, each with the amplitude \qty{0.71}{cm} and a single frequency.
:::


::: figure fig:eig-ellipse {fig=f3-11-ellipse width=1}
The energy bowl of the carts in @ex:eig-carts. (a) Contours of $U$ of @eq:eig-energy over the shifts $x_1$ and $x_2$, at 1, 2, 3 and \qty{4}{mJ}. The axes of the ellipses lie along the mode shapes $(1, 1)$ and $(1, -1)$ (accent). The bowl is shallow along $(1, 1)$, the slow mode, and steep along $(1, -1)$, the fast mode. (b) The same contours over the mode coordinates $q_1$ and $q_2$: upright ellipses, with no cross term.
:::

The contour $U = U_0$ meets the axis of mode $i$ at $q_i = \sqrt{2U_0/\lambda_i}$. So the long axis of each ellipse belongs to the small eigenvalue. For the carts the ratio of the axes is $\sqrt{\lambda_2/\lambda_1} = \sqrt{3}$, the ratio of the two frequencies. Think of a ball in such a bowl. Let go on an axis, it rolls straight through the bottom and back. Let go anywhere else, it does not.

## Close frequencies

The two pendulums of the last section swapped their swing completely. Make one string a little longer, and the swap can fail. The reason is that when two eigenvalues are close, a small change in the matrix turns the eigenvectors a long way. Keep the weak spring of @eq:eig-pendulums between the pendulums, and let their lengths differ a little. Divide $\mathsf{K}$ by $m\omega_0^2$, where $\omega_0^2$ is the mean of the two diagonal entries of $\mathsf{K}/m$:
$$ \frac{1}{m\omega_0^2}\,\mathsf{K} = \begin{pmatrix} 1 + \delta & -c \\ -c & 1 - \delta \end{pmatrix} , $$ {#eq:eig-detuned}
where $\delta$ is the detuning of the two pendulums and $c$ is the coupling. By @eq:eig-sym2 the eigenvalues are $1 \pm \sqrt{\delta^2 + c^2}$. With no coupling they are the two lines $1 \pm \delta$, which cross at $\delta = 0$. With coupling they never meet, and the gap is at least $2c$. This is the [[avoided crossing]] of M2, drawn in @fig:cpl-avoided-crossing.

For $\delta$ much larger than $c$, the eigenvectors are close to $(1, 0)$ and $(0, 1)$. Each mode then lives on one pendulum, and the weak spring hardly matters. For $\delta$ much smaller than $c$, they are close to $(1, 1)$ and $(1, -1)$: each mode is shared almost equally, however weak the spring. That is why the full swap of @ex:eig-beat needs two pendulums of the same length. With $\delta$ larger than $c$, less than half of the energy of the first bob reaches the second.

## When the matrix is not symmetric

Without symmetry, nothing of this is certain. The matrix
$$ \mathsf{B} = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix} $$ {#eq:eig-not-symmetric}
has the trace 3 and the determinant 2, so its eigenvalues are 1 and 2, both real. Its eigenvectors are $(1, 0)$ for $\lambda = 2$ and $(1, -1)$ for $\lambda = 1$, at $45^\circ$ to each other, not $90^\circ$. @fig:eig-not-symmetric shows the map: the circle still becomes an ellipse, but the axes of the ellipse are not the eigenvectors. Other matrices that are not symmetric have complex eigenvalues, as the turn of @eq:eig-rotation does, or too few eigenvectors, as the shear of @exr:eig-shear does. So, before you look for modes, check that $\mathsf{K}$ is symmetric. If it is not, look for a spring that you entered in one place only, or for a lost sign.

::: figure fig:eig-not-symmetric {fig=f3-11-not-symmetric width=1}
A matrix that is not symmetric, $\mathsf{B}$ of @eq:eig-not-symmetric. (a) The unit circle and its image, an ellipse. The two eigenvectors (accent) stay on their lines, but they are at $45^\circ$ to each other, and neither lies along an axis of the ellipse (dashed). (b) For comparison, the symmetric sheet of @eq:eig-sheet: its eigenvectors are the axes of the ellipse.
:::

::: check chk:eig-symmetric
1. Find the eigenvalues of $\begin{pmatrix} 3 & 4 \\ 4 & -3 \end{pmatrix}$ with @eq:eig-sym2, and check that the eigenvectors are at right angles.
2. One eigenvector of a symmetric 2 by 2 matrix is $(3, 4)$. Write down the other without knowing the matrix.
3. In @eq:eig-detuned, take $c = 0.05$ and $\delta = 0.15$. Find the two eigenvalues and the gap between them.
:::

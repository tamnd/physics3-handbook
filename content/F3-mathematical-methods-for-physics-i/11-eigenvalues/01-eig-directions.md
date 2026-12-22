---
title: Directions that do not turn
---

A matrix is a map: it takes each vector to a new vector, as in Chapter 10. Most vectors come out turned as well as stretched. But some directions come out on their own line, only stretched or flipped. These directions and their stretch factors tell you more about the map than its four entries do.

## A sheet that stretches

Take the matrix
$$ \mathsf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} $$ {#eq:eig-sheet}
as a map of a rubber sheet. @fig:eig-sheet draws a circle of radius 1 on the sheet and its image. The circle becomes an ellipse. The vector $(1, 0)$ goes to the first column, $(2, 1)$, so it turns by $27^\circ$. The vector $(0, 1)$ goes to $(1, 2)$ and turns the other way. Between them the vector $(1, 1)/\sqrt{2}$ goes to $(3, 3)/\sqrt{2}$: it stays on its line and is three times as long. The vector $(1, -1)/\sqrt{2}$ goes to itself. These two directions are the long and the short axis of the ellipse.

::: figure fig:eig-sheet {fig=f3-11-sheet width=1 interactive=special-directions}
The map $\mathsf{A}$ of @eq:eig-sheet on a sheet. (a) A unit circle with eight vectors on it. (b) The images of the same vectors, with the originals faint: the circle becomes an ellipse. Six of the eight vectors turn. The two on the lines $y = x$ and $y = -x$ (accent) stay on their lines, stretched by 3 and by 1.
:::

@fig:eig-turn-or-stay follows one vector as it goes round the circle. The angle between the vector and its image is zero at $45^\circ$ and at $135^\circ$, and between these it changes sign. Every other vector is turned toward the line $y = x$, the direction of the larger stretch, and away from the line $y = -x$.

::: figure fig:eig-turn-or-stay {fig=f3-11-turn-or-stay width=1}
Which vectors turn. (a) The angle by which $\mathsf{A}$ of @eq:eig-sheet turns a unit vector, against the angle of the vector, from $0^\circ$ to $180^\circ$. It is zero at $45^\circ$ and $135^\circ$ (accent dots), the two directions that stay on their lines. (b) The stretch $|\mathsf{A}\mathbf{v}|$ of the same unit vectors: 3 at $45^\circ$, the largest, and 1 at $135^\circ$, the smallest.
:::

## Eigenvalues and eigenvectors

A vector $\mathbf{v}$, not zero, that the matrix $\mathsf{A}$ sends along its own line is an [eigenvector]{.idx} of $\mathsf{A}$ (math3:A1, Chapter 8):
$$ \mathsf{A}\mathbf{v} = \lambda\mathbf{v} . $$ {#eq:eig-definition}
The number $\lambda$ is its [eigenvalue]{.idx}. "Eigen" is German for "own": the vector keeps its own direction. For the sheet, $(1, 1)$ has the eigenvalue 3 and $(1, -1)$ the eigenvalue 1.

Three points follow from @eq:eig-definition. Any multiple $c\mathbf{v}$ is an eigenvector with the same $\lambda$, so an eigenvector gives a direction, not a length; we often scale it to length 1. A negative $\lambda$ flips the vector to the other side of the origin, still on its line. And $\lambda = 0$ is allowed: then $\mathsf{A}\mathbf{v} = \mathbf{0}$, and the map squashes that direction flat.

## The characteristic equation

Move $\lambda\mathbf{v}$ to the left of @eq:eig-definition, and write it as $\lambda\mathsf{I}\mathbf{v}$:
$$ (\mathsf{A} - \lambda\mathsf{I})\,\mathbf{v} = \mathbf{0} . $$
This is a linear system with the right side zero. It always has the answer $\mathbf{v} = \mathbf{0}$. It has another answer, not zero, only when the system has no single answer, and by Chapter 10 that happens when the determinant is zero:
$$ \det(\mathsf{A} - \lambda\mathsf{I}) = 0 . $$ {#eq:eig-characteristic}
This is the [characteristic equation]{.idx} of $\mathsf{A}$. For an $n$ by $n$ matrix it is a polynomial equation of degree $n$ in $\lambda$, so the matrix has $n$ eigenvalues, some of which may be equal or complex.

For a 2 by 2 matrix, @eq:mtx-det2 gives
$$ \det\begin{pmatrix} a - \lambda & b \\ c & d - \lambda \end{pmatrix} = \lambda^2 - (a + d)\,\lambda + (ad - bc) = 0 . $$ {#eq:eig-char2}
The sum $a + d$ of the diagonal entries is the [trace]{.idx} of the matrix, $\operatorname{tr}\mathsf{A}$. So the equation is $\lambda^2 - (\operatorname{tr}\mathsf{A})\,\lambda + \det\mathsf{A} = 0$. The sum of its two roots is the trace, and their product is the determinant. @sec:eig-checks uses this as a check for matrices of any size.

Once you have an eigenvalue, put it back into $(\mathsf{A} - \lambda\mathsf{I})\mathbf{v} = \mathbf{0}$. The rows of this system are multiples of each other, so one row gives the direction of $\mathbf{v}$.

::: example ex:eig-two-by-two (The eigenvalues of the sheet)
Find the eigenvalues and eigenvectors of $\mathsf{A}$ in @eq:eig-sheet.

*Estimate.* @fig:eig-sheet suggests a stretch by 3 along $y = x$ and by 1 along $y = -x$.

*Eigenvalues.* The trace is $2 + 2 = 4$ and the determinant is $2 \times 2 - 1 \times 1 = 3$. @eq:eig-char2 gives $\lambda^2 - 4\lambda + 3 = (\lambda - 1)(\lambda - 3) = 0$, so $\lambda_1 = 1$ and $\lambda_2 = 3$.

*Eigenvectors.* For $\lambda_1 = 1$ the first row of $\mathsf{A} - \mathsf{I}$ reads $v_1 + v_2 = 0$, so $\mathbf{v}_1 = (1, -1)/\sqrt{2}$. For $\lambda_2 = 3$ it reads $-v_1 + v_2 = 0$, so $\mathbf{v}_2 = (1, 1)/\sqrt{2}$.

*Check.* $\mathsf{A}(1, 1) = (3, 3)$ and $\mathsf{A}(1, -1) = (1, -1)$. The sum $1 + 3$ is the trace 4, and the product $1 \times 3$ is the determinant 3. The dot product of the two eigenvectors is zero: they are at right angles, the axes of the ellipse.
:::

## A map with no special direction

A turn has no direction that stays on its line, unless it turns by $0^\circ$ or $180^\circ$. The rotation $\mathsf{R}(\theta)$ of @eq:mtx-rotation has the trace $2\cos\theta$ and the determinant 1, so @eq:eig-char2 gives
$$ \lambda^2 - 2\lambda\cos\theta + 1 = 0 , \qquad \lambda = \cos\theta \pm i\sin\theta = \mathrm{e}^{\pm i\theta} . $$ {#eq:eig-rotation}
For $\theta = 30^\circ$ the roots are complex, and no real vector is an eigenvector. @fig:eig-char-poly plots the two characteristic polynomials. The parabola of the sheet crosses zero at 1 and 3. The parabola of the turn stays above zero. Its complex roots $\mathrm{e}^{\pm i\theta}$ are the turn written as a multiplication of complex numbers, as in Chapter 1.

::: figure fig:eig-char-poly {fig=f3-11-char-poly width=0.8}
The characteristic polynomial $p(\lambda) = \det(\mathsf{A} - \lambda\mathsf{I})$ of two maps. The sheet of @eq:eig-sheet (accent) gives $\lambda^2 - 4\lambda + 3$, which crosses zero at the eigenvalues 1 and 3 (dots). The turn by $30^\circ$ gives $\lambda^2 - 1.732\,\lambda + 1$ (dashed), which has its lowest value 0.25 at $\lambda = 0.866$ and never reaches zero: no real eigenvalue.
:::

## Larger matrices

For a 3 by 3 matrix, @eq:eig-characteristic is a cubic. You can find its roots by hand when the matrix has many zeros, as in @exr:eig-three-masses. For larger matrices, programs do not solve the polynomial at all. They turn the matrix step by step until it is diagonal, and read the eigenvalues off the diagonal. The program `sims/M2/chain` of M2 does this with the rotations of Jacobi, and the package `examples/F3/towermodes` does it for the towers of @sec:eig-tower. In Python, `numpy.linalg.eigh` does the same for a symmetric matrix.

::: check chk:eig-directions
1. Is $(2, 1)$ an eigenvector of $\begin{pmatrix} 4 & -2 \\ 1 & 1 \end{pmatrix}$? If it is, find its eigenvalue.
2. Find the eigenvalues of $\begin{pmatrix} 5 & 0 \\ 0 & -2 \end{pmatrix}$ without a calculation, and say what the map does to the sheet.
3. A matrix has the trace 7 and the determinant 10. Find its eigenvalues.
:::

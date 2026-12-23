---
title: Matrices as maps
---

Open a door by $30^\circ$, and every point of it moves to a new place. Points near the edge move far and points near the hinge only a little, but one small table of numbers tells you where each point goes. That table is a matrix. In this section we read a matrix as a map, which takes a vector $\mathbf{x}$ and gives a new vector $\mathsf{A}\mathbf{x}$. Two maps in a row give the product of two matrices. A rotation, like that of the door, is a map that keeps each length.

## Matrix times vector

Write the columns of a 2 by 2 matrix as the vectors $\mathbf{a}_1$ and $\mathbf{a}_2$. Then @eq:mtx-matrix-vector says
$$ \mathsf{A}\mathbf{x} = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = x_1 \begin{pmatrix} A_{11} \\ A_{21} \end{pmatrix} + x_2 \begin{pmatrix} A_{12} \\ A_{22} \end{pmatrix} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 . $$ {#eq:mtx-columns}
So $\mathsf{A}\mathbf{x}$ is a combination of the columns of $\mathsf{A}$, with the entries of $\mathbf{x}$ as the weights. The unit vector $\hat{\mathbf{x}} = (1, 0)$ goes to the first column, and $\hat{\mathbf{y}} = (0, 1)$ goes to the second. So the columns tell you where the map sends the axes, as in @fig:mtx-matvec.

::: figure fig:mtx-matvec {fig=f3-10-matvec width=1}
A matrix as a map. (a) The columns $\mathbf{a}_1 = (2, 1)$ and $\mathbf{a}_2 = (-1, 1)$ of the matrix $\mathsf{A}$, with the grid that they make. The vector $\mathbf{x} = (1, 2)$ goes to $\mathsf{A}\mathbf{x} = 1\,\mathbf{a}_1 + 2\,\mathbf{a}_2 = (0, 3)$. (b) The unit grid and the vector $\mathbf{x}$ before the map.
:::

This gives a second way to see the system $\mathsf{A}\mathbf{x} = \mathbf{b}$: you look for the weights that combine the columns of $\mathsf{A}$ into $\mathbf{b}$. If two columns in the plane do not lie along one line, they reach every $\mathbf{b}$, and in one way only. If they lie along one line, they reach only the points of that line. These are the cases of @fig:mtx-lines, seen from the columns.

## The product of two matrices

Often one map follows another: you turn a thing and then stretch it. Apply the map $\mathsf{B}$ and then the map $\mathsf{A}$, and the vector $\mathbf{x}$ goes first to $\mathsf{B}\mathbf{x}$ and then to $\mathsf{A}(\mathsf{B}\mathbf{x})$. The two maps together are also a matrix, the product $\mathsf{A}\mathsf{B}$. Its column $j$ is $\mathsf{A}$ times the column $j$ of $\mathsf{B}$, and its entries are
$$ (\mathsf{A}\mathsf{B})_{ij} = \sum_k A_{ik}\, B_{kj} . $$ {#eq:mtx-product}
Each entry is the dot product of a row of $\mathsf{A}$ with a column of $\mathsf{B}$. Read the product from the right: $\mathsf{A}\mathsf{B}$ means "first $\mathsf{B}$, then $\mathsf{A}$", because the matrix nearest to $\mathbf{x}$ acts first.

Now look again at @fig:mtx-predict. The quarter turn and the stretch are
$$ \mathsf{R} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , \qquad \mathsf{S} = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix} , \qquad \mathsf{S}\mathsf{R} = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix} , \qquad \mathsf{R}\mathsf{S} = \begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix} . $$ {#eq:mtx-order}
The two products differ, and so do the two flags. In (b) the turn puts the pole of the flag along $x$, and then the stretch doubles it. In (c) the stretch comes first, while the pole still stands along $y$, so the pole keeps its length and only the cloth gets longer. The student of the prediction is wrong: for matrices, $\mathsf{A}\mathsf{B}$ and $\mathsf{B}\mathsf{A}$ are in general not equal. The order does not matter in a few cases, such as two turns about one point or two stretches along the same axes.

## Rotations in the plane

To find the matrix of a turn, you only need to know where the two axes go. A counterclockwise turn by the angle $\theta$ sends $\hat{\mathbf{x}}$ to $(\cos\theta, \sin\theta)$ and $\hat{\mathbf{y}}$ to $(-\sin\theta, \cos\theta)$, and these are the columns:
$$ \mathsf{R}(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} . $$ {#eq:mtx-rotation}
Two turns in a row should add their angles, and they do. Multiply out $\mathsf{R}(\alpha)\mathsf{R}(\beta)$ by @eq:mtx-product and use @eq:vec-addition-formulas: the product is $\mathsf{R}(\alpha + \beta)$. This is the multiplication of complex numbers of @eq:vec-product, written with matrices. @fig:mtx-rotation-square shows a turn by $30^\circ$.

::: figure fig:mtx-rotation-square {fig=f3-10-rotation-square width=1}
A turn by $30^\circ$ in the plane. (a) A square of side 2 (grey) and its image under $\mathsf{R}(30^\circ)$ (accent). The sides and the diagonals keep their lengths. (b) The vector $\mathbf{v} = (3.0, 4.0)$ and its image $\mathsf{R}\mathbf{v} = (0.598, 4.964)$, both of the length 5.
:::

::: example ex:mtx-rotate (A turn by 30 degrees)
Turn the vector $\mathbf{v} = 3.0\,\hat{\mathbf{x}} + 4.0\,\hat{\mathbf{y}}$ by $30^\circ$ counterclockwise, and check its length.

*Estimate.* $\mathbf{v}$ makes the angle $53^\circ$ with the $x$ axis. After the turn it makes $83^\circ$, nearly along $y$, so its $x$ part is small and its $y$ part is close to 5.

*Map.* With $\cos 30^\circ = 0.8660$ and $\sin 30^\circ = 0.5000$, @eq:mtx-rotation gives
$$ \mathsf{R}\mathbf{v} = \begin{pmatrix} 0.8660 \times 3.0 - 0.5000 \times 4.0 \\ 0.5000 \times 3.0 + 0.8660 \times 4.0 \end{pmatrix} = \begin{pmatrix} 0.598 \\ 4.964 \end{pmatrix} . $$

*Check.* The length is $\sqrt{0.598^2 + 4.964^2} = \sqrt{0.358 + 24.642} = 5.000$, the length of $\mathbf{v}$. The angle is $\arctan(4.964/0.598) = 83.1^\circ$, as estimated.
:::

## Rotations in space

In space a rotation turns about an axis, as the door turns about the line of its hinges. A turn by $\theta$ about the $z$ axis changes $x$ and $y$ as in the plane and keeps $z$:
$$ \mathsf{R}_z(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:mtx-rotation-z}
A turn about the $x$ axis has the same form in the rows and columns of $y$ and $z$. Any rotation of a rigid body is a product of such turns. In space the order of two turns matters, and you can see it with a book. Lay it flat, turn it by $90^\circ$ about a vertical axis and then by $90^\circ$ about the line from left to right. Start again and do the two turns in the other order: the book ends in another position. @fig:mtx-rotation-cube does this with a cube. The two results are different, but in each the edges keep the length 1 and the diagonal keeps $\sqrt{3}$.

::: figure fig:mtx-rotation-cube {fig=f3-10-rotation-cube width=1 interactive=rotation}
Rotations of a cube of side 1 with one corner at the origin. (a) First a turn by $40^\circ$ about $z$, then a turn by $30^\circ$ about $x$: the image is $\mathsf{R}_x\mathsf{R}_z$ times each corner (accent). (b) The same two turns in the other order, $\mathsf{R}_z\mathsf{R}_x$. The images differ, and each edge keeps its length 1. The grey cube is the start.
:::

## Lengths, the transpose and the inverse

A door does not grow when you open it. To see from the numbers of a matrix that it keeps lengths, you need one more tool. The transpose $\mathsf{A}^\mathsf{T}$ of a matrix has the rows of $\mathsf{A}$ as its columns: $(\mathsf{A}^\mathsf{T})_{ij} = A_{ji}$. The transpose of a column $\mathbf{x}$ is the row $\mathbf{x}^\mathsf{T}$, and the dot product is $\mathbf{x} \cdot \mathbf{y} = \mathbf{x}^\mathsf{T}\mathbf{y}$. From @eq:mtx-product, $(\mathsf{A}\mathsf{B})^\mathsf{T} = \mathsf{B}^\mathsf{T}\mathsf{A}^\mathsf{T}$. So, if $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{I}$, the square of the length of $\mathsf{R}\mathbf{x}$ is
$$ (\mathsf{R}\mathbf{x})^\mathsf{T}(\mathsf{R}\mathbf{x}) = \mathbf{x}^\mathsf{T}\,\mathsf{R}^\mathsf{T}\mathsf{R}\,\mathbf{x} = \mathbf{x}^\mathsf{T}\mathbf{x} . $$ {#eq:mtx-orthogonal}
Here $\mathsf{I}$ is the identity matrix, with 1 on the diagonal and 0 elsewhere, which changes no vector: $\mathsf{I}\mathbf{x} = \mathbf{x}$. So the length of $\mathsf{R}\mathbf{x}$ is the length of $\mathbf{x}$. A matrix with $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{I}$ is orthogonal: its columns have the length 1 and are at right angles to each other. Check it for @eq:mtx-rotation. Each column has $\cos^2\theta + \sin^2\theta = 1$, and the dot product of the two columns is $-\cos\theta\sin\theta + \sin\theta\cos\theta = 0$. An orthogonal matrix also keeps the angles between vectors.

The inverse $\mathsf{A}^{-1}$ undoes the map: $\mathsf{A}^{-1}\mathsf{A} = \mathsf{A}\mathsf{A}^{-1} = \mathsf{I}$. If it exists, the system $\mathsf{A}\mathbf{x} = \mathbf{b}$ has the one answer $\mathbf{x} = \mathsf{A}^{-1}\mathbf{b}$. For a 2 by 2 matrix,
$$ \begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} , $$ {#eq:mtx-inverse}
and you can check it by multiplying. For a rotation you need no division at all: the inverse is the transpose, $\mathsf{R}^{-1} = \mathsf{R}^\mathsf{T}$, a turn by $-\theta$. In @eq:mtx-inverse the number $ad - bc$ must not be zero. It is the determinant, the subject of the next section.

The transpose also gives a change of axes. Keep a vector $\mathbf{v}$ fixed and turn the axes by $\theta$: its components along the new axes are $\mathsf{R}(\theta)^\mathsf{T}\mathbf{v}$. You do this each time you split the weight of a body on a slope into two parts, along the slope and across it. @exr:mtx-tilted-axes does it with the matrix.

::: check chk:mtx-matrices
1. Find $\mathsf{A}\mathbf{x}$ for $\mathsf{A} = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and $\mathbf{x} = (1, -1)$, by rows and by columns.
2. Find $\mathsf{R}(90^\circ)\,\mathsf{R}(90^\circ)$. Which map is it?
3. A matrix has the columns $(0.6, 0.8)$ and $(-0.8, 0.6)$. Does it keep lengths? Find its inverse.
:::

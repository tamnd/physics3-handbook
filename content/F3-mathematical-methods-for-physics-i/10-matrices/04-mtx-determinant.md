---
title: The determinant
---

A map of the plane sends the unit square to a parallelogram. The area of that parallelogram is the same factor for each shape: a map that doubles the area of the square doubles the area of any region. This factor, with a sign, is the determinant of the matrix. In this section we compute it for 2 by 2 and 3 by 3 matrices. A determinant of zero means a system with no single answer.

## Area and volume of a map

The matrix $\mathsf{A}$ sends the unit square to the parallelogram on its columns $\mathbf{a}_1 = (a, c)$ and $\mathbf{a}_2 = (b, d)$. The area of that parallelogram is the size of the cross product of the two columns, @eq:vec-cross-components, with zero $z$ parts. So the factor is
$$ \det \mathsf{A} = \det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc . $$ {#eq:mtx-det2}
The size $\lvert \det \mathsf{A} \rvert$ is the factor of the area, and the sign tells the order of the corners. If $\det \mathsf{A} > 0$, the map keeps the turn from $\hat{\mathbf{x}}$ to $\hat{\mathbf{y}}$ anticlockwise. If $\det \mathsf{A} < 0$, it flips the plane over, as a mirror does. @fig:mtx-det-area shows both. The Jacobian of @eq:mul-jacobian is the determinant of the matrix of the partial derivatives. It gives the factor of the area of a small cell under a change of variables.

::: figure fig:mtx-det-area {fig=f3-10-det-area width=1 interactive=matrix-map}
The determinant as a factor of area. (a) The unit square, with $\mathbf{e}_1 = \hat{\mathbf{x}}$ and $\mathbf{e}_2 = \hat{\mathbf{y}}$. (b) Its image under the matrix with the columns $(3, 1)$ and $(1, 2)$, a parallelogram of the area 5. (c) Its image under the matrix with the columns $(1, 3)$ and $(2, 1)$: the area is 5 again, but the corners go round the other way, and $\det \mathsf{A} = -5$.
:::

::: example ex:mtx-det-area (The area of a parallelogram)
A flat panel has the shape of a parallelogram with the corners at $(0, 0)$, $(\qty{3.0}{m}, \qty{1.0}{m})$, $(\qty{4.0}{m}, \qty{3.0}{m})$ and $(\qty{1.0}{m}, \qty{2.0}{m})$. Find its area.

*Estimate.* The panel fits in a box of \qty{4}{m} by \qty{3}{m}, and it fills a bit less than half of the box, so its area is about \qty{5}{m^2}.

*Determinant.* The two sides from the origin are $(3.0, 1.0)$ and $(1.0, 2.0)$ in metres. Put them as the columns of a matrix. By @eq:mtx-det2 its determinant is $3.0 \times 2.0 - 1.0 \times 1.0 = 5.0$, so the area is \qty{5.0}{m^2}.

*Check.* Take the side $(3.0, 1.0)$ as the base, of the length $\sqrt{10}\ \mathrm{m} = \qty{3.16}{m}$. The height is the distance of the corner $(1.0, 2.0)$ from the line of the base, $(3.0 \times 2.0 - 1.0 \times 1.0)/\sqrt{10}\ \mathrm{m} = \qty{1.58}{m}$. The base times the height is \qty{5.0}{m^2}.
:::

In space the matrix $\mathsf{A}$ sends the unit cube to a box with slanted sides on its three columns, as in @fig:mtx-det-volume. The volume of this box is the triple product of @eq:vec-triple. Expand along the first row:
$$ \det \begin{pmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{pmatrix} = a_{11} (a_{22}a_{33} - a_{23}a_{32}) - a_{12} (a_{21}a_{33} - a_{23}a_{31}) + a_{13} (a_{21}a_{32} - a_{22}a_{31}) . $$ {#eq:mtx-det3}
Each term is an entry of the first row times the 2 by 2 determinant that is left when you remove its row and its column, with the signs $+$, $-$, $+$. For the three loops of @eq:mtx-system,
$$ \det \mathsf{A} = 4\,(5 \times 6 - 4) + 2\,(-2 \times 6 - 0) + 0 = 104 - 24 = 80 . $$

::: figure fig:mtx-det-volume {fig=f3-10-det-volume width=0.8}
The unit cube (grey) and its image under a 3 by 3 matrix (accent), a box with slanted sides on the three columns $(2, 0, 0)$, $(0.6, 1.5, 0)$ and $(0.4, 0.5, 1.2)$. Its volume is the determinant, $2 \times 1.5 \times 1.2 = 3.6$.
:::

The pivots of the elimination in @ex:mtx-elimination were 4, 4 and 5, and their product is 80 too. This holds in general. The step "add a multiple of one row to another" does not change the determinant, and the determinant of a triangular matrix is the product of its diagonal. So elimination is also the fast way to compute a large determinant. Each swap of two rows changes the sign. Two other rules are useful. The determinant of the transpose is the same, $\det \mathsf{A}^\mathsf{T} = \det \mathsf{A}$. The determinant of a product is the product of the determinants:
$$ \det(\mathsf{A}\mathsf{B}) = \det \mathsf{A}\,\det \mathsf{B} . $$ {#eq:mtx-det-product}
Two maps in a row multiply areas by each factor in turn. A rotation has $\det \mathsf{R} = +1$, because it keeps areas and does not flip.

## Zero means no single answer

If $\det \mathsf{A} = 0$, the map flattens the square to a segment or to a point, as in @fig:mtx-det-zero. Two points of the plane go to the same image, so the map has no inverse. The columns lie along one line, and $\mathsf{A}\mathbf{x} = \mathbf{b}$ has no answer for most $\mathbf{b}$, and many answers for the rest. In @eq:mtx-inverse the factor $1/(ad - bc)$ shows the same thing. So a square system has one answer exactly when its determinant is not zero.

::: figure fig:mtx-det-zero {fig=f3-10-det-zero width=1}
A matrix with the determinant zero. (a) The matrix with the columns $(2, 4)$ and $(1, 2)$ flattens the unit square onto a segment of the line $y = 2x$ (accent). (b) The system $2x + y = 3$, $4x + 2y = 5$ of this matrix: its two lines are parallel, and it has no answer.
:::

A determinant of zero is a sharp line, but a determinant near zero is not a measure of trouble by itself. Multiply each entry of a 3 by 3 matrix by $0.1$, and its determinant falls by a factor of 1000, but the system is no harder to solve. @sec:mtx-ill-conditioned gives the right measure.

## Cramer's rule for two unknowns

For two unknowns the inverse of @eq:mtx-inverse gives the answer as a ratio of two determinants:
$$ x_1 = \frac{\det \begin{pmatrix} b_1 & A_{12} \\ b_2 & A_{22} \end{pmatrix}}{\det \mathsf{A}} , \qquad x_2 = \frac{\det \begin{pmatrix} A_{11} & b_1 \\ A_{21} & b_2 \end{pmatrix}}{\det \mathsf{A}} . $$ {#eq:mtx-cramer}
To find $x_j$, put $\mathbf{b}$ in the column $j$ of $\mathsf{A}$, take the determinant and divide by $\det \mathsf{A}$. For the two loops of @eq:mtx-two-loop, $\det \mathsf{A} = 4.0 \times 5.0 - 3.0 \times 3.0 = 11.0$. Then $I_1 = (9.0 \times 5.0 - 3.0 \times 1.5)/11.0 = 3.682$ and $I_2 = (4.0 \times (-1.5) + 3.0 \times 9.0)/11.0 = 1.909$, as in @ex:mtx-two-loop. The rule holds for any size, but for more than three unknowns it needs far more work than elimination.

::: check chk:mtx-determinant
1. Find the determinant of $\begin{pmatrix} 2 & 1 \\ 3 & 4 \end{pmatrix}$, and the area of the image of a square of side \qty{2}{cm} under this map.
2. Find $\det \mathsf{R}(\theta)$ from @eq:mtx-rotation.
3. For which value of $k$ has the system $x + 2y = 1$, $3x + ky = 2$ no single answer?
:::

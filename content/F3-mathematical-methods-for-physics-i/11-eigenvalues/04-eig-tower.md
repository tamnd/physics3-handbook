---
title: A tower of three floors
---

When the ground shakes under a building, its floors slide sideways, each a little against the one below. The floors are heavy, and the columns between them bend like springs. That is why a tower of plasticine and rulers is a fair model of a building. It has more to it than the two carts. Three floors give a 3 by 3 matrix and a cubic, and with a tank on the roof the masses are not equal.

## The model

Each floor of the tower is a mass $m$, and each storey of columns is a sideways spring $k$. Hold the floor below a storey and shift the floor above it sideways by $x$, and the columns push back with $-kx$. The floors move only sideways, by $x_1$, $x_2$ and $x_3$ from the bottom up, and the base is fixed. @fig:eig-tower-model shows the model. The rule of @sec:eig-two-masses gives $\mathsf{K}$ column by column. Move floor 1 by a unit distance with the others held. Storeys 1 and 2 both bend, so the force on floor 1 is $-2k$ and the force on floor 2 is $+k$. Floor 2 works the same way. Floor 3 has a storey only below it, so its diagonal entry is $k$:
$$ \mathsf{K} = k\begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix} , \qquad \mathsf{M} = m\,\mathsf{I} . $$ {#eq:eig-tower}
The matrix is symmetric, as @sec:eig-symmetric says it must be. It is zero away from the three middle diagonals, because each floor is joined only to its neighbours.

::: figure fig:eig-tower-model {fig=f3-11-tower-model width=1}
The tower as a model. (a) Three floors of mass $m$ on storeys of sideways stiffness $k$, with the shifts $x_1$, $x_2$ and $x_3$ of the floors. (b) The same model as a chain of masses and springs on its side, fixed at the base and free at the top. (c) The stiffness matrix of @eq:eig-tower: each spring adds $k$ to two diagonal entries and $-k$ to the two entries that join its floors (shaded for the storey between floors 1 and 2).
:::

## The cubic

With $\mathsf{M} = m\mathsf{I}$, the modes are the eigenvectors of $\mathsf{K}/k$, and $\omega^2 = (k/m)\lambda$. Expand $\det(\mathsf{K}/k - \lambda\mathsf{I})$ along the first row, as in @eq:mtx-det3:
$$ (2 - \lambda)\big[(2 - \lambda)(1 - \lambda) - 1\big] - (1 - \lambda) = 0 , \qquad \lambda^3 - 5\lambda^2 + 6\lambda - 1 = 0 . $$ {#eq:eig-tower-cubic}
This cubic has no neat roots. But it is easy to plot, and @fig:eig-tower-cubic shows that it crosses zero three times between 0 and 4. A change of sign shows where each root is: the cubic is $-1$ at $\lambda = 0$ and $+1$ at $\lambda = 1$, so one root lies between them. Halve this interval again and again, always keep the half with the change of sign, and you close in on the root. The program `examples/F3/towermodes` does not use the cubic at all. It applies the rotations of Jacobi, as in @sec:eig-directions, until $\mathsf{K}$ is diagonal. Both ways give
$$ \lambda_1 = 0.198 , \qquad \lambda_2 = 1.555 , \qquad \lambda_3 = 3.247 . $$

::: figure fig:eig-tower-cubic {fig=f3-11-tower-cubic width=0.8}
The characteristic cubic $p(\lambda) = \lambda^3 - 5\lambda^2 + 6\lambda - 1$ of the tower, @eq:eig-tower-cubic. It crosses zero at the three eigenvalues 0.198, 1.555 and 3.247 (accent dots). The values $p(0) = -1$, $p(1) = 1$, $p(2) = -1$ and $p(4) = 7$ bracket the three roots.
:::

The three numbers pass two checks at once. Their sum is 5.000, the trace $2 + 2 + 1$ of $\mathsf{K}/k$. Their product is 1.000, the determinant of $\mathsf{K}/k$. @sec:eig-checks explains why these checks hold for any matrix.

::: example ex:eig-tower (The modes of the tower)
The tower of @fig:eig-opening has $m = \qty{0.200}{kg}$ on each floor and $k = \qty{800}{N/m}$ for each storey. Find the three mode frequencies and the shapes of the modes.

*Estimate.* The lowest mode moves every floor the same way. If all the mass sat on the top floor, the three storeys in series would make one spring $k/3$, holding $3m$, so $\omega = \sqrt{k/9m} = \qty{21}{rad/s}$. If the tower were one stiff block on one storey, $\omega = \sqrt{k/3m} = \qty{37}{rad/s}$. The true mass is spread out, so the lowest $\omega$ lies between, from 3.4 to \qty{5.8}{Hz}.

*Frequencies.* $\sqrt{k/m} = \sqrt{800/0.200} = \qty{63.25}{rad/s}$. Multiply by $\sqrt{\lambda}$ for each eigenvalue:
$$ \omega = \qty{28.15}{rad/s},\ \qty{78.87}{rad/s},\ \qty{113.96}{rad/s} , \qquad f = \qty{4.48}{Hz},\ \qty{12.55}{Hz},\ \qty{18.14}{Hz} . $$

*Shapes.* Put $\lambda_1 = 0.198$ into the first row of $\mathsf{K}/k - \lambda\mathsf{I}$: $1.802\,x_1 = x_2$. The second row then gives $x_3 = -x_1 + 1.802\,x_2$. Scale so that the largest entry is 1, and do the same for the other two:
$$ \mathbf{a}_1 = (0.445,\ 0.802,\ 1) , \quad \mathbf{a}_2 = (-1,\ -0.445,\ 0.802) , \quad \mathbf{a}_3 = (0.802,\ -1,\ 0.445) . $$
These are drawn in @fig:eig-opening (b).

*Check.* The estimate gave 3.4 to \qty{5.8}{Hz}, and 4.48 lies inside. The shapes are at right angles: $\mathbf{a}_1 \cdot \mathbf{a}_2 = -0.445 - 0.357 + 0.802 = 0$. Mode $j$ changes sign $j - 1$ times up the tower.
:::

The frequencies are in the ratio $1 : 2.80 : 4.05$. They are not whole multiples of the lowest, so the tower, pushed at its base, never repeats its motion. That is the mess of the top floor in @fig:eig-opening (a). The overtones of a string or a pipe are in whole ratios, which is why it sounds a clear note. Those of a tower or a bell are not.

## Floors of different mass

Put a water tank on the roof, so that the top floor has the mass $\mu m$. Now $\mathsf{M}$ is diagonal with the entries $m$, $m$ and $\mu m$, and the modes satisfy @eq:eig-generalized, $\mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a}$. The shapes $\mathbf{a}$ are no longer eigenvectors of $\mathsf{K}$. A change of variables brings back an ordinary symmetric problem. Write $\mathbf{a} = \mathsf{M}^{-1/2}\mathbf{b}$, where $\mathsf{M}^{-1/2}$ is diagonal with the entries $1/\sqrt{m_i}$, and multiply on the left by $\mathsf{M}^{-1/2}$:
$$ \mathsf{M}^{-1/2}\,\mathsf{K}\,\mathsf{M}^{-1/2}\,\mathbf{b} = \omega^2\,\mathbf{b} . $$ {#eq:eig-mass-weighted}
The new matrix has the entries $K_{ij}/\sqrt{m_i m_j}$, and it is still symmetric. So its eigenvalues $\omega^2$ are real, and its eigenvectors $\mathbf{b}$ are at right angles. Back in the floor shifts, the shapes $\mathbf{a}$ are at right angles only when each product is weighted with its mass, $\mathbf{a}_i^\mathsf{T}\mathsf{M}\,\mathbf{a}_j = 0$, as in @der:cpl-orthogonal. This is how programs treat unequal masses, and @sec:eig-molecules uses the same form for a molecule.

@fig:eig-mass-ratio shows the three frequencies as the roof gets heavier. With $\mu = 2$, a tank as heavy as a floor, the lowest frequency falls from 4.48 to \qty{3.58}{Hz}, by \qty{20}{\%}. The highest falls only from 18.14 to \qty{17.72}{Hz}. In that mode the heavy roof hardly moves: its entry in the shape falls from 0.445 to 0.19. A heavy mass is hard to shake fast, so the fast modes go on almost without it.

::: figure fig:eig-mass-ratio {fig=f3-11-mass-ratio width=1}
The tower of @ex:eig-tower with a top floor of mass $\mu m$. (a) The three mode frequencies against $\mu$ from 0.25 to 3. The dots mark $\mu = 1$, the tower of @ex:eig-tower, and $\mu = 2$. (b) The shift of the top floor in each mode, with the largest shift of the mode scaled to 1. As $\mu$ grows the top floor moves less in modes 2 and 3.
:::

::: check chk:eig-tower
1. Write $\mathsf{K}$ for a tower of two floors with storeys $k$, and find $\lambda_1 + \lambda_2$ and $\lambda_1\lambda_2$ without solving.
2. A tower of three floors has the eigenvalues of @eq:eig-tower-cubic. Its storeys are made twice as stiff. By what factor does each frequency change?
3. Show that $\mathbf{a}_1 \cdot \mathbf{a}_3 = 0$ for the shapes of @ex:eig-tower.
:::

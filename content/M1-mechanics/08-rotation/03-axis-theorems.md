---
title: The axis theorems
---

Hold a long ruler at its middle and turn it quickly to and fro. Then hold it at one end and do the same. It is the same ruler, but the second time it is much harder to turn. A body has a different moment of inertia about each axis. And many bodies do not turn about their centre: a pendulum turns about a pivot at its end. Fortunately we do not need a new integral for each axis. Two theorems give the moment of inertia about a new axis from values that we already know.

## The parallel-axis theorem

::: theorem thm:parallel-axis (Parallel-axis theorem)
Let $I_\mathrm{cm}$ be the moment of inertia of a body of mass $M$ about an axis through its centre of mass. About a parallel axis at the distance $d$, the moment of inertia is
$$ I = I_\mathrm{cm} + Md^2 . $$ {#eq:parallel-axis}
:::

We call @thm:parallel-axis the **parallel-axis theorem**. The proof uses one property of the centre of mass, from @def:centre-of-mass: the mass-weighted mean of the positions measured from the centre of mass is zero.

::: derivation der:parallel-axis (Proof of the parallel-axis theorem)
Let both axes be at right angles to the page, as in @fig:parallel-axis-proof (a). The axis through the centre of mass passes through C, and the second axis passes through A. Only the positions in the plane of the page count, because the distance from an axis does not depend on the position along it. Let $\mathbf{r}'$ go from C to a piece $\mathrm{d}m$, and let $\mathbf{d}$ go from C to A. The vector from A to the piece is $\mathbf{r} = \mathbf{r}' - \mathbf{d}$, so
$$ r^2 = \mathbf{r}\cdot\mathbf{r} = r'^2 - 2\,\mathbf{d}\cdot\mathbf{r}' + d^2 . $$
Integrate over the body. The vector $\mathbf{d}$ is the same for all pieces, so it comes out of the integral:
$$ I = \int r^2\,\mathrm{d}m = \int r'^2\,\mathrm{d}m - 2\,\mathbf{d}\cdot\int\mathbf{r}'\,\mathrm{d}m + d^2\int\mathrm{d}m . $$
The first integral is $I_\mathrm{cm}$, and the last integral is $M$. The middle integral is $M$ times the position of the centre of mass measured from C, and that position is zero. So $I = I_\mathrm{cm} + Md^2$.
:::

::: lean der:parallel-axis
Lean checks this derivation for a finite set of point masses $m_i$ at the positions $\mathbf{r}_i$, with the total mass $M \neq 0$. A linear map $P$ takes each displacement to its part at right angles to the axis. So the distance of mass $i$ from the axis through the point $\mathbf{a}$ is $\lVert P(\mathbf{r}_i - \mathbf{a})\rVert$, and $I = \sum_i m_i \lVert P(\mathbf{r}_i - \mathbf{a})\rVert^2$. Lean shows that $I = I_\mathrm{cm} + Md^2$, where $d = \lVert P(\mathbf{R} - \mathbf{a})\rVert$ and $\mathbf{R}$ is the centre of mass of @def:centre-of-mass. The middle term is zero for the same reason as above: $\sum_i m_i(\mathbf{r}_i - \mathbf{R}) = \mathbf{0}$. Lean also gives the theorem for the inertia tensor of a rigid body of Physlib, from a theorem of Physlib.
:::

::: figure fig:parallel-axis-proof {fig=m1-08-parallel-axis-proof width=0.95 interactive=parallel-axis-proof}
(a) A body with its centre of mass C and a second axis A at the distance $d$. A piece $\mathrm{d}m$ is at $\mathbf{r}'$ from C and at $\mathbf{r}$ from A. (b) The moment of inertia of a thin rod against the distance $d$ of the axis from its centre: the parabola $I = \tfrac1{12}ML^2 + Md^2$.
:::

The term $Md^2$ is the moment of inertia of a point of mass $M$ at the centre of mass. So the moment of inertia about any axis has two parts. One belongs to the motion of the centre of mass about the axis, the other to the turn about the centre of mass. The second part is $I_\mathrm{cm}$, and the first part is never negative. Of all parallel axes, the axis through the centre of mass gives the smallest moment of inertia.

::: pitfall
The theorem connects an axis through the centre of mass with a parallel axis. It does not connect two axes that both miss the centre of mass. To go from one such axis to the other, go through the centre of mass: first subtract $Md_1^2$, then add $Md_2^2$.
:::

::: example ex:rod-end (A rod about its end)
A uniform rod of mass $M = \qty{0.60}{kg}$ and length $L = \qty{1.20}{m}$ turns about an axis through one end, at right angles to the rod. Find its moment of inertia.

*Solution.* @eq:i-rod-centre gives $I_\mathrm{cm} = \tfrac1{12}ML^2$ about the centre C. The axis through the end A is parallel to it, at the distance $d = L/2$, as @fig:rod-end-axis shows.

By @eq:parallel-axis,
$$ I_A = \frac1{12}ML^2 + M\left(\frac{L}{2}\right)^2 = \frac1{12}ML^2 + \frac14ML^2 = \frac13ML^2 . $$
With the numbers, $I_A = \tfrac13 \times \qty{0.60}{kg} \times (\qty{1.20}{m})^2 = \qty{0.288}{kg m^2}$.

*Check.* The integral from the end gives the same result: $\int_0^L x^2\,(M/L)\,\mathrm{d}x = \tfrac13ML^2$. The value is four times the value about the centre, because the far end of the rod is now twice as far from the axis.
:::

::: figure fig:rod-end-axis {fig=m1-08-rod-end-axis width=0.75}
A thin rod with an axis through its centre C and a parallel axis through its end A, at the distance $L/2$.
:::

## The perpendicular-axis theorem

The second theorem holds only for a flat body, a plate whose thickness is small compared with its size.

::: theorem thm:perpendicular-axis (Perpendicular-axis theorem)
Let a flat body lie in the $x$-$y$ plane. The moment of inertia about the $z$ axis, at right angles to the body, is the sum of the moments of inertia about the $x$ and $y$ axes in the plane of the body:
$$ I_z = I_x + I_y . $$ {#eq:perpendicular-axis}
:::

We call @thm:perpendicular-axis the **perpendicular-axis theorem**. The three axes must pass through one point of the plane, but that point need not be the centre of mass.

::: proof
A piece $\mathrm{d}m$ of the body is at the point $(x, y, 0)$, as in @fig:perpendicular-axis-plate. Its distance from the $x$ axis is $|y|$, and its distance from the $y$ axis is $|x|$, because $z = 0$. Its distance from the $z$ axis is $\rho = \sqrt{x^2 + y^2}$. So
$$ I_z = \int(x^2 + y^2)\,\mathrm{d}m = \int y^2\,\mathrm{d}m + \int x^2\,\mathrm{d}m = I_x + I_y . $$
For a thick body, the distances from the $x$ and $y$ axes contain $z^2$ too, and the proof fails.
:::

::: figure fig:perpendicular-axis-plate {fig=m1-08-perpendicular-axis-plate width=0.7}
A flat plate in the $x$-$y$ plane. A piece $\mathrm{d}m$ at $(x, y)$ is at the distance $|y|$ from the $x$ axis, $|x|$ from the $y$ axis and $\rho = \sqrt{x^2 + y^2}$ from the $z$ axis.
:::

The theorem gives the moment of inertia about a diameter without a new integral. For a disc, the axes $x$ and $y$ are two diameters, and the symmetry of the disc gives $I_x = I_y$. So $I_z = 2I_x$, and with @eq:i-disc,
$$ I_\text{diameter} = \tfrac12 I_z = \tfrac14 MR^2 . $$
For a thin ring, the same steps give $I_\text{diameter} = \tfrac12 MR^2$. For a rectangular plate with the sides $a$ along $x$ and $b$ along $y$, the axis $y$ sees the plate as a rod of length $a$, so $I_y = \tfrac1{12}Ma^2$. In the same way, $I_x = \tfrac1{12}Mb^2$, and $I_z = \tfrac1{12}M(a^2 + b^2)$.

The two theorems together give many axes from one integral. @fig:i-depends-on-axis shows one disc about four axes. The moment of inertia changes by a factor of six between them. So a moment of inertia always belongs to a body and an axis together.

::: figure fig:i-depends-on-axis {fig=m1-08-i-depends-on-axis width=0.95}
One disc of mass $M$ and radius $R$ about four axes, with $I$ in units of $MR^2$. Through the centre at right angles: $\tfrac12$. Along a diameter: $\tfrac14$, by @thm:perpendicular-axis. Through the rim at right angles: $\tfrac12 + 1 = \tfrac32$, by @thm:parallel-axis. Along a tangent in the plane: $\tfrac14 + 1 = \tfrac54$.
:::

::: check chk:axis-theorems
1. A disc of $\qty{2.0}{kg}$ and radius $\qty{0.20}{m}$ turns about an axis at right angles to it through a point of its rim. Find $I$.
2. The moment of inertia of a body about an axis A is $\qty{0.50}{kg m^2}$. Its mass is $\qty{2.0}{kg}$, and the centre of mass is $\qty{0.30}{m}$ from A. Find $I_\mathrm{cm}$ about the parallel axis.
3. Can the moment of inertia about an axis be less than $I_\mathrm{cm}$ about the parallel axis through the centre of mass? Why?
4. Can you use the perpendicular-axis theorem for a cube? Why?
5. A square plate has the side $a$ and the mass $M$. Find its moment of inertia about an axis at right angles to the plate through its centre.
:::

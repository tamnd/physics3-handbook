---
title: The differential form
---

Gauss's law in the form @eq:gau-law is about a whole surface. It gives the flux through a closed surface from the charge inside it, and it says nothing about the field at one point. In this section we make the surface small. Then the law becomes a statement about one point: how the field changes near a point tells us the charge per volume at that point. This form of the law is the one that the equations of Maxwell use (Chapter 12).

## Flux per volume

Take a point $P$ and a small closed surface round it, of volume $\Delta V$. Divide the flux out of the surface by $\Delta V$, and let the surface shrink to $P$.

::: definition def:gau-divergence (Divergence)
The **divergence** of a field $\mathbf{E}$ at a point $P$ is the flux out of a small closed surface round $P$, per volume:
<!-- phb:allow U003 V is a volume here, not the potential of Chapter 4 -->
$$ \nabla\cdot\mathbf{E} = \lim_{\Delta V \to 0} \frac{1}{\Delta V}\oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:gau-divergence}
The divergence is a scalar. Its unit is the unit of the field divided by a metre; for the electric field it is N/(C m).
:::

The divergence tells us whether more field goes out of a small region than comes in. @fig:gau-div-signs shows three fields in a plane, each with a small dashed box. In (a) the field spreads out from the centre, and the flux out of the box is positive. In (b) the field comes in at the top and the bottom and goes out at the sides, and the two fluxes cancel. In (c) all the arrows point to the right, but the field is weaker on the right side of the box than on the left. Less flux leaves than comes in, so the divergence is negative. A field can point in one direction everywhere and still have a divergence. What counts is how the field changes from one face to the opposite face.

::: figure fig:gau-div-signs {fig=e1-03-div-signs width=1 interactive=div-drag}
Three fields in a plane, with a small dashed box at the centre. (a) $\mathbf{E} = (x, y)$ spreads out: the divergence is $+2$. (b) $\mathbf{E} = (x, -y)$ comes in at the top and the bottom and goes out at the sides: the divergence is $0$. (c) $\mathbf{E} = (1 - 0.4x, 0)$ points to the right and gets weaker along $x$: the divergence is $-0.4$. On the site the reader drags the box through a field, and the box shows the net flux out.
:::

## The divergence in Cartesian coordinates

The definition does not depend on the shape of the small surface. A box with its edges along the axes is the easiest shape to compute with.

::: derivation der:gau-div-cartesian (The divergence in Cartesian coordinates)
Take a small box with one corner at $(x, y, z)$ and edges $\mathrm{d}x$, $\mathrm{d}y$ and $\mathrm{d}z$, @fig:gau-div-box. The two faces normal to the $x$ axis have the area $\mathrm{d}y\,\mathrm{d}z$. On the face at $x + \mathrm{d}x$ the outward normal is $+\hat{\mathbf{x}}$, and the flux is $+E_x(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z$. On the face at $x$ the outward normal is $-\hat{\mathbf{x}}$, and the flux is $-E_x(x)\,\mathrm{d}y\,\mathrm{d}z$. For a small $\mathrm{d}x$ the sum of the two is
$$ \bigl(E_x(x + \mathrm{d}x) - E_x(x)\bigr)\,\mathrm{d}y\,\mathrm{d}z = \frac{\partial E_x}{\partial x}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z . $$
The faces normal to $y$ and to $z$ give $(\partial E_y/\partial y)\,\mathrm{d}V$ and $(\partial E_z/\partial z)\,\mathrm{d}V$, with $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Add the three pairs and divide by $\mathrm{d}V$:
$$ \nabla\cdot\mathbf{E} = \frac{\partial E_x}{\partial x} + \frac{\partial E_y}{\partial y} + \frac{\partial E_z}{\partial z} . $$ {#eq:gau-div-cartesian}
The field also changes a little across each face. This adds terms of the size $\mathrm{d}V$ times a small length, and they go to zero in the limit.
:::

::: lean der:gau-div-cartesian
Lean checks this derivation for a cube of edge $h$ with a corner at the point, when $E_x$, $E_y$ and $E_z$ have derivatives along their own axes there. It takes the flux through each pair of faces as the change of that part times the area $h^2$. It then shows that the sum of the three fluxes divided by $h^3$ tends to @eq:gau-div-cartesian as $h$ tends to $0$. The change of the field across each face is not in Lean. Lean also checks @der:gau-differential. For a family of small surfaces, let the flux and the enclosed charge, divided by the volume, tend to $\nabla\cdot\mathbf{E}$ and $\rho$. If Gauss's law holds for each surface, Lean shows @eq:gau-differential. The step back with the divergence theorem is not in Lean. It checks @der:gau-div-spherical for $r \ne 0$ when $r^2E_r$ has a derivative: the flux out of the shell divided by $4\pi r^2\,\mathrm{d}r$ tends to @eq:gau-div-spherical. For $E_r = c/r^2$, Lean shows that $r^2E_r$ has the derivative $0$. In Cartesian coordinates, for $r = \sqrt{x^2 + y^2 + z^2} > 0$, it shows that $x/r^3$, $y/r^3$ and $z/r^3$ have the derivatives $(r^2 - 3x^2)/r^5$, $(r^2 - 3y^2)/r^5$ and $(r^2 - 3z^2)/r^5$ along their own axes, and that these add to $0$.
:::

::: figure fig:gau-div-box {fig=e1-03-div-box width=0.85}
A small box with edges $\mathrm{d}x$, $\mathrm{d}y$ and $\mathrm{d}z$, in a field along $x$ that grows with $x$. The field enters through the face at $x$ (grey) and leaves through the face at $x + \mathrm{d}x$ (colour). More leaves than enters, so the net flux out is positive.
:::

The symbol $\nabla\cdot\mathbf{E}$ reads as a dot product of the vector of derivatives $\nabla = (\partial/\partial x, \partial/\partial y, \partial/\partial z)$ with $\mathbf{E}$. Math 3.0 treats the divergence and its rules (math3:N2, Chapter 15). For the fields of @fig:gau-div-signs, @eq:gau-div-cartesian gives $1 + 1 = 2$, $1 - 1 = 0$ and $-0.4 + 0 = -0.4$, the values in the caption.

## The divergence theorem

Now take a large region $V$ with the closed surface $S$, and cut it into many small boxes, @fig:gau-div-theorem. Two boxes that touch share a face. The flux that leaves one box through that face enters the other one. So when we add the fluxes of all the boxes, the flux through every inner face cancels, and only the faces on the outside remain. Their sum is the flux out of $S$. The flux out of each small box is its divergence times its volume. In the limit of small boxes, the sum becomes an integral:

::: theorem thm:gau-div-theorem (The divergence theorem) {lean="none: physics3-lean does not state the divergence theorem on a box yet; it is asked for"}
For a region $V$ with the closed surface $S$, and a field $\mathbf{E}$ whose derivatives are continuous in $V$,
$$ \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot\mathbf{E}\,\mathrm{d}V . $$ {#eq:gau-div-theorem}
:::

The argument above is not a full proof, because a curved surface does not fit exactly into boxes. Math 3.0 gives the proof (math3:N2, Chapter 15). Gauss used special cases of it in 1813, and Ostrogradsky proved it in general in 1826, so some books call it Gauss's theorem and others Ostrogradsky's theorem. In @fig:gau-div-theorem the region is itself a staircase of 64 squares. The program sums the flux out of each square and gets 4.00, the same as the flux out of the staircase edge.

::: figure fig:gau-div-theorem {fig=e1-03-div-theorem width=1}
The divergence theorem as a sum over small boxes, drawn as squares in a cut. (a) Two boxes that share a face. The flux out of the left box through the shared face is the flux into the right box, so it cancels in the sum. (b) A region of 64 squares in the field $\mathbf{E} = (0.5x + 0.3x^2, 0.5y)$. The sum of the fluxes out of the squares is equal to the flux out of the outer edge (colour), 4.00 in the units of the drawing.
:::

## Gauss's law at a point

::: derivation der:gau-differential (The differential form of Gauss's law)
Apply Gauss's law to a small closed surface round a point where the charge per volume is $\rho$. The surface encloses the charge $\rho\,\Delta V$, so its flux is $\rho\,\Delta V/\varepsilon_0$. Divide by $\Delta V$ and let the surface shrink. By the definition @eq:gau-divergence,
$$ \nabla\cdot\mathbf{E} = \frac{\rho}{\varepsilon_0} . $$ {#eq:gau-differential}
The step also goes back. Integrate @eq:gau-differential over a region $V$ and use the divergence theorem: the flux out of $S$ is the integral of $\rho/\varepsilon_0$ over $V$, which is $q_\text{enc}/\varepsilon_0$. So the two forms say the same thing.
:::

@eq:gau-differential is local. The field near a point and the charge at that point appear in it, and nothing else. Where $\rho$ is positive, field lines start; where $\rho$ is negative, they end. In empty space the divergence is zero, and the lines neither start nor end. This does not mean that the field is zero there. The field of a charge outside a region has zero divergence at every point of the region.

## Radial fields

For a field with spherical symmetry, $\mathbf{E} = E_r(r)\,\hat{\mathbf{r}}$, a box is a poor shape. A thin spherical shell is better. @fig:gau-div-shell shows such a shell inside and outside a uniform ball.

::: figure fig:gau-div-shell {fig=e1-03-div-shell width=1}
The thin shell between the spheres of radius $r$ and $r + \mathrm{d}r$, in a cut through a uniform charged ball of radius $R$. The arrows show $E_r$ on the two spheres. (a) A shell inside the ball, $r = 0.5R$ and $r + \mathrm{d}r = 0.7R$: the flux out is $(0.7/0.5)^3 = 2.74$ times the flux in, and the divergence is $\rho/\varepsilon_0$. (b) A shell outside the ball, $r = 1.25R$ and $r + \mathrm{d}r = 1.55R$: $r^2E_r$ is the same on both spheres, the flux out equals the flux in, and the divergence is zero.
:::

::: derivation der:gau-div-spherical (The divergence of a radial field)
Take the shell between the spheres of radius $r$ and $r + \mathrm{d}r$. The flux out through the outer sphere is $E_r(r + \mathrm{d}r)\,4\pi(r + \mathrm{d}r)^2$. The flux out through the inner sphere is $-E_r(r)\,4\pi r^2$, because there the outward normal of the shell points to the centre. The sum is the change of $4\pi r^2 E_r$ over $\mathrm{d}r$, which is $4\pi\,\mathrm{d}(r^2 E_r)/\mathrm{d}r$ times $\mathrm{d}r$. The volume of the shell is $4\pi r^2\,\mathrm{d}r$. By the symmetry the divergence is the same at all points of the shell, so it is the flux divided by the volume:
$$ \nabla\cdot\mathbf{E} = \frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\left(r^2 E_r\right) . $$ {#eq:gau-div-spherical}
:::

This form holds only for a field that points along $\hat{\mathbf{r}}$ and depends only on $r$. The general form in spherical coordinates has more terms (math3:N2, Chapter 15). Two checks with fields from @sec:gau-symmetry:

- Inside a uniform ball, $E_r = \rho r/(3\varepsilon_0)$. Then $r^2 E_r = \rho r^3/(3\varepsilon_0)$, its derivative is $\rho r^2/\varepsilon_0$, and @eq:gau-div-spherical gives $\rho/\varepsilon_0$, as it must.
- Outside any ball with spherical symmetry, $E_r = kQ/r^2$. Then $r^2 E_r = kQ$ is a constant, and the divergence is zero. There is no charge there.

::: example ex:gau-div-kr (A field that grows with r)
In a region, the field is $\mathbf{E} = \gamma\,r\,\hat{\mathbf{r}}$ with $\gamma = \qty{2.0e5}{N/(C m)}$: it points away from the origin and grows in proportion to the distance. Find its divergence and the charge per volume that makes it.

*Estimate.* The divergence is a few times $\gamma$, so $\rho$ is about $10^{-11} \times 6 \times 10^5 = 6 \times 10^{-6}$ in C/m³.

*Solution.* With @eq:gau-div-spherical, $r^2 E_r = \gamma r^3$, its derivative is $3\gamma r^2$, and the divergence is $3\gamma$. In Cartesian coordinates the field is $\gamma\,(x, y, z)$, and @eq:gau-div-cartesian gives $\gamma + \gamma + \gamma = 3\gamma$ again. By @eq:gau-differential,
$$ \rho = 3\varepsilon_0 \gamma = \qty{5.31e-6}{C/m^3} . $$

*Check.* The charge per volume is the same at every point. This is the field inside a uniform ball of @sec:gau-symmetry, which has the size $\rho r/(3\varepsilon_0)$, so $\gamma$ is $\rho/(3\varepsilon_0)$.
:::

## The point charge as a limit

The field of a point charge, $\mathbf{E} = kq\,\hat{\mathbf{r}}/r^2$, has $r^2 E_r = kq$, so its divergence is zero at every point except the origin. @fig:gau-div-point (a) shows this with a small box away from the charge: the lines that enter through the near face leave through the far face and the sides, and the net flux is zero. But a sphere round the charge has the flux $q/\varepsilon_0$, however small the sphere is. All the flux comes from one point.

::: figure fig:gau-div-point {fig=e1-03-div-point width=1}
(a) A point charge $q$. A small box away from the charge has zero net flux, so the divergence is zero there. A small sphere round the charge (dashed) has the flux $q/\varepsilon_0$, however small it is. (b) The field of a uniform ball with the charge $q$ and the radius $a$, against $r$, for $a$ equal to 1, 0.7 and 0.5. Inside, the field grows in a straight line; outside, all three follow $kq/r^2$. As $a$ shrinks, the charge per volume grows, and the field outside does not change.
:::

@fig:gau-div-point (b) shows how to think of this. Spread the charge $q$ evenly through a small ball of radius $a$. The charge per volume is $3q/(4\pi a^3)$, and outside the ball the field is the field of the point charge. As $a$ shrinks, the field outside stays the same, and $\rho$ becomes larger in a smaller ball, while its integral stays $q$. In the limit, $\rho$ is zero everywhere except at the origin, where it has no finite value. Physicists write such a density with the Dirac delta, $\rho = q\,\delta^3(\mathbf{r})$, a limit of functions whose integral over every region round the origin is 1. Then @eq:gau-differential holds also for point charges. Chapter 4 meets the same limit again: the energy of a charge on a sphere grows without bound as the sphere shrinks (@est:pot-electron-radius).

::: check chk:gau-divergence
1. A field is $\mathbf{E} = \alpha x\,\hat{\mathbf{x}}$ with $\alpha = \qty{3.0}{N/(C m)}$. Find its divergence and the charge per volume.
2. In a region the divergence of $\mathbf{E}$ is zero. Must the field be zero there? Give an example.
3. In @fig:gau-div-signs (c) all the arrows point to the right. Why is the divergence negative?
4. A radial field is $E_r = b/r$, with $b$ a constant. Find its divergence with @eq:gau-div-spherical.
:::

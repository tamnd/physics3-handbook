---
title: The divergence theorem
---

Picture a house full of people. For each room, count the people who go out and take away those who come in, and then add up all the rooms. A step from one room to the next counts once as out and once as in, so the inner doors drop out of the sum. What is left is the count at the front door.

The flux of a field works in the same way. Chapter 6 gave the divergence as the flux out of a small box, per unit volume. Cut a large region into such boxes, and their fluxes add up to the flux out of its whole surface. That is the divergence theorem. This section makes it exact and says when it holds.

## The flux out of a small box

Take a field $\mathbf{F}$ and a small box with the sides $\Delta x$, $\Delta y$ and $\Delta z$ at the point $(x, y, z)$. The flux out through the face at $x + \Delta x$ is about $F_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$. At the face at $x$ the outward normal points along $-\hat{\mathbf{x}}$, so the flux out there is about $-F_x(x, y, z)\,\Delta y\,\Delta z$. The two faces together give $(\partial F_x/\partial x)\,\Delta x\,\Delta y\,\Delta z$. The other two pairs of faces give the same with $y$ and $z$, so the flux out of the box is
$$ \oint_\text{box} \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A \approx \left( \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z} \right) \Delta V = (\nabla\cdot\mathbf{F})\,\Delta V , $$ {#eq:ith-box-flux}
with $\Delta V = \Delta x\,\Delta y\,\Delta z$. The error falls faster than the volume when you shrink the box. This is the definition of Chapter 6 read backward: the divergence is the flux per unit volume.

## Two boxes that share a face

Put two small boxes side by side, so that they share one face, as in @fig:ith-two-boxes. The outward normal of the shared face points along $+\hat{\mathbf{x}}$ for the left box and along $-\hat{\mathbf{x}}$ for the right box, so the two fluxes through it are the same number with opposite signs. In the sum the shared face drops out. What is left is the flux out of the ten outer faces, those of the large box that the two make together.

::: figure fig:ith-two-boxes {fig=f3-08-two-boxes width=0.8}
Two boxes that share a face (shaded), in a field drawn as arrows. The outward normal of the shared face points along $+\hat{\mathbf{x}}$ for the left box and along $-\hat{\mathbf{x}}$ for the right box (accent). Its flux counts once with each sign, so the two boxes together give the flux out of the ten outer faces.
:::

The same holds for a region cut into any number of small boxes. Each inner face belongs to two boxes, with opposite normals, and its flux cancels. Each outer face belongs to one box, so the fluxes out of all the boxes add up to the flux out of the outer surface. By @eq:ith-box-flux each box gives $(\nabla\cdot\mathbf{F})\,\Delta V$, and the sum over the boxes is a Riemann sum, as in Chapter 4. As the boxes shrink, this sum becomes the integral of the divergence over the region.

A region with a curved surface does not fit into boxes: the boxes at the edge form a staircase, as in @fig:ith-region-boxes. Still, as the boxes shrink, the flux out of the staircase tends to the flux out of the sphere. To see why, look at a small patch of the sphere. The faces of the steps that point along $x$ add up to the area of the patch times $n_x$, and the same holds for $y$ and $z$. The flux of a smooth field needs only these three sums. It does not need the area of the staircase, which does not tend to the area of the sphere. This step is the hard part of the proof, and Math 3.0 gives it (math3:N2, Chapter 15).

::: figure fig:ith-region-boxes {fig=f3-08-region-boxes width=1}
A cut through a ball of radius 1 in the field $\mathbf{F} = (x + y^2,\ y,\ z)$, filled with cubes of the side 1/2, 1/4 and 1/8. The cubes with their centre inside the ball are shaded, and the accent line is the outer surface of the staircase. Below each cut stand the sum of the fluxes out of the cubes, which is 3 times the volume of the staircase, and the flux out of the sphere, $4\pi = 12.57$. The three sums, 12.00, 13.13 and 12.75, fall on either side of $4\pi$ and close in on it as the cubes shrink.
:::

@fig:ith-box-splitter shows the same for a square in a plane. Each time you halve the side, you get four times as many squares (in space, eight times as many boxes). The flux through each inner edge cancels with its twin, and the total does not change.

::: figure fig:ith-box-splitter {fig=f3-08-box-splitter width=0.8 interactive=box-splitter}
A square region in a plane field, cut into $1$, $4$, $16$ and $64$ squares. In the panels of 1, 4 and 16 squares, each square shows its outward flux, and each inner edge carries two opposite arrows, one for each square. The sum of the numbers in the squares equals the flux out through the outer edge (accent) for each number of cuts.
:::

## The theorem

::: theorem thm:ith-divergence (The divergence theorem) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Let $V$ be a closed and bounded region of space whose boundary $S$ is made of one or more closed surfaces, smooth in pieces, with the outward unit normal $\hat{\mathbf{n}}$. Let $\mathbf{F}$ be a vector field whose components have continuous first partial derivatives on $V$ and on $S$. Then
$$ \oint_S \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot\mathbf{F}\,\mathrm{d}V . $$ {#eq:ith-divergence}
:::

The left side is the flux out of the closed surface, as in Chapter 7; the circle on the integral sign says that the surface is closed. The right side is a triple integral over the region inside. The theorem is also called Gauss's theorem, or Ostrogradsky's theorem, after Mikhail Ostrogradsky, who proved it in general in 1826. Gauss had used special cases of it in 1813, and George Green used it in 1828 in his essay on electricity [@katz1979; @green1828].

Each condition does some work. The region is bounded, so that the integrals are finite. The surface is closed, so that it has an inside and an outside for the normal to point out of. "Smooth in pieces" lets in a cube or a can, whose faces meet at edges; you then add the integrals over the faces. The field has continuous first derivatives at each point of $V$, so that the divergence is defined and finite everywhere inside. This last condition is the one that physics breaks most often, as the end of this section shows. @sec:gau-divergence and [@purcell2013, Chapter 2] give the theorem for the electric field, and [@schey2005, Chapter II] and [@feynman1964, Chapter 3] have more pictures.

## Checking the theorem on a cube

A theorem is easier to trust once you have seen both sides come out the same. @fig:ith-cube-check and @ex:ith-cube do this for a cube.

::: figure fig:ith-cube-check {fig=f3-08-cube-check width=0.7}
The unit cube $0 \le x, y, z \le 1$ in the field $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. Each face carries its outward flux: 1 out of the face $x = 1$, 1/2 out of the face $y = 1$ and 1 out of the face $z = 1$. The flux is 0 out of the three faces through the origin (accent), where the normal component of $\mathbf{F}$ is zero.
:::

::: example ex:ith-cube (The flux out of a cube)
<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
Find the flux of the field $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ out of the unit cube $0 \le x, y, z \le 1$, face by face and with the divergence theorem.

*Estimate.* On the far faces each component of $\mathbf{F}$ is between 0 and 1 and each face has the area 1, so the flux out is a few units.

<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
*Face by face.* On the face $x = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = x^2 = 1$, so the flux is 1. On the face $y = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = x$, so the flux is $\int_0^1\!\int_0^1 x\,\mathrm{d}x\,\mathrm{d}z = 1/2$. On the face $z = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = z = 1$, so the flux is 1. On the three faces through the origin, $\mathbf{F}\cdot\hat{\mathbf{n}}$ is $-x^2$, $-xy$ or $-z$, which is zero there. The total is $1 + 1/2 + 1 = 5/2$.

<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
*Divergence.* $\nabla\cdot\mathbf{F} = 2x + x + 1 = 3x + 1$. Its integral over the cube is
<!-- phb:allow U003 x, y and z are pure numbers in this field of mathematics, and F is not a force -->
$$ \int_0^1\!\int_0^1\!\int_0^1 (3x + 1)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z = \frac{3}{2} + 1 = \frac{5}{2} . $$

*Check.* The two ways agree, as @eq:ith-divergence says.
:::

Face by face you need six integrals, and with the divergence only one. For a ball, a can or a surface that is hard to describe, the triple integral is often much the easier side.

## A volume from a surface

The theorem also runs the other way. The position field $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ has the divergence 3 at each point, so for any closed surface
$$ V = \frac{1}{3} \oint_S \mathbf{r}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-volume}
This is useful when you know only the skin of a body. A 3D scanner, for example, gives a closed net of small triangles. For each triangle a program multiplies $\mathbf{r}\cdot\hat{\mathbf{n}}$ by the area. It adds up the results and divides by 3, and that is the volume, with no grid of points inside the body. For a can of the radius $a$ and the height $h$, the side gives $a \times 2\pi a h$, the top $h \times \pi a^2$ and the bottom 0, so $V = \pi a^2 h$, as it must be.

## Where the theorem fails

The theorem asks for a surface that is the whole boundary of the region, and for a field that is smooth at each point inside. A real problem can fail on either point, and @fig:ith-theorem-limits shows a case of each.

The first case is a region with a cavity, such as a thick shell between two spheres or a block of cheese with a bubble. Its boundary has two pieces, the outer surface and the surface of the cavity. On the cavity the outward normal of the region points into the cavity, away from the cheese. Leave out this surface, and you get a wrong answer; count it, and the theorem holds. For a field with zero divergence in the shell, the flux out of the outer sphere equals the flux into the region through the inner sphere.

::: figure fig:ith-theorem-limits {fig=f3-08-theorem-limits width=1}
Two cases at the edge of the theorem. (a) A shell between two spheres. Its boundary has two pieces, and on the inner sphere the outward normal of the region (accent) points toward the centre. (b) The field $\hat{\mathbf{r}}/r^2$ of a point source at the origin. Its divergence is zero away from the origin, yet its flux out of each sphere about the origin is $4\pi$. The field is not defined at the origin, so the theorem does not apply to a region that holds it.
:::

The second case is the field of a point source,
$$ \mathbf{F} = \frac{\hat{\mathbf{r}}}{r^2} = \frac{\mathbf{r}}{r^3} . $$
Chapter 6 found that its divergence is zero at each point with $r \ne 0$. On the sphere of radius $R$ about the origin, $\mathbf{F}\cdot\hat{\mathbf{n}} = 1/R^2$ over the area $4\pi R^2$, so the flux out is $4\pi$ for each $R$. The integral of zero would give zero. The theorem does not apply, because the field and its derivatives are not defined at the origin. All of the flux comes from that one point.

Physics deals with this point in two ways. @sec:gau-divergence treats a point charge as the limit of a small ball of charge, whose field is smooth. Inside the ball the divergence is large and positive, and its integral over the ball is $4\pi$ for each size. The second way cuts the point out: take the region between a small sphere about the origin and the outer surface. There the field is smooth and the divergence is zero, so the flux out of the outer surface is the flux out of the small sphere, $4\pi$. @sec:ith-gauss-law uses this way.

The theorem gives only the total flux: in @ex:ith-cube it gave $5/2$ but not the split $1 + 1/2 + 1$. For the flux through one face, or through an open surface, you need the integral of Chapter 7.

::: check chk:ith-divergence
1. Find the flux of the field $\mathbf{F} = x^3\,\hat{\mathbf{x}} + y^3\,\hat{\mathbf{y}} + z^3\,\hat{\mathbf{z}}$ out of the sphere of radius $a$ about the origin. Use the divergence theorem, with the triple integral in spherical coordinates.
2. A field is constant, $\mathbf{F} = \mathbf{c}$. Show that its flux out of any closed surface is zero, and say what this means for the areas of the faces of a closed box when each is multiplied by its normal.
3. Find the flux of $\mathbf{F} = y\,\hat{\mathbf{x}} + z\,\hat{\mathbf{y}} + x\,\hat{\mathbf{z}}$ out of the cube $-1 \le x, y, z \le 1$, and explain the answer without integrals.
:::
